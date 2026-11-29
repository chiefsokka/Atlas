import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { parseBody, handler } from "@/lib/validation";
import { getStripe } from "@/lib/stripe";
import { PLAN_ANNUAL_CENTS, PLAN_PRICE_CENTS, TIER_RANK, type Tier } from "@/lib/plans";
import { syncSubjectPlans } from "@/lib/billing";

/** Start a Stripe Checkout for one or more subject plans (Plus $5 / Pro $10 per subject per month). */
export const POST = handler(async (req: Request) => {
  const session = await requireRole(["STUDENT"]);
  const { items, interval } = await parseBody(req, z.object({
    interval: z.enum(["month", "year"]).default("month"),
    items: z.array(z.object({ subjectId: z.string().min(1), tier: z.enum(["PLUS", "PRO"]) })).min(1).max(12),
  }));

  const user = await prisma.user.findUniqueOrThrow({ where: { id: session.user.id } });
  if (user.stripeCustomerId) await syncSubjectPlans(user.id).catch(() => {});
  const [subjects, owned] = await Promise.all([
    prisma.subject.findMany({ where: { id: { in: items.map((i) => i.subjectId) } }, select: { id: true, name: true } }),
    prisma.subjectPlan.findMany({ where: { userId: user.id, status: { in: ["ACTIVE", "TRIALING", "PAST_DUE"] } }, select: { subjectId: true, tier: true } }),
  ]);
  const name = new Map(subjects.map((s) => [s.id, s.name]));
  const have = new Map(owned.map((o) => [o.subjectId, o.tier as Tier]));

  const lines = [];
  const seen = new Set<string>();
  for (const it of items) {
    if (!name.has(it.subjectId) || seen.has(it.subjectId)) continue;
    seen.add(it.subjectId);
    if (TIER_RANK[it.tier] <= TIER_RANK[have.get(it.subjectId) ?? "FREE"]) continue; // already on this or a higher plan
    lines.push({
      quantity: 1,
      price_data: {
        currency: "usd",
        unit_amount: interval === "year" ? PLAN_ANNUAL_CENTS[it.tier] : PLAN_PRICE_CENTS[it.tier],
        recurring: { interval },
        product_data: { name: `Atlas ${it.tier === "PRO" ? "Pro" : "Plus"}${interval === "year" ? " (annual)" : ""}: ${name.get(it.subjectId)}`, metadata: { atlasSubjectId: it.subjectId, atlasTier: it.tier } },
      },
    });
  }
  if (!lines.length) return Response.json({ error: "You already have those plans." }, { status: 409 });

  const stripe = getStripe();
  let customerId = user.stripeCustomerId;
  if (!customerId) {
    const customer = await stripe.customers.create({ email: user.email, name: user.name ?? undefined, metadata: { atlasUserId: user.id } });
    customerId = customer.id;
    await prisma.user.update({ where: { id: user.id }, data: { stripeCustomerId: customerId } });
  }
  const base = (process.env.NEXTAUTH_URL ?? "").replace(/\/$/, "");
  const checkout = await stripe.checkout.sessions.create({
    customer: customerId,
    mode: "subscription",
    payment_method_types: ["card"],
    line_items: lines,
    allow_promotion_codes: true,
    success_url: `${base}/student/subscription?success=1`,
    cancel_url: `${base}/student/subscription?canceled=1`,
    metadata: { atlasUserId: user.id },
  });
  return Response.json({ url: checkout.url });
});
