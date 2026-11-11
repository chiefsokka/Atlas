import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";

export const DELETE = handler(async (_req: Request, { params }: { params: { id: string } }) => {
  await requireRole(["ADMIN"]);
  await prisma.exemplar.delete({ where: { id: params.id } }).catch(() => null);
  return Response.json({ ok: true });
});
