import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";

/** Coursework submissions from the teacher's enrolled students. */
export const GET = handler(async () => {
  const session = await requireRole(["TEACHER", "ADMIN"]);

  const submissions = await prisma.courseWorkSubmission.findMany({
    where:
      session.user.role === "ADMIN"
        ? {}
        : { student: { enrollments: { some: { classroom: { teacherId: session.user.id } } } } },
    include: { student: { select: { id: true, name: true, email: true } } },
    orderBy: { submittedAt: "desc" },
    take: 100,
  });
  return Response.json({ submissions });
});
