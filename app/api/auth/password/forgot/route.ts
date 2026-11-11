import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { parseBody, handler } from "@/lib/validation";
import { enforceRateLimit, clientIp } from "@/lib/rate-limit";
import { issueOtp } from "@/lib/otp";

const schema = z.object({ email: z.string().email() });

/** Emails a reset code. Same answer whether or not the account exists, so it can't be used to probe for registered emails. */
export const POST = handler(async (req: Request) => {
  await enforceRateLimit(`pw-forgot:${clientIp(req)}`, 8, 60_000);
  const { email: raw } = await parseBody(req, schema);
  const email = raw.toLowerCase().trim();
  const user = await prisma.user.findUnique({ where: { email }, select: { passwordHash: true } });
  if (!user?.passwordHash) return Response.json({ ok: true });
  const r = await issueOtp(email, "LOGIN", "reset your password");
  if (!r.ok) return Response.json({ error: r.error, wait: r.wait }, { status: 429 });
  return Response.json({ ok: true });
});
