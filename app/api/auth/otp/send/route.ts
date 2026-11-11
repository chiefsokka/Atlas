import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { parseBody, handler } from "@/lib/validation";
import { enforceRateLimit, clientIp } from "@/lib/rate-limit";
import { issueOtp } from "@/lib/otp";

const schema = z.object({ email: z.string().email() });

/** Resend the sign-up code. Only works for an account that has not been verified yet. */
export const POST = handler(async (req: Request) => {
  await enforceRateLimit(`otp-send:${clientIp(req)}`, 40, 60_000);
  const { email: raw } = await parseBody(req, schema);
  const email = raw.toLowerCase().trim();
  const user = await prisma.user.findUnique({ where: { email }, select: { emailVerified: true, termsAcceptedAt: true } });
  // same answer whether or not the account exists, so the form can't be used to probe for registered emails
  if (!user || user.emailVerified || !user.termsAcceptedAt) return Response.json({ ok: true });
  const r = await issueOtp(email, "SIGNUP");
  if (!r.ok) return Response.json({ error: r.error, wait: r.wait }, { status: 429 });
  return Response.json({ ok: true });
});
