import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { handler } from "@/lib/validation";

// Per-request data: never prerender or cache.
export const dynamic = "force-dynamic";

export const GET = handler(async (_req: Request, { params }: { params: { id: string } }) => {
  await requireAuth();
  const subject = await prisma.subject.findUnique({
    where: { id: params.id },
    select: { id: true, name: true, color: true, group: true },
  });
  if (!subject) return Response.json({ error: "Subject not found" }, { status: 404 });
  const units = await prisma.unit.findMany({
    where: { subjectId: params.id },
    orderBy: { order: "asc" },
    include: {
      chapters: {
        orderBy: { order: "asc" },
        include: { lessons: { orderBy: { order: "asc" }, select: { id: true, title: true, isPremium: true, order: true } } },
      },
      _count: { select: { questions: true } },
    },
  });
  return Response.json({ subject, units });
});
