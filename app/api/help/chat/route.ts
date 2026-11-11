import { z } from "zod";
import { aiErrorMessage } from "@/lib/gemini";
import { handler } from "@/lib/validation";
import { enforceRateLimit } from "@/lib/rate-limit";
import { streamPip } from "@/lib/pip";

export const runtime = "nodejs";
export const maxDuration = 30;

const bodySchema = z.object({
  messages: z
    .array(z.object({ role: z.enum(["user", "assistant"]), content: z.string().min(1).max(2000) }))
    .min(1)
    .max(30),
});

/** Pip help agent. Open to everyone (signed in or not), stateless and rate limited by IP. */
export const POST = handler(async (req: Request) => {
  const ip = req.headers.get("x-forwarded-for")?.split(",")[0]?.trim() || "anon";
  await enforceRateLimit(`pip:${ip}`, 12, 60_000);

  const parsed = bodySchema.safeParse(await req.json().catch(() => null));
  if (!parsed.success) return Response.json({ error: "Invalid message." }, { status: 400 });

  // Keep the last 12 turns and make sure the conversation starts with a user message.
  let msgs = parsed.data.messages.slice(-12);
  while (msgs.length && msgs[0].role !== "user") msgs = msgs.slice(1);
  if (!msgs.length) return Response.json({ error: "Invalid message." }, { status: 400 });

  const stream = streamPip(msgs);
  const encoder = new TextEncoder();
  const readable = new ReadableStream({
    async start(controller) {
      try {
        for await (const text of stream) controller.enqueue(encoder.encode(text));
      } catch (err) {
        console.error("[help/chat]", err);
        controller.enqueue(encoder.encode(aiErrorMessage(err)));
      } finally {
        controller.close();
      }
    },
  });
  return new Response(readable, {
    headers: { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-cache" },
  });
});
