import { z } from "zod";
import type { Prisma } from "@prisma/client";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { requirePro } from "@/lib/entitlement";
import { handler } from "@/lib/validation";
import { enforceRateLimit } from "@/lib/rate-limit";
import { completeJson, hasAi } from "@/lib/anthropic";
import { updatePerformance, weakPoints, ratio, type Factors } from "@/lib/performance";
import { buildPracticeTest } from "@/lib/practice";
import { practiceReadiness, PRACTICE_MIN } from "@/lib/practice-gate";

export const runtime = "nodejs";
export const maxDuration = 60;
export const dynamic = "force-dynamic";

/** The student's recent practice tests (for the list on the question bank page). */
export const GET = handler(async () => {
  const session = await requireRole(["STUDENT"]);
  const tests = await prisma.practiceTest.findMany({
    where: { studentId: session.user.id },
    orderBy: { startedAt: "desc" },
    take: 8,
    select: { id: true, title: true, status: true, score: true, totalMarks: true, startedAt: true, submittedAt: true, durationMin: true },
  });
  // subjects that have enough questions to build a paper from
  const subs = await prisma.subject.findMany({
    orderBy: [{ order: "asc" }, { name: "asc" }],
    select: { id: true, name: true, units: { select: { _count: { select: { questions: true } } } } },
  });
  const subjects = subs
    .map((x) => ({ id: x.id, name: x.name, questions: x.units.reduce((n, u) => n + u._count.questions, 0) }))
    .filter((x) => x.questions >= 12);
  const readiness = await practiceReadiness(session.user.id, subjects);
  return Response.json({ tests, subjects: subjects.map((x) => ({ ...x, readiness: readiness[x.id] })), min: PRACTICE_MIN });
});

const schema = z.object({ subjectId: z.string().min(1) });

/**
 * Create a practice test. Pip first reads the student's performance database, then the selector builds a 100-mark paper
 * aimed at the weak topics and criteria it finds there.
 */
export const POST = handler(async (req: Request) => {
  const session = await requireRole(["STUDENT"]);
  await enforceRateLimit(`ptest:${session.user.id}`, 6, 60_000);
  const parsed = schema.safeParse(await req.json().catch(() => null));
  if (!parsed.success) return Response.json({ error: "Choose a subject first." }, { status: 400 });

  const subject = await prisma.subject.findUnique({ where: { id: parsed.data.subjectId }, select: { id: true, name: true } });
  if (!subject) return Response.json({ error: "Subject not found." }, { status: 404 });

  // an unfinished test for the same subject is resumed instead of creating a second one
  const open = await prisma.practiceTest.findFirst({ where: { studentId: session.user.id, subjectId: subject.id, status: "IN_PROGRESS" }, orderBy: { startedAt: "desc" } });
  const openBegun = !!(open?.rationale as { begun?: boolean } | null)?.begun;
  if (open && (!openBegun || Date.now() < open.startedAt.getTime() + open.durationMin * 60_000)) return Response.json({ id: open.id, resumed: true });

  const gate = (await practiceReadiness(session.user.id, [subject]))[subject.id];
  if (!gate.ready) {
    const short = Object.entries(gate.criteria).filter(([, v]) => v.done < v.need).map(([k, v]) => `criterion ${k} (${v.done}/${v.need})`).join(", ");
    return Response.json({ error: `Complete at least ${PRACTICE_MIN} questions for every criterion in ${subject.name} first. Still to do: ${short}.`, locked: true, readiness: gate }, { status: 403 });
  }
  const { row } = await updatePerformance(session.user.id);
  const factors = row.factors as unknown as Factors;
  await requirePro(session.user, subject.id, "Custom practice tests");
  const canAccess = true;
  const built = await buildPracticeTest({ studentId: session.user.id, subjectId: subject.id, factors, canAccessPremium: canAccess });
  if (built.picked.length < 4) return Response.json({ error: "There are not enough questions in this subject yet to build a practice test." }, { status: 400 });

  // Pip's briefing, grounded in the performance database
  const weak = weakPoints(factors, { subjectId: subject.id, limit: 6 });
  let briefing = "";
  if (hasAi()) {
    try {
      const sf = factors.subjects?.[subject.id];
      const out = await completeJson<{ briefing: string }>({
        system: `You are Pip, the friendly owl coach in Atlas. In 2 or 3 short, warm sentences, tell the student what their practice test focuses on and why, using ONLY the data given. Mention one or two concrete weak spots. If there is little data, say the test samples new ground to find their strengths. Return JSON {"briefing":"..."}.`,
        user: `Subject: ${subject.name}. Questions answered in this subject: ${sf?.attempts ?? 0}.
Weak points: ${weak.map((w) => `${w.kind === "criterion" ? w.label : w.label} at ${Math.round(w.ratio * 100)}%`).join("; ") || "none yet"}.
Test covers topics: ${built.focus.units.join(", ")}; criteria: ${built.focus.criteria.join(", ")}. Total ${built.total} marks.`,
        maxTokens: 400,
      });
      briefing = String(out.briefing ?? "").slice(0, 500);
    } catch {
      /* fall back below */
    }
  }
  if (!briefing) {
    briefing = weak.length
      ? `This test targets your weakest spots: ${weak.slice(0, 3).map((w) => w.label).join(", ")}.`
      : `You have little history in ${subject.name} yet, so this test samples new topics to find your strengths and gaps.`;
  }

  const durationMin = Math.max(30, Math.round(built.total * 0.9));
  const test = await prisma.practiceTest.create({
    data: {
      studentId: session.user.id,
      subjectId: subject.id,
      title: `${subject.name} practice test`,
      totalMarks: built.total,
      durationMin,
      questionIds: built.picked.map((p) => p.id) as unknown as Prisma.InputJsonValue,
      rationale: { briefing, focus: built.focus, picks: built.picked.map((p) => ({ questionId: p.id, reason: p.reason, criterion: p.criterion })), targeted: weak.length > 0, ascentScore: row.ascentScore, subjectRatio: ratio(factors.subjects?.[subject.id]) } as unknown as Prisma.InputJsonValue,
    },
  });
  return Response.json({ id: test.id });
});
