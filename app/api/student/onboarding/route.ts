import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { parseBody, onboardingSchema, handler } from "@/lib/validation";
import { completeJson, studyPlanPrompt, hasAi } from "@/lib/anthropic";

/**
 * Student onboarding: MYP year + subjects + target grades, then auto-generate
 * an AI study plan. AI failure is non-fatal — onboarding still completes and
 * the plan can be regenerated later.
 */
export const POST = handler(async (req: Request) => {
  const session = await requireRole(["STUDENT"]);
  const data = await parseBody(req, onboardingSchema);

  const profile = await prisma.studentProfile.findUnique({ where: { userId: session.user.id } });
  if (!profile) return Response.json({ error: "Profile not found" }, { status: 404 });

  // Only subjects that really exist are kept (a stale page could send an id an admin has since removed), once each.
  const subjects = await prisma.subject.findMany({ where: { id: { in: Array.from(new Set(data.subjectIds)) } } });
  if (subjects.length === 0) {
    return Response.json({ error: "None of those subjects exist any more. Refresh the page and choose again." }, { status: 400 });
  }
  const validIds = subjects.map((s) => s.id);
  const targetGrades = Object.fromEntries(Object.entries(data.targetGrades).filter(([id]) => validIds.includes(id)));

  await prisma.$transaction([
    prisma.subjectSelection.deleteMany({ where: { studentProfileId: profile.id } }),
    prisma.subjectSelection.createMany({
      data: validIds.map((subjectId) => ({ studentProfileId: profile.id, subjectId })),
      skipDuplicates: true,
    }),
    prisma.studentProfile.update({
      where: { id: profile.id },
      data: {
        mypYear: data.mypYear,
        targetGrades,
        examDate: data.examDate ? new Date(data.examDate) : null,
      },
    }),
  ]);

  // AI study plan (best-effort).
  let studyPlan: unknown = null;
  const PLAN_AT_SIGNUP = false as boolean;
  if (hasAi() && PLAN_AT_SIGNUP) { // the study planner is a Pro feature: free accounts do not get an AI plan at sign-up
    try {
      const prompt = studyPlanPrompt({
        subjects: subjects.map((s) => ({ name: s.name, targetGrade: data.targetGrades[s.id] })),
        mypYear: data.mypYear,
        examDate: data.examDate ?? null,
      });
      studyPlan = await completeJson(prompt);
      await prisma.studentProfile.update({
        where: { id: profile.id },
        data: { studyPlan: studyPlan as object },
      });
    } catch (err) {
      console.error("[onboarding] study plan generation failed:", err);
    }
  }

  return Response.json({ ok: true, studyPlanGenerated: Boolean(studyPlan) });
});
