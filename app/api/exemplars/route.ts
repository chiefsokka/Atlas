import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { enforceRateLimit } from "@/lib/rate-limit";
import { tierMap, tierFor, hasAnyPro } from "@/lib/entitlement";
import { handler } from "@/lib/validation";
import { isExemplarSubject } from "@/lib/arts";

export const dynamic = "force-dynamic";

/** Coursework exemplars, filterable by subject, grade and kind. */
export const GET = handler(async (req: Request) => {
  const session = await requireAuth();
  // cheap per-user throttle (memory, fails open) so bulk copying of the library is slow; normal browsing never gets near it
  await enforceRateLimit(`content:${session.user.id}`, 120, 60_000);
  const sp = new URL(req.url).searchParams;
  const subject = sp.get("subject");
  const grade = parseInt(sp.get("grade") ?? "", 10);
  const kind = sp.get("kind");
  const items = await prisma.exemplar.findMany({
    where: {
      ...(subject ? { subjectName: { contains: subject.trim(), mode: "insensitive" as const } } : {}),
      ...(grade >= 1 && grade <= 7 ? { grade } : {}),
      ...(kind === "ARTS" || kind === "PERSONAL_PROJECT" || kind === "OTHER" ? { kind } : {}),
    },
    orderBy: [{ createdAt: "desc" }],
    take: 300,
  });
  const all = await prisma.exemplar.findMany({ select: { subjectName: true }, distinct: ["subjectName"], orderBy: { subjectName: "asc" } });
  const m = await tierMap(session.user);
  const subs = await prisma.subject.findMany({ select: { id: true, name: true } });
  const idByName = new Map(subs.map((s) => [s.name.toLowerCase(), s.id]));
  const gated = items.map((it) => {
    const sid = idByName.get(it.subjectName.toLowerCase());
    const ok = sid ? tierFor(m, sid) === "PRO" : hasAnyPro(m);
    return ok ? { ...it, locked: false } : { ...it, fileUrl: "", locked: true };
  });
  return Response.json({ items: gated, subjects: all.map((a) => a.subjectName).filter(isExemplarSubject) });
});
