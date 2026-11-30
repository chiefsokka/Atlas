import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";
import { prisma } from "@/lib/prisma";
import { launchpadGet, syncStudentsToLaunchpad, type BundleExam } from "@/lib/launchpad";

/** The Atlas mock-exam bundle, read live from Launchpad so the two lists can never drift apart. */
export const GET = handler(async () => {
  const session = await requireRole(["STUDENT"]);
  // Make sure this student's email exists on Launchpad too (links an existing account, or creates one). Best-effort.
  const me = await prisma.user.findUnique({ where: { id: session.user.id }, select: { id: true, email: true, name: true } });
  if (me?.email) void syncStudentsToLaunchpad([{ id: me.id, email: me.email, name: me.name }]).catch(() => {});
  const { exams } = await launchpadGet<{ exams: BundleExam[] }>("/api/atlas/bundle");
  return Response.json({ exams });
});
