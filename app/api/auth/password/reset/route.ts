import bcrypt from "bcryptjs";
import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { parseBody, handler } from "@/lib/validation";
import { enforceRateLimit, clientIp } from "@/lib/rate-limit";
import { verifyOtp } from "@/lib/otp";

const schema = z.object({
  email: z.string().email(),
  code: z.string().regex(/^\d{4}$/),
  password: z.string().min(8, "At least 8 characters").regex(/[a-zA-Z]/, "Must include a letter").regex(/[0-9]/, "Must include a number"),
});

/** Sets a new password after the emailed code checks out. A correct code also proves the inbox, so it verifies the email. */
export const POST = handler(async (req: Request) => {
  await enforceRateLimit(`pw-reset:${clientIp(req)}`, 15, 60_000);
  const { email: raw, code, password } = await parseBody(req, schema);
  const email = raw.toLowerCase().trim();
  const user = await prisma.user.findUnique({ where: { email }, select: { id: true, emailVerified: true } });
  if (!user || !(await verifyOtp(email, "LOGIN", code))) {
    return Response.json({ error: "That code isn't right, or it has expired." }, { status: 400 });
  }
  await prisma.$transaction([
    prisma.user.update({
      where: { id: user.id },
      data: { passwordHash: await bcrypt.hash(password, 12), mustChangePassword: false, tokenVersion: { increment: 1 }, ...(user.emailVerified ? {} : { emailVerified: new Date() }) },
    }),
    // A reset signs the account out everywhere (sessions notice within a few minutes).
    prisma.userDevice.updateMany({ where: { userId: user.id, revokedAt: null }, data: { revokedAt: new Date() } }),
  ]);
  return Response.json({ ok: true });
});
