import { prisma } from "@/lib/prisma";
import { hasActiveSubscription, hasPremiumAccess } from "@/lib/auth";
import { PLUS_COURSEWORK_CHECKS, QUESTION_LIMIT, TIER_RANK, type Tier } from "@/lib/plans";

/** Does the 7-day sign-up trial unlock everything? Set to false to make the trial a no-op. */
export const TRIAL_GRANTS_PRO = false;

type U = { id: string; role: string; subscriptionStatus: string; trialEndsAt?: string | null };

/** Staff (admins, institution admins, verified teachers) see everything; students are limited by what they pay for. */
async function isStaff(user: U): Promise<boolean> {
  if (user.role === "STUDENT") return false;
  return hasPremiumAccess(user as Parameters<typeof hasPremiumAccess>[0]);
}

function trialActive(user: U): boolean {
  return TRIAL_GRANTS_PRO && user.role === "STUDENT" && user.subscriptionStatus === "TRIALING" && hasActiveSubscription("TRIALING", user.trialEndsAt ?? null);
}

/** The student's tier in every subject they have paid for (live from the database). Missing subject = FREE. */
export async function tierMap(user: U): Promise<{ all: Tier | null; bySubject: Record<string, Tier> }> {
  if (await isStaff(user)) return { all: "PRO", bySubject: {} };
  if (trialActive(user)) return { all: "PRO", bySubject: {} };
  const rows = await prisma.subjectPlan.findMany({
    where: { userId: user.id, status: { in: ["ACTIVE", "TRIALING", "PAST_DUE"] } },
    select: { subjectId: true, tier: true, status: true, currentPeriodEnd: true },
  });
  const bySubject: Record<string, Tier> = {};
  for (const r of rows) {
    // a lapsed card gets a short grace period, then the plan stops counting
    if (r.status === "PAST_DUE" && r.currentPeriodEnd && r.currentPeriodEnd.getTime() + 3 * 86_400_000 < Date.now()) continue;
    bySubject[r.subjectId] = r.tier;
  }
  return { all: null, bySubject };
}

export function tierFor(m: { all: Tier | null; bySubject: Record<string, Tier> }, subjectId?: string | null): Tier {
  if (m.all) return m.all;
  return subjectId ? m.bySubject[subjectId] ?? "FREE" : "FREE";
}

export function hasAnyPro(m: { all: Tier | null; bySubject: Record<string, Tier> }): boolean {
  return m.all === "PRO" || Object.values(m.bySubject).includes("PRO");
}

export function hasAnyPlus(m: { all: Tier | null; bySubject: Record<string, Tier> }): boolean {
  return m.all === "PLUS" || m.all === "PRO" || Object.values(m.bySubject).some((t) => t === "PLUS" || t === "PRO");
}

function monthStart(): Date {
  const d = new Date();
  return new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), 1));
}

/** AI coursework checks used this month and the allowance: unlimited on Pro, a small monthly allowance on Plus, none on Free. */
export async function courseworkAllowance(user: U) {
  const m = await tierMap(user);
  if (hasAnyPro(m)) return { tier: "PRO" as const, limit: Infinity, used: 0 };
  const used = await prisma.courseWorkSubmission.count({ where: { studentId: user.id, submittedAt: { gte: monthStart() } } });
  return { tier: hasAnyPlus(m) ? ("PLUS" as const) : ("FREE" as const), limit: hasAnyPlus(m) ? PLUS_COURSEWORK_CHECKS : 0, used };
}

/** Throw a paywalled 403 unless this user may run another coursework check. */
export async function requireCourseworkCheck(user: U) {
  const a = await courseworkAllowance(user);
  if (a.used >= a.limit) {
    const msg = a.tier === "PLUS"
      ? `You have used your ${PLUS_COURSEWORK_CHECKS} coursework checks for this month. Pro has unlimited checks.`
      : "The coursework checker is part of the Plus and Pro plans.";
    throw Response.json({ error: msg, paywalled: true, need: a.tier === "PLUS" ? "PRO" : "PLUS" }, { status: 403 });
  }
  return a;
}

/** Throw a paywalled 403 unless the user has Pro in this subject (or in any subject when none is given). */
export async function requirePro(user: U, subjectId?: string | null, what = "This feature") {
  const m = await tierMap(user);
  const ok = subjectId ? tierFor(m, subjectId) === "PRO" : hasAnyPro(m);
  if (!ok) throw Response.json({ error: `${what} is part of the Pro plan.`, paywalled: true, need: "PRO" }, { status: 403 });
  return m;
}

/**
 * Which of a subject's questions this tier can open: the first N in topic order (same order the question bank lists).
 * Returns the set of unlocked question ids, or null when every question is open.
 */
export async function unlockedQuestionIds(subjectId: string, tier: Tier): Promise<Set<string> | null> {
  const limit = QUESTION_LIMIT[tier];
  if (!Number.isFinite(limit)) return null;
  const rows = await prisma.topicalQuestion.findMany({
    where: { unit: { subjectId } },
    select: { id: true },
    orderBy: [{ unit: { order: "asc" } }, { createdAt: "asc" }, { id: "asc" }],
    take: limit,
  });
  return new Set(rows.map((r) => r.id));
}

/** Can this user open one specific question? */
export async function canOpenQuestion(user: U, questionId: string): Promise<boolean> {
  const q = await prisma.topicalQuestion.findUnique({ where: { id: questionId }, select: { unit: { select: { subjectId: true } } } });
  if (!q) return false;
  const m = await tierMap(user);
  const tier = tierFor(m, q.unit.subjectId);
  const ids = await unlockedQuestionIds(q.unit.subjectId, tier);
  return ids === null || ids.has(questionId);
}

export { TIER_RANK };

/** Mark questions locked/unlocked for this user and strip the content of locked ones. Each item needs its subject id. */
export async function lockQuestions<T extends { id: string }>(
  user: U,
  items: T[],
  subjectOf: (t: T) => string,
  strip: (keyof T)[]
): Promise<(T & { locked: boolean })[]> {
  const m = await tierMap(user);
  const cache = new Map<string, Set<string> | null>();
  const out: (T & { locked: boolean })[] = [];
  for (const it of items) {
    const sid = subjectOf(it);
    if (!cache.has(sid)) cache.set(sid, await unlockedQuestionIds(sid, tierFor(m, sid)));
    const set = cache.get(sid)!;
    const locked = set !== null && !set.has(it.id);
    const copy = { ...it, locked } as T & { locked: boolean };
    if (locked) for (const f of strip) (copy as Record<keyof T, unknown>)[f] = null;
    // video solutions are Pro-only even on questions the tier can open
    else if (tierFor(m, sid) !== "PRO" && "videoSolutionUrl" in copy) (copy as Record<string, unknown>).videoSolutionUrl = null;
    out.push(copy);
  }
  return out;
}

/** Premium-flagged resources (videos, lessons, flashcards, books, papers) need Pro in their subject. Unflagged ones stay free. */
export async function markLockedBySubject<T extends { isPremium: boolean }>(
  user: U,
  items: T[],
  subjectOf: (t: T) => string | null | undefined,
  strip: (keyof T)[] = []
): Promise<(T & { locked: boolean })[]> {
  const m = await tierMap(user);
  return items.map((it) => {
    const locked = it.isPremium && tierFor(m, subjectOf(it)) !== "PRO";
    const copy = { ...it, locked } as T & { locked: boolean };
    if (locked) for (const f of strip) (copy as Record<keyof T, unknown>)[f] = null;
    return copy;
  });
}

export async function requireProItem(user: U, item: { isPremium: boolean }, subjectId?: string | null) {
  if (!item.isPremium) return;
  await requirePro(user, subjectId ?? null, "This resource");
}
