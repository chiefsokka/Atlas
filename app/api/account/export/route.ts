import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { handler } from "@/lib/validation";
import { enforceRateLimit } from "@/lib/rate-limit";

export const dynamic = "force-dynamic";
export const maxDuration = 60;

/**
 * Right of access / data portability: everything Atlas holds about the signed-in person, as a JSON download.
 * Excludes secrets (password hash, one-time codes) and other people's data.
 */
export const GET = handler(async () => {
  const s = await requireAuth();
  const id = s.user.id;
  await enforceRateLimit(`export:${id}`, 3, 3_600_000);

  const cap = 10_000;
  const [
    user, studentProfile, subjectSelections, attempts, practiceTests, mockExams, performance, diagnostics, flashcardProgress,
    chat, activity, notifications, submissions, attendance, coursework, consultancy, personalProject, subscription, devices,
    enrollments, classesTaught,
  ] = await Promise.all([
    prisma.user.findUnique({
      where: { id },
      select: {
        id: true, email: true, name: true, role: true, package: true, institutionId: true, subscriptionStatus: true, trialEndsAt: true,
        twoFactorEnabled: true, marketingOptOut: true, termsAcceptedAt: true, termsVersion: true, ageConfirmedAt: true, emailVerified: true, createdAt: true,
      },
    }),
    prisma.studentProfile.findUnique({ where: { userId: id } }),
    prisma.subjectSelection.findMany({ where: { studentProfile: { userId: id } }, include: { subject: { select: { name: true } } } }),
    prisma.questionAttempt.findMany({ where: { studentId: id }, take: cap, orderBy: { createdAt: "desc" } }),
    prisma.practiceTest.findMany({ where: { studentId: id }, take: cap }),
    prisma.mockExam.findMany({ where: { studentId: id }, take: cap }),
    prisma.performanceProfile.findUnique({ where: { studentId: id } }),
    prisma.diagnosticReport.findMany({ where: { studentId: id }, take: cap }),
    prisma.flashcardProgress.findMany({ where: { userId: id }, take: cap }),
    prisma.chatMessage.findMany({ where: { studentId: id }, take: cap, orderBy: { createdAt: "asc" } }),
    prisma.activityEvent.findMany({ where: { userId: id }, take: cap, orderBy: { createdAt: "desc" } }),
    prisma.notification.findMany({ where: { userId: id }, take: cap, orderBy: { createdAt: "desc" } }),
    prisma.assignmentSubmission.findMany({ where: { studentId: id }, take: cap }),
    prisma.attendance.findMany({ where: { studentId: id }, take: cap }),
    prisma.courseWorkSubmission.findMany({ where: { studentId: id }, take: cap }),
    prisma.consultancyRequest.findMany({ where: { studentId: id }, take: cap }),
    prisma.personalProject.findUnique({ where: { studentId: id } }),
    prisma.userSubscription.findUnique({ where: { userId: id } }),
    prisma.userDevice.findMany({ where: { userId: id }, select: { label: true, ip: true, createdAt: true, lastSeenAt: true, revokedAt: true } }),
    prisma.classEnrollment.findMany({ where: { studentId: id }, include: { classroom: { select: { name: true } } } }),
    prisma.classroom.findMany({ where: { teacherId: id }, select: { id: true, name: true, yearGroup: true, createdAt: true, archived: true } }),
  ]);

  const body = {
    exportedAt: new Date().toISOString(),
    note: "Uploaded files are not inlined; their links are in the fileUrl fields and stay available while you are signed in.",
    account: user,
    studentProfile, subjectSelections, performance, personalProject,
    attempts, practiceTests, mockExams, diagnostics, flashcardProgress,
    aiTutorMessages: chat,
    activity, notifications,
    classroom: { enrollments, classesTaught, submissions, attendance },
    coursework, consultancyRequests: consultancy,
    subscription, devices,
  };

  return new Response(JSON.stringify(body, null, 2), {
    headers: {
      "Content-Type": "application/json; charset=utf-8",
      "Content-Disposition": `attachment; filename="atlas-my-data-${new Date().toISOString().slice(0, 10)}.json"`,
      "Cache-Control": "no-store",
    },
  });
});
