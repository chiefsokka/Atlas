import { z } from "zod";
import { requireRole } from "@/lib/auth";
import { requirePro } from "@/lib/entitlement";
import { handler, parseBody } from "@/lib/validation";
import { enforceRateLimit } from "@/lib/rate-limit";
import { prisma } from "@/lib/prisma";
import { trackEvent } from "@/lib/activity";
import { LAUNCHPAD_URL, signLaunchToken } from "@/lib/launchpad";

const schema = z.object({ assignmentId: z.string().uuid() });

/** Returns the Launchpad address that signs this student in (linking their account on first use) and opens the chosen exam. */
export const POST = handler(async (req: Request) => {
  const session = await requireRole(["STUDENT"]);
  await enforceRateLimit(`launchpad:${session.user.id}`, 20, 60 * 60_000);
  await requirePro(session.user, null, "Mock exams");
  const { assignmentId } = await parseBody(req, schema);
  const user = await prisma.user.findUnique({ where: { id: session.user.id }, select: { id: true, email: true, name: true, emailVerified: true } });
  if (!user?.email) return Response.json({ error: "Your account needs an email address." }, { status: 400 });
  if (!user.emailVerified) return Response.json({ error: "Confirm your email to open Launchpad.", needVerify: true }, { status: 403 });
  void trackEvent(user.id, "launchpad_launched");
  const token = signLaunchToken({ id: user.id, email: user.email, name: user.name, emailVerified: true }, assignmentId);
  return Response.json({ launchUrl: `${LAUNCHPAD_URL}/api/atlas/launch?token=${encodeURIComponent(token)}&assignment=${assignmentId}` });
});
