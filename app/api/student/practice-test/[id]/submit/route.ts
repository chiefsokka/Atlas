import { z } from "zod";
import { aiErrorMessage } from "@/lib/gemini";
import type { Prisma } from "@prisma/client";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";
import { enforceRateLimit } from "@/lib/rate-limit";
import { completeJson, hasAi } from "@/lib/anthropic";
import { markAnswer, markMcq, criterionSplit, type MarkResult } from "@/lib/marking";
import { updatePerformance } from "@/lib/performance";
import { trackEvent, touchStreak } from "@/lib/activity";

export const runtime = "nodejs";
export const maxDuration = 60;
export const dynamic = "force-dynamic";

const schema = z.object({
  answers: z.record(z.string(), z.object({ text: z.string().max(10_000).optional(), picked: z.number().int().min(0).max(9).optional() })),
  timeSpentSec: z.number().int().min(0).max(36000).optional(),
});

interface QContent { text?: string; options?: string[]; answer?: string; markScheme?: string; criterion?: string; criteria?: Record<string, number> }

async function pool<T, R>(items: T[], size: number, fn: (t: T) => Promise<R>): Promise<R[]> {
  const out: R[] = new Array(items.length);
  let next = 0;
  await Promise.all(
    Array.from({ length: Math.min(size, items.length) }, async () => {
      while (next < items.length) {
        const i = next++;
        out[i] = await fn(items[i]);
      }
    })
  );
  return out;
}

/** Submit a practice test: Pip marks every answer against its mark scheme, then the level and diagnostics update. */
export const POST = handler(async (req: Request, { params }: { params: { id: string } }) => {
  const session = await requireRole(["STUDENT"]);
  await enforceRateLimit(`ptsubmit:${session.user.id}`, 4, 60_000);
  const parsed = schema.safeParse(await req.json().catch(() => null));
  if (!parsed.success) return Response.json({ error: "Invalid submission." }, { status: 400 });

  const test = await prisma.practiceTest.findUnique({ where: { id: params.id } });
  if (!test || test.studentId !== session.user.id) return Response.json({ error: "Not found" }, { status: 404 });
  if (test.status === "SUBMITTED") return Response.json({ error: "This test was already submitted." }, { status: 409 });

  // Atomically claim the test so two simultaneous submits can't both mark it and double-count attempts.
  // While IN_PROGRESS, submittedAt doubles as a short-lived lock (stale after 2 minutes so a crash can't wedge the test).
  const claimed = await prisma.practiceTest.updateMany({
    where: {
      id: test.id,
      status: "IN_PROGRESS",
      OR: [{ submittedAt: null }, { submittedAt: { lt: new Date(Date.now() - 120_000) } }],
    },
    data: { submittedAt: new Date() },
  });
  if (claimed.count === 0) return Response.json({ error: "This test is already being submitted." }, { status: 409 });
  const release = () => prisma.practiceTest.updateMany({ where: { id: test.id, status: "IN_PROGRESS" }, data: { submittedAt: null } }).catch(() => {});

  const ids = test.questionIds as string[];
  const rows = await prisma.topicalQuestion.findMany({
    where: { id: { in: ids } },
    include: { unit: { select: { title: true, subject: { select: { name: true } } } } },
  });
  const byId = new Map(rows.map((r) => [r.id, r]));
  const answers = parsed.data.answers;
  const aiOn = hasAi();

  let lastErr: unknown = null;
  const marked = await pool(ids, 6, async (id) => {
    const r = byId.get(id);
    if (!r) return null;
    const c = (r.content ?? {}) as QContent;
    const a = answers[id];
    const base = {
      subject: r.unit.subject.name, unit: r.unit.title, difficulty: r.difficulty, maxMarks: r.maxMarks, qType: r.qType,
      text: c.text ?? r.title, options: c.options, answer: c.answer, markScheme: c.markScheme, criteria: c.criteria, criterion: c.criterion,
    };
    const text = (a?.text ?? "").trim();
    let result: MarkResult;
    let submitted = text;
    if (r.qType === "MCQ" && a?.picked !== undefined) {
      result = markMcq(base, a.picked);
      submitted = `${String.fromCharCode(65 + a.picked)}. ${(c.options ?? [])[a.picked] ?? ""}`;
    } else if (!text) {
      const split = criterionSplit(base);
      result = { criteriaMarks: Object.fromEntries(Object.entries(split).map(([k, v]) => [k, { awarded: 0, max: v }])), total: 0, summary: "No answer given.", strengths: [], improvements: ["Attempt every question, even a partial method can earn marks."], points: [] };
    } else if (!aiOn) {
      return { id, r, result: null as MarkResult | null, submitted };
    } else {
      try {
        result = await markAnswer({ ...base, studentAnswer: text });
      } catch (err) {
        console.error("[practice-mark]", err); lastErr = err;
        return { id, r, result: null as MarkResult | null, submitted };
      }
    }
    return { id, r, result, submitted };
  });

  if (marked.some((m) => m && m.result === null)) {
    await release();
    return Response.json({ error: `${aiErrorMessage(lastErr)} Your answers are safe; press Submit again in a moment.` }, { status: 502 });
  }

  const perQuestion: { answer: string; questionId: string; awarded: number; max: number; criteriaMarks: MarkResult["criteriaMarks"]; summary: string; improvements: string[] }[] = [];
  const critTotals: Record<string, { awarded: number; max: number }> = {};
  let score = 0;
  for (const m of marked) {
    if (!m || !m.result) continue;
    const res = m.result;
    score += res.total;
    perQuestion.push({ answer: m.submitted.slice(0, 3000), questionId: m.id, awarded: res.total, max: m.r.maxMarks, criteriaMarks: res.criteriaMarks, summary: res.summary, improvements: res.improvements });
    for (const [k, v] of Object.entries(res.criteriaMarks)) {
      const t = (critTotals[k] ??= { awarded: 0, max: 0 });
      t.awarded += v.awarded;
      t.max += v.max;
    }
  }

  await prisma.questionAttempt.createMany({
    data: marked
      .filter((m): m is NonNullable<typeof m> & { result: MarkResult } => !!m && !!m.result)
      // questions left blank still cost marks on the paper, but they say nothing about ability, so they do not feed the level
      .filter((m) => !!answers[m.id]?.text?.trim() || answers[m.id]?.picked !== undefined)
      .map((m) => ({
        studentId: session.user.id,
        questionId: m.id,
        isCorrect: m.result.total >= m.r.maxMarks,
        marksAwarded: m.result.total,
        submittedAnswer: m.submitted.slice(0, 10_000),
        criteriaMarks: m.result.criteriaMarks as unknown as Prisma.InputJsonValue,
        feedback: { summary: m.result.summary, strengths: m.result.strengths, improvements: m.result.improvements, points: m.result.points } as unknown as Prisma.InputJsonValue,
        source: "practice",
        practiceTestId: test.id,
      })),
  });

  // Pip's debrief
  let debrief = "";
  if (aiOn) {
    try {
      const out = await completeJson<{ debrief: string }>({
        system: `You are Pip, the friendly owl coach in Atlas. Write a 3 to 4 sentence debrief of a student's practice test: what went well, the main criterion or topic to work on, and one concrete next step. Warm, specific, honest, no grade promises. Return JSON {"debrief":"..."}.`,
        user: `Score ${score}/${test.totalMarks}. By criterion: ${Object.entries(critTotals).map(([k, v]) => `${k} ${v.awarded}/${v.max}`).join(", ")}. Test focus: ${JSON.stringify((test.rationale as { focus?: unknown } | null)?.focus ?? {})}. Weakest answers' feedback: ${perQuestion.filter((p) => p.awarded < p.max).slice(0, 5).map((p) => p.improvements[0] ?? p.summary).join(" | ")}`,
        maxTokens: 500,
      });
      debrief = String(out.debrief ?? "").slice(0, 700);
    } catch {
      /* optional */
    }
  }

  await prisma.practiceTest.update({
    where: { id: test.id },
    data: { status: "SUBMITTED", submittedAt: new Date(), score, results: { perQuestion, criteria: critTotals, debrief, timeSpentSec: parsed.data.timeSpentSec ?? null } as unknown as Prisma.InputJsonValue },
  });
  void trackEvent(session.user.id, "practice_test_submitted", { testId: test.id, score, total: test.totalMarks });
  void touchStreak(session.user.id);
  const perf = await updatePerformance(session.user.id).catch(() => null);
  return Response.json({ score, total: test.totalMarks, level: perf ? { name: perf.row.levelName, leveledUp: perf.leveledUp, score: perf.row.ascentScore } : null });
});
