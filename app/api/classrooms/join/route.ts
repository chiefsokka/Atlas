import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { parseBody, handler } from "@/lib/validation";
import { notify } from "@/lib/activity";
import { enforceRateLimit } from "@/lib/rate-limit";

/** Student joins a classroom by code. */
export const POST = handler(async (req: Request) => {
  const session = await requireRole(["STUDENT"]);
  await enforceRateLimit(`join:${session.user.id}`, 10, 10 * 60_000); // stops guessing join codes
  const { code } =await parseBody(req, z.object({ code: z.string().min(4).max(12) }));

  const classroom = await prisma.classroom.findUnique({ where: { joinCode: code.toUpperCase() } });
  if (!classroom || classroom.archived) {
    return Response.json({ error: "Invalid join code." }, { status: 404 });
  }

  await prisma.classEnrollment.upsert({
    where: { studentId_classroomId: { studentId: session.user.id, classroomId: classroom.id } },
    update: {},
    create: { studentId: session.user.id, classroomId: classroom.id },
  });

  await notify(classroom.teacherId, "New student joined", `${session.user.name ?? session.user.email} joined ${classroom.name}.`, `/teacher/classrooms/${classroom.id}`);
  return Response.json({ ok: true, classroomId: classroom.id });
});
