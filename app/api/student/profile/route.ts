import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { parseBody, handler } from "@/lib/validation";

export const GET = handler(async () => {
  const session = await requireRole(["STUDENT"]);
  const profile = await prisma.studentProfile.findUnique({
    where: { userId: session.user.id },
    include: { selectedSubjects: { include: { subject: true } }, user: { select: { name: true, email: true, subscriptionStatus: true, trialEndsAt: true } } },
  });
  return Response.json({ profile });
});

const updateSchema = z.object({
  mypYear: z.number().int().min(1).max(5).nullish().transform((v) => v ?? undefined),
  subjectIds: z.array(z.string()).max(6, "You can pick up to 6 subjects.").optional(),
  // Blank or out-of-range grades are dropped instead of failing the whole save.
  targetGrades: z
    .record(z.string(), z.unknown())
    .optional()
    .transform((r) =>
      r
        ? Object.fromEntries(
            Object.entries(r).filter(([, v]) => typeof v === "number" && Number.isInteger(v) && v >= 1 && v <= 7)
          ) as Record<string, number>
        : undefined
    ),
  examDate: z.string().datetime().nullable().optional(),
  name: z.string().trim().max(100).optional().transform((v) => (v && v.length >= 2 ? v : undefined)),
});

export const PATCH = handler(async (req: Request) => {
  const session = await requireRole(["STUDENT"]);
  const data = await parseBody(req, updateSchema);

  const profile = await prisma.studentProfile.findUnique({ where: { userId: session.user.id } });
  if (!profile) return Response.json({ error: "Profile not found" }, { status: 404 });

  if (data.name) {
    await prisma.user.update({ where: { id: session.user.id }, data: { name: data.name } });
  }

  // Subjects: keep only ones that exist, once each, and drop target grades for subjects that were removed.
  let targetGrades = data.targetGrades;
  if (data.subjectIds) {
    const found = await prisma.subject.findMany({
      where: { id: { in: Array.from(new Set(data.subjectIds)) } },
      select: { id: true },
    });
    const validIds = found.map((s) => s.id);
    await prisma.$transaction([
      prisma.subjectSelection.deleteMany({ where: { studentProfileId: profile.id } }),
      prisma.subjectSelection.createMany({
        data: validIds.map((subjectId) => ({ studentProfileId: profile.id, subjectId })),
        skipDuplicates: true,
      }),
    ]);
    const source = (targetGrades ?? (profile.targetGrades as Record<string, number> | null) ?? {}) as Record<string, number>;
    targetGrades = Object.fromEntries(Object.entries(source).filter(([id]) => validIds.includes(id)));
  }

  const updated = await prisma.studentProfile.update({
    where: { id: profile.id },
    data: {
      ...(data.mypYear !== undefined ? { mypYear: data.mypYear } : {}),
      ...(targetGrades !== undefined ? { targetGrades } : {}),
      ...(data.examDate !== undefined ? { examDate: data.examDate ? new Date(data.examDate) : null } : {}),
    },
    include: { selectedSubjects: { include: { subject: true } } },
  });

  return Response.json({ profile: updated });
});
