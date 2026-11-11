import type { Prisma } from "@prisma/client";
import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { enforceRateLimit } from "@/lib/rate-limit";
import { lockQuestions, tierMap, tierFor, unlockedQuestionIds } from "@/lib/entitlement";
import { handler } from "@/lib/validation";
import { isArtsSubject } from "@/lib/arts";

export const dynamic = "force-dynamic";

/**
 * Question bank with filters. Locked premium items lose their body and answers.
 * A student only ever sees questions from the subjects on their profile; teachers and admins see everything.
 */
export const GET = handler(async (req: Request) => {
  const session = await requireAuth();
  // cheap per-user throttle (memory, fails open) so bulk copying of the library is slow; normal browsing never gets near it
  await enforceRateLimit(`content:${session.user.id}`, 120, 60_000);
  const sp = new URL(req.url).searchParams;
  const subjectId = sp.get("subjectId");
  const unitId = sp.get("unitId");
  const difficulty = sp.get("difficulty");
  const qType = sp.get("type");
  const format = sp.get("format");
  const q = sp.get("q")?.trim();

  const offset = Math.max(0, parseInt(sp.get("offset") ?? "0", 10) || 0);
  // Bookmarked / flagged lists load by id, so they never depend on which pages happen to be loaded.
  const ids = (sp.get("ids") ?? "").split(",").map((x) => x.trim()).filter(Boolean).slice(0, 300);
  // Ordinary browsing pages are capped at 100 rows (bulk copying of the library is slow); lists by id may take up to 300.
  const limit = Math.min(ids.length ? 300 : 100, Math.max(1, parseInt(sp.get("limit") ?? "100", 10) || 100));

  const isStudent = session.user.role === "STUDENT";
  // null = no restriction; otherwise the subject ids this student has chosen on their profile
  let allowed: string[] | null = null;
  // The plan lookup does not depend on the subject list, so both run together.
  const [sel, tiers] = await Promise.all([
    isStudent
      ? prisma.subjectSelection.findMany({
          where: { studentProfile: { userId: session.user.id } },
          select: { subjectId: true, subject: { select: { name: true } } },
        })
      : Promise.resolve(null),
    tierMap(session.user),
  ]);
  // arts subjects are portfolio and performance based: no questions
  if (sel) allowed = sel.filter((s) => !isArtsSubject(s.subject.name)).map((s) => s.subjectId);

  // A subject the student has not chosen returns nothing.
  if (allowed && (allowed.length === 0 || (subjectId && !allowed.includes(subjectId)))) {
    return Response.json({ units: [], unitCounts: {}, subjectCounts: {}, total: 0, questions: [] }, { headers: { "Cache-Control": "no-store" } });
  }

  // Only the questions this student's plan opens are listed at all: Free 25, Plus 200 per subject, Pro everything.
  let scope: Prisma.TopicalQuestionWhereInput = allowed ? { unit: { subjectId: { in: allowed } } } : {};
  if (allowed && !tiers.all) {
    const parts: Prisma.TopicalQuestionWhereInput[] = await Promise.all(
      allowed.map(async (sid) => {
        const unlocked = await unlockedQuestionIds(sid, tierFor(tiers, sid));
        return unlocked === null ? { unit: { subjectId: sid } } : { id: { in: [...unlocked] } };
      }),
    );
    scope = parts.length ? { OR: parts } : { id: { in: [] } };
  }
  const where: Prisma.TopicalQuestionWhereInput = {
    AND: [
      scope,
      {
        ...(ids.length ? { id: { in: ids } } : {}),
        ...(unitId ? { unitId } : subjectId ? { unit: { subjectId } } : {}),
        ...(difficulty === "EASY" || difficulty === "MEDIUM" || difficulty === "HARD" ? { difficulty } : {}),
        ...(format && /^(SAQ|COMPARE|LITERARY|NONLITERARY|SKILLS)$/.test(format) ? { content: { path: ["format"], equals: format } } : {}),
        ...(qType === "MCQ" || qType === "SHORT" || qType === "STRUCTURED" ? { qType } : {}),
        ...(q ? { title: { contains: q, mode: "insensitive" as const } } : {}),
      },
    ],
  };
  // The page, its total, the topic list, the unit list and the per-topic counts are independent: one round trip.
  const [total, questions, unitRows, everyUnit, counted] = await Promise.all([
    prisma.topicalQuestion.count({ where }),
    prisma.topicalQuestion.findMany({
      where,
      include: { unit: { select: { id: true, title: true, subject: { select: { id: true, name: true } } } } },
      orderBy: [{ unit: { subject: { name: "asc" } } }, { unit: { order: "asc" } }, { createdAt: "asc" }, { id: "asc" }],
      skip: offset,
      take: limit,
    }),
    // Topic list for the topic picker (independent of the take cap)
    prisma.unit.findMany({
      where: { ...(subjectId ? { subjectId } : {}), ...(allowed ? { subjectId: subjectId ? subjectId : { in: allowed } } : {}) },
      select: { id: true, title: true, subjectId: true, subject: { select: { name: true } } },
      orderBy: [{ subject: { name: "asc" } }, { order: "asc" }],
      take: 600,
    }),
    // Counts per topic and per subject (across every subject the viewer can see, so the subject list can show totals too)
    prisma.unit.findMany({
      where: allowed ? { subjectId: { in: allowed } } : {},
      select: { id: true, subjectId: true },
      take: 3000,
    }),
    prisma.topicalQuestion.groupBy({
      by: ["unitId"],
      where: { AND: [scope, allowed ? { unit: { subjectId: { in: allowed } } } : {}] },
      _count: { _all: true },
    }),
  ]);
  const units = unitRows.map((u) => [u.id, subjectId ? u.title : `${u.subject.name}: ${u.title}`]);
  const perUnit: Record<string, number> = {};
  for (const c of counted) perUnit[c.unitId] = c._count._all;
  const unitCounts: Record<string, number> = {};
  for (const u of unitRows) unitCounts[u.id] = perUnit[u.id] ?? 0;
  const subjectCounts: Record<string, number> = {};
  for (const u of everyUnit) subjectCounts[u.subjectId] = (subjectCounts[u.subjectId] ?? 0) + (perUnit[u.id] ?? 0);

  return Response.json(
    { units, unitCounts, subjectCounts, total, questions: await lockQuestions(session.user, questions, (q) => q.unit.subject.id, ["content", "markSchemeUrl", "videoSolutionUrl"]) },
    { headers: { "Cache-Control": "no-store" } }
  );
});
