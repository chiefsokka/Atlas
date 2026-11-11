import { z } from "zod";
import { aiErrorMessage } from "@/lib/gemini";
import type { Prisma } from "@prisma/client";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { canOpenQuestion } from "@/lib/entitlement";
import { handler } from "@/lib/validation";
import { enforceRateLimit } from "@/lib/rate-limit";
import { hasAi } from "@/lib/anthropic";
import { markAnswer, markMcq, type MarkInput } from "@/lib/marking";
import { updatePerformance } from "@/lib/performance";
import { trackEvent, touchStreak } from "@/lib/activity";

export const runtime = "nodejs";
export const maxDuration = 45;
export const dynamic = "force-dynamic";

const schema = z.object({
  questionId: z.string().min(1),
  answer: z.string().max(10_000).optional(),
  pickedIndex: z.number().int().min(0).max(9).optional(),
  timeSpentSec: z.number().int().min(0).max(36000).optional(),
});

interface QContent {
  text?: string;
  options?: string[];
  answer?: string;
  markScheme?: string;
  criterion?: string;
  criteria?: Record<string, number>;
}

/** Pip checks a student's answer against the mark scheme, stores the per-criterion marks, and updates their level. */
export const POST = handler(async (req: Request) => {
  const session = await requireRole(["STUDENT"]);
  await enforceRateLimit(`check:${session.user.id}`, 15, 60_000);
  const parsed = schema.safeParse(await req.json().catch(() => null));
  if (!parsed.success) return Response.json({ error: "Invalid request." }, { status: 400 });
  const { questionId, answer, pickedIndex, timeSpentSec } = parsed.data;

  const q = await prisma.topicalQuestion.findUnique({
    where: { id: questionId },
    include: { unit: { select: { title: true, subject: { select: { name: true } } } } },
  });
  if (!q) return Response.json({ error: "Question not found." }, { status: 404 });
  if (!(await canOpenQuestion(session.user, q.id))) {
    return Response.json({ error: "This question is part of a paid plan.", paywalled: true }, { status: 403 });
  }

  const c = (q.content ?? {}) as QContent;
  const base = {
    subject: q.unit.subject.name,
    unit: q.unit.title,
    difficulty: q.difficulty,
    maxMarks: q.maxMarks,
    qType: q.qType,
    text: c.text ?? q.title,
    options: c.options,
    answer: c.answer,
    markScheme: c.markScheme,
    criteria: c.criteria,
    criterion: c.criterion,
  };

  let result;
  let submitted = (answer ?? "").trim();
  if (q.qType === "MCQ" && pickedIndex !== undefined) {
    result = markMcq(base, pickedIndex);
    submitted = `${String.fromCharCode(65 + pickedIndex)}. ${(c.options ?? [])[pickedIndex] ?? ""}`;
  } else {
    if (submitted.length < 1) return Response.json({ error: "Type an answer first." }, { status: 400 });
    if (!hasAi()) return Response.json({ error: "Pip's marking is not available right now." }, { status: 503 });
    try {
      result = await markAnswer({ ...base, studentAnswer: submitted } as MarkInput);
    } catch (err) {
      console.error("[check-answer]", err);
      return Response.json({ error: aiErrorMessage(err) }, { status: 503 });
    }
  }

  const attempt = await prisma.questionAttempt.create({
    data: {
      studentId: session.user.id,
      questionId: q.id,
      isCorrect: result.total >= q.maxMarks,
      marksAwarded: result.total,
      timeSpentSec,
      submittedAnswer: submitted.slice(0, 10_000),
      criteriaMarks: result.criteriaMarks as unknown as Prisma.InputJsonValue,
      feedback: { summary: result.summary, strengths: result.strengths, improvements: result.improvements, points: result.points } as unknown as Prisma.InputJsonValue,
      source: "bank",
    },
  });
  void trackEvent(session.user.id, "answer_checked", { questionId: q.id, awarded: result.total, max: q.maxMarks });
  void touchStreak(session.user.id);
  const perf = await updatePerformance(session.user.id).catch(() => null);

  return Response.json({
    attemptId: attempt.id,
    result,
    level: perf ? { name: perf.row.levelName, index: perf.row.levelIndex, score: perf.row.ascentScore, leveledUp: perf.leveledUp } : null,
  });
});
