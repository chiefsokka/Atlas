import bcrypt from "bcryptjs";
import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { parseBody, handler } from "@/lib/validation";
import { enforceRateLimit } from "@/lib/rate-limit";

const schema = z.object({
  currentPassword: z.string().min(1),
  newPassword: z.string().min(8).regex(/[a-zA-Z]/).regex(/[0-9]/),
});

export const POST = handler(async (req: Request) => {
  const session = await requireAuth();
  await enforceRateLimit(`chgpw:${session.user.id}`, 6, 15 * 60_000); // the current password is checked here, so guessing must be capped
  const data = await parseBody(req, schema);

  const user = await prisma.user.findUnique({ where: { id: session.user.id } });
  if (!user?.passwordHash) {
    return Response.json({ error: "Password login not enabled for this account." }, { status: 400 });
  }
  const valid = await bcrypt.compare(data.currentPassword, user.passwordHash);
  if (!valid) return Response.json({ error: "Current password is incorrect." }, { status: 400 });

  await prisma.user.update({
    where: { id: user.id },
    data: { passwordHash: await bcrypt.hash(data.newPassword, 12), mustChangePassword: false, tokenVersion: { increment: 1 } },
  });

  return Response.json({ ok: true });
});
