import { prisma } from "@/lib/prisma";
import { requireAuth, requireRole } from "@/lib/auth";
import { parseBody, classroomSchema, handler } from "@/lib/validation";
import { generateJoinCode } from "@/lib/utils";

/** GET: classrooms for the current user (teacher → owned, student → enrolled). */
export const GET = handler(async () => {
  const session = await requireAuth();
  const { role, id } = session.user;

  if (role === "TEACHER" || role === "ADMIN") {
    const classrooms = await prisma.classroom.findMany({
      where: role === "ADMIN" ? {} : { teacherId: id, archived: false },
      include: {
        subject: { select: { name: true, color: true } },
        _count: { select: { enrollments: true, assignments: true } },
      },
      orderBy: { createdAt: "desc" },
    });
    return Response.json({ classrooms });
  }

  if (role === "INSTITUTION_ADMIN") {
    const classrooms = await prisma.classroom.findMany({
      where: { institutionId: session.user.institutionId ?? "__none__" },
      include: {
        subject: { select: { name: true, color: true } },
        teacher: { select: { name: true } },
        _count: { select: { enrollments: true } },
      },
    });
    return Response.json({ classrooms });
  }

  const classrooms = await prisma.classroom.findMany({
    where: { enrollments: { some: { studentId: id } }, archived: false },
    include: {
      subject: { select: { name: true, color: true } },
      teacher: { select: { name: true } },
      _count: { select: { enrollments: true } },
    },
  });
  return Response.json({ classrooms });
});

/** POST: teacher creates a classroom. */
export const POST = handler(async (req: Request) => {
  const session = await requireRole(["TEACHER", "ADMIN"]);
  const data = await parseBody(req, classroomSchema);

  const classroom = await prisma.classroom.create({
    data: {
      name: data.name,
      subjectId: data.subjectId,
      yearGroup: data.yearGroup,
      teacherId: session.user.id,
      institutionId: session.user.institutionId,
      joinCode: generateJoinCode(),
    },
  });
  return Response.json({ classroom }, { status: 201 });
});
