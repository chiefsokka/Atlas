import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { enforceRateLimit } from "@/lib/rate-limit";
import { requireProItem } from "@/lib/entitlement";
import { handler } from "@/lib/validation";
import { trackEvent, touchStreak } from "@/lib/activity";

// Per-request data: never prerender or cache.
export const dynamic = "force-dynamic";

export const GET = handler(async (_req: Request, { params }: { params: { id: string } }) => {
  const session = await requireAuth();
  // cheap per-user throttle (memory, fails open) so bulk copying of the library is slow; normal browsing never gets near it
  await enforceRateLimit(`content:${session.user.id}`, 120, 60_000);
  const lesson = await prisma.lesson.findUnique({
    where: { id: params.id },
    include: { chapter: { include: { unit: { include: { subject: true } } } } },
  });
  if (!lesson) return Response.json({ error: "Not found" }, { status: 404 });

  await requireProItem(session.user, lesson, lesson.chapter.unit.subjectId); // throws 403 { paywalled: true } when locked

  if (session.user.role === "STUDENT") {
    void trackEvent(session.user.id, "lesson_viewed", {
      lessonId: lesson.id,
      subjectId: lesson.chapter.unit.subjectId,
    });
    void touchStreak(session.user.id);
  }
  return Response.json({ lesson });
});
