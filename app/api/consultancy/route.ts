import { prisma } from "@/lib/prisma";
import { requireRole, requireAuth } from "@/lib/auth";
import { requirePro } from "@/lib/entitlement";
import { consultancySchema, handler } from "@/lib/validation";
import { saveFile } from "@/lib/storage";
import { notify } from "@/lib/activity";

/** Student: list own requests. Admin: list all. */
export const GET = handler(async () => {
  const session = await requireAuth();
  const isAdmin = session.user.role === "ADMIN";
  const requests = await prisma.consultancyRequest.findMany({
    where: isAdmin ? {} : { studentId: session.user.id },
    include: {
      student: { select: { id: true, name: true, email: true } },
      consultant: { select: { id: true, name: true } },
    },
    orderBy: { createdAt: "desc" },
  });
  return Response.json({ requests });
});

/** Student submits a consultancy request (multipart: category, subject?, message, file?). */
export const POST = handler(async (req: Request) => {
  const session = await requireRole(["STUDENT"]);
  await requirePro(session.user, null, "Human consultancy");

  const form = await req.formData();
  const parsed = consultancySchema.safeParse({
    category: form.get("category"),
    subject: form.get("subject") || undefined,
    message: form.get("message"),
  });
  if (!parsed.success) {
    return Response.json({ error: "Validation failed", details: parsed.error.flatten() }, { status: 400 });
  }

  let fileUrl: string | null = null;
  const file = form.get("file");
  if (file instanceof File && file.size > 0) {
    fileUrl = (await saveFile(file, "consultancy")).url;
  }

  const request = await prisma.consultancyRequest.create({
    data: { ...parsed.data, studentId: session.user.id, fileUrl },
  });

  // Notify all admins.
  const admins = await prisma.user.findMany({ where: { role: "ADMIN" }, select: { id: true } });
  await Promise.all(
    admins.map((a) => notify(a.id, "New consultancy request", parsed.data.category, "/admin/consultancy"))
  );

  return Response.json({ request }, { status: 201 });
});
