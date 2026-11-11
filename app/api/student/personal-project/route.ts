import type { Prisma } from "@prisma/client";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { requirePro } from "@/lib/entitlement";
import { handler } from "@/lib/validation";
import { normalizePP, completion } from "@/lib/personal-project";

export const dynamic = "force-dynamic";

/** The student's Personal Project planner (empty until they save). */
export const GET = handler(async () => {
  const session = await requireRole(["STUDENT"]);
  await requirePro(session.user, null, "The Personal Project planner");
  const row = await prisma.personalProject.findUnique({ where: { studentId: session.user.id } });
  const data = normalizePP(row?.data);
  return Response.json({
    project: { title: row?.title ?? "", data, ideas: row?.ideas ?? null, answers: row?.answers ?? null, updatedAt: row?.updatedAt ?? null },
    progress: completion(data),
  });
});

/** Save the planner. The whole document is replaced each time (it autosaves while the student types). */
export const PUT = handler(async (req: Request) => {
  const session = await requireRole(["STUDENT"]);
  await requirePro(session.user, null, "The Personal Project planner");
  const body = (await req.json().catch(() => null)) as { data?: unknown; title?: unknown } | null;
  if (!body || typeof body.data !== "object" || body.data === null) return Response.json({ error: "Invalid planner data." }, { status: 400 });
  if (JSON.stringify(body.data).length > 400_000) return Response.json({ error: "That planner is too large to save." }, { status: 413 });
  const data = normalizePP(body.data);
  const title = (typeof body.title === "string" ? body.title : data.idea).trim().slice(0, 140);
  const row = await prisma.personalProject.upsert({
    where: { studentId: session.user.id },
    create: { studentId: session.user.id, title, data: data as unknown as Prisma.InputJsonValue },
    update: { title, data: data as unknown as Prisma.InputJsonValue },
  });
  return Response.json({ ok: true, updatedAt: row.updatedAt, progress: completion(data) });
});
