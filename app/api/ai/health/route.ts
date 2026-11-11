import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";
import { geminiEnabled, modelChain } from "@/lib/gemini";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";
export const maxDuration = 60;

/** Quick check that the AI key works. Returns Google's status and error text (never the key). */
export const GET = handler(async () => {
  await requireRole(["ADMIN"]);
  const out: Record<string, unknown> = {
    gemini: geminiEnabled(),
    keyLength: (process.env.GEMINI_API_KEY ?? "").trim().length,
    model: (process.env.GEMINI_MODEL_NAME || "").trim() || "gemini-3-flash-preview (default)",
    anthropic: !!process.env.ANTHROPIC_API_KEY,
  };
  if (geminiEnabled()) {
    const key = (process.env.GEMINI_API_KEY ?? "").trim();
    const site = (process.env.NEXTAUTH_URL || "https://atlas-myp.vercel.app").replace(/\/$/, "");
    const models = modelChain();
    const tries: unknown[] = [];
    for (const m of [...new Set(models)]) {
      const t0 = Date.now();
      try {
        const res = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${m}:generateContent`, {
          method: "POST",
          headers: { "Content-Type": "application/json", "x-goog-api-key": key, Referer: `${site}/`, Origin: site },
          signal: AbortSignal.timeout(9000), body: JSON.stringify({ contents: [{ role: "user", parts: [{ text: "Say ok" }] }], generationConfig: { maxOutputTokens: 8 } }),
        });
        const body = await res.text();
        tries.push({ model: m, ms: Date.now() - t0, status: res.status, body: body.replace(/\s+/g, " ").slice(0, 160) });
      } catch (e) {
        tries.push({ model: m, ms: Date.now() - t0, error: String(e).slice(0, 200) });
      }
    }
    out.tries = tries;
  }
  return Response.json(out);
});
