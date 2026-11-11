import { prisma } from "@/lib/prisma";
import { ratio, type Factors } from "@/lib/performance";
import { criterionSplit } from "@/lib/marking";

/**
 * Builds a 100-mark practice test from the student's performance database.
 * Every candidate question is scored on how well it targets what the student is weak at:
 *   - topic (unit) weakness      - criterion weakness (using the criteria the question awards marks for)
 *   - difficulty fit             - freshness (questions they already aced are skipped)
 * Topics and criteria with no evidence yet count as moderately weak, so unexplored ground gets covered too.
 */

export interface PickedQuestion {
  id: string;
  maxMarks: number;
  difficulty: string;
  qType: string;
  unitId: string;
  unitTitle: string;
  criterion: string;
  reason: string;
}

interface Cand {
  id: string;
  maxMarks: number;
  difficulty: string;
  qType: string;
  unitId: string;
  unitTitle: string;
  split: Record<string, number>;
}

const DIFF_ORDER: Record<string, number> = { EASY: 0, MEDIUM: 1, HARD: 2 };

export async function buildPracticeTest(opts: {
  studentId: string;
  subjectId: string;
  factors: Factors;
  canAccessPremium: boolean;
  targetMarks?: number;
}): Promise<{ picked: PickedQuestion[]; total: number; focus: { units: string[]; criteria: string[] } }> {
  const target = opts.targetMarks ?? 100;
  const sf = opts.factors.subjects?.[opts.subjectId];

  // 1) which topics are worth fetching: weakest evidence-based first, then unexplored, then a few strong ones for balance
  const units = await prisma.unit.findMany({ where: { subjectId: opts.subjectId }, select: { id: true, title: true, _count: { select: { questions: true } } } });
  const usable = units.filter((u) => u._count.questions > 0);
  if (!usable.length) return { picked: [], total: 0, focus: { units: [], criteria: [] } };
  const unitScore = (id: string) => {
    const r = ratio(sf?.units?.[id]);
    return r === null ? 0.55 : 1 - r; // unexplored topics count as moderately weak
  };
  const ranked = [...usable].sort((a, b) => unitScore(b.id) - unitScore(a.id));
  const chosenUnits = ranked.slice(0, Math.max(5, Math.min(ranked.length, 8)));

  // 2) fetch their questions
  const rows = await prisma.topicalQuestion.findMany({
    where: { unitId: { in: chosenUnits.map((u) => u.id) }, ...(opts.canAccessPremium ? {} : { isPremium: false }), maxMarks: { gte: 1, lte: 12 } },
    select: { id: true, maxMarks: true, difficulty: true, qType: true, unitId: true, content: true },
    take: 1200,
  });

  // 3) what the student already nailed (skip) and the most recent attempt per question
  const attempts = await prisma.questionAttempt.findMany({
    where: { studentId: opts.studentId, questionId: { in: rows.map((r) => r.id) } },
    orderBy: { createdAt: "desc" },
    select: { questionId: true, marksAwarded: true, isCorrect: true },
  });
  const last = new Map<string, { marks: number | null; ok: boolean | null }>();
  for (const a of attempts) if (!last.has(a.questionId)) last.set(a.questionId, { marks: a.marksAwarded, ok: a.isCorrect });

  const unitTitle = new Map(units.map((u) => [u.id, u.title]));
  const cands: Cand[] = rows.map((r) => {
    const c = (r.content ?? {}) as { criteria?: Record<string, number>; criterion?: string };
    return { id: r.id, maxMarks: r.maxMarks, difficulty: r.difficulty, qType: r.qType, unitId: r.unitId, unitTitle: unitTitle.get(r.unitId) ?? "", split: criterionSplit({ criteria: c.criteria, criterion: c.criterion, maxMarks: r.maxMarks }) };
  });

  const critWeak = (k: string) => {
    const r = ratio(sf?.criteria?.[k]);
    return r === null ? 0.5 : 1 - r;
  };
  const diffRatio = (d: string) => ratio(sf?.difficulty?.[d]);
  const diffFit = (d: string) => {
    // students doing well on a difficulty should be stretched; students struggling get more of the level they are missing marks on
    const r = diffRatio(d);
    if (r === null) return 0.5;
    return r < 0.7 ? 0.8 : 0.45;
  };

  const scored = cands
    .map((q) => {
      const lastTry = last.get(q.id);
      if (lastTry && lastTry.ok === true) return null; // already full marks: not a weakness
      const total = Object.values(q.split).reduce((s, v) => s + v, 0) || 1;
      let cw = 0;
      let topCrit = "A";
      let topShare = -1;
      for (const [k, v] of Object.entries(q.split)) {
        cw += (v / total) * critWeak(k);
        if (v > topShare) { topShare = v; topCrit = k; }
      }
      const fresh = lastTry ? 0.7 : 1;
      const score = (0.5 * unitScore(q.unitId) + 0.38 * cw + 0.12 * diffFit(q.difficulty)) * fresh + Math.random() * 0.06;
      return { q, score, topCrit, cw };
    })
    .filter((x): x is { q: Cand; score: number; topCrit: string; cw: number } => !!x)
    .sort((a, b) => b.score - a.score);

  // 4) greedy fill to exactly `target` marks, with a cap per topic so one unit cannot swallow the test
  const picked: PickedQuestion[] = [];
  const used = new Set<string>();
  const perUnit = new Map<string, number>();
  const unitCap = Math.ceil(target * 0.4);
  let total = 0;
  const take = (x: { q: Cand; topCrit: string }, why: string) => {
    picked.push({ id: x.q.id, maxMarks: x.q.maxMarks, difficulty: x.q.difficulty, qType: x.q.qType, unitId: x.q.unitId, unitTitle: x.q.unitTitle, criterion: x.topCrit, reason: why });
    used.add(x.q.id);
    perUnit.set(x.q.unitId, (perUnit.get(x.q.unitId) ?? 0) + x.q.maxMarks);
    total += x.q.maxMarks;
  };
  const why = (x: { q: Cand; topCrit: string }) => {
    const ur = ratio(sf?.units?.[x.q.unitId]);
    const cr = ratio(sf?.criteria?.[x.topCrit]);
    if (ur !== null && ur < 0.7) return `Targets ${x.q.unitTitle}, where you scored ${Math.round(ur * 100)}%`;
    if (cr !== null && cr < 0.7) return `Builds Criterion ${x.topCrit}, currently ${Math.round(cr * 100)}%`;
    if (ur === null) return `New ground: ${x.q.unitTitle}`;
    return `Keeps ${x.q.unitTitle} sharp`;
  };
  for (const x of scored) {
    if (total >= target) break;
    if (x.q.maxMarks > target - total) continue;
    if ((perUnit.get(x.q.unitId) ?? 0) + x.q.maxMarks > unitCap) continue;
    take(x, why(x));
  }
  // top up to the exact total with anything that still fits
  for (const x of scored) {
    if (total >= target) break;
    if (used.has(x.q.id) || x.q.maxMarks > target - total) continue;
    take(x, why(x));
  }

  picked.sort((a, b) => (a.qType === "MCQ" ? 0 : 1) - (b.qType === "MCQ" ? 0 : 1) || DIFF_ORDER[a.difficulty] - DIFF_ORDER[b.difficulty]);
  const unitsFocus = Array.from(new Set(picked.map((p) => p.unitTitle))).slice(0, 5);
  const critsFocus = Array.from(new Set(picked.map((p) => p.criterion))).sort();
  return { picked, total, focus: { units: unitsFocus, criteria: critsFocus } };
}
