import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";

/** Teacher analytics: per-class performance, completion rates, topic weaknesses. */
export const GET = handler(async () => {
  const session = await requireRole(["TEACHER", "ADMIN"]);

  const classrooms = await prisma.classroom.findMany({
    where: { teacherId: session.user.id, archived: false },
    include: {
      subject: { select: { name: true, color: true } },
      enrollments: { select: { studentId: true, student: { select: { id: true, name: true } } } },
      assignments: { include: { submissions: { select: { grade: true, studentId: true, gradedAt: true } } } },
    },
  });

  const studentIds = [...new Set(classrooms.flatMap((c) => c.enrollments.map((e) => e.studentId)))];

  const [mockExams, diagnostics] = await Promise.all([
    prisma.mockExam.findMany({
      where: { studentId: { in: studentIds }, completedAt: { not: null } },
      orderBy: { completedAt: "desc" },
      take: 100,
      include: { student: { select: { id: true, name: true } }, subject: { select: { name: true } } },
    }),
    prisma.diagnosticReport.findMany({
      where: { studentId: { in: studentIds } },
      orderBy: { generatedAt: "desc" },
      take: 50,
      include: { student: { select: { id: true, name: true } } },
    }),
  ]);

  const classes = classrooms.map((c) => {
    const totalSubmissions = c.assignments.reduce((n, a) => n + a.submissions.length, 0);
    const possibleSubmissions = c.assignments.length * c.enrollments.length;
    const grades = c.assignments.flatMap((a) => a.submissions.map((s) => s.grade).filter((g): g is number => g != null));
    return {
      id: c.id,
      name: c.name,
      subject: c.subject,
      studentCount: c.enrollments.length,
      assignmentCount: c.assignments.length,
      completionRate: possibleSubmissions ? Math.round((totalSubmissions / possibleSubmissions) * 100) : null,
      averageGrade: grades.length ? Math.round((grades.reduce((a, b) => a + b, 0) / grades.length) * 10) / 10 : null,
    };
  });

  return Response.json({ classes, mockExams, diagnostics });
});
