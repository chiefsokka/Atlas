import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { parseBody, handler } from "@/lib/validation";

export const GET = handler(async () => {
  await requireRole(["ADMIN"]);
  const institutions = await prisma.institution.findMany({
    include: {
      plan: { select: { name: true } },
      _count: { select: { users: true, classrooms: true } },
    },
    orderBy: { createdAt: "desc" },
  });
  return Response.json({ institutions });
});

const updateSchema = z.object({
  institutionId: z.string(),
  seats: z.number().int().min(1).optional(),
  planId: z.string().nullable().optional(),
  name: z.string().min(2).optional(),
});

export const PATCH = handler(async (req: Request) => {
  await requireRole(["ADMIN"]);
  const { institutionId, ...fields } = await parseBody(req, updateSchema);
  const institution = await prisma.institution.update({ where: { id: institutionId }, data: fields });
  return Response.json({ institution });
});
