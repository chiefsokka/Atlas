import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { requirePro } from "@/lib/entitlement";
import { handler } from "@/lib/validation";
import { enforceRateLimit } from "@/lib/rate-limit";
import { completeJson, studyPlanPrompt, hasAi } from "@/lib/anthropic";
import { GeminiError, aiErrorMessage } from "@/lib/gemini";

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

  if (!hasAi()) {
    return Response.json({ error: "The AI planner is not available right now. Please try again later." }, { status: 503 });
  }

  type Plan = { weeks?: unknown[] } & Record<string, unknown>;
  let studyPlan: Plan | null = null;
  let lastErr: unknown = null;
  for (let attempt = 0; attempt < 2 && !studyPlan; attempt++) {
    try {
      const out = await completeJson<Plan>({ ...prompt, maxTokens: 8192 });
      if (out && Array.isArray(out.weeks) && out.weeks.length > 0) studyPlan = out;
      else lastErr = new Error("plan had no weeks");
    } catch (err) {
      lastErr = err;
      console.error("[study-plan] attempt", attempt + 1, err);
      if (err instanceof GeminiError && (err.kind === "quota" || err.kind === "auth")) break;
    }
  }
  if (!studyPlan) {
    const msg = lastErr instanceof GeminiError ? aiErrorMessage(lastErr) : "Pip couldn't build your plan this time. Please try again.";
    return Response.json({ error: msg }, { status: 503 });
  }
  await prisma.studentProfile.update({ where: { id: profile.id }, data: { studyPlan: studyPlan as object } });

  return Response.json({ studyPlan });
});
