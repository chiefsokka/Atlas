import crypto from "crypto";
import { prisma } from "@/lib/prisma";
import { parseBody, mockExamResultSchema, handler } from "@/lib/validation";
import { enforceRateLimit, clientIp } from "@/lib/rate-limit";
import { notify, trackEvent } from "@/lib/activity";
import { generateDiagnostic } from "@/lib/diagnostics";

export const runtime = "nodejs";
export const maxDuration = 120;

/**
 * ═══════════════════════════════════════════════════════════════════
 * eASSESSMENT SIMULATOR INTEGRATION — RESULT WEBHOOK
 * ═══════════════════════════════════════════════════════════════════
 * Your external simulator should POST completed exam results here.
 *
 * Expected payload:
 * {
 *   studentId: string,            // Atlas user id (passed to the simulator at launch)
 *   subjectId?: string,           // Atlas subject id
 *   score: number,
 *   maxScore: number,
 *   breakdown: [{ topicId, topicName?, score, maxScore }],
 *   completedAt: string (ISO),
 *   externalSessionId: string     // your simulator's session id (idempotency key)
 * }
 *
 * Authentication: HMAC-SHA256 of the raw body using SIMULATOR_WEBHOOK_SECRET,
 * sent as the `x-atlas-signature` header (hex). If the env var is unset
 * (local dev), signature checking is skipped with a console warning.
 *
 * On success this endpoint:
 *  1. Creates/updates the MockExam record (idempotent on externalSessionId)
 *  2. Notifies the student's teacher(s)
 *  3. Triggers an AI diagnostic update (best-effort, async)
 * ═══════════════════════════════════════════════════════════════════
 */
export const POST = handler(async (req: Request) => {
  await enforceRateLimit(`mockwebhook:${clientIp(req)}`, 60, 60_000);

  // Signature verification (read raw body first, then parse).
  const raw = await req.text();
  const secret = process.env.SIMULATOR_WEBHOOK_SECRET;
  // Unsigned results are only accepted in local development; in production a missing secret rejects everything.
  if (!secret && process.env.NODE_ENV === "production") {
    return Response.json({ error: "Webhook not configured" }, { status: 503 });
  }
  if (secret) {
    const signature = req.headers.get("x-atlas-signature") ?? "";
    const expected = crypto.createHmac("sha256", secret).update(raw).digest("hex");
    const valid =
      signature.length === expected.length &&
      crypto.timingSafeEqual(Buffer.from(signature), Buffer.from(expected));
    if (!valid) return Response.json({ error: "Invalid signature" }, { status: 401 });
  } else {
    console.warn("[mock-exams] SIMULATOR_WEBHOOK_SECRET unset — skipping signature check (dev only)");
  }

  const data = await parseBody(
    new Request(req.url, { method: "POST", headers: { "content-type": "application/json" }, body: raw }),
    mockExamResultSchema
  );

  const student = await prisma.user.findUnique({
    where: { id: data.studentId },
    select: { id: true, name: true, role: true },
  });
  if (!student || student.role !== "STUDENT") {
    return Response.json({ error: "Unknown studentId" }, { status: 404 });
  }

  // Idempotent upsert on the simulator's session id.
  const mockExam = await prisma.mockExam.upsert({
    where: { externalSessionId: data.externalSessionId },
    update: {
      score: data.score,
      maxScore: data.maxScore,
      breakdown: data.breakdown,
      completedAt: new Date(data.completedAt),
    },
    create: {
      studentId: data.studentId,
      subjectId: data.subjectId ?? null,
      externalSessionId: data.externalSessionId,
      score: data.score,
      maxScore: data.maxScore,
      breakdown: data.breakdown,
      completedAt: new Date(data.completedAt),
    },
  });

  // Notify the student's teachers.
  const teachers = await prisma.classroom.findMany({
    where: { enrollments: { some: { studentId: data.studentId } } },
    select: { teacherId: true },
    distinct: ["teacherId"],
  });
  const pct = Math.round((data.score / data.maxScore) * 100);
  await Promise.all(
    teachers.map((t) =>
      notify(
        t.teacherId,
        `Mock exam completed: ${student.name ?? "A student"}`,
        `Score: ${data.score}/${data.maxScore} (${pct}%)`,
        `/teacher/mock-results`
      )
    )
  );
  await notify(data.studentId, "Mock exam result recorded", `You scored ${pct}%.`, "/student/mock-exams");
  void trackEvent(data.studentId, "mock_completed", { mockExamId: mockExam.id, score: data.score, maxScore: data.maxScore });

  // Best-effort diagnostic refresh (does not block the webhook response).
  void generateDiagnostic(data.studentId, data.subjectId ?? null);

  return Response.json({ ok: true, mockExamId: mockExam.id });
});
