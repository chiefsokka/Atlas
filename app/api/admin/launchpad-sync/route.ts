import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";
import { prisma } from "@/lib/prisma";
import { syncStudentsToLaunchpad } from "@/lib/launchpad";

export const maxDuration = 300;

/** Links every verified Atlas student email to a Launchpad account (existing ones are linked, missing ones created). Admin only. */
export const POST = handler(async () => {
  await requireRole(["ADMIN"]);
  const students = await prisma.user.findMany({
    where: { role: "STUDENT", emailVerified: { not: null } },
    select: { id: true, email: true, name: true },
  });
  let linked = 0;
  const skipped: { email: string; reason: string }[] = [];
  for (let i = 0; i < students.length; i += 50) {
    const r = await syncStudentsToLaunchpad(students.slice(i, i + 50).map((s) => ({ id: s.id, email: s.email, name: s.name })));
    linked += r.linked;
    skipped.push(...r.skipped);
  }
  return Response.json({ total: students.length, linked, skipped });
});
