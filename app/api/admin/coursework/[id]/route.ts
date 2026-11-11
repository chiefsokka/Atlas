import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { parseBody, handler } from "@/lib/validation";
import { notify } from "@/lib/activity";

/** Admin edits AI coursework feedback before/after the student sees it. */
export const PATCH = handler(async (req: Request, { params }: { params: { id: string } }) => {
  await requireRole(["ADMIN"]);
  const { aiFeedback } = await parseBody(req, z.object({ aiFeedback: z.record(z.unknown()) }));

  const submission = await prisma.courseWorkSubmission.update({
    where: { id: params.id },
    data: { aiFeedback: aiFeedback as object, adminEdited: true },
  });

  await notify(submission.studentId, "Coursework feedback updated", "An expert reviewed your AI feedback.", "/student/coursework-checker");
  return Response.json({ submission });
});
