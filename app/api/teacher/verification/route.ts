import { requireAuth } from "@/lib/auth";
import { handler } from "@/lib/validation";
import { getVerification } from "@/lib/teacher-verification";

export const dynamic = "force-dynamic";

/**
 * A teacher's own verification status. The personal code is returned only to the signed-in teacher it belongs to,
 * and only while they are not yet approved; this is the one place it is ever shown.
 */
export const GET = handler(async () => {
  const session = await requireAuth(); // not requireRole: a pending teacher must be able to read their own status
  if (session.user.role !== "TEACHER") return Response.json({ error: "Forbidden" }, { status: 403 });
  const v = await getVerification(session.user.id);
  // no record = a teacher from before verification existed, or one made by an admin: approved
  if (!v || v.status === "APPROVED") return Response.json({ status: "APPROVED" }, { headers: { "Cache-Control": "no-store" } });
  return Response.json(
    { status: v.status, code: v.status === "PENDING" ? v.code : undefined, note: v.note, requestedAt: v.requestedAt, idResult: v.idCheck?.result },
    { headers: { "Cache-Control": "no-store" } }
  );
});
