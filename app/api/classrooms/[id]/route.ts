import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { handler } from "@/lib/validation";
import { authorizeClassroom } from "@/lib/classroom";

// Per-request data: never prerender or cache.
export const dynamic = "force-dynamic";

export const GET = handler(async (_req: Request, { params }: { params: { id: string } }) => {
  const session = await requireAuth();
  const classroom = await authorizeClassroom(params.id, session.user.id, session.user.role);
  // Hide join code from students.
  const isOwner = classroom.teacherId === session.user.id || session.user.role === "ADMIN";
  return Response.json({
    classroom: { ...classroom, joinCode: isOwner ? classroom.joinCode : undefined },
  });
});

export const DELETE = handler(async (_req: Request, { params }: { params: { id: string } }) => {
  const session = await requireAuth();
  const classroom = await prisma.classroom.findUnique({ where: { id: params.id } });
  if (!classroom) return Response.json({ error: "Not found" }, { status: 404 });
  if (classroom.teacherId !== session.user.id && session.user.role !== "ADMIN") {
    return Response.json({ error: "Forbidden" }, { status: 403 });
  }
  await prisma.classroom.update({ where: { id: params.id }, data: { archived: true } });
  return Response.json({ ok: true });
});
