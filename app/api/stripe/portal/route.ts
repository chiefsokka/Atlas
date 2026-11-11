import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { handler } from "@/lib/validation";
import { getStripe } from "@/lib/stripe";

// Per-request data: never prerender or cache.
export const dynamic = "force-dynamic";

/** Stripe Customer Portal for self-serve billing management. */
export const GET = handler(async () => {
  const session = await requireAuth();
  const user = await prisma.user.findUniqueOrThrow({ where: { id: session.user.id } });
  if (!user.stripeCustomerId) {
    return Response.json({ error: "No billing account yet." }, { status: 404 });
  }
  const stripe = getStripe();
  const portal = await stripe.billingPortal.sessions.create({
    customer: user.stripeCustomerId,
    return_url: `${process.env.NEXTAUTH_URL}/student/subscription`,
  });
  return Response.json({ url: portal.url });
});
