import { prisma } from "@/lib/prisma";
import { completeJson, diagnosticPrompt, hasAi } from "@/lib/anthropic";

interface DiagnosticJson {
  weakAreas: { topic: string; severity: string; evidence: string }[];
  recommendations?: { action: string; reason: string }[];
  studyPlanUpdate?: Record<string, unknown>;
}

/**
 * Shared diagnostic pipeline — used by POST /api/ai/diagnostic and
 * auto-triggered by the mock-exam result webhook.
 * Returns null when there is no data or AI is unconfigured.
 */
export async function generateDiagnostic(studentId: string, subjectId?: string | null) {
  const [attempts, mocks] = await Promise.all([
    prisma.questionAttempt.findMany({
      where: { studentId },
      orderBy: { createdAt: "desc" },
      take: 100,
      include: {
        question: {
          select: {
            title: true,
            difficulty: true,
            unit: { select: { title: true, subject: { select: { id: true, name: true } } } },
          },
        },
      },
    }),
    prisma.mockExam.findMany({
      where: { studentId, completedAt: { not: null } },
      orderBy: { completedAt: "desc" },
      take: 5,
    }),
  ]);

  if (attempts.length === 0 && mocks.length === 0) return null;
  if (!hasAi()) return null;

  const prompt = diagnosticPrompt({
    questionAttempts: attempts.map((a) => ({
      topic: a.question.unit.title,
      subject: a.question.unit.subject.name,
      difficulty: a.question.difficulty,
      correct: a.isCorrect,
      timeSpentSec: a.timeSpentSec,
    })),
    mockExams: mocks.map((m) => ({ score: m.score, maxScore: m.maxScore, breakdown: m.breakdown })),
  });

  try {
    const result = await completeJson<DiagnosticJson>(prompt);
    return prisma.diagnosticReport.create({
      data: {
        studentId,
        subjectId: subjectId ?? null,
        weakAreas: result.weakAreas as object[],
        recommendations: (result.recommendations as object[]) ?? undefined,
        studyPlanUpdate: (result.studyPlanUpdate as object) ?? undefined,
      },
    });
  } catch (err) {
    console.error("[diagnostics]", err);
    return null;
  }
}
