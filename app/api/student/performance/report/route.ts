import type { Prisma } from "@prisma/client";
import { aiErrorMessage } from "@/lib/gemini";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { requirePro } from "@/lib/entitlement";
import { handler } from "@/lib/validation";
import { enforceRateLimit } from "@/lib/rate-limit";
import { completeJson, hasAi } from "@/lib/anthropic";
import { updatePerformance, weakPoints, ratio, type Factors } from "@/lib/performance";
import { criteriaNames } from "@/lib/criteria";
import { levelForScore, nextLevel } from "@/lib/levels";

export const runtime = "nodejs";
export const maxDuration = 60;
export const dynamic = "force-dynamic";

interface PipReport {
  levelSummary: string;
  adviceLine: string;
  strengths: { area: string; evidence: string }[];
  weaknesses: { area: string; evidence: string; fix: string }[];
  criteria: { subject: string; criterion: string; name: string; status: string; tip: string }[];
  advice: string;
  nextSteps: string[];
}
interface PipPlan {
  weeks: { weekNumber: number; focus: string; days: { day: string; tasks: { subject: string; task: string; minutes: number }[] }[]; goals: string[] }[];
  topicPriorities: { subject: string; topics: string[] }[];
  advice: string;
}

const pct = (n: number | null) => (n === null ? "n/a" : `${Math.round(n * 100)}%`);

/**
 * Pip reads the student's performance database and writes (1) a diagnostic report and (2) a study plan
 * aimed at the weakest criteria and topics. Both are stored on the PerformanceProfile.
 */
export const POST = handler(async () => {
  const session = await requireRole(["STUDENT"]);
  await requirePro(session.user, null, "Pip's progress report");
  const userId = session.user.id;
  await enforceRateLimit(`perfreport:${userId}`, 4, 60_000);
  if (!hasAi()) return Response.json({ error: "Pip's analysis is not available right now." }, { status: 503 });

  const { row } = await updatePerformance(userId);
  if (row.attempts < 3) {
    return Response.json({ error: "Answer a few more questions first (at least 3), then Pip can build your report." }, { status: 400 });
  }
  const factors = row.factors as unknown as Factors;
  const level = levelForScore(row.ascentScore);
  const nxt = nextLevel(level.index);
  const weak = weakPoints(factors, { limit: 10 });

  const [profile, recent, tests] = await Promise.all([
    prisma.studentProfile.findUnique({ where: { userId }, include: { selectedSubjects: { include: { subject: true } } } }),
    prisma.questionAttempt.findMany({
      where: { studentId: userId, feedback: { not: undefined } },
      orderBy: { createdAt: "desc" },
      take: 12,
      select: { marksAwarded: true, feedback: true, question: { select: { maxMarks: true, title: true, unit: { select: { title: true, subject: { select: { name: true } } } } } } },
    }),
    prisma.practiceTest.findMany({ where: { studentId: userId, status: "SUBMITTED" }, orderBy: { submittedAt: "desc" }, take: 3, select: { title: true, score: true, totalMarks: true } }),
  ]);

  const lines: string[] = [];
  for (const s of Object.values(factors.subjects)) {
    const names = criteriaNames(s.name);
    lines.push(`${s.name}: ${pct(ratio(s))} of marks over ${s.attempts} questions`);
    for (const [k, b] of Object.entries(s.criteria)) lines.push(`  Criterion ${k} (${names[k] ?? ""}): ${pct(ratio(b))} over ${b.attempts} questions`);
    const units = Object.values(s.units).sort((a, b) => (ratio(a) ?? 1) - (ratio(b) ?? 1)).slice(0, 4);
    for (const u of units) lines.push(`  Topic "${u.title}": ${pct(ratio(u))} over ${u.attempts} questions`);
    const d = ["EASY", "MEDIUM", "HARD"].map((k) => `${k.toLowerCase()} ${pct(ratio(s.difficulty[k]))}`).join(", ");
    lines.push(`  By difficulty: ${d}`);
  }
  const feedbackLines = recent
    .map((a) => {
      const f = a.feedback as { improvements?: string[] } | null;
      const imp = f?.improvements?.[0];
      return imp ? `- ${a.question.unit.subject.name} / ${a.question.unit.title} (${a.marksAwarded}/${a.question.maxMarks}): ${imp}` : null;
    })
    .filter(Boolean)
    .join("\n");

  const system = `You are Pip, the friendly owl study coach inside Atlas (an MYP revision platform). You are given a student's performance database. Write a warm, honest diagnostic report and a study plan that targets their weakest MYP criteria and topics first.

Rules:
- Only use the data provided. Never invent scores or topics. If evidence is thin (few questions), say so kindly.
- Name criteria by letter and name (for example "Criterion C: Communicating") and say what a student can do to move up.
- The study plan must prioritise the weakest criteria/topics (about 70% of tasks) and keep one lighter revision task on strengths. Use realistic sessions of 15 to 45 minutes. 7 days per week, 2 weeks, with a rest day.
- Task text is an instruction a student can do inside Atlas (for example "Do 5 Medium questions on Forces and motion, then check each with Pip").
- Tone: encouraging, specific, never harsh. No promises about final grades.

Return ONLY JSON:
{"report":{"levelSummary":"2-3 sentences about their level and what it means","adviceLine":"ONE short motivating line (max 20 words) for the home page, naming the single most useful next focus","strengths":[{"area":"","evidence":""}],"weaknesses":[{"area":"","evidence":"","fix":""}],"criteria":[{"subject":"","criterion":"A","name":"","status":"strong|developing|needs work","tip":""}],"advice":"one short paragraph","nextSteps":["3 to 5 concrete steps"]},
"plan":{"weeks":[{"weekNumber":1,"focus":"","days":[{"day":"Monday","tasks":[{"subject":"","task":"","minutes":25}]}],"goals":["",""]}],"topicPriorities":[{"subject":"","topics":[""]}],"advice":""}}`;

  const user = `STUDENT
MYP year: ${profile?.mypYear ?? "unknown"}; subjects: ${(profile?.selectedSubjects ?? []).map((s) => s.subject.name).join(", ") || "not set"}
Level: ${level.name} (ascent score ${row.ascentScore}/100). Next level: ${nxt ? `${nxt.name} at ${nxt.min}` : "none (top level)"}
Questions answered: ${row.attempts}; marks ${row.marksAwarded}/${row.marksPossible}; practice tests taken: ${row.practiceTests}
${tests.length ? "Recent practice tests: " + tests.map((t) => `${t.title} ${t.score}/${t.totalMarks}`).join("; ") : ""}

PERFORMANCE BREAKDOWN
${lines.join("\n")}

WEAKEST POINTS (lowest first)
${weak.map((w) => `${w.subject} - ${w.kind === "criterion" ? w.label : "topic " + w.label}: ${pct(w.ratio)} over ${w.attempts} questions`).join("\n") || "none identified yet"}

RECENT FEEDBACK ON THEIR ANSWERS
${feedbackLines || "none"}`;

  let out: { report: PipReport; plan: PipPlan };
  try {
    out = await completeJson<{ report: PipReport; plan: PipPlan }>({ system, user, maxTokens: 6000 });
  } catch (err) {
    console.error("[performance-report]", err);
    return Response.json({ error: aiErrorMessage(err) }, { status: 503 });
  }
  if (!out?.report || !out?.plan) return Response.json({ error: "Pip's report came back incomplete. Please try again." }, { status: 502 });

  await prisma.performanceProfile.update({
    where: { studentId: userId },
    data: {
      report: out.report as unknown as Prisma.InputJsonValue,
      reportAt: new Date(),
      studyPlan: out.plan as unknown as Prisma.InputJsonValue,
    },
  });
  // The existing study-plan page and the dashboard's "today" list read StudentProfile.studyPlan.
  if (profile) {
    await prisma.studentProfile.update({ where: { userId }, data: { studyPlan: out.plan as unknown as Prisma.InputJsonValue } });
  }
  return Response.json({ report: out.report, plan: out.plan, reportAt: new Date().toISOString() });
});
