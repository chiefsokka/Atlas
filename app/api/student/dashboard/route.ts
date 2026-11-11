import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { tierMap, hasAnyPro } from "@/lib/entitlement";
import { handler } from "@/lib/validation";
import { updatePerformance, weakPoints, type Factors } from "@/lib/performance";
import { levelForScore, nextLevel, progressInLevel } from "@/lib/levels";

/** Aggregated data for the student dashboard's four zones. */
export const GET = handler(async () => {
  const session = await requireRole(["STUDENT", "ADMIN"]);
  const userId = session.user.id;

  const [profile, recentActivity, upcomingAssignments, latestDiagnostic, recentMocks, attemptStats] =
    await Promise.all([
      prisma.studentProfile.findUnique({
        where: { userId },
        include: { selectedSubjects: { include: { subject: true } } },
      }),
      prisma.activityEvent.findMany({
        where: { userId },
        orderBy: { createdAt: "desc" },
        take: 10,
      }),
      prisma.assignment.findMany({
        where: {
          classroom: { enrollments: { some: { studentId: userId } } },
          dueDate: { gte: new Date() },
        },
        orderBy: { dueDate: "asc" },
        take: 5,
        include: {
          classroom: { select: { name: true, subject: { select: { name: true, color: true } } } },
          submissions: { where: { studentId: userId }, select: { id: true } },
        },
      }),
      prisma.diagnosticReport.findFirst({
        where: { studentId: userId },
        orderBy: { generatedAt: "desc" },
      }),
      prisma.mockExam.findMany({
        where: { studentId: userId, completedAt: { not: null } },
        orderBy: { completedAt: "desc" },
        take: 3,
        include: { subject: { select: { name: true, color: true } } },
      }),
      prisma.questionAttempt.groupBy({
        by: ["isCorrect"],
        where: { studentId: userId },
        _count: true,
      }),
    ]);

  // Per-subject progress: % of recent attempts correct (proxy until richer analytics).
  const subjectProgress = await Promise.all(
    (profile?.selectedSubjects ?? []).map(async (sel) => {
      const [total, correct] = await Promise.all([
        prisma.questionAttempt.count({
          where: { studentId: userId, question: { unit: { subjectId: sel.subjectId } } },
        }),
        prisma.questionAttempt.count({
          where: { studentId: userId, isCorrect: true, question: { unit: { subjectId: sel.subjectId } } },
        }),
      ]);
      const targetGrades = (profile?.targetGrades ?? {}) as Record<string, number>;
      return {
        subject: sel.subject,
        attempted: total,
        accuracy: total ? Math.round((correct / total) * 100) : null,
        targetGrade: targetGrades[sel.subjectId] ?? null,
      };
    })
  );

  // level + the line of advice for the home page (Pip's report when there is one, otherwise the lowest criterion/topic)
  let perf = await prisma.performanceProfile.findUnique({ where: { studentId: userId } });
  if (!perf) perf = (await updatePerformance(userId).catch(() => null))?.row ?? null;
  let performance: Record<string, unknown> | null = null;
  try {
  if (perf) {
    const lvl = levelForScore(perf.ascentScore);
    const nxt = nextLevel(lvl.index);
    const weak = weakPoints(perf.factors as unknown as Factors, { limit: 1 })[0];
    const report = perf.report as { adviceLine?: string } | null;
    performance = {
      levelIndex: lvl.index,
      levelName: lvl.name,
      ascentScore: perf.ascentScore,
      progress: progressInLevel(perf.ascentScore),
      nextName: nxt?.name ?? null,
      attempts: perf.attempts,
      adviceLine:
        report?.adviceLine ??
        (weak ? `${weak.kind === "criterion" ? `${weak.label} in ${weak.subject}` : `${weak.label} (${weak.subject})`} is your lowest at ${Math.round(weak.ratio * 100)}%. A few targeted questions will lift it.` : null),
      adviceFromPip: !!report?.adviceLine,
    };
  }
  } catch (e) {
    console.error("[dashboard] performance block failed", e);
    performance = null;
  }

  let studyPlan: unknown = null;
  try { studyPlan = hasAnyPro(await tierMap(session.user)) ? profile?.studyPlan ?? null : null; } catch (e) { console.error("[dashboard] tier lookup failed", e); }

  return Response.json({
    performance,
    streakDays: profile?.streakDays ?? 0,
    mypYear: profile?.mypYear,
    subjectProgress,
    recentActivity,
    upcomingAssignments: upcomingAssignments.map((a) => ({
      id: a.id,
      title: a.title,
      type: a.type,
      dueDate: a.dueDate,
      classroom: a.classroom.name,
      subject: a.classroom.subject,
      submitted: a.submissions.length > 0,
    })),
    diagnostic: latestDiagnostic,
    recentMocks,
    attemptStats,
    studyPlan,
  });
});
