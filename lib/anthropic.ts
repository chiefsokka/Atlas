import Anthropic from "@anthropic-ai/sdk";
import { prisma } from "@/lib/prisma";
import { MYP_TUTOR_SYSTEM } from "@/lib/myp-tutor";
import { MYP_KNOWLEDGE } from "@/lib/myp-knowledge";
import { geminiEnabled, streamGemini, geminiJson } from "@/lib/gemini";

/**
 * Modular AI service layer.
 * All Claude calls go through this module so the admin panel can control
 * model selection, usage limits, and prompt overrides at runtime
 * (PlatformSetting key "ai").
 */

const anthropic = new Anthropic({ apiKey: process.env.ANTHROPIC_API_KEY ?? "" });

/** True when any AI back end is configured (Gemini first, then Claude). */
export function hasAi(): boolean {
  return geminiEnabled() || !!process.env.ANTHROPIC_API_KEY || !!process.env.TUTOR_API_URL;
}

export interface AiSettings {
  model: string;
  dailyMessageLimit: number;
  courseworkCheckLimit: number;
  systemPromptOverride: string | null;
}

const DEFAULTS: AiSettings = {
  model: process.env.ANTHROPIC_MODEL ?? "claude-sonnet-4-6",
  dailyMessageLimit: 50,
  courseworkCheckLimit: 5,
  systemPromptOverride: null,
};

export async function getAiSettings(): Promise<AiSettings> {
  const setting = await prisma.platformSetting.findUnique({ where: { key: "ai" } });
  if (!setting) return DEFAULTS;
  return { ...DEFAULTS, ...(setting.value as Partial<AiSettings>) };
}

/** Enforce per-student daily AI usage limits. Throws a 429 Response. */
export async function enforceDailyLimit(studentId: string, limit: number) {
  const since = new Date();
  since.setHours(0, 0, 0, 0);
  const count = await prisma.chatMessage.count({
    where: { studentId, role: "USER", createdAt: { gte: since } },
  });
  if (count >= limit) {
    throw Response.json(
      { error: "Daily AI usage limit reached. Try again tomorrow." },
      { status: 429 }
    );
  }
}

/**
 * Streaming chat for the AI tutor. Yields plain text chunks.
 *
 * Two back ends, chosen by environment variables:
 *  - default: Claude (ANTHROPIC_API_KEY), with the MYP tutor prompt from lib/myp-tutor.ts
 *  - custom:  any OpenAI-compatible chat endpoint (TUTOR_API_URL + TUTOR_API_KEY + TUTOR_MODEL),
 *             for example a model you fine-tuned on MYP material and host on Together, Fireworks,
 *             OpenAI, Azure, Bedrock-via-gateway, vLLM or Ollama.
 * The MYP system prompt, the student's context and Atlas library retrieval are sent to both.
 */
export async function* streamTutor(opts: {
  messages: { role: "user" | "assistant"; content: string }[];
  /** extra system blocks: student context, library retrieval */
  context?: string[];
}): AsyncGenerator<string> {
  const settings = await getAiSettings();
  const system = [settings.systemPromptOverride ?? MYP_TUTOR_SYSTEM, ...(opts.context ?? [])]
    .filter(Boolean)
    .join("\n\n");

  if (geminiEnabled()) {
    yield* streamGemini({ system, messages: opts.messages, maxTokens: 1536 });
    return;
  }

  const customUrl = process.env.TUTOR_API_URL;
  if (customUrl) {
    const res = await fetch(customUrl, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        ...(process.env.TUTOR_API_KEY ? { Authorization: `Bearer ${process.env.TUTOR_API_KEY}` } : {}),
      },
      body: JSON.stringify({
        model: process.env.TUTOR_MODEL ?? "atlas-myp-tutor",
        stream: true,
        max_tokens: 1024,
        temperature: 0.4,
        messages: [{ role: "system", content: system }, ...opts.messages],
      }),
    });
    if (!res.ok || !res.body) throw new Error(`Tutor endpoint returned ${res.status}`);
    const reader = res.body.getReader();
    const decoder = new TextDecoder();
    let buf = "";
    for (;;) {
      const { done, value } = await reader.read();
      if (done) break;
      buf += decoder.decode(value, { stream: true });
      const lines = buf.split("\n");
      buf = lines.pop() ?? "";
      for (const line of lines) {
        const t = line.trim();
        if (!t.startsWith("data:")) continue;
        const data = t.slice(5).trim();
        if (data === "[DONE]") return;
        try {
          const delta = JSON.parse(data)?.choices?.[0]?.delta?.content;
          if (delta) yield delta as string;
        } catch {
          /* ignore keep-alive or partial frames */
        }
      }
    }
    return;
  }

  const stream = anthropic.messages.stream({
    model: settings.model,
    max_tokens: 1536,
    system,
    messages: opts.messages,
  });
  for await (const event of stream) {
    if (event.type === "content_block_delta" && event.delta.type === "text_delta") yield event.delta.text;
  }
}

/** Non-streaming structured-JSON helper used by coursework / diagnostics / planner. */
export async function completeJson<T>(opts: {
  system: string;
  user: string;
  maxTokens?: number;
  /** base64 PDFs sent to the model as native documents (no text extraction library needed) */
  pdfs?: string[];
}): Promise<T> {
  if (geminiEnabled()) {
    return geminiJson<T>({
      system: opts.system + "\n\n" + MYP_KNOWLEDGE + "\n\nRespond with ONLY valid JSON.",
      user: opts.user,
      maxTokens: opts.maxTokens,
      pdfs: opts.pdfs,
    });
  }
  const settings = await getAiSettings();
  const content = opts.pdfs?.length
    ? ([
        ...opts.pdfs.map((data) => ({
          type: "document" as const,
          source: { type: "base64" as const, media_type: "application/pdf" as const, data },
        })),
        { type: "text" as const, text: opts.user },
      ] as unknown as Anthropic.MessageParam["content"])
    : opts.user;
  const res = await anthropic.messages.create({
    model: settings.model,
    max_tokens: opts.maxTokens ?? 4096,
    system: opts.system + "\n\nRespond with ONLY valid JSON. No markdown fences, no prose.",
    messages: [{ role: "user", content }],
  });
  const text = res.content
    .filter((b): b is Anthropic.TextBlock => b.type === "text")
    .map((b) => b.text)
    .join("");
  // Tolerate accidental code fences.
  const cleaned = text.replace(/^```(?:json)?\s*/i, "").replace(/```\s*$/, "").trim();
  return JSON.parse(cleaned) as T;
}

// ── Prompt builders ──────────────────────────────────────────

export function courseworkPrompt(type: string, extractedText: string) {
  return {
    system: `You are a strict but constructive IB MYP examiner. Evaluate the student's ${type.replaceAll("_", " ").toLowerCase()} submission against the official MYP assessment criteria for that component (criteria A to D, each scored 0 to 8; levels 1-2 limited, 3-4 adequate, 5-6 substantial, 7-8 excellent). For each criterion give: a score with max, concrete strengths, concrete weaknesses, and specific suggested improvements. Output JSON with shape:
{ "criteria": [{ "id": "A", "name": string, "score": number, "maxScore": number, "strengths": string[], "improvements": string[] }], "summary": string, "overallEstimate": string }`,
    user: `Submission type: ${type}\n\nSubmission text:\n${extractedText.slice(0, 50_000)}`,
  };
}

export function diagnosticPrompt(performanceData: unknown) {
  return {
    system: `You are an IB MYP learning analyst. Given a student's recent performance data, identify weak areas and produce a structured diagnostic. Output JSON:
{ "weakAreas": [{ "topic": string, "severity": "low"|"medium"|"high", "evidence": string }], "recommendations": [{ "action": string, "reason": string }], "studyPlanUpdate": { "focusTopics": string[], "weeklyAdjustment": string } }`,
    user: `Performance data:\n${JSON.stringify(performanceData).slice(0, 30_000)}`,
  };
}

export function studyPlanPrompt(input: {
  subjects: { name: string; targetGrade?: number }[];
  mypYear?: number | null;
  examDate?: string | null;
  performanceSummary?: unknown;
}) {
  return {
    system: `You are an IB MYP study planner. Create a realistic weekly study plan. Output JSON:
{ "weeks": [{ "weekNumber": number, "focus": string, "days": [{ "day": "Monday"|...|"Sunday", "tasks": [{ "subject": string, "task": string, "minutes": number }] }], "goals": string[] }], "topicPriorities": [{ "subject": string, "topics": string[] }], "advice": string }
Keep daily load under 120 minutes. Balance subjects by target-grade gap.
Plan exactly 2 weeks, with at most 3 tasks per day. Keep every string short (under 90 characters), "goals" to at most 3 items and "advice" to 2 sentences.`,
    user: JSON.stringify(input),
  };
}
