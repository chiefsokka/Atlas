import type { Prisma } from "@prisma/client";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { requirePro } from "@/lib/entitlement";
import { handler } from "@/lib/validation";
import { enforceRateLimit } from "@/lib/rate-limit";
import { completeJson, hasAi } from "@/lib/anthropic";
import { aiErrorMessage } from "@/lib/gemini";
import { GLOBAL_CONTEXTS, PIP_QUESTIONS, type PPIdea } from "@/lib/personal-project";

export const runtime = "nodejs";
export const maxDuration = 60;
export const dynamic = "force-dynamic";

/**
 * Pip turns the student's answers about their life and interests into a handful of personal project ideas,
 * each one already shaped like the planner (problem, product, goals, global context, ATL skills).
 */
export const POST = handler(async (req: Request) => {
  const session = await requireRole(["STUDENT"]);
  await requirePro(session.user, null, "Pip's idea generator");
  await enforceRateLimit(`ppideas:${session.user.id}`, 6, 60_000);
  if (!hasAi()) return Response.json({ error: "Pip's idea generator is not available right now." }, { status: 503 });

  const body = (await req.json().catch(() => null)) as { answers?: Record<string, string | string[]> } | null;
  const raw = body?.answers ?? {};
  const answers = PIP_QUESTIONS.map((q) => {
    const a = raw[q.id];
    const text = Array.isArray(a) ? a.join(", ") : String(a ?? "");
    return { id: q.id, q: q.q, a: text.trim().slice(0, 600) };
  });
  if (answers.filter((a) => a.a).length < 3) return Response.json({ error: "Answer at least three of Pip's questions so the ideas can be about you." }, { status: 400 });

  const profile = await prisma.studentProfile.findUnique({
    where: { userId: session.user.id },
    include: { selectedSubjects: { include: { subject: { select: { name: true } } } } },
  });
  const subjects = (profile?.selectedSubjects ?? []).map((s) => s.subject.name).join(", ");

  const system = `You are Pip, a friendly owl who helps IB MYP students (ages 14 to 16) find a Personal Project idea. The Personal Project is a student-led year-long project with a learning goal, a product or outcome, a global context and ATL skills. Ideas must be realistic for one student in about 6 months, safe, ethical, and based on THEIR answers, not generic. Write in plain, warm English a 15-year-old understands. No emoji.

Return JSON only: {"ideas":[ ... exactly 4 objects ... ]}. Each idea object has: "title" (short), "pitch" (one sentence), "problem" (the problem or need it tackles, 1-2 sentences), "product" (what they will make, 1 sentence), "learningGoal" (what the student wants to learn, 1-2 sentences, starts with "I want to"), "productGoal" (what the product should achieve, 1-2 sentences), "audience" (who it is for), "globalContext" (one of exactly: ${GLOBAL_CONTEXTS.map((g) => g.name).join(" | ")}), "whyContext" (2 sentences on why that context fits), "atlSkills" (2 to 4 strings from: Thinking: Critical thinking, Thinking: Creative thinking, Research: Information literacy, Research: Media literacy, Communication: Communication, Communication: Collaboration, Self-management: Organisation, Self-management: Affective skills, Self-management: Reflection, Social: Empathy and ethics), "firstSteps" (exactly 3 short concrete first steps), "whyYou" (one sentence linking it to something they said). Make the 4 ideas clearly different from each other (different products and different global contexts where possible).`;
  const user = `The student takes: ${subjects || "unknown subjects"}.\n\nTheir answers to Pip's questions:\n${answers.filter((a) => a.a).map((a) => `Q: ${a.q}\nA: ${a.a}`).join("\n\n")}`;

  let out: { ideas?: PPIdea[] };
  try {
    out = await completeJson<{ ideas?: PPIdea[] }>({ system, user, maxTokens: 3500 });
  } catch (err) {
    console.error("[pp-ideas]", err);
    return Response.json({ error: aiErrorMessage(err) }, { status: 503 });
  }
  const known = new Set<string>(GLOBAL_CONTEXTS.map((g) => g.name));
  const s = (v: unknown, n = 600) => String(v ?? "").trim().slice(0, n);
  const ideas: PPIdea[] = (out?.ideas ?? [])
    .map((i) => ({
      title: s(i.title, 120), pitch: s(i.pitch), problem: s(i.problem), product: s(i.product), learningGoal: s(i.learningGoal), productGoal: s(i.productGoal),
      audience: s(i.audience, 200), globalContext: known.has(s(i.globalContext)) ? s(i.globalContext) : GLOBAL_CONTEXTS[0].name, whyContext: s(i.whyContext),
      atlSkills: (Array.isArray(i.atlSkills) ? i.atlSkills : []).map((x) => s(x, 60)).filter(Boolean).slice(0, 4),
      firstSteps: (Array.isArray(i.firstSteps) ? i.firstSteps : []).map((x) => s(x, 200)).filter(Boolean).slice(0, 3), whyYou: s(i.whyYou),
    }))
    .filter((i) => i.title && i.product)
    .slice(0, 4);
  if (ideas.length === 0) return Response.json({ error: "Pip could not come up with ideas that time. Please try again." }, { status: 502 });

  await prisma.personalProject.upsert({
    where: { studentId: session.user.id },
    create: { studentId: session.user.id, ideas: ideas as unknown as Prisma.InputJsonValue, answers: answers as unknown as Prisma.InputJsonValue },
    update: { ideas: ideas as unknown as Prisma.InputJsonValue, answers: answers as unknown as Prisma.InputJsonValue },
  });
  return Response.json({ ideas });
});
