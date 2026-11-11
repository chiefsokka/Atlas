import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { parseBody, handler } from "@/lib/validation";
import { issueOtp, verifyOtp } from "@/lib/otp";
import { eraseUser } from "@/lib/erasure";

/** Step 1 (no body code): email a DELETE code. Step 2 (code + typed DELETE): cancel billing and erase the account. */
const schema = z.object({ code: z.string().regex(/^\d{4}$/).optional(), confirm: z.string().optional() });

export const POST = handler(async (req: Request) => {
  const s = await requireAuth();
  const { code, confirm } = await parseBody(req, schema);
  const me = await prisma.user.findUnique({ where: { id: s.user.id }, select: { id: true, email: true, role: true } });
  if (!me) return Response.json({ error: "Not found" }, { status: 404 });
  if (me.role === "ADMIN") return Response.json({ error: "Admin accounts can't be deleted here." }, { status: 403 });

  if (!code) {
    const r = await issueOtp(me.email, "DELETE");
    if (!r.ok) return Response.json({ error: r.error }, { status: 429 });
    return Response.json({ needsCode: true, email: me.email });
  }
  if (confirm !== "DELETE") return Response.json({ error: "Type DELETE to confirm." }, { status: 400 });
  if (!(await verifyOtp(me.email, "DELETE", code))) return Response.json({ error: "That code isn't right, or it has expired." }, { status: 400 });

  // Removes the account, its uploaded files, email codes and the Stripe customer (see lib/erasure.ts).
  await eraseUser(me.id);
  return Response.json({ ok: true });
});
