import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { parseBody, attendanceSchema, handler } from "@/lib/validation";
import { authorizeClassroom } from "@/lib/classroom";

export const GET = handler(async (req: Request, { params }: { params: { id: string } }) => {
  const session = await requireAuth();
  const classroom = await authorizeClassroom(params.id, session.user.id, session.user.role);

  const url = new URL(req.url);
  const date = url.searchParams.get("date");
  if (date && (!/^\d{4}-\d{2}-\d{2}$/.test(date) || Number.isNaN(new Date(date).getTime()))) {
    return Response.json({ error: "Date must be yyyy-mm-dd" }, { status: 400 });
  }
  const where = {
    classroomId: params.id,
    ...(date ? { date: new Date(date) } : {}),
    // Students only see their own attendance.
    ...(session.user.role === "STUDENT" ? { studentId: session.user.id } : {}),
  };
  const records = await prisma.attendance.findMany({
    where,
    include: { student: { select: { id: true, name: true } } },
    orderBy: { date: "desc" },
    take: 500,
  });
  return Response.json({ records, students: classroom.enrollments.map((e) => e.student) });
});

/** Bulk mark attendance for a date (teacher only). Upserts per student. */
export const POST = handler(async (req: Request, { params }: { params: { id: string } }) => {
  const session = await requireAuth();
  const classroom = await authorizeClassroom(params.id, session.user.id, session.user.role);
  if (classroom.teacherId !== session.user.id && session.user.role !== "ADMIN") {
    return Response.json({ error: "Forbidden" }, { status: 403 });
  }

  const data = await parseBody(req, attendanceSchema);
  const date = new Date(data.date);

  // Only students actually enrolled in this class can be marked.
  const enrolled = new Set(classroom.enrollments.map((e) => e.studentId));
  if (data.records.some((r) => !enrolled.has(r.studentId))) {
    return Response.json({ error: "One or more students are not enrolled in this class." }, { status: 400 });
  }

  await prisma.$transaction(
    data.records.map((r) =>
      prisma.attendance.upsert({
        where: { classroomId_studentId_date: { classroomId: params.id, studentId: r.studentId, date } },
        update: { status: r.status },
        create: { classroomId: params.id, studentId: r.studentId, date, status: r.status },
      })
    )
  );
  return Response.json({ ok: true });
});
