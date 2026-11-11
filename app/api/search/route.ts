import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { tierMap, hasAnyPro } from "@/lib/entitlement";
import { handler } from "@/lib/validation";

export const dynamic = "force-dynamic";

type Hit = { kind: string; title: string; sub?: string; href: string };

/**
 * Site-wide content search used by the jump bar. Matches subjects, units, lessons, videos, questions,
 * flashcard decks, cards and books, and returns where each one lives for the caller's role.
 */
export const GET = handler(async (req: Request) => {
  const session = await requireAuth();
  const q = new URL(req.url).searchParams.get("q")?.trim() ?? "";
  if (q.length < 2) return Response.json({ hits: [] }, { headers: { "Cache-Control": "no-store" } });

  const role = session.user.role;
  const admin = role === "ADMIN";
  const student = role === "STUDENT";
  const c = { contains: q.slice(0, 80), mode: "insensitive" as const };
  const canPremium = !student || hasAnyPro(await tierMap(session.user));

  const [subjects, units, lessons, videos, questions, decks, cards, books] = await Promise.all([
    prisma.subject.findMany({ where: { name: c }, select: { id: true, name: true }, take: 5 }),
    prisma.unit.findMany({ where: { title: c }, select: { id: true, title: true, subject: { select: { id: true, name: true } } }, take: 6 }),
    prisma.lesson.findMany({
      where: { OR: [{ title: c }, { description: c }] },
      select: { id: true, title: true, chapter: { select: { unit: { select: { subject: { select: { id: true, name: true } } } } } } },
      take: 6,
    }),
    prisma.video.findMany({
      where: { OR: [{ title: c }, { description: c }] },
      select: { id: true, title: true, kind: true, subject: { select: { id: true, name: true } } },
      take: 6,
    }),
    prisma.topicalQuestion.findMany({
      where: { title: c },
      select: { id: true, title: true, unit: { select: { subject: { select: { name: true } } } } },
      take: 6,
    }),
    prisma.flashcardDeck.findMany({ where: { title: c }, select: { id: true, title: true, subject: { select: { name: true } } }, take: 5 }),
    prisma.flashcard.findMany({
      // card text of premium decks is not searchable by people who can't open them (it would leak the content)
      where: { OR: [{ front: c }, { back: c }], ...(canPremium ? {} : { deck: { isPremium: false } }) },
      select: { front: true, deckId: true, deck: { select: { title: true } } },
      take: 5,
    }),
    prisma.book.findMany({ where: { OR: [{ title: c }, { author: c }] }, select: { id: true, title: true, subject: { select: { id: true, name: true } } }, take: 5 }),
  ]);

  const to = {
    subject: (id: string) => (student ? `/student/subjects/${id}` : admin ? "/admin/content/subjects" : "/teacher/content-library"),
    lessons: (id: string) => (student ? `/student/subjects/${id}/lessons` : admin ? "/admin/content/lessons" : "/teacher/content-library"),
    books: (id: string) => (student ? `/student/subjects/${id}/books` : admin ? "/admin/content/books" : "/teacher/content-library"),
  };

  const hits: Hit[] = [
    ...subjects.map((s) => ({ kind: "Subject", title: s.name, href: to.subject(s.id) })),
    ...units.map((u) => ({ kind: "Unit", title: u.title, sub: u.subject.name, href: to.subject(u.subject.id) })),
    ...lessons.map((l) => {
      const s = l.chapter.unit.subject;
      return { kind: "Lesson", title: l.title, sub: s.name, href: to.lessons(s.id) };
    }),
    ...videos.map((v) => ({
      kind: v.kind === "SOLUTION" ? "Video solution" : "Video lesson",
      title: v.title,
      sub: v.subject.name,
      href: student ? `/student/videos?subject=${v.subject.id}` : admin ? "/admin/content/videos" : "/teacher/content-library",
    })),
    ...questions.map((x) => ({
      kind: "Question",
      title: x.title,
      sub: x.unit.subject.name,
      href: student ? `/student/question-bank?q=${encodeURIComponent(x.title)}` : admin ? "/admin/content/questions" : "/teacher/content-library",
    })),
    ...decks.map((d) => ({
      kind: "Flashcard deck",
      title: d.title,
      sub: d.subject.name,
      href: student ? `/student/flashcards/${d.id}` : admin ? "/admin/content/flashcards" : "/teacher/content-library",
    })),
    ...cards.map((k) => ({
      kind: "Flashcard",
      title: k.front,
      sub: k.deck.title,
      href: student ? `/student/flashcards/${k.deckId}` : admin ? "/admin/content/flashcards" : "/teacher/content-library",
    })),
    ...books.map((b) => ({ kind: "Book", title: b.title, sub: b.subject.name, href: to.books(b.subject.id) })),
  ];

  return Response.json({ hits }, { headers: { "Cache-Control": "no-store" } });
});
