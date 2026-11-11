import crypto from "crypto";
import { prisma } from "@/lib/prisma";
import { handler } from "@/lib/validation";
import { eraseUser, fileKey, deleteFiles, USER_UPLOAD_FOLDERS } from "@/lib/erasure";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";
export const maxDuration = 120;

/**
 * Data-retention job, run daily by Vercel Cron (vercel.json). Keep these periods in step with the Privacy Policy.
 * Requires CRON_SECRET; Vercel sends it as "Authorization: Bearer <secret>".
 */
const DAY = 86_400_000;
const RETENTION = {
  otpCodesDays: 1,
  unverifiedAccountDays: 7,
  activityEventDays: 365,
  aiChatDays: 365,
  notificationDays: 90,
  deviceRecordDays: 90,
  orphanUploadDays: 1,
};

export const GET = handler(async (req: Request) => {
  const secret = process.env.CRON_SECRET;
  if (!secret) return Response.json({ error: "CRON_SECRET is not configured" }, { status: 503 });
  const given = req.headers.get("authorization") ?? "";
  const expected = `Bearer ${secret}`;
  const ok = given.length === expected.length && crypto.timingSafeEqual(Buffer.from(given), Buffer.from(expected));
  if (!ok) return Response.json({ error: "Unauthorized" }, { status: 401 });

  const now = Date.now();
  const ago = (days: number) => new Date(now - days * DAY);
  const result: Record<string, number> = {};

  result.otpCodes = (await prisma.otpCode.deleteMany({ where: { createdAt: { lt: ago(RETENTION.otpCodesDays) } } })).count;
  result.activityEvents = (await prisma.activityEvent.deleteMany({ where: { createdAt: { lt: ago(RETENTION.activityEventDays) } } })).count;
  result.aiChatMessages = (await prisma.chatMessage.deleteMany({ where: { createdAt: { lt: ago(RETENTION.aiChatDays) } } })).count;
  result.notifications = (await prisma.notification.deleteMany({ where: { createdAt: { lt: ago(RETENTION.notificationDays) } } })).count;
  // Rate-limit counters (see lib/rate-limit.ts) are stored as PlatformSetting rows; drop the ones whose window has passed.
  result.rateLimitCounters = Number(
    await prisma.$executeRaw`DELETE FROM "PlatformSetting" WHERE "key" LIKE 'rl:%' AND "updatedAt" < now() - interval '2 hours'`
  );
  // Device records hold an IP address and device label: drop them once the device has been unused for a while.
  result.devices = (await prisma.userDevice.deleteMany({ where: { lastSeenAt: { lt: ago(RETENTION.deviceRecordDays) } } })).count;

  // Sign-ups that never confirmed their email (they carry a terms stamp; admin-made accounts do not).
  const abandoned = await prisma.user.findMany({
    where: { emailVerified: null, termsAcceptedAt: { not: null }, role: { not: "ADMIN" }, createdAt: { lt: ago(RETENTION.unverifiedAccountDays) } },
    select: { id: true },
    take: 100,
  });
  let erased = 0;
  for (const u of abandoned) {
    try {
      await eraseUser(u.id);
      erased++;
    } catch (e) {
      console.error("[purge] could not erase", u.id, e);
    }
  }
  result.unverifiedAccounts = erased;

  // Uploaded files that no record points at any more (e.g. a failed save, or a row deleted by hand).
  // Only user-upload folders are considered, so admin content can never be removed here.
  const [a, c, q] = await Promise.all([
    prisma.assignmentSubmission.findMany({ where: { fileUrl: { not: null } }, select: { fileUrl: true } }),
    prisma.courseWorkSubmission.findMany({ select: { fileUrl: true } }),
    prisma.consultancyRequest.findMany({ where: { fileUrl: { not: null } }, select: { fileUrl: true } }),
  ]);
  const referenced = new Set([...a, ...c, ...q].map((r) => fileKey(r.fileUrl)).filter((k): k is string => Boolean(k)));
  const candidates = await prisma.storedFile.findMany({
    where: { createdAt: { lt: ago(RETENTION.orphanUploadDays) }, OR: USER_UPLOAD_FOLDERS.map((f) => ({ key: { startsWith: `${f}/` } })) },
    select: { key: true },
  });
  const orphans = candidates.map((f) => f.key).filter((k) => !referenced.has(k));
  await deleteFiles(orphans);
  result.orphanFiles = orphans.length;

  return Response.json({ ok: true, ranAt: new Date(now).toISOString(), removed: result });
});
