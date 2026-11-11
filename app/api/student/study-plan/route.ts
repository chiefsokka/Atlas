import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { requirePro } from "@/lib/entitlement";
import { handler } from "@/lib/validation";

export const GET = handler(async () => {
  const session = await requireRole(["STUDENT"]);
  await requirePro(session.user, null, "The study planner");
  const profile = await prisma.studentProfile.findUnique({
    where: { userId: session.user.id },
    select: { studyPlan: true, examDate: true, targetGrades: true },
  });
  return Response.json({ studyPlan: profile?.studyPlan ?? null, examDate: profile?.examDate });
});
