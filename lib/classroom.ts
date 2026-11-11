import { prisma } from "@/lib/prisma";

/**
 * Verify the current user may access a classroom; returns it with relations
 * or throws a 404/403 Response.
 */
export async function authorizeClassroom(classroomId: string, userId: string, role: string) {
  const classroom = await prisma.classroom.findUnique({
    where: { id: classroomId },
    include: {
      subject: true,
      teacher: { select: { id: true, name: true, email: true } },
      enrollments: { include: { student: { select: { id: true, name: true, email: true } } } },
      scheduleSlots: true,
      announcements: {
        orderBy: { createdAt: "desc" },
        take: 20,
        include: { author: { select: { name: true } } },
      },
    },
  });
  if (!classroom) throw Response.json({ error: "Not found" }, { status: 404 });

  const isTeacher = classroom.teacherId === userId;
  const isStudent = classroom.enrollments.some((e) => e.studentId === userId);
  // An institution admin only reaches classrooms taught by someone in their own institution.
  let isInstAdmin = false;
  if (role === "INSTITUTION_ADMIN") {
    const [me, teacher] = await Promise.all([
      prisma.user.findUnique({ where: { id: userId }, select: { institutionId: true } }),
      prisma.user.findUnique({ where: { id: classroom.teacherId }, select: { institutionId: true } }),
    ]);
    isInstAdmin = Boolean(me?.institutionId) && me?.institutionId === teacher?.institutionId;
  }
  if (!isTeacher && !isStudent && role !== "ADMIN" && !isInstAdmin) {
    throw Response.json({ error: "Forbidden" }, { status: 403 });
  }
  // Students never see classmates' email addresses.
  if (isStudent && !isTeacher && role !== "ADMIN" && !isInstAdmin) {
    for (const e of classroom.enrollments) if (e.studentId !== userId) (e.student as { email?: string | null }).email = null;
  }
  // ...nor their teacher's email address.
  if (isStudent && !isTeacher && role !== "ADMIN" && !isInstAdmin) {
    (classroom.teacher as { email?: string | null }).email = null;
  }
  return classroom;
}
