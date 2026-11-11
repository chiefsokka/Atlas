import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { requirePro } from "@/lib/entitlement";
import { handler } from "@/lib/validation";
import { enforceRateLimit } from "@/lib/rate-limit";
import { completeJson, studyPlanPrompt } from "@/lib/anthropic";

export const POST = handler(async () => {
  const session = await requireRole(["STUDENT"]);
  await requirePro(session.user, null, "The study planner");
  await enforceRateLimit(`studyplan:${session.user.id}`, 3, 3_600_000); // 3/hour

  const profile = await prisma.studentProfile.findUnique({
    where: { userId: session.user.id },
    include: { selectedSubjects: { include: { subject: true } } },
  });
  if (!profile) return Response.json({ error: "Profile not found" }, { status: 404 });

  // Pull recent performance to ground the plan.
  const [attempts, mocks] = await Promise.all([
    prisma.questionAttempt.findMany({
      where: { studentId: session.user.id },
      orderBy: { createdAt: "desc" },
      take: 100,
      include: { question: { select: { title: true, difficulty: true, unit: { select: { title: true, subject: { select: { name: true } } } } } } },
    }),
    prisma.mockExam.findMany({
      where: { studentId: session.user.id, completedAt: { not: null } },
      orderBy: { completedAt: "desc" },
      take: 5,
    }),
  ]);

  const targetGrades = (profile.targetGrades ?? {}) as Record<string, number>;
  const prompt = studyPlanPrompt({
    subjects: profile.selectedSubjects.map((s) => ({ name: s.subject.name, targetGrade: targetGrades[s.subjectId] })),
    mypYear: profile.mypYear,
    examDate: profile.examDate?.toISOString() ?? null,
    performanceSummary: {
      recentAttempts: attempts.map((a) => ({
        topic: a.question.unit.title,
        subject: a.question.unit.subject.name,
        correct: a.isCorrect,
        difficulty: a.question.difficulty,
      })),
      mockScores: mocks.map((m) => ({ score: m.score, maxScore: m.maxScore, breakdown: m.breakdown })),
    },
  });

  const studyPlan = await completeJson(prompt);
  await prisma.studentProfile.update({ where: { id: profile.id }, data: { studyPlan: studyPlan as object } });

  return Response.json({ studyPlan });
});
