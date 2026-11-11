import { prisma } from "@/lib/prisma";
import { aiErrorMessage } from "@/lib/gemini";
import { requireRole } from "@/lib/auth";
import { requirePro } from "@/lib/entitlement";
import { parseBody, chatSchema, handler } from "@/lib/validation";
import { streamTutor, getAiSettings, enforceDailyLimit } from "@/lib/anthropic";
import { studentContextBlock, libraryContext } from "@/lib/myp-tutor";
import { enforceRateLimit } from "@/lib/rate-limit";

export const runtime = "nodejs";
export const maxDuration = 60;

/** GET: chat history. */
export const GET = handler(async () => {
  const session = await requireRole(["STUDENT"]);
  const messages = await prisma.chatMessage.findMany({
    where: { studentId: session.user.id },
    orderBy: { createdAt: "asc" },
    take: 100,
  });
  return Response.json({ messages });
});

/** DELETE: clear the conversation ("New chat"). */
export const DELETE = handler(async () => {
  const session = await requireRole(["STUDENT"]);
  await prisma.chatMessage.deleteMany({ where: { studentId: session.user.id } });
  return Response.json({ ok: true });
});

/** POST: send a message, stream the assistant reply (SSE-style text stream). */
export const POST = handler(async (req: Request) => {
  const session = await requireRole(["STUDENT"]);

  // AI tools are a premium feature.
  await requirePro(session.user, null, "The AI assistant");

  await enforceRateLimit(`chat:${session.user.id}`, 10, 60_000);
  const settings = await getAiSettings();
  await enforceDailyLimit(session.user.id, settings.dailyMessageLimit);

  const { message } = await parseBody(req, chatSchema);

  // Persist user message + build context from history.
  await prisma.chatMessage.create({
    data: { studentId: session.user.id, role: "USER", content: message },
  });
  const history = await prisma.chatMessage.findMany({
    where: { studentId: session.user.id },
    orderBy: { createdAt: "desc" },
    take: 20,
  });
  const profile = await prisma.studentProfile.findUnique({
    where: { userId: session.user.id },
    include: { selectedSubjects: { include: { subject: { select: { id: true, name: true } } } } },
  });

  const subjectList = profile?.selectedSubjects.map((s) => s.subject) ?? [];
  const targets = (profile?.targetGrades ?? {}) as Record<string, number>;
  const context = [
    studentContextBlock({
      mypYear: profile?.mypYear,
      subjects: subjectList.map((s) => s.name),
      targets: subjectList.filter((s) => targets[s.id]).map((s) => ({ subject: s.name, target: targets[s.id] })),
    }),
    await libraryContext(message, subjectList.map((s) => s.id)),
  ].filter(Boolean);

  const stream = streamTutor({
    messages: history
      .reverse()
      .map((m) => ({ role: m.role === "USER" ? ("user" as const) : ("assistant" as const), content: m.content })),
    context,
  });

  const studentId = session.user.id;
  const encoder = new TextEncoder();
  let full = "";

  const readable = new ReadableStream({
    async start(controller) {
      try {
        for await (const text of stream) {
          full += text;
          controller.enqueue(encoder.encode(text));
        }
        // Persist assistant reply once complete.
        await prisma.chatMessage.create({
          data: { studentId, role: "ASSISTANT", content: full },
        });
      } catch (err) {
        console.error("[ai/chat]", err);
        controller.enqueue(encoder.encode(`\n\n[${aiErrorMessage(err)}]`));
      } finally {
        controller.close();
      }
    },
  });

  return new Response(readable, {
    headers: { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-cache" },
  });
});
