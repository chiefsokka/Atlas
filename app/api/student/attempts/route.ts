import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { canOpenQuestion } from "@/lib/entitlement";
import { parseBody, handler } from "@/lib/validation";
import { enforceRateLimit } from "@/lib/rate-limit";
import { trackEvent, touchStreak } from "@/lib/activity";
import { updatePerformance } from "@/lib/performance";

const attemptSchema = z.object({
  questionId: z.string(),
  isCorrect: z.boolean().optional(),
  marksAwarded: z.number().int().min(0).optional(),
  timeSpentSec: z.number().int().min(0).optional(),
  submittedAnswer: z.string().max(10_000).optional(),
});

/** Record a topical-question attempt. */
export const POST = handler(async (req: Request) => {
  const session = await requireRole(["STUDENT"]);
  const data = await parseBody(req, attemptSchema);

  const question = await prisma.topicalQuestion.findUnique({ where: { id: data.questionId } });
  if (!question) return Response.json({ error: "Question not found" }, { status: 404 });
  if (!(await canOpenQuestion(session.user, question.id))) return Response.json({ error: "This question is part of a paid plan.", paywalled: true }, { status: 403 });

  await enforceRateLimit(`attempt:${session.user.id}`, 60, 60_000);

  // Self-reported results can't claim more than the question is worth, and the two fields must agree.
  const marksAwarded = data.marksAwarded !== undefined ? Math.min(data.marksAwarded, question.maxMarks) : undefined;
  const isCorrect = marksAwarded !== undefined ? marksAwarded >= question.maxMarks : data.isCorrect;
  const attempt = await prisma.questionAttempt.create({
    data: { ...data, marksAwarded, isCorrect, studentId: session.user.id, source: "self" },
  });

  void trackEvent(session.user.id, "question_attempted", {
    questionId: question.id,
    unitId: question.unitId,
    isCorrect: data.isCorrect,
  });
  void touchStreak(session.user.id);
  await updatePerformance(session.user.id).catch(() => null);

  return Response.json({ attempt }, { status: 201 });
});
