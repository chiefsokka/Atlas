import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { enforceRateLimit } from "@/lib/rate-limit";
import { markLockedBySubject } from "@/lib/entitlement";
import { handler } from "@/lib/validation";

export const dynamic = "force-dynamic";

/** Videos (lessons / solutions), optionally filtered by subject and kind. Locked items lose their URL. */
export const GET = handler(async (req: Request) => {
  const session = await requireAuth();
  // cheap per-user throttle (memory, fails open) so bulk copying of the library is slow; normal browsing never gets near it
  await enforceRateLimit(`content:${session.user.id}`, 120, 60_000);
  const url = new URL(req.url);
  const subjectId = url.searchParams.get("subjectId");
  const kind = url.searchParams.get("kind");

  const videos = await prisma.video.findMany({
    where: {
      ...(subjectId ? { subjectId } : {}),
      ...(kind === "LESSON" || kind === "SOLUTION" ? { kind } : {}),
    },
    include: { subject: { select: { id: true, name: true, color: true, group: true } }, unit: { select: { id: true, title: true } } },
    orderBy: [{ subjectId: "asc" }, { order: "asc" }, { createdAt: "desc" }],
    take: 500,
  });

  return Response.json(
    { videos: await markLockedBySubject(session.user, videos.map((v) => ({ ...v, isPremium: v.isPremium || v.kind === "SOLUTION" })), (v) => v.subjectId, ["url"]) },
    { headers: { "Cache-Control": "no-store" } }
  );
});
