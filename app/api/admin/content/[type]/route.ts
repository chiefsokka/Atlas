import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";
import { MYP_GROUPS } from "@/lib/myp-subjects";

/**
 * Generic admin content CRUD — one endpoint per content type.
 * Types: subjects, units, chapters, lessons, videos, questions, past-papers (retired, kept for old data), decks, cards, books
 * GET ?parentId= lists (extra filters: ?kind=, ?unitId=); POST creates. Item-level PATCH/DELETE in [id]/route.ts.
 */

const GROUP_KEYS = MYP_GROUPS.map((g) => g.key) as [string, ...string[]];

const SCHEMAS = {
  subjects: z.object({
    name: z.string().trim().min(2).max(80),
    group: z.enum(GROUP_KEYS),
    color: z.string().trim().min(1).max(32).optional(),
    icon: z.string().max(40).optional(),
    order: z.number().int().default(0),
  }),
  videos: z.object({
    subjectId: z.string(),
    unitId: z.string().optional(),
    kind: z.enum(["LESSON", "SOLUTION"]),
    title: z.string().trim().min(1).max(160),
    description: z.string().max(2000).optional(),
    url: z.string().trim().min(1).max(2000),
    durationSec: z.number().int().min(0).optional(),
    isPremium: z.boolean().default(false),
    order: z.number().int().default(0),
  }),
  units: z.object({ subjectId: z.string(), title: z.string().min(1), order: z.number().int().default(0) }),
  chapters: z.object({ unitId: z.string(), title: z.string().min(1), order: z.number().int().default(0) }),
  lessons: z.object({
    chapterId: z.string(),
    title: z.string().min(1),
    description: z.string().optional(),
    videoUrl: z.string().url().optional(),
    isPremium: z.boolean().default(false),
    order: z.number().int().default(0),
  }),
  questions: z.object({
    unitId: z.string(),
    title: z.string().min(1),
    difficulty: z.enum(["EASY", "MEDIUM", "HARD"]).default("MEDIUM"),
    qType: z.enum(["MCQ", "SHORT", "STRUCTURED"]).default("SHORT"),
    isPremium: z.boolean().default(false),
    content: z.record(z.unknown()).default({}),
    markSchemeUrl: z.string().optional(),
    videoSolutionUrl: z.string().optional(),
    maxMarks: z.number().int().min(0).default(0),
  }),
  "past-papers": z.object({
    subjectId: z.string(),
    year: z.number().int(),
    session: z.string().min(1),
    title: z.string().min(1),
    pdfUrl: z.string().min(1),
    markSchemeUrl: z.string().optional(),
    isPremium: z.boolean().default(false),
  }),
  decks: z.object({
    subjectId: z.string(),
    unitId: z.string().optional(),
    title: z.string().min(1),
    isPremium: z.boolean().default(false),
  }),
  cards: z.object({
    deckId: z.string(),
    front: z.string().min(1),
    back: z.string().min(1),
    order: z.number().int().default(0),
  }),
  books: z.object({
    subjectId: z.string(),
    title: z.string().min(1),
    author: z.string().optional(),
    pdfUrl: z.string().min(1),
    coverUrl: z.string().optional(),
    isPremium: z.boolean().default(false),
  }),
} as const;

type ContentType = keyof typeof SCHEMAS;

// Prisma delegate lookup. Typed loosely on purpose — the zod schemas above
// guarantee shape correctness per type.
function delegate(type: ContentType) {
  const map: Record<ContentType, { findMany: Function; create: Function }> = {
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
  return map[type];
}

const PARENT_FIELD: Record<ContentType, string> = {
  subjects: "group",
  videos: "subjectId",
  units: "subjectId",
  chapters: "unitId",
  lessons: "chapterId",
  questions: "unitId",
  "past-papers": "subjectId",
  decks: "subjectId",
  cards: "deckId",
  books: "subjectId",
};

function validType(type: string): type is ContentType {
  return type in SCHEMAS;
}

export const GET = handler(async (req: Request, { params }: { params: { type: string } }) => {
  await requireRole(["ADMIN"]);
  if (!validType(params.type)) return Response.json({ error: "Unknown content type" }, { status: 404 });

  const url = new URL(req.url);
  const parentId = url.searchParams.get("parentId");
  const where: Record<string, unknown> = parentId ? { [PARENT_FIELD[params.type]]: parentId } : {};
  const kind = url.searchParams.get("kind");
  if (kind && params.type === "videos") where.kind = kind;
  const unitId = url.searchParams.get("unitId");
  if (unitId && (params.type === "videos" || params.type === "questions")) where.unitId = unitId;
  const orderBy =
    params.type === "questions"
      ? { createdAt: "desc" as const }
      : params.type === "videos"
        ? [{ order: "asc" as const }, { createdAt: "desc" as const }]
        : params.type === "subjects" || params.type === "units" || params.type === "chapters"
          ? { order: "asc" as const }
          : undefined;
  const items = await delegate(params.type).findMany({ where, ...(orderBy ? { orderBy } : {}), take: 500 });
  return Response.json({ items });
});

export const POST = handler(async (req: Request, { params }: { params: { type: string } }) => {
  await requireRole(["ADMIN"]);
  if (!validType(params.type)) return Response.json({ error: "Unknown content type" }, { status: 404 });

  const body = await req.json().catch(() => null);
  const parsed = SCHEMAS[params.type].safeParse(body);
  if (!parsed.success) {
    return Response.json({ error: "Validation failed", details: parsed.error.flatten() }, { status: 400 });
  }
  try {
    let data: Record<string, unknown> = parsed.data;
    if (params.type === "subjects") {
      // New subjects take their group's colour and go to the end of the list unless told otherwise.
      const d = parsed.data as { group: string; color?: string; order?: number };
      const last = await prisma.subject.findFirst({ orderBy: { order: "desc" }, select: { order: true } });
      data = {
        ...d,
        color: d.color ?? MYP_GROUPS.find((g) => g.key === d.group)?.color ?? "#9DB1A0",
        order: d.order ? d.order : (last?.order ?? 0) + 1,
      };
    }
    const item = await delegate(params.type).create({ data });
    return Response.json({ item }, { status: 201 });
  } catch (err) {
    return createError(err, params.type);
  }
});

/** Turn the common database failures into messages an admin can act on. */
function createError(err: unknown, type: string) {
  const code = (err as { code?: string })?.code;
  if (code === "P2002") {
    return Response.json({ error: type === "subjects" ? "A subject with that name already exists." : "That item already exists." }, { status: 409 });
  }
  if (code === "P2003") {
    return Response.json({ error: "The parent item no longer exists. Refresh the page and try again." }, { status: 409 });
  }
  console.error(`[admin/content:${type}]`, err);
  return Response.json({ error: "Could not save. Please try again." }, { status: 500 });
}
