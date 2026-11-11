import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";

/** Auto-synced eAssessment results for the teacher's students. */
export const GET = handler(async () => {
  const session = await requireRole(["TEACHER", "ADMIN"]);
  const results = await prisma.mockExam.findMany({
    where: {
      completedAt: { not: null },
      ...(session.user.role === "ADMIN"
        ? {}
        : { student: { enrollments: { some: { classroom: { teacherId: session.user.id } } } } }),
    },
    include: {
      student: { select: { id: true, name: true } },
      subject: { select: { name: true, color: true } },
    },
    orderBy: { completedAt: "desc" },
    take: 200,
  });
  return Response.json({ results });
});
