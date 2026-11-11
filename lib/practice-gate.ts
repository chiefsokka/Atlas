import { prisma } from "@/lib/prisma";

/** Questions a student must complete per criterion in a subject before the practice test opens. */
export const PRACTICE_MIN = 20;

export interface Readiness {
  ready: boolean;
  /** criterion letter -> { done, need } for every criterion that is required in this subject */
  criteria: Record<string, { done: number; need: number }>;
}

type Row = { subjectId: string; key: string; n: number };

/**
 * A practice test only opens once the student has completed at least 20 questions in the subject for each criterion
 * (Mathematics criterion C is exempt). A criterion with fewer than 20 questions in the bank needs all of them.
 */
export async function practiceReadiness(userId: string, subjects: { id: string; name: string }[]): Promise<Record<string, Readiness>> {
  const avail = await prisma.$queryRaw<Row[]>`
    SELECT u."subjectId" AS "subjectId", k.key AS key, count(*)::int AS n
    FROM "TopicalQuestion" q
    JOIN "Unit" u ON u.id = q."unitId"
    CROSS JOIN LATERAL jsonb_object_keys(CASE WHEN jsonb_typeof(q.content->'criteria') = 'object' THEN q.content->'criteria' ELSE '{}'::jsonb END) AS k(key)
    GROUP BY 1, 2`;
  const done = await prisma.$queryRaw<Row[]>`
    SELECT u."subjectId" AS "subjectId", k.key AS key, count(DISTINCT a."questionId")::int AS n
    FROM "QuestionAttempt" a
    JOIN "TopicalQuestion" q ON q.id = a."questionId"
    JOIN "Unit" u ON u.id = q."unitId"
    CROSS JOIN LATERAL jsonb_object_keys(
      CASE WHEN jsonb_typeof(COALESCE(a."criteriaMarks", q.content->'criteria')) = 'object' THEN COALESCE(a."criteriaMarks", q.content->'criteria') ELSE '{}'::jsonb END
    ) AS k(key)
    WHERE a."studentId" = ${userId}
    GROUP BY 1, 2`;
  const out: Record<string, Readiness> = {};
  for (const s of subjects) {
    const isMaths = /math/i.test(s.name);
    const criteria: Readiness["criteria"] = {};
    for (const c of ["A", "B", "C", "D"]) {
      if (isMaths && c === "C") continue;
      const have = avail.find((r) => r.subjectId === s.id && r.key === c)?.n ?? 0;
      if (have === 0) continue; // nothing to practise for this criterion in the bank
      const d = done.find((r) => r.subjectId === s.id && r.key === c)?.n ?? 0;
      criteria[c] = { done: Math.min(d, PRACTICE_MIN), need: Math.min(PRACTICE_MIN, have) };
    }
    out[s.id] = { ready: Object.values(criteria).every((v) => v.done >= v.need), criteria };
  }
  return out;
}
