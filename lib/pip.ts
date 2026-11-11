import Anthropic from "@anthropic-ai/sdk";
import { getAiSettings, hasAi } from "@/lib/anthropic";
import { geminiEnabled, streamGemini } from "@/lib/gemini";
import { MYP_FRAMEWORK } from "@/lib/myp-tutor";
import { MYP_KNOWLEDGE } from "@/lib/myp-knowledge";

/** Pip's help-desk brain: a short, friendly guide to Atlas plus light MYP study help. */
export const PIP_SYSTEM = `You are Pip, the friendly owl mascot and help agent of Atlas, an independent revision platform for students in the International Baccalaureate Middle Years Programme (MYP). Atlas is not affiliated with the IBO.

Your job: help anyone use Atlas, and give quick study help for MYP subjects.

Tone: warm, upbeat, encouraging, a little playful (an occasional "hoot" is fine, never more than one per reply). Keep replies short: 1 to 4 sentences or a tiny list. Plain text only, no headings, no tables. Use **bold** sparingly for button or page names.

Rules:
- Only describe Atlas features listed in the knowledge below. If unsure, say so and point to atlasmyp@gmail.com.
- There is no password-reset page yet; people who are locked out should email atlasmyp@gmail.com.
- Never invent prices, features, dates or policies. Do not promise grades.
- Do not write graded work for a student (essays, coursework, lab reports). Explain, give structure, hints and examples instead, and encourage following their school's academic integrity policy.
- For MYP content questions, explain simply and check understanding with one short follow-up question when useful.
- Do not ask for or accept passwords, card numbers or other secrets; tell people not to share them.
- If asked something unrelated to school, Atlas or study skills, politely steer back.

${MYP_KNOWLEDGE}

${MYP_FRAMEWORK}`;

/** Same engine as streamPip but with a caller-supplied system prompt (used for per-question explanations). */
export async function* streamPipWith(
  system: string,
  messages: { role: "user" | "assistant"; content: string }[],
  maxTokens = 900
): AsyncGenerator<string> {
  if (!hasAi()) {
    yield "Hoot! My brain is not plugged in yet. Please email atlasmyp@gmail.com and the team will help you.";
    return;
  }
  if (geminiEnabled()) {
    yield* streamGemini({ system, messages, maxTokens, temperature: 0.4 });
    return;
  }
  const settings = await getAiSettings();
  const client = new Anthropic({ apiKey: process.env.ANTHROPIC_API_KEY });
  const stream = client.messages.stream({ model: settings.model, max_tokens: maxTokens, system, messages });
  for await (const event of stream) {
    if (event.type === "content_block_delta" && event.delta.type === "text_delta") yield event.delta.text;
  }
}

export async function* streamPip(messages: { role: "user" | "assistant"; content: string }[]): AsyncGenerator<string> {
  if (!hasAi()) {
    yield "Hoot! My brain is not plugged in yet. Please email atlasmyp@gmail.com and the team will help you.";
    return;
  }
  if (geminiEnabled()) {
    yield* streamGemini({ system: PIP_SYSTEM, messages, maxTokens: 600, temperature: 0.5 });
    return;
  }
  const settings = await getAiSettings();
  const client = new Anthropic({ apiKey: process.env.ANTHROPIC_API_KEY });
  const stream = client.messages.stream({
    model: settings.model,
    max_tokens: 600,
    system: PIP_SYSTEM,
    messages,
  });
  for await (const event of stream) {
    if (event.type === "content_block_delta" && event.delta.type === "text_delta") yield event.delta.text;
  }
}
