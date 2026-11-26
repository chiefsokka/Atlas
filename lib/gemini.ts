/**
 * Google Gemini over REST (no SDK). The key is read from the environment only:
 *   GEMINI_API_KEY   required to enable Gemini
 *   GEMINI_MODEL_NAME optional, default "gemini-3-flash-preview"
 */

export function geminiEnabled(): boolean {
  return !!process.env.GEMINI_API_KEY;
}

/** Thrown for any Gemini failure. `kind` lets callers show a useful message. */
export class GeminiError extends Error {
  kind: "quota" | "busy" | "auth" | "other";
  status: number;
  constructor(status: number, detail: string) {
    super(`Gemini returned ${status}: ${detail}`);
    this.status = status;
    this.kind = status === 429 ? "quota" : status === 503 || status === 500 ? "busy" : status === 401 || status === 403 ? "auth" : "other";
  }
}

/** Plain-English reason for the student (never includes the key). */
export function aiErrorMessage(err: unknown): string {
  if (err instanceof GeminiError) {
    if (err.kind === "quota") return "Pip has used up the AI allowance for now. Please try again later.";
    if (err.kind === "busy") return "The AI service is busy right now. Please try again in a moment.";
    if (err.kind === "auth") return "The AI key is not accepted. The site owner needs to check it.";
  }
  return "Pip could not answer just now. Please try again.";
}

/** Models to try in order. A 429/503/404 on one moves on to the next (each model has its own quota). */
export function modelChain(): string[] {
  const first = (process.env.GEMINI_MODEL_NAME || "").trim() || "gemini-3-flash-preview";
  const extra = (process.env.GEMINI_FALLBACK_MODELS || "gemini-flash-lite-latest,gemini-flash-latest,gemini-3.8-flash")
    .split(",").map((m) => m.trim()).filter(Boolean);
  return [...new Set([first, ...extra])];
}

/** POST to the first model that accepts the request. */
async function callGemini(method: "generateContent" | "streamGenerateContent", body: unknown): Promise<Response> {
  const key = (process.env.GEMINI_API_KEY ?? "").trim();
  // Keys restricted to "websites" only accept requests that name the site, so server calls send it too.
  const site = (process.env.NEXTAUTH_URL || process.env.NEXT_PUBLIC_APP_URL || "https://atlas-myp.vercel.app").replace(/\/$/, "");
  const headers: Record<string, string> = { "Content-Type": "application/json", Referer: `${site}/`, Origin: site, "x-goog-api-key": key };
  const qs = method === "streamGenerateContent" ? "?alt=sse" : "";
  let lastStatus = 500;
  let lastDetail = "";
  const started = Date.now();
  for (const m of modelChain()) {
    // Total budget: after 20s of trying models, stop (each try is capped at 7s, so one request can never pile up a minute of waiting)
    if (Date.now() - started > 20_000) { lastDetail = lastDetail || "budget"; break; }
    // A model that does not answer within 7s is skipped (the connection stays open for streaming once headers arrive)
    const ctl = new AbortController();
    const timer = setTimeout(() => ctl.abort(), 7000);
    let res: Response;
    try {
      res = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${m}:${method}${qs}`, { method: "POST", headers, body: JSON.stringify(body), signal: ctl.signal });
    } catch (e) {
      clearTimeout(timer);
      console.error("[gemini]", m, "no answer", String(e).slice(0, 80));
      lastStatus = 503;
      lastDetail = "timeout";
      continue;
    }
    clearTimeout(timer);
    if (res.ok) return res;
    // Some models reject thinkingConfig (HTTP 400): retry this model once without it
    if (res.status === 400 && JSON.stringify(body).includes("thinkingConfig")) {
      const b2 = JSON.parse(JSON.stringify(body));
      delete b2?.generationConfig?.thinkingConfig;
      const ctl2 = new AbortController();
      const t2 = setTimeout(() => ctl2.abort(), 7000);
      try {
        const r2 = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${m}:${method}${qs}`, { method: "POST", headers, body: JSON.stringify(b2), signal: ctl2.signal });
        clearTimeout(t2);
        if (r2.ok) return r2;
        res = r2;
      } catch {
        clearTimeout(t2);
      }
    }
    lastStatus = res.status;
    lastDetail = (await res.text().catch(() => "")).replace(/\s+/g, " ").slice(0, 300);
    console.error("[gemini]", m, res.status, lastDetail);
    if (![429, 503, 500, 404].includes(res.status)) break; // bad request / bad key: another model will not help
  }
  throw new GeminiError(lastStatus, lastDetail);
}

type Msg = { role: "user" | "assistant"; content: string };

function toContents(messages: Msg[]) {
  return messages.map((m) => ({ role: m.role === "assistant" ? "model" : "user", parts: [{ text: m.content }] }));
}

/** Streams plain text chunks. */
export async function* streamGemini(opts: {
  system: string;
  messages: Msg[];
  maxTokens?: number;
  temperature?: number;
}): AsyncGenerator<string> {
  const res = await callGemini("streamGenerateContent", {
    systemInstruction: { parts: [{ text: opts.system }] },
    contents: toContents(opts.messages),
    generationConfig: {
      maxOutputTokens: opts.maxTokens ?? 1536,
      temperature: opts.temperature ?? 0.4,
      thinkingConfig: { thinkingBudget: 0 },
    },
  });
  if (!res.body) throw new GeminiError(502, "empty stream");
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
      try {
        const parts = JSON.parse(t.slice(5).trim())?.candidates?.[0]?.content?.parts as { text?: string }[] | undefined;
        const text = parts?.map((p) => p.text ?? "").join("");
        if (text) yield text;
      } catch {
        /* partial frame */
      }
    }
  }
}

/** One-shot JSON answer, optionally with PDFs (base64) attached. */
export async function geminiJson<T>(opts: {
  system: string;
  user: string;
  maxTokens?: number;
  pdfs?: string[];
  images?: { mimeType: string; data: string }[];
}): Promise<T> {
  const parts: unknown[] = [
    ...(opts.pdfs ?? []).map((data) => ({ inlineData: { mimeType: "application/pdf", data } })),
    ...(opts.images ?? []).map((im) => ({ inlineData: { mimeType: im.mimeType, data: im.data } })),
    { text: opts.user },
  ];
  const res = await callGemini("generateContent", {
    systemInstruction: { parts: [{ text: opts.system }] },
    contents: [{ role: "user", parts }],
    generationConfig: {
      maxOutputTokens: opts.maxTokens ?? 8192,
      temperature: 0.3,
      responseMimeType: "application/json",
      thinkingConfig: { thinkingBudget: 0 },
    },
  });
  const data = await res.json();
  const text = ((data?.candidates?.[0]?.content?.parts ?? []) as { text?: string }[]).map((p) => p.text ?? "").join("");
  const cleaned = text.replace(/^```(?:json)?\s*/i, "").replace(/```\s*$/, "").trim();
  if (!cleaned) throw new Error("Gemini returned an empty answer");
  try {
    return JSON.parse(cleaned) as T;
  } catch {
    const repaired = repairJson(cleaned);
    if (repaired !== null) return repaired as T;
    throw new Error("Gemini returned JSON that could not be read");
  }
}

/** Best-effort repair of JSON cut off mid-way (token limit): closes open strings, arrays and objects. */
function repairJson(src: string): unknown | null {
  // take from first { or [
  const start = src.search(/[{[]/);
  if (start < 0) return null;
  let s = src.slice(start);
  for (let cut = 0; cut < 40; cut++) {
    const stack: string[] = [];
    let inStr = false, esc = false;
    for (const ch of s) {
      if (inStr) {
        if (esc) esc = false;
        else if (ch === "\\") esc = true;
        else if (ch === '"') inStr = false;
        continue;
      }
      if (ch === '"') inStr = true;
      else if (ch === "{") stack.push("}");
      else if (ch === "[") stack.push("]");
      else if (ch === "}" || ch === "]") stack.pop();
    }
    let t = s;
    if (inStr) t += '"';
    t = t.replace(/[,:\s]+$/, "");
    t = t.replace(/,\s*"[^"]*"\s*$/, ""); // dangling key
    try {
      return JSON.parse(t + stack.reverse().join(""));
    } catch {
      // drop the last chunk back to the previous comma and retry
      const i = s.lastIndexOf(",");
      if (i <= 0) return null;
      s = s.slice(0, i);
    }
  }
  return null;
}
