import { z } from "zod";
import { aiErrorMessage } from "@/lib/gemini";
import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { canOpenQuestion } from "@/lib/entitlement";
import { handler } from "@/lib/validation";
import { enforceRateLimit } from "@/lib/rate-limit";
import { streamPipWith } from "@/lib/pip";
import { MYP_FRAMEWORK } from "@/lib/myp-tutor";

export const runtime = "nodejs";
export const maxDuration = 45;
export const dynamic = "force-dynamic";

const bodySchema = z.object({
  questionId: z.string().min(1),
  mode: z.enum(["hint", "steps", "full", "ask"]),
  history: z.array(z.object({ role: z.enum(["user", "assistant"]), content: z.string().max(4000) })).max(10).optional(),
  message: z.string().max(1000).optional(),
});

const MODE_BRIEF = {
  hint: "The student wants a NUDGE only. Give one short hint (max 3 sentences) that points to the first idea or formula to use. Do NOT solve it and do NOT reveal the final answer. End with a short question that prompts them to try the first step.",
  steps: "The student is stuck and wants a walkthrough. Guide them step by step in short numbered steps, explaining the reasoning for each. Stop before the final calculation or final answer and ask them to finish it themselves. Do not state the final answer.",
  full: "The student wants the complete worked solution. Give a clear, numbered solution that follows the marking points, showing the working an examiner expects, then state the final answer. Add one short line on the most common mistake. Mention which marking points each step earns (e.g. BP1) where helpful.",
  ask: "Answer the student's follow-up question about this problem. Keep it focused and short. If they ask for the final answer without trying, give a hint first and encourage an attempt.",
} as const;

/** Pip explains one topical question. Mark scheme stays on the server and only steers the explanation. */
export const POST = handler(async (req: Request) => {
  const session = await requireAuth();
  await enforceRateLimit(`pipq:${session.user.id}`, 20, 60_000);

  const parsed = bodySchema.safeParse(await req.json().catch(() => null));
  if (!parsed.success) return Response.json({ error: "Invalid request." }, { status: 400 });
  const { questionId, mode, history = [], message } = parsed.data;

  const q = await prisma.topicalQuestion.findUnique({
    where: { id: questionId },
    include: { unit: { select: { title: true, subject: { select: { name: true } } } } },
  });
  if (!q) return Response.json({ error: "Question not found." }, { status: 404 });

  if (!(await canOpenQuestion(session.user, q.id))) return Response.json({ error: "Premium content.", paywalled: true }, { status: 403 });

  const c = (q.content ?? {}) as { text?: string; options?: string[]; answer?: string; markScheme?: string; explanation?: string };
  const system = `You are Pip, the friendly owl tutor inside Atlas, an MYP revision platform. You are helping a student with ONE practice question.

Tone: warm and encouraging, never condescending. Plain text only (no markdown headings or tables). Use numbered steps where useful and write maths in plain text with unicode symbols (², √, ×, ÷). At most one "hoot" per reply, and only when it feels natural. Never claim to be a teacher or promise grades.

${MODE_BRIEF[mode]}

QUESTION (${q.unit.subject.name} - ${q.unit.title}, ${q.difficulty.toLowerCase()}, ${q.maxMarks} marks):
${c.text ?? q.title}
${Array.isArray(c.options) && c.options.length ? "Options: " + c.options.map((o, i) => `${String.fromCharCode(65 + i)}. ${o}`).join(" | ") : ""}

CONFIDENTIAL REFERENCE (use to be accurate; do not paste it verbatim and do not reveal the final answer unless the mode allows it):
Answer: ${c.answer ?? "n/a"}
Mark scheme:
${c.markScheme ?? "n/a"}
${c.explanation ? "Notes: " + c.explanation : ""}

${MYP_FRAMEWORK}`;

  const msgs: { role: "user" | "assistant"; content: string }[] = [...history];
  const prompt =
    mode === "ask"
      ? message?.trim() || "Can you explain this question to me?"
      : mode === "hint"
        ? "Give me a hint for this question."
        : mode === "steps"
          ? "Walk me through this question step by step."
          : "Show me the full worked solution.";
  msgs.push({ role: "user", content: prompt });
  while (msgs.length && msgs[0].role !== "user") msgs.shift();

  const stream = streamPipWith(system, msgs, mode === "full" ? 1200 : 700);
  const encoder = new TextEncoder();
  const readable = new ReadableStream({
    async start(controller) {
      try {
        for await (const text of stream) controller.enqueue(encoder.encode(text));
      } catch (err) {
        console.error("[pip-explain]", err);
        controller.enqueue(encoder.encode(aiErrorMessage(err)));
      } finally {
        controller.close();
      }
    },
  });
  return new Response(readable, { headers: { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-cache" } });
});
