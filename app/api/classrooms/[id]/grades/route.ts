import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { parseBody, gradeSchema, handler } from "@/lib/validation";
import { authorizeClassroom } from "@/lib/classroom";
import { notify } from "@/lib/activity";

// Per-request data: never prerender or cache.
export const dynamic = "force-dynamic";

/** Gradebook: all submissions for the class (teacher) or own grades (student). */
export const GET = handler(async (_req: Request, { params }: { params: { id: string } }) => {
  const session = await requireAuth();
  const classroom = await authorizeClassroom(params.id, session.user.id, session.user.role);
  const isTeacher = classroom.teacherId === session.user.id || session.user.role === "ADMIN";

  const submissions = await prisma.assignmentSubmission.findMany({
    where: {
      assignment: { classroomId: params.id },
      ...(isTeacher ? {} : { studentId: session.user.id }),
    },
    include: {
      assignment: { select: { id: true, title: true, points: true, type: true, dueDate: true, rubric: true } },
      student: { select: { id: true, name: true } },
    },
    orderBy: { submittedAt: "desc" },
  });
  return Response.json({ submissions });
});

const gradeBody = gradeSchema.extend({ submissionId: z.string() });

/** Teacher grades a submission (score + rubric + written feedback). */
export const PATCH = handler(async (req: Request, { params }: { params: { id: string } }) => {
  const session = await requireAuth();
  const classroom = await authorizeClassroom(params.id, session.user.id, session.user.role);
  if (classroom.teacherId !== session.user.id && session.user.role !== "ADMIN") {
    return Response.json({ error: "Forbidden" }, { status: 403 });
  }

  const data = await parseBody(req, gradeBody);
  const submission = await prisma.assignmentSubmission.findFirst({
    where: { id: data.submissionId, assignment: { classroomId: params.id } },
    include: { assignment: { select: { points: true } } },
  });
  if (!submission) return Response.json({ error: "Submission not found" }, { status: 404 });
  const max = submission.assignment.points;
  if (max != null) {
    const total = (data.rubricScores ?? []).reduce((a, r) => a + r.points, 0);
    if ((data.grade ?? 0) > max || total > max) {
      return Response.json({ error: `Score can't exceed the assignment's ${max} points.` }, { status: 400 });
    }
  }

  const updated = await prisma.assignmentSubmission.update({
    where: { id: submission.id },
    data: {
      grade: data.grade,
      feedback: data.feedback,
      rubricScores: data.rubricScores ?? undefined,
      gradedAt: new Date(),
    },
  });

  await notify(submission.studentId, "Assignment graded", data.feedback?.slice(0, 100), `/student/classroom/${params.id}`);
  return Response.json({ submission: updated });
});
