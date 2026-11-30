import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";
import { enforceRateLimit } from "@/lib/rate-limit";
import { syncLaunchpadResults } from "@/lib/launchpad-sync";

/** Pulls this student's released Launchpad results into Atlas (marks only appear once the teacher or AI has marked and released them). */
export const POST = handler(async () => {
  const session = await requireRole(["STUDENT"]);
  await enforceRateLimit(`lpsync:${session.user.id}`, 12, 60 * 60_000);
  return Response.json({ imported: await syncLaunchpadResults(session.user.id, session.user.name ?? null) });
});
