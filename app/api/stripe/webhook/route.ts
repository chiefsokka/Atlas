import type Stripe from "stripe";
import { prisma } from "@/lib/prisma";
import { handler } from "@/lib/validation";
import { getStripe } from "@/lib/stripe";
import { syncSubjectPlans } from "@/lib/billing";

export const runtime = "nodejs";

/**
 * Stripe webhook. Every relevant event just triggers a re-sync of that customer from Stripe's live state,
 * so replayed, duplicated or out-of-order events cannot corrupt access. Events to enable in Stripe:
 * checkout.session.completed, customer.subscription.created / updated / deleted, invoice.payment_failed.
 */
export const POST = handler(async (req: Request) => {
  const stripe = getStripe();
  const signature = req.headers.get("stripe-signature");
  const secret = process.env.STRIPE_WEBHOOK_SECRET;
  if (!signature || !secret) return Response.json({ error: "Webhook not configured" }, { status: 503 });

  const raw = await req.text();
  let event: Stripe.Event;
  try {
    event = stripe.webhooks.constructEvent(raw, signature, secret);
  } catch {
    return Response.json({ error: "Invalid signature" }, { status: 400 });
  }

  let customer: string | null = null;
  const o = event.data.object as { customer?: string | { id: string } | null };
  if (
    event.type.startsWith("customer.subscription.") ||
    event.type === "checkout.session.completed" ||
    event.type === "invoice.payment_failed" ||
    event.type === "invoice.paid"
  ) customer = typeof o.customer === "string" ? o.customer : o.customer?.id ?? null;

  if (customer) {
    const user = await prisma.user.findUnique({ where: { stripeCustomerId: customer }, select: { id: true } });
    if (!user) console.warn("[stripe] webhook for unknown customer", customer);
    else await syncSubjectPlans(user.id);
  }
  return Response.json({ received: true });
});
