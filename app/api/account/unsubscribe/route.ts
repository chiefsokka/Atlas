import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { handler } from "@/lib/validation";
import { getStripe, stripeConfigured } from "@/lib/stripe";

/** Stops marketing email and cancels the paid plan at the end of the current period (access continues until then). */
export const POST = handler(async () => {
  const s = await requireAuth();
  await prisma.user.update({ where: { id: s.user.id }, data: { marketingOptOut: true } });
  let cancelled = false;
  const sub = await prisma.userSubscription.findUnique({ where: { userId: s.user.id }, select: { stripeSubscriptionId: true } });
  if (sub?.stripeSubscriptionId && stripeConfigured()) {
    try { await getStripe().subscriptions.update(sub.stripeSubscriptionId, { cancel_at_period_end: true }); cancelled = true; }
    catch (e) { console.error("[unsubscribe] stripe:", e); }
  }
  return Response.json({ ok: true, cancelled });
});
