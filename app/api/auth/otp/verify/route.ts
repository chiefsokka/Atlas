import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { parseBody, handler } from "@/lib/validation";
import { enforceRateLimit, clientIp } from "@/lib/rate-limit";
import { verifyOtp } from "@/lib/otp";

const schema = z.object({ email: z.string().email(), code: z.string().regex(/^\d{4}$/) });

/** Confirms the sign-up code and unlocks the account. The client then signs in with the password it already has. */
export const POST = handler(async (req: Request) => {
  await enforceRateLimit(`otp-verify:${clientIp(req)}`, 60, 60_000);
  const { email: raw, code } = await parseBody(req, schema);
  const email = raw.toLowerCase().trim();
  const ok = await verifyOtp(email, "SIGNUP", code);
  if (!ok) return Response.json({ error: "That code isn't right, or it has expired." }, { status: 400 });
  await prisma.user.updateMany({ where: { email, emailVerified: null }, data: { emailVerified: new Date() } });
  return Response.json({ ok: true });
});
