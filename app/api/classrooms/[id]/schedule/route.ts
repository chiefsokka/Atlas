import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { parseBody, handler } from "@/lib/validation";
import { authorizeClassroom } from "@/lib/classroom";

const slotSchema = z.object({
  slots: z.array(
    z.object({
      dayOfWeek: z.number().int().min(0).max(6),
      startTime: z.string().regex(/^\d{2}:\d{2}$/),
      endTime: z.string().regex(/^\d{2}:\d{2}$/),
      label: z.string().max(100).optional(),
    })
  ),
});

/** Replace the weekly schedule grid for a classroom. */
export const PUT = handler(async (req: Request, { params }: { params: { id: string } }) => {
  const session = await requireAuth();
  const classroom = await authorizeClassroom(params.id, session.user.id, session.user.role);
  if (classroom.teacherId !== session.user.id && session.user.role !== "ADMIN") {
    return Response.json({ error: "Forbidden" }, { status: 403 });
  }

  const { slots } = await parseBody(req, slotSchema);
  await prisma.$transaction([
    prisma.scheduleSlot.deleteMany({ where: { classroomId: params.id } }),
    prisma.scheduleSlot.createMany({
      data: slots.map((s) => ({ ...s, classroomId: params.id })),
    }),
  ]);
  return Response.json({ ok: true });
});
