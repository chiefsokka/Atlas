import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { enforceRateLimit } from "@/lib/rate-limit";
import { lockQuestions } from "@/lib/entitlement";
import { handler } from "@/lib/validation";

/** List topical questions for a unit; locked premium items lose their URLs. */
export const GET = handler(async (req: Request) => {
  const session = await requireAuth();
  // cheap per-user throttle (memory, fails open) so bulk copying of the library is slow; normal browsing never gets near it
  await enforceRateLimit(`content:${session.user.id}`, 120, 60_000);
  const url = new URL(req.url);
  const unitId = url.searchParams.get("unitId");
  const difficulty = url.searchParams.get("difficulty");
  if (!unitId) return Response.json({ error: "unitId required" }, { status: 400 });

  const questions = await prisma.topicalQuestion.findMany({
    where: {
      unitId,
      ...(difficulty ? { difficulty: difficulty as "EASY" | "MEDIUM" | "HARD" } : {}),
    },
    orderBy: { title: "asc" },
  });

  const unit = await prisma.unit.findUnique({ where: { id: unitId }, select: { subjectId: true } });
  return Response.json({
    questions: (await lockQuestions(session.user, questions, () => unit?.subjectId ?? "", ["markSchemeUrl", "videoSolutionUrl", "content"])).filter((q) => !q.locked),
  });
});
