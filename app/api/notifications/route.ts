import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { handler } from "@/lib/validation";

// Per-request data: never prerender or cache.
export const dynamic = "force-dynamic";

export const GET = handler(async () => {
  const session = await requireAuth();
  const notifications = await prisma.notification.findMany({
    where: { userId: session.user.id },
    orderBy: { createdAt: "desc" },
    take: 30,
  });
  return Response.json({ notifications, unread: notifications.filter((n) => !n.readAt).length });
});

/** Mark all as read. */
export const PATCH = handler(async () => {
  const session = await requireAuth();
  await prisma.notification.updateMany({
    where: { userId: session.user.id, readAt: null },
    data: { readAt: new Date() },
  });
  return Response.json({ ok: true });
});
