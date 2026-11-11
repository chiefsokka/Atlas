import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { handler } from "@/lib/validation";
import { eraseUser } from "@/lib/erasure";
import { isEphemeralEmail, sweepEphemeral } from "@/lib/ephemeral";

export const maxDuration = 15;

/**
 * Heartbeat / close signal for throw-away test accounts only. Everyone else gets an empty 204.
 * { closing: false } -> mark alive. { closing: true } (tab closed) -> wait a few seconds; if no page
 * pinged since (so it wasn't just a reload), erase the account.
 */
export const POST = handler(async (req: Request) => {
  const s = await requireAuth();
  const me = await prisma.user.findUnique({ where: { id: s.user.id }, select: { id: true, email: true, role: true } });
  if (!me || me.role === "ADMIN" || !isEphemeralEmail(me.email)) return new Response(null, { status: 204 });

  const body = (await req.json().catch(() => ({}))) as { closing?: boolean };
  if (!body.closing) {
    await prisma.user.update({ where: { id: me.id }, data: { pingAt: new Date() } });
    await sweepEphemeral();
    return Response.json({ ok: true });
  }

  const closedAt = Date.now();
  await new Promise((r) => setTimeout(r, 8000));
  const after = await prisma.user.findUnique({ where: { id: me.id }, select: { pingAt: true } });
  if (after && (!after.pingAt || after.pingAt.getTime() <= closedAt)) await eraseUser(me.id);
  return Response.json({ ok: true });
});
