import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { parseBody, assignmentSchema, handler } from "@/lib/validation";
import { authorizeClassroom } from "@/lib/classroom";
import { notify } from "@/lib/activity";

// Per-request data: never prerender or cache.
export const dynamic = "force-dynamic";

export const GET = handler(async (_req: Request, { params }: { params: { id: string } }) => {
  const session = await requireAuth();
  await authorizeClassroom(params.id, session.user.id, session.user.role);

  const assignments = await prisma.assignment.findMany({
    where: { classroomId: params.id },
    orderBy: { dueDate: "asc" },
    include: {
      submissions:
        session.user.role === "STUDENT"
          ? { where: { studentId: session.user.id } }
          : { include: { student: { select: { id: true, name: true } } } },
    },
  });
  return Response.json({ assignments });
});

export const POST = handler(async (req: Request, { params }: { params: { id: string } }) => {
  const session = await requireAuth();
  const classroom = await authorizeClassroom(params.id, session.user.id, session.user.role);
  if (classroom.teacherId !== session.user.id && session.user.role !== "ADMIN") {
    return Response.json({ error: "Only the class teacher can create assignments." }, { status: 403 });
  }

  const data = await parseBody(req, assignmentSchema);
  const assignment = await prisma.assignment.create({
    data: {
      classroomId: params.id,
      type: data.type,
      title: data.title,
      instructions: data.instructions,
      dueDate: data.dueDate ? new Date(data.dueDate) : null,
      points: data.points,
      contentRef: data.contentRef ?? undefined,
      rubric: data.rubric ?? undefined,
    },
  });

  // Notify all enrolled students.
  await Promise.all(
    classroom.enrollments.map((e) =>
      notify(e.studentId, `New ${data.type.toLowerCase()}: ${data.title}`, classroom.name, `/student/classroom/${params.id}`)
    )
  );

  return Response.json({ assignment }, { status: 201 });
});
