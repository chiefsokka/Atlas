import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";

/** Platform-wide analytics for the admin dashboard. */
export const GET = handler(async () => {
  await requireRole(["ADMIN"]);

  const thirtyDaysAgo = new Date(Date.now() - 30 * 86_400_000);
  const [
    totalUsers,
    usersByRole,
    newUsers30d,
    activeSubscriptions,
    totalInstitutions,
    totalClassrooms,
    events30d,
    pendingConsultancy,
    contentCounts,
  ] = await Promise.all([
    prisma.user.count(),
    prisma.user.groupBy({ by: ["role"], _count: true }),
    prisma.user.count({ where: { createdAt: { gte: thirtyDaysAgo } } }),
    prisma.userSubscription.count({ where: { status: "ACTIVE" } }),
    prisma.institution.count(),
    prisma.classroom.count({ where: { archived: false } }),
    prisma.activityEvent.groupBy({
      by: ["type"],
      where: { createdAt: { gte: thirtyDaysAgo } },
      _count: true,
    }),
    prisma.consultancyRequest.count({ where: { status: "PENDING" } }),
    Promise.all([
      prisma.lesson.count(),
      prisma.topicalQuestion.count(),
      prisma.pastPaper.count(),
      prisma.flashcardDeck.count(),
      prisma.book.count(),
    ]).then(([lessons, questions, pastPapers, decks, books]) => ({ lessons, questions, pastPapers, decks, books })),
  ]);

  // Revenue estimate from active subscriptions (authoritative source: Stripe dashboard).
  const activeSubs = await prisma.userSubscription.findMany({
    where: { status: "ACTIVE" },
    include: { plan: { select: { priceCents: true, interval: true } } },
  });
  const mrrCents = activeSubs.reduce(
    (sum, s) => sum + (s.plan.interval === "year" ? Math.round(s.plan.priceCents / 12) : s.plan.priceCents),
    0
  );

  return Response.json({
    totalUsers,
    usersByRole,
    newUsers30d,
    activeSubscriptions,
    mrrCents,
    totalInstitutions,
    totalClassrooms,
    engagement: events30d,
    pendingConsultancy,
    contentCounts,
  });
});
