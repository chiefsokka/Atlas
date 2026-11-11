import { Prisma } from "@prisma/client";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";
import { authorizeClassroom } from "@/lib/classroom";
import { saveFile } from "@/lib/storage";
import { notify } from "@/lib/activity";

/** Student submits work for an assignment (multipart: assignmentId, file?, textAnswer?). */
export const POST = handler(async (req: Request, { params }: { params: { id: string } }) => {
  const session = await requireRole(["STUDENT"]);
  const classroom = await authorizeClassroom(params.id, session.user.id, session.user.role);

  const form = await req.formData();
  const assignmentId = String(form.get("assignmentId") ?? "");
  const textAnswer = form.get("textAnswer") ? String(form.get("textAnswer")) : null;
  const file = form.get("file");

  const assignment = await prisma.assignment.findFirst({
    where: { id: assignmentId, classroomId: params.id },
  });
  if (!assignment) return Response.json({ error: "Assignment not found" }, { status: 404 });

  let fileUrl: string | null = null;
  if (file instanceof File && file.size > 0) {
    fileUrl = (await saveFile(file, "submissions")).url;
  }
  if (!fileUrl && !textAnswer) {
    return Response.json({ error: "Provide a file or a text answer." }, { status: 400 });
  }

  const submission = await prisma.assignmentSubmission.upsert({
    where: { assignmentId_studentId: { assignmentId, studentId: session.user.id } },
    // A resubmission is new work: clear the previous grade so the teacher re-grades it.
    update: { fileUrl: fileUrl ?? undefined, textAnswer: textAnswer ?? undefined, submittedAt: new Date(), grade: null, rubricScores: Prisma.DbNull, feedback: null, gradedAt: null },
    create: { assignmentId, studentId: session.user.id, fileUrl, textAnswer },
  });

  await notify(classroom.teacherId, "New submission", `${session.user.name ?? "A student"} submitted "${assignment.title}".`, `/teacher/classrooms/${params.id}/gradebook`);
  return Response.json({ submission }, { status: 201 });
});
