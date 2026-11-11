import crypto from "crypto";
import { requireRole } from "@/lib/auth";
import { requirePro } from "@/lib/entitlement";
import { handler } from "@/lib/validation";
import { prisma } from "@/lib/prisma";
import { enforceRateLimit } from "@/lib/rate-limit";

/**
 * eASSESSMENT INTEGRATION — LAUNCH TOKEN
 * Issues a short-lived signed token the simulator can verify, plus the
 * launch URL with student context as query params. The student page embeds
 * this URL in an iframe.
 */
export const POST = handler(async (req: Request) => {
  const session = await requireRole(["STUDENT"]);
  await enforceRateLimit(`launch:${session.user.id}`, 10, 60 * 60_000); // each launch creates a database row
  const { subjectId } = (await req.json().catch(() => ({}))) as { subjectId?: string };
  await requirePro(session.user, subjectId ?? null, "Mock exams");

  const base = process.env.NEXT_PUBLIC_SIMULATOR_URL;
  const secret = process.env.SIMULATOR_WEBHOOK_SECRET;
  if (!base || !secret) {
    return Response.json(
      { error: "Simulator not configured. Set NEXT_PUBLIC_SIMULATOR_URL." },
      { status: 503 }
    );
  }

  // Pre-create a pending MockExam so the webhook can match if desired.
  const exam = await prisma.mockExam.create({
    data: { studentId: session.user.id, subjectId: subjectId ?? null },
  });

  // Signed launch token: studentId.examId.expiry.signature
  const expires = Date.now() + 4 * 3_600_000; // 4 hours
  const payload = `${session.user.id}.${exam.id}.${expires}`;
  const sig = crypto.createHmac("sha256", secret).update(payload).digest("hex");
  const token = `${payload}.${sig}`;

  const url = new URL(base);
  url.searchParams.set("studentId", session.user.id);
  url.searchParams.set("examId", exam.id);
  url.searchParams.set("token", token);
  if (subjectId) url.searchParams.set("subjectId", subjectId);

  return Response.json({ launchUrl: url.toString(), examId: exam.id });
});
