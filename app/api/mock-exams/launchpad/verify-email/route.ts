import { z } from "zod";
import { requireRole } from "@/lib/auth";
import { prisma } from "@/lib/prisma";
import { handler, parseBody } from "@/lib/validation";
import { issueOtp, verifyOtp } from "@/lib/otp";

const schema = z.object({ code: z.string().regex(/^\d{4}$/).optional() });

/**
 * Launchpad only links an existing account to an Atlas email that Atlas has confirmed. Older accounts may never have confirmed theirs,
 * so a signed-in student can confirm it here: no code sends one to their address, a code confirms it.
 */
export const POST = handler(async (req: Request) => {
  const session = await requireRole(["STUDENT"]);
  const { code } = await parseBody(req, schema);
  const user = await prisma.user.findUnique({ where: { id: session.user.id }, select: { id: true, email: true, emailVerified: true } });
  if (!user?.email) return Response.json({ error: "Your account needs an email address." }, { status: 400 });
  if (user.emailVerified) return Response.json({ ok: true, verified: true });
  const email = user.email.toLowerCase().trim();
  if (!code) {
    const r = await issueOtp(email, "SIGNUP");
    if (!r.ok) return Response.json({ error: r.error, wait: r.wait }, { status: 429 });
    return Response.json({ ok: true, sent: true });
  }
  if (!(await verifyOtp(email, "SIGNUP", code))) return Response.json({ error: "That code isn't right, or it has expired." }, { status: 400 });
  await prisma.user.update({ where: { id: user.id }, data: { emailVerified: new Date() } });
  return Response.json({ ok: true, verified: true });
});
