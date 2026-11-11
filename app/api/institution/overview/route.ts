import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";

/** Institution-wide dashboard data. */
export const GET = handler(async () => {
  const session = await requireRole(["INSTITUTION_ADMIN", "ADMIN"]);
  const institutionId = session.user.institutionId;
  if (!institutionId) return Response.json({ error: "No institution linked" }, { status: 404 });

  const [institution, teachers, students, classrooms, recentMocks] = await Promise.all([
    prisma.institution.findUnique({ where: { id: institutionId }, include: { plan: true } }),
    prisma.user.findMany({
      where: { institutionId, role: "TEACHER" },
      select: { id: true, name: true, email: true, createdAt: true, _count: { select: { teacherClassrooms: true } } },
    }),
    prisma.user.findMany({
      where: { institutionId, role: "STUDENT" },
      select: { id: true, name: true, email: true, subscriptionStatus: true, createdAt: true },
      take: 500,
    }),
    prisma.classroom.findMany({
      where: { institutionId, archived: false },
      include: {
        teacher: { select: { name: true } },
        subject: { select: { name: true, color: true } },
        _count: { select: { enrollments: true, assignments: true } },
      },
    }),
    prisma.mockExam.findMany({
      where: { student: { institutionId }, completedAt: { not: null } },
      orderBy: { completedAt: "desc" },
      take: 20,
      include: { student: { select: { name: true } }, subject: { select: { name: true } } },
    }),
  ]);

  return Response.json({
    institution,
    teachers,
    students,
    classrooms,
    recentMocks,
    seatsUsed: students.length,
  });
});
