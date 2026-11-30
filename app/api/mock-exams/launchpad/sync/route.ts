import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";
import { prisma } from "@/lib/prisma";
import { enforceRateLimit } from "@/lib/rate-limit";
import { launchpadGet } from "@/lib/launchpad";
import { recordMockResult } from "@/lib/mock-results";

interface LpResult {
  attemptId: string;
  subject: string;
  score: number;
  maxScore: number;
  completedAt: string;
  criteria: { code: string; name: string; score: number; max: number }[];
}

/** Pulls this student's released Launchpad results into Atlas (marks only appear once the teacher or AI has marked and released them). */
export const POST = handler(async () => {
  const session = await requireRole(["STUDENT"]);
  await enforceRateLimit(`lpsync:${session.user.id}`, 12, 60 * 60_000);
  const { results } = await launchpadGet<{ results: LpResult[] }>(`/api/atlas/results?atlasUserId=${encodeURIComponent(session.user.id)}`);
  const subjects = await prisma.subject.findMany({ select: { id: true, name: true } });
  let imported = 0;
  for (const r of results) {
    if (!(r.maxScore > 0)) continue;
    const subject = subjects.find((s) => r.subject.toLowerCase().includes(s.name.toLowerCase()) || s.name.toLowerCase().includes(r.subject.toLowerCase()));
    await recordMockResult(
      {
        studentId: session.user.id,
        subjectId: subject?.id,
        score: r.score,
        maxScore: r.maxScore,
        completedAt: r.completedAt,
        externalSessionId: `launchpad:${r.attemptId}`,
        breakdown: r.criteria.filter((c) => c.max > 0).map((c) => ({ topicId: `criterion-${c.code}`, topicName: `Criterion ${c.code}: ${c.name}`, score: c.score, maxScore: c.max })),
      },
      session.user.name ?? null,
    );
    imported++;
  }
  return Response.json({ imported });
});
