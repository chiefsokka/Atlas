import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { handler, parseBody } from "@/lib/validation";

const schema = z.object({
  title: z.string().min(2).max(160),
  kind: z.enum(["ARTS", "PERSONAL_PROJECT", "OTHER"]),
  subjectName: z.string().min(2).max(80),
  grade: z.number().int().min(1).max(7),
  description: z.string().max(1000).optional(),
  fileUrl: z.string().min(3).max(500),
  fileName: z.string().max(200).optional(),
});

export const GET = handler(async () => {
  await requireRole(["ADMIN"]);
  const items = await prisma.exemplar.findMany({ orderBy: { createdAt: "desc" }, take: 500 });
  return Response.json({ items });
});

export const POST = handler(async (req: Request) => {
  await requireRole(["ADMIN"]);
  const data = await parseBody(req, schema);
  const item = await prisma.exemplar.create({ data });
  return Response.json({ item }, { status: 201 });
});
