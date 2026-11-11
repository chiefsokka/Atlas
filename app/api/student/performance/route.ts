import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";
import { updatePerformance, weakPoints, type Factors } from "@/lib/performance";
import { LEVELS, levelForScore, nextLevel, progressInLevel } from "@/lib/levels";

export const dynamic = "force-dynamic";

/** The student's level plus every factor behind it. Recomputes on read so it can never be stale. */
export const GET = handler(async () => {
  const session = await requireRole(["STUDENT"]);
  const { row } = await updatePerformance(session.user.id);
  const level = levelForScore(row.ascentScore);
  const next = nextLevel(level.index);
  const factors = row.factors as unknown as Factors;
  const recentTests = await prisma.practiceTest.findMany({
    where: { studentId: session.user.id, status: "SUBMITTED" },
    orderBy: { submittedAt: "desc" },
    take: 5,
    select: { id: true, title: true, score: true, totalMarks: true, submittedAt: true },
  });
  return Response.json({
    level: { index: level.index, name: level.name, blurb: level.blurb, min: level.min },
    next: next ? { name: next.name, min: next.min } : null,
    progress: progressInLevel(row.ascentScore),
    ascentScore: row.ascentScore,
    attempts: row.attempts,
    marksAwarded: row.marksAwarded,
    marksPossible: row.marksPossible,
    practiceTests: row.practiceTests,
    factors,
    weak: weakPoints(factors, { limit: 8 }),
    report: row.report,
    reportAt: row.reportAt,
    studyPlan: row.studyPlan,
    history: row.history,
    recentTests,
    levels: LEVELS,
  });
});
