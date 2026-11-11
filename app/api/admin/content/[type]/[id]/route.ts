import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";

const DELEGATES: Record<string, { update: Function; delete: Function }> = {
  subjects: prisma.subject,
  videos: prisma.video,
  units: prisma.unit,
  chapters: prisma.chapter,
  lessons: prisma.lesson,
  questions: prisma.topicalQuestion,
  "past-papers": prisma.pastPaper,
  decks: prisma.flashcardDeck,
  cards: prisma.flashcard,
  books: prisma.book,
};

// Fields admins may PATCH per type (includes the paywall toggle everywhere it exists).
const PATCHABLE: Record<string, string[]> = {
  subjects: ["name", "group", "color", "icon", "order"],
  videos: ["title", "description", "url", "kind", "unitId", "durationSec", "isPremium", "order"],
  units: ["title", "order"],
  chapters: ["title", "order"],
  lessons: ["title", "description", "videoUrl", "isPremium", "order"],
  questions: ["title", "difficulty", "qType", "isPremium", "content", "markSchemeUrl", "videoSolutionUrl", "maxMarks"],
  "past-papers": ["year", "session", "title", "pdfUrl", "markSchemeUrl", "isPremium"],
  decks: ["title", "isPremium", "unitId"],
  cards: ["front", "back", "order"],
  books: ["title", "author", "pdfUrl", "coverUrl", "isPremium"],
};

export const PATCH = handler(
  async (req: Request, { params }: { params: { type: string; id: string } }) => {
    await requireRole(["ADMIN"]);
    const d = DELEGATES[params.type];
    if (!d) return Response.json({ error: "Unknown content type" }, { status: 404 });

    const body = (await req.json().catch(() => ({}))) as Record<string, unknown>;
    const allowed = PATCHABLE[params.type];
    const data = Object.fromEntries(Object.entries(body).filter(([k]) => allowed.includes(k)));
    if (Object.keys(data).length === 0) {
      return Response.json({ error: "No patchable fields provided" }, { status: 400 });
    }

    try {
      const item = await d.update({ where: { id: params.id }, data });
      return Response.json({ item });
    } catch (err) {
      const code = (err as { code?: string })?.code;
      if (code === "P2002") return Response.json({ error: "That name is already used." }, { status: 409 });
      if (code === "P2025") return Response.json({ error: "That item no longer exists." }, { status: 404 });
      console.error("[admin/content PATCH]", err);
      return Response.json({ error: "Could not save. Please try again." }, { status: 500 });
    }
  }
);

export const DELETE = handler(
  async (_req: Request, { params }: { params: { type: string; id: string } }) => {
    await requireRole(["ADMIN"]);
    const d = DELEGATES[params.type];
    if (!d) return Response.json({ error: "Unknown content type" }, { status: 404 });
    try {
      await d.delete({ where: { id: params.id } });
    } catch (err) {
      if ((err as { code?: string })?.code !== "P2025") {
        console.error("[admin/content DELETE]", err);
        return Response.json({ error: "Could not delete." }, { status: 500 });
      }
    }
    return Response.json({ ok: true });
  }
);
