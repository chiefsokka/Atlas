import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { parseBody, handler } from "@/lib/validation";
import { notify } from "@/lib/activity";
import { sendEmail } from "@/lib/email";

const updateSchema = z.object({
  status: z.enum(["PENDING", "ACCEPTED", "ASSIGNED", "RESPONDED", "COMPLETED", "REJECTED", "CLOSED"]).optional(),
  adminResponse: z.string().max(10_000).optional(),
  consultantId: z.string().nullable().optional(),
});

/** Admin updates a consultancy request: accept/reject/assign/respond/complete. */
export const PATCH = handler(async (req: Request, { params }: { params: { id: string } }) => {
  await requireRole(["ADMIN"]);
  const data = await parseBody(req, updateSchema);

  const request = await prisma.consultancyRequest.findUnique({
    where: { id: params.id },
    include: { student: { select: { id: true, email: true, name: true } } },
  });
  if (!request) return Response.json({ error: "Not found" }, { status: 404 });

  const updated = await prisma.consultancyRequest.update({
    where: { id: params.id },
    data: {
      ...(data.status ? { status: data.status } : {}),
      ...(data.adminResponse !== undefined ? { adminResponse: data.adminResponse } : {}),
      ...(data.consultantId !== undefined ? { consultantId: data.consultantId } : {}),
    },
  });

  if (data.status || data.adminResponse) {
    await notify(
      request.studentId,
      "Consultancy request updated",
      data.status ? `Status: ${data.status}` : "You have a response.",
      "/student/consultancy"
    );
    await sendEmail({
      to: request.student.email,
      subject: "Your Atlas consultancy request was updated",
      html: `<p>Hi ${request.student.name ?? ""},</p><p>Your consultancy request "${request.category}" has been updated${data.status ? ` — status: <strong>${data.status}</strong>` : ""}.</p><p>Log in to view details.</p>`,
    });
  }

  return Response.json({ request: updated });
});
