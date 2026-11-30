import crypto from "crypto";
import { prisma } from "@/lib/prisma";
import { handler } from "@/lib/validation";
import { syncLaunchpadResults } from "@/lib/launchpad-sync";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";
export const maxDuration = 300;

/** Daily safety net: collects released Launchpad results for every student who opened Launchpad in the last 60 days, so notifications arrive even if they don't visit Atlas. */
export const GET = handler(async (req: Request) => {
  const secret = process.env.CRON_SECRET;
  if (!secret) return Response.json({ error: "CRON_SECRET is not configured" }, { status: 503 });
  const given = req.headers.get("authorization") ?? "";
  const expected = `Bearer ${secret}`;
  if (given.length !== expected.length || !crypto.timingSafeEqual(Buffer.from(given), Buffer.from(expected))) return Response.json({ error: "Unauthorized" }, { status: 401 });
  const since = new Date(Date.now() - 60 * 86_400_000);
  const events = await prisma.activityEvent.findMany({ where: { type: "launchpad_launched", createdAt: { gte: since } }, distinct: ["userId"], select: { userId: true, user: { select: { name: true } } } });
  let done = 0;
  for (const e of events) {
    await syncLaunchpadResults(e.userId, e.user.name).then(() => done++).catch(() => {});
  }
  return Response.json({ students: events.length, done });
});
