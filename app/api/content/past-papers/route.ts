import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { enforceRateLimit } from "@/lib/rate-limit";
import { markLockedBySubject } from "@/lib/entitlement";
import { handler } from "@/lib/validation";

export const GET = handler(async (req: Request) => {
  const session = await requireAuth();
  // cheap per-user throttle (memory, fails open) so bulk copying of the library is slow; normal browsing never gets near it
  await enforceRateLimit(`content:${session.user.id}`, 120, 60_000);
  const url = new URL(req.url);
  const subjectId = url.searchParams.get("subjectId");
  if (!subjectId) return Response.json({ error: "subjectId required" }, { status: 400 });

  const papers = await prisma.pastPaper.findMany({
    where: { subjectId },
    orderBy: [{ year: "desc" }, { session: "asc" }],
  });

  return Response.json({ papers: await markLockedBySubject(session.user, papers, () => subjectId, ["pdfUrl", "markSchemeUrl"]) });
});
