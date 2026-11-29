import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { handler } from "@/lib/validation";
import { tierMap, tierFor, hasAnyPro, hasAnyPlus, courseworkAllowance, TRIAL_GRANTS_PRO } from "@/lib/entitlement";
import { ANNUAL_DISCOUNT_PCT, PLAN_ANNUAL_CENTS, PLAN_PRICE_CENTS, QUESTION_LIMIT } from "@/lib/plans";

// Per-request data: never prerender or cache.
export const dynamic = "force-dynamic";

export const GET = handler(async () => {
  const session = await requireAuth();
  const me = await prisma.user.findUniqueOrThrow({ where: { id: session.user.id }, select: { id: true, role: true, subscriptionStatus: true, trialEndsAt: true, stripeCustomerId: true } });
  const m = await tierMap({ id: me.id, role: me.role, subscriptionStatus: me.subscriptionStatus, trialEndsAt: me.trialEndsAt?.toISOString() ?? null });
  const [sel, plans] = await Promise.all([
    prisma.subjectSelection.findMany({
      where: { studentProfile: { userId: me.id } },
      select: { subject: { select: { id: true, name: true, color: true } } },
    }),
    prisma.subjectPlan.findMany({ where: { userId: me.id }, select: { subjectId: true, status: true, currentPeriodEnd: true } }),
  ]);
  const meta = new Map(plans.map((p) => [p.subjectId, p]));
  const trial = TRIAL_GRANTS_PRO && me.subscriptionStatus === "TRIALING" && me.trialEndsAt && me.trialEndsAt > new Date();
  return Response.json({
    trialActive: Boolean(trial),
    trialEndsAt: me.trialEndsAt?.toISOString() ?? null,
    hasPro: hasAnyPro(m),
    hasPlus: hasAnyPlus(m),
    coursework: await courseworkAllowance({ id: me.id, role: me.role, subscriptionStatus: me.subscriptionStatus, trialEndsAt: me.trialEndsAt?.toISOString() ?? null }).then((a) => ({ tier: a.tier, limit: Number.isFinite(a.limit) ? a.limit : null, used: a.used })),
    hasBilling: Boolean(me.stripeCustomerId),
    prices: PLAN_PRICE_CENTS,
    annualPrices: PLAN_ANNUAL_CENTS,
    annualDiscountPct: ANNUAL_DISCOUNT_PCT,
    limits: { FREE: QUESTION_LIMIT.FREE, PLUS: QUESTION_LIMIT.PLUS },
    subjects: sel.map((s) => ({ ...s.subject, tier: tierFor(m, s.subject.id), status: meta.get(s.subject.id)?.status ?? null, renews: meta.get(s.subject.id)?.currentPeriodEnd ?? null })),
  });
});
