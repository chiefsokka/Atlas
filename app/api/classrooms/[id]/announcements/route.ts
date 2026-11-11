import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { parseBody, handler } from "@/lib/validation";
import { authorizeClassroom } from "@/lib/classroom";
import { notify } from "@/lib/activity";

const schema = z.object({ title: z.string().min(1).max(200), body: z.string().min(1).max(5000) });

export const POST = handler(async (req: Request, { params }: { params: { id: string } }) => {
  const session = await requireAuth();
  const classroom = await authorizeClassroom(params.id, session.user.id, session.user.role);
  if (classroom.teacherId !== session.user.id && session.user.role !== "ADMIN") {
    return Response.json({ error: "Forbidden" }, { status: 403 });
  }

  const data = await parseBody(req, schema);
  const announcement = await prisma.announcement.create({
    data: { classroomId: params.id, authorId: session.user.id, title: data.title, body: data.body },
  });

  await Promise.all(
    classroom.enrollments.map((e) =>
      notify(e.studentId, data.title, classroom.name, `/student/classroom/${params.id}`)
    )
  );
  return Response.json({ announcement }, { status: 201 });
});
