import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";
import { PLAN_PRICE_CENTS } from "@/lib/plans";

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
    // Paid plans are per subject (SubjectPlan). Count the paid ones that are currently live.
    prisma.subjectPlan.count({ where: { status: { in: ["ACTIVE", "PAST_DUE"] }, tier: { in: ["PLUS", "PRO"] } } }),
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
  const livePlans = await prisma.subjectPlan.findMany({
    where: { status: { in: ["ACTIVE", "PAST_DUE"] }, tier: { in: ["PLUS", "PRO"] } },
    select: { tier: true, userId: true },
  });
  const mrrCents = livePlans.reduce((sum, p) => sum + PLAN_PRICE_CENTS[p.tier as "PLUS" | "PRO"], 0);
  const payingStudents = new Set(livePlans.map((p) => p.userId)).size;
  const byTier = { PLUS: livePlans.filter((p) => p.tier === "PLUS").length, PRO: livePlans.filter((p) => p.tier === "PRO").length };

  return Response.json({
    totalUsers,
    usersByRole,
    newUsers30d,
    activeSubscriptions,
    payingStudents,
    byTier,
    mrrCents,
    totalInstitutions,
    totalClassrooms,
    engagement: events30d,
    pendingConsultancy,
    contentCounts,
  });
});
