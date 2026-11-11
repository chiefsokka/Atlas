import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { handler } from "@/lib/validation";

export const GET = handler(async (req: Request) => {
  const session = await requireAuth();
  const url = new URL(req.url);
  const subjectId = url.searchParams.get("subjectId");
  if (!subjectId) return Response.json({ error: "subjectId required" }, { status: 400 });

  const decks = await prisma.flashcardDeck.findMany({
    where: { subjectId },
    include: { _count: { select: { cards: true } }, unit: { select: { title: true } } },
  });

  return Response.json({ decks: decks.map((d) => ({ ...d, locked: false })) });
});
