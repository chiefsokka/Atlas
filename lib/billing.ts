import type Stripe from "stripe";
import { prisma } from "@/lib/prisma";
import { getStripe, mapStripeStatus } from "@/lib/stripe";
import { TIER_RANK, type Tier } from "@/lib/plans";

type Paid = "PLUS" | "PRO";
interface Found { subjectId: string; tier: Paid; status: ReturnType<typeof mapStripeStatus>; subId: string; itemId: string; periodEnd: Date | null }

/**
 * Make the SubjectPlan rows match what Stripe says this customer currently pays for.
 * Safe to run any number of times (webhooks can repeat or arrive out of order): it always reads the live state.
 */
export async function syncSubjectPlans(userId: string): Promise<void> {
  const user = await prisma.user.findUnique({ where: { id: userId }, select: { stripeCustomerId: true } });
  if (!user?.stripeCustomerId) return;
  const stripe = getStripe();
  const subs = await stripe.subscriptions.list({ customer: user.stripeCustomerId, status: "all", limit: 100, expand: ["data.items.data.price.product"] });

  const found: Found[] = [];
  for (const sub of subs.data) {
    const status = mapStripeStatus(sub.status);
    if (status === "CANCELED") continue;
    for (const item of sub.items.data) {
      const product = item.price.product as Stripe.Product | string;
      const meta = typeof product === "string" ? {} : product.metadata ?? {};
      const tier = meta.atlasTier as Paid | undefined;
      if (!meta.atlasSubjectId || (tier !== "PLUS" && tier !== "PRO")) continue;
      found.push({ subjectId: meta.atlasSubjectId, tier, status, subId: sub.id, itemId: item.id, periodEnd: new Date(sub.current_period_end * 1000) });
    }
  }

  // One row per subject: the highest tier wins; a lower duplicate (after an upgrade) is removed from Stripe so it stops billing.
  const best = new Map<string, Found>();
  for (const f of found) {
    const cur = best.get(f.subjectId);
    if (!cur || TIER_RANK[f.tier as Tier] > TIER_RANK[cur.tier as Tier]) best.set(f.subjectId, f);
  }
  for (const f of found) {
    if (best.get(f.subjectId) === f) continue;
    try {
      const sub = subs.data.find((s) => s.id === f.subId);
      if (sub && sub.items.data.length <= 1) await stripe.subscriptions.cancel(f.subId, { prorate: false });
      else await stripe.subscriptionItems.del(f.itemId, { proration_behavior: "none" });
    } catch (e) { console.error("[billing] could not remove replaced plan", f.subjectId, e); }
  }

  const keep = new Set<string>();
  for (const f of best.values()) {
    keep.add(f.subjectId);
    await prisma.subjectPlan.upsert({
      where: { userId_subjectId: { userId, subjectId: f.subjectId } },
      update: { tier: f.tier, status: f.status, stripeSubscriptionId: f.subId, currentPeriodEnd: f.periodEnd },
      create: { userId, subjectId: f.subjectId, tier: f.tier, status: f.status, stripeSubscriptionId: f.subId, currentPeriodEnd: f.periodEnd },
    });
  }
  // anything we recorded that Stripe no longer has is cancelled
  await prisma.subjectPlan.deleteMany({ where: { userId, stripeSubscriptionId: { not: null }, subjectId: { notIn: [...keep] } } });

  const top = [...best.values()].reduce<Paid | null>((a, f) => (a === "PRO" || f.tier === "PRO" ? "PRO" : "PLUS"), null);
  await prisma.user.update({
    where: { id: userId },
    data: { package: top === "PRO" ? "PRO" : top === "PLUS" ? "PREMIUM" : "FREE", ...(top ? { subscriptionStatus: "ACTIVE" as const } : {}) },
  });
}

/** Recompute the user-level summary (package, status) from their subject plans. */
export async function refreshUserSummary(userId: string) {
  const rows = await prisma.subjectPlan.findMany({ where: { userId, status: { in: ["ACTIVE", "TRIALING", "PAST_DUE"] } }, select: { tier: true } });
  const top = rows.some((r) => r.tier === "PRO") ? "PRO" : rows.length ? "PREMIUM" : "FREE";
  await prisma.user.update({
    where: { id: userId },
    data: { package: top, subscriptionStatus: rows.length ? "ACTIVE" : "NONE", ...(rows.length ? {} : { trialEndsAt: null }) },
  });
}

/** Admin override: give a student Free / Plus / Pro on one subject or on all of their subjects. No Stripe involved. */
export async function setAdminPlan(userId: string, subjectId: string | "ALL", tier: "FREE" | "PLUS" | "PRO") {
  let ids: string[];
  if (subjectId === "ALL") {
    const sel = await prisma.subjectSelection.findMany({ where: { studentProfile: { userId } }, select: { subjectId: true } });
    const have = await prisma.subjectPlan.findMany({ where: { userId }, select: { subjectId: true } });
    ids = [...new Set([...sel.map((s) => s.subjectId), ...have.map((h) => h.subjectId)])];
    if (!ids.length) ids = (await prisma.subject.findMany({ select: { id: true } })).map((s) => s.id);
  } else ids = [subjectId];
  if (tier === "FREE") {
    await prisma.subjectPlan.deleteMany({ where: { userId, subjectId: { in: ids } } });
  } else {
    for (const sid of ids) {
      await prisma.subjectPlan.upsert({
        where: { userId_subjectId: { userId, subjectId: sid } },
        update: { tier, status: "ACTIVE" },
        create: { userId, subjectId: sid, tier, status: "ACTIVE" },
      });
    }
  }
  await refreshUserSummary(userId);
}
