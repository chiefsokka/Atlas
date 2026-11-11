import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { parseBody, handler } from "@/lib/validation";
import { trackEvent, touchStreak } from "@/lib/activity";

/** GET: cards due for review in this deck (SM-2 spaced repetition). */
export const GET = handler(async (_req: Request, { params }: { params: { deckId: string } }) => {
  const session = await requireRole(["STUDENT"]);
  const deck = await prisma.flashcardDeck.findUnique({
    where: { id: params.deckId },
    include: { cards: { orderBy: { order: "asc" } } },
  });
  if (!deck) return Response.json({ error: "Not found" }, { status: 404 });

  const progress = await prisma.flashcardProgress.findMany({
    where: { userId: session.user.id, flashcardId: { in: deck.cards.map((c) => c.id) } },
  });
  const progressMap = new Map(progress.map((p) => [p.flashcardId, p]));
  const now = new Date();

  const due = deck.cards.filter((c) => {
    const p = progressMap.get(c.id);
    return !p || p.dueAt <= now;
  });
  const mastered = progress.filter((p) => p.repetitions >= 3).length;

  return Response.json({
    deck: { id: deck.id, title: deck.title },
    cards: due,
    stats: { total: deck.cards.length, due: due.length, masteryPercent: deck.cards.length ? Math.round((mastered / deck.cards.length) * 100) : 0 },
  });
});

const reviewSchema = z.object({
  flashcardId: z.string(),
  // quality: 0 = "still learning", 1 = "know it" (simplified SM-2 inputs)
  known: z.boolean(),
});

/** POST: record a review result and reschedule via SM-2. */
export const POST = handler(async (req: Request, { params }: { params: { deckId: string } }) => {
  const session = await requireRole(["STUDENT"]);
  const { flashcardId, known } = await parseBody(req, reviewSchema);

  const card = await prisma.flashcard.findFirst({ where: { id: flashcardId, deckId: params.deckId } });
  if (!card) return Response.json({ error: "Card not found in deck" }, { status: 404 });

  const existing = await prisma.flashcardProgress.findUnique({
    where: { userId_flashcardId: { userId: session.user.id, flashcardId } },
  });

  // SM-2 (simplified): known → grow interval by ease factor; unknown → reset.
  let easeFactor = existing?.easeFactor ?? 2.5;
  let repetitions = existing?.repetitions ?? 0;
  let intervalDays: number;

  if (known) {
    repetitions += 1;
    intervalDays = repetitions === 1 ? 1 : repetitions === 2 ? 3 : Math.round((existing?.intervalDays ?? 1) * easeFactor);
    easeFactor = Math.max(1.3, easeFactor + 0.1);
  } else {
    repetitions = 0;
    intervalDays = 0; // due again this session
    easeFactor = Math.max(1.3, easeFactor - 0.2);
  }

  const dueAt = new Date(Date.now() + intervalDays * 86_400_000);
  await prisma.flashcardProgress.upsert({
    where: { userId_flashcardId: { userId: session.user.id, flashcardId } },
    update: { easeFactor, repetitions, intervalDays, dueAt },
    create: { userId: session.user.id, flashcardId, easeFactor, repetitions, intervalDays, dueAt },
  });

  void trackEvent(session.user.id, "flashcard_reviewed", { deckId: params.deckId, known });
  void touchStreak(session.user.id);
  return Response.json({ ok: true, nextDue: dueAt });
});
