import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";

export const dynamic = "force-dynamic";

interface QContent { text?: string; options?: string[]; criteria?: Record<string, number>; criterion?: string; calculator?: boolean }

/** A practice test. While it is in progress the answers and mark schemes are NOT sent. */
export const GET = handler(async (_req: Request, { params }: { params: { id: string } }) => {
  const session = await requireRole(["STUDENT"]);
  const test = await prisma.practiceTest.findUnique({ where: { id: params.id } });
  if (!test || test.studentId !== session.user.id) return Response.json({ error: "Not found" }, { status: 404 });

  const ids = test.questionIds as string[];
  const rows = await prisma.topicalQuestion.findMany({
    where: { id: { in: ids } },
    include: { unit: { select: { title: true, subject: { select: { name: true } } } } },
  });
  const byId = new Map(rows.map((r) => [r.id, r]));
  const submitted = test.status === "SUBMITTED";
  const begun = submitted || !!(test.rationale as { begun?: boolean } | null)?.begun;
  const questions = !begun ? [] : ids
    .map((id) => byId.get(id))
    .filter((r): r is NonNullable<typeof r> => !!r)
    .map((r) => {
      const c = (r.content ?? {}) as QContent & { answer?: string; markScheme?: string };
      return {
        id: r.id,
        maxMarks: r.maxMarks,
        difficulty: r.difficulty,
        qType: r.qType,
        unit: r.unit.title,
        subject: r.unit.subject.name,
        text: c.text ?? r.title,
        options: c.options ?? [],
        criteria: c.criteria ?? null,
        criterion: c.criterion ?? null,
        calculator: !!c.calculator,
        ...(submitted ? { answer: c.answer ?? null, markScheme: c.markScheme ?? null } : {}),
      };
    });

  return Response.json({
    id: test.id,
    title: test.title,
    status: test.status,
    totalMarks: test.totalMarks,
    durationMin: test.durationMin,
    startedAt: test.startedAt,
    endsAt: new Date(test.startedAt.getTime() + test.durationMin * 60_000),
    begun,
    rationale: test.rationale,
    score: test.score,
    results: test.results,
    questions,
  });
});

/** Start the clock. Reading the briefing is free; the timer only begins here. */
export const PATCH = handler(async (_req: Request, { params }: { params: { id: string } }) => {
  const session = await requireRole(["STUDENT"]);
  const test = await prisma.practiceTest.findUnique({ where: { id: params.id } });
  if (!test || test.studentId !== session.user.id) return Response.json({ error: "Not found" }, { status: 404 });
  if (test.status !== "IN_PROGRESS") return Response.json({ error: "Already finished." }, { status: 409 });
  const r = (test.rationale ?? {}) as Record<string, unknown>;
  if (!r.begun) {
    await prisma.practiceTest.update({
      where: { id: test.id },
      data: { startedAt: new Date(), rationale: { ...r, begun: true } as never },
    });
  }
  return Response.json({ ok: true });
});
