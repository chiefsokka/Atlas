import crypto from "crypto";
import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";

/**
 * DEV-ONLY test endpoint for the eAssessment webhook.
 * POST a payload here (as an admin) and it forwards it to
 * /api/mock-exams/result with a correctly computed HMAC signature —
 * lets you test the full pipeline without the simulator.
 *
 * Example body:
 * { "studentId": "...", "score": 42, "maxScore": 60,
 *   "breakdown": [{ "topicId": "t1", "score": 10, "maxScore": 15 }],
 *   "completedAt": "2026-06-12T10:00:00.000Z", "externalSessionId": "test-1" }
 */
export const POST = handler(async (req: Request) => {
  if (process.env.NODE_ENV === "production") {
    return Response.json({ error: "Disabled in production" }, { status: 404 });
  }
  await requireRole(["ADMIN"]);

  const raw = await req.text();
  const secret = process.env.SIMULATOR_WEBHOOK_SECRET;
  const headers: Record<string, string> = { "Content-Type": "application/json" };
  if (secret) {
    headers["x-atlas-signature"] = crypto.createHmac("sha256", secret).update(raw).digest("hex");
  }

  const target = new URL("/api/mock-exams/result", process.env.NEXTAUTH_URL ?? "http://localhost:3000");
  const res = await fetch(target, { method: "POST", headers, body: raw });
  return Response.json({ forwardedStatus: res.status, response: await res.json() });
});
