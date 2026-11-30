import { prisma } from "@/lib/prisma";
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

/**
 * Pulls one student's marked-and-released Launchpad results into Atlas. A result that is new sends the student (and their teachers)
 * a notification and refreshes their diagnostic; ones already imported change nothing. Returns how many results it saw.
 */
export async function syncLaunchpadResults(userId: string, name: string | null) {
  const { results } = await launchpadGet<{ results: LpResult[] }>(`/api/atlas/results?atlasUserId=${encodeURIComponent(userId)}`);
  const subjects = await prisma.subject.findMany({ select: { id: true, name: true } });
  let seen = 0;
  for (const r of results) {
    if (!(r.maxScore > 0)) continue;
    const subject = subjects.find((s) => r.subject.toLowerCase().includes(s.name.toLowerCase()) || s.name.toLowerCase().includes(r.subject.toLowerCase()));
    await recordMockResult(
      {
        studentId: userId,
        subjectId: subject?.id,
        score: r.score,
        maxScore: r.maxScore,
        completedAt: r.completedAt,
        externalSessionId: `launchpad:${r.attemptId}`,
        breakdown: r.criteria.filter((c) => c.max > 0).map((c) => ({ topicId: `criterion-${c.code}`, topicName: `Criterion ${c.code}: ${c.name}`, score: c.score, maxScore: c.max })),
      },
      name,
    );
    seen++;
  }
  return seen;
}

const lastRun = new Map<string, number>();

/** Fire-and-forget version for page loads: at most once every 10 minutes per student, only for students who have opened Launchpad. */
export async function syncLaunchpadResultsThrottled(userId: string, name: string | null) {
  const now = Date.now();
  if (now - (lastRun.get(userId) ?? 0) < 10 * 60_000) return;
  lastRun.set(userId, now);
  const launched = await prisma.activityEvent.findFirst({ where: { userId, type: "launchpad_launched" }, select: { id: true } });
  if (!launched) return;
  await syncLaunchpadResults(userId, name).catch(() => {});
}
