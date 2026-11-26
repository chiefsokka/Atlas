import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { parseBody, handler } from "@/lib/validation";
import { enforceRateLimit } from "@/lib/rate-limit";
import {
  getVerification, normaliseCode, isFreeMailAddress, approveTeacher, rejectTeacher, type TeacherVerification,
} from "@/lib/teacher-verification";

export const dynamic = "force-dynamic";

/**
 * Admin: teachers waiting for verification.
 * The list deliberately does NOT include each teacher's code. To approve, the admin types the code from the email the
 * teacher sent from their school / work address, so approval can't be clicked through without that email.
 */
export const GET = handler(async (req: Request) => {
  await requireRole(["ADMIN"]);
  const status = new URL(req.url).searchParams.get("status") ?? "PENDING";

  const rows = await prisma.platformSetting.findMany({ where: { key: { startsWith: "teacher:" } } });
  const records = rows
    .map((r) => ({ userId: r.key.slice("teacher:".length), v: r.value as unknown as TeacherVerification }))
    .filter((r) => status === "ALL" || r.v.status === status);

  const users = await prisma.user.findMany({
    where: { id: { in: records.map((r) => r.userId) } },
    select: { id: true, name: true, email: true, createdAt: true, emailVerified: true, institution: { select: { name: true } } },
  });
  const byId = new Map(users.map((u) => [u.id, u]));

  const teachers = records
    .flatMap((r) => {
      const u = byId.get(r.userId);
      if (!u) return [];
      return [{
        userId: u.id, name: u.name, email: u.email, institution: u.institution?.name ?? null,
        emailConfirmed: Boolean(u.emailVerified),
        freeMail: isFreeMailAddress(u.email), // gmail / outlook etc: needs extra care
        status: r.v.status, requestedAt: r.v.requestedAt, decidedAt: r.v.decidedAt ?? null, note: r.v.note ?? null,
        idResult: r.v.idCheck?.result ?? null, idReason: r.v.idCheck?.reason ?? null, method: r.v.method ?? null,
      }];
    })
    .sort((a, b) => b.requestedAt.localeCompare(a.requestedAt));

  return Response.json({ teachers });
});

const schema = z.discriminatedUnion("action", [
  // One click from the admin screen. A code is optional: if one is sent it must match.
  z.object({ action: z.literal("approve"), userId: z.string(), code: z.string().max(20).optional() }),
  z.object({ action: z.literal("reject"), userId: z.string(), note: z.string().max(300).optional() }),
]);

export const POST = handler(async (req: Request) => {
  const session = await requireRole(["ADMIN"]);
  await enforceRateLimit(`pw-tv:${session.user.id}`, 60, 10 * 60_000);
  const data = await parseBody(req, schema);

  const v = await getVerification(data.userId);
  if (!v) return Response.json({ error: "That teacher has no verification request." }, { status: 404 });

  if (data.action === "approve") {
    if (data.code?.trim() && normaliseCode(data.code) !== normaliseCode(v.code)) {
      return Response.json({ error: "That code doesn't match this teacher's code. Check the email they sent." }, { status: 400 });
    }
    const out = await approveTeacher(data.userId, { decidedBy: session.user.id, method: "ADMIN" });
    if (!out.ok) return Response.json({ error: out.error }, { status: out.status });
    return Response.json({ ok: true, status: "APPROVED" });
  }

  // reject, or take approval away from a teacher who was approved
  await rejectTeacher(data.userId, session.user.id, data.note);
  return Response.json({ ok: true, status: "REJECTED" });
});
