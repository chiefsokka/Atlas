import { prisma } from "@/lib/prisma";
import { notify, trackEvent } from "@/lib/activity";
import { generateDiagnostic } from "@/lib/diagnostics";

export interface MockResultInput {
  studentId: string;
  subjectId?: string;
  score: number;
  maxScore: number;
  breakdown: { topicId: string; topicName?: string; score: number; maxScore: number }[];
  completedAt: string;
  externalSessionId: string;
}

/** Saves one finished mock exam (idempotent on externalSessionId), tells the student's teachers and refreshes the diagnostic. Used by the result webhook and by the Launchpad sync. */
export async function recordMockResult(data: MockResultInput, studentName: string | null) {
  const fields = { score: data.score, maxScore: data.maxScore, breakdown: data.breakdown, completedAt: new Date(data.completedAt) };
  const existing = await prisma.mockExam.findUnique({ where: { externalSessionId: data.externalSessionId }, select: { id: true } });
  const mockExam = await prisma.mockExam.upsert({
    where: { externalSessionId: data.externalSessionId },
    update: fields,
    create: { studentId: data.studentId, subjectId: data.subjectId ?? null, externalSessionId: data.externalSessionId, ...fields },
  });
  if (existing) return mockExam; // already announced

  const teachers = await prisma.classroom.findMany({
    where: { enrollments: { some: { studentId: data.studentId } } },
    select: { teacherId: true },
    distinct: ["teacherId"],
  });
  const pct = Math.round((data.score / data.maxScore) * 100);
  await Promise.all(
    teachers.map((t) => notify(t.teacherId, `Mock exam completed: ${studentName ?? "A student"}`, `Score: ${data.score}/${data.maxScore} (${pct}%)`, `/teacher/mock-results`)),
  );
  await notify(data.studentId, "Mock exam result recorded", `You scored ${pct}%.`, "/student/mock-exams");
  void trackEvent(data.studentId, "mock_completed", { mockExamId: mockExam.id, score: data.score, maxScore: data.maxScore });
  void generateDiagnostic(data.studentId, data.subjectId ?? null);
  return mockExam;
}
