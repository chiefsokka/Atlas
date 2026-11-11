import type { Prisma } from "@prisma/client";
import { prisma } from "@/lib/prisma";
import { levelForScore } from "@/lib/levels";

/**
 * The student performance database. Every attempt (self-marked, Pip-checked or practice test) feeds one
 * PerformanceProfile row per student: level, ascent score, and the breakdown by subject, criterion, topic and difficulty.
 * Practice tests, the diagnostic report, the study plan and the dashboard all read from this.
 */

export interface Bucket { awarded: number; possible: number; attempts: number }
export interface SubjectFactors {
  name: string;
  awarded: number;
  possible: number;
  attempts: number;
  criteria: Record<string, Bucket>;
  units: Record<string, Bucket & { title: string }>;
  difficulty: Record<string, Bucket>;
}
export interface Factors { subjects: Record<string, SubjectFactors> }

const DIFF_WEIGHT: Record<string, number> = { EASY: 0.8, MEDIUM: 1, HARD: 1.3 };

const bucket = (): Bucket => ({ awarded: 0, possible: 0, attempts: 0 });
const add = (b: Bucket, awarded: number, possible: number) => {
  b.awarded += awarded;
  b.possible += possible;
  b.attempts += 1;
};

export const ratio = (b?: Bucket | null) => (b && b.possible > 0 ? b.awarded / b.possible : null);

export async function computeFactors(studentId: string) {
  const attempts = await prisma.questionAttempt.findMany({
    where: { studentId },
    orderBy: { createdAt: "desc" },
    take: 600,
    select: {
      isCorrect: true,
      marksAwarded: true,
      criteriaMarks: true,
      source: true,
      question: {
        select: {
          maxMarks: true,
          difficulty: true,
          content: true,
          unit: { select: { id: true, title: true, subject: { select: { id: true, name: true } } } },
        },
      },
    },
  });

  const factors: Factors = { subjects: {} };
  let wNum = 0;
  let wDen = 0;
  let wEvidence = 0;
  let totalAwarded = 0;
  let totalPossible = 0;

  attempts.forEach((a, i) => {
    const q = a.question;
    const max = q.maxMarks > 0 ? q.maxMarks : 1;
    const hasMarks = a.marksAwarded !== null && a.marksAwarded !== undefined;
    if (!hasMarks && a.isCorrect === null) return;
    const awarded = hasMarks ? Math.min(max, Math.max(0, a.marksAwarded as number)) : a.isCorrect ? max : 0;

    const subj = (factors.subjects[q.unit.subject.id] ??= {
      name: q.unit.subject.name,
      awarded: 0,
      possible: 0,
      attempts: 0,
      criteria: {},
      units: {},
      difficulty: {},
    });
    subj.awarded += awarded;
    subj.possible += max;
    subj.attempts += 1;
    add((subj.units[q.unit.id] ??= { ...bucket(), title: q.unit.title }), awarded, max);
    add((subj.difficulty[q.difficulty] ??= bucket()), awarded, max);

    const cm = a.criteriaMarks as Record<string, { awarded: number; max: number }> | null;
    if (cm && typeof cm === "object") {
      for (const [k, v] of Object.entries(cm)) {
        if (v && typeof v.max === "number" && v.max > 0) add((subj.criteria[k] ??= bucket()), v.awarded ?? 0, v.max);
      }
    }

    // ascent score inputs: recency-weighted, harder questions count more, practice tests count most, self-marks least
    const recency = Math.pow(0.992, i);
    const srcW = a.source === "practice" ? 1.4 : a.source === "bank" ? 1 : 0.55;
    const w = recency * srcW * (DIFF_WEIGHT[q.difficulty] ?? 1);
    wNum += (awarded / max) * w;
    wDen += w;
    wEvidence += srcW;
    totalAwarded += awarded;
    totalPossible += max;
  });

  const mastery = wDen > 0 ? wNum / wDen : 0;
  const confidence = Math.min(1, Math.sqrt(wEvidence / 140));
  const ascentScore = Math.round(mastery * confidence * 1000) / 10;
  return { factors, ascentScore, attempts: attempts.length, totalAwarded, totalPossible, mastery, confidence };
}

/** Recompute and store the student's performance profile. Safe to call after every attempt. */
export async function updatePerformance(studentId: string) {
  const c = await computeFactors(studentId);
  const level = levelForScore(c.ascentScore);
  const existing = await prisma.performanceProfile.findUnique({ where: { studentId } });
  const practiceTests = await prisma.practiceTest.count({ where: { studentId, status: "SUBMITTED" } });

  const hist = Array.isArray(existing?.history) ? (existing!.history as { at: string; ascentScore: number; levelIndex: number; attempts: number }[]) : [];
  const today = new Date().toISOString().slice(0, 10);
  const last = hist[hist.length - 1];
  const point = { at: new Date().toISOString(), ascentScore: c.ascentScore, levelIndex: level.index, attempts: c.attempts };
  if (last && last.at.slice(0, 10) === today) hist[hist.length - 1] = point;
  else hist.push(point);

  const data = {
    levelIndex: level.index,
    levelName: level.name,
    ascentScore: c.ascentScore,
    attempts: c.attempts,
    marksAwarded: c.totalAwarded,
    marksPossible: c.totalPossible,
    practiceTests,
    factors: c.factors as unknown as Prisma.InputJsonValue,
    history: hist.slice(-90) as unknown as Prisma.InputJsonValue,
  };
  const row = await prisma.performanceProfile.upsert({
    where: { studentId },
    create: { studentId, ...data },
    update: data,
  });
  return { row, leveledUp: !!existing && level.index > existing.levelIndex, previousLevel: existing?.levelName ?? null };
}

export interface WeakPoint {
  subjectId: string;
  subject: string;
  kind: "criterion" | "unit";
  key: string;
  label: string;
  ratio: number;
  attempts: number;
}

/** Ranked weak points (lowest ratio first) from the stored factors. Unattempted topics are handled by the caller. */
export function weakPoints(factors: Factors, opts: { subjectId?: string | null; limit?: number } = {}): WeakPoint[] {
  const out: WeakPoint[] = [];
  for (const [sid, s] of Object.entries(factors.subjects ?? {})) {
    if (opts.subjectId && sid !== opts.subjectId) continue;
    for (const [k, b] of Object.entries(s.criteria)) {
      const r = ratio(b);
      if (r !== null && b.attempts >= 1 && r < 0.75) out.push({ subjectId: sid, subject: s.name, kind: "criterion", key: k, label: `Criterion ${k}`, ratio: r, attempts: b.attempts });
    }
    for (const [uid, b] of Object.entries(s.units)) {
      const r = ratio(b);
      if (r !== null && r < 0.7) out.push({ subjectId: sid, subject: s.name, kind: "unit", key: uid, label: b.title, ratio: r, attempts: b.attempts });
    }
  }
  return out.sort((a, b) => a.ratio - b.ratio).slice(0, opts.limit ?? 12);
}
