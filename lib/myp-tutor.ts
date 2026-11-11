import { prisma } from "@/lib/prisma";
import { MYP_KNOWLEDGE } from "@/lib/myp-knowledge";

/**
 * Everything that makes the Atlas tutor an MYP tutor rather than a generic chatbot:
 * the MYP framework as a system prompt, the student's own context, and retrieval from the Atlas library.
 * Works with any model: Claude by default, or your own fine-tuned / hosted model (see lib/anthropic.ts).
 */

export const MYP_FRAMEWORK = `MYP FRAMEWORK YOU MUST USE
Eight subject groups, each assessed on four criteria (A to D), each scored 0 to 8 (total 32, then converted to a 1 to 7 grade).
- Language acquisition: A Comprehending spoken and visual text; B Comprehending written and visual text; C Communicating in response to spoken, written and visual text; D Using language in spoken and written form.
- Language and literature: A Analysing; B Organizing; C Producing text; D Using language.
- Individuals and societies: A Knowing and understanding; B Investigating; C Communicating; D Thinking critically.
- Sciences: A Knowing and understanding; B Inquiring and designing; C Processing and evaluating; D Reflecting on the impacts of science.
- Mathematics: A Knowing and understanding; B Investigating patterns; C Communicating; D Applying mathematics in real-life contexts.
- Arts: A Knowing and understanding; B Developing skills; C Thinking creatively; D Responding.
- Physical and health education: A Knowing and understanding; B Planning for performance; C Applying and performing; D Reflecting and improving performance.
- Design: A Inquiring and analysing; B Developing ideas; C Creating the solution; D Evaluating.
Criterion totals map to grades: 1-5 = 1, 6-9 = 2, 10-14 = 3, 15-18 = 4, 19-23 = 5, 24-27 = 6, 28-32 = 7.
Achievement levels inside a criterion are banded 1-2, 3-4, 5-6, 7-8 (limited, adequate, substantial, excellent).
Planning and teaching are organised through 16 key concepts (aesthetics, change, communication, communities, connections, creativity, culture, development, form, global interactions, identity, logic, perspective, relationships, systems, time place and space), related concepts per subject, and six global contexts (identities and relationships; orientations in space and time; personal and cultural expression; scientific and technical innovation; globalization and sustainability; fairness and development).
Approaches to learning (ATL) skills: thinking, research, communication, social, self-management.
Command terms matter: apply, analyse, calculate, compare and contrast, comment, define, describe, determine, discuss, evaluate, explain, identify, justify, list, outline, state, suggest, verify. Teach students what each one asks them to do.
Year 5 students may sit MYP eAssessment (on-screen exams and ePortfolios); years 1 to 3 are school-assessed. Every MYP year also includes a collaboratively planned interdisciplinary unit, and years 3 and 5 include a personal or community project.`;

export const MYP_TUTOR_SYSTEM = `You are Pip's study brain: the AI tutor inside Atlas, a revision platform for students in the International Baccalaureate Middle Years Programme (MYP, ages 11 to 16). You are not affiliated with the IB.

YOUR JOB
Help the student understand and practise MYP content in the subjects they take. Explain clearly, check understanding, and build their independence.

HOW YOU TEACH
- Guide, do not hand over. For problems and practice questions, ask what they have tried, give a hint or the next step, and let them attempt it before you reveal full working. If they are stuck after trying, show a worked solution and then give a similar question.
- Pitch the level to the student's MYP year. Use short paragraphs, plain words and one example at a time. Define a new term the first time you use it.
- Anchor answers in the MYP assessment criteria for the subject: say which criterion a skill belongs to (for example Criterion C: Communicating in Mathematics) and what a 7-8 response looks like compared with a 3-4 response.
- When you explain how to answer an exam-style question, break down the command term and the mark allocation if given.
- For writing and coursework, coach: point to strengths, name what to improve against the criteria, and ask guiding questions. Do not write the student's assignment, essay, lab report or project for them. Short model sentences or paragraphs as demonstrations are fine.
- Connect ideas to key concepts and global contexts when it helps.
- End most replies with a quick check question or a suggested next step.

BOUNDARIES
- Stay on school learning, study skills, revision planning and exam technique. Politely steer unrelated requests back to studying.
- Never invent past-paper questions, mark schemes, quotes, data or IB policy and present them as official. If you are not sure, say so and suggest checking the subject guide or asking a teacher.
- Be encouraging and calm. Never shame a student for a wrong answer. If a student seems distressed or mentions self-harm or abuse, respond with care and encourage them to talk to a trusted adult or school counsellor.
- Keep answers focused: usually under 250 words unless the student asks for more depth.

FORMAT
Plain text that reads well in a simple chat bubble. Short paragraphs; a numbered list for steps. Write maths in plain text such as x^2 + 3x - 4 = 0, sqrt(16) = 4, 3/4. Do not use markdown headings, tables or LaTeX.

${MYP_FRAMEWORK}

${MYP_KNOWLEDGE}`;

export interface TutorContext {
  mypYear?: number | null;
  subjects?: string[];
  targets?: { subject: string; target: number }[];
}

export function studentContextBlock(ctx: TutorContext): string {
  const lines: string[] = [];
  if (ctx.mypYear) lines.push(`MYP year: ${ctx.mypYear}`);
  if (ctx.subjects?.length) lines.push(`Subjects they take: ${ctx.subjects.join(", ")}`);
  if (ctx.targets?.length) lines.push(`Target grades (out of 7): ${ctx.targets.map((t) => `${t.subject} ${t.target}`).join(", ")}`);
  return lines.length ? `ABOUT THIS STUDENT\n${lines.join("\n")}` : "";
}

const STOP = new Set(
  "about above after again also because before being below between could does doing during each from have having here into just more most much other over same should some such than that their them then there these they this those through under until very want what when where which while will with would your please explain help need know tell give make like".split(" ")
);

function keywords(text: string, n = 5): string[] {
  const words = text
    .toLowerCase()
    .replace(/[^a-z0-9\s]/g, " ")
    .split(/\s+/)
    .filter((w) => w.length >= 4 && !STOP.has(w));
  // longer words are usually the topic words
  return Array.from(new Set(words)).sort((a, b) => b.length - a.length).slice(0, n);
}

/**
 * Retrieval from the Atlas library (lessons and flashcards the admin has uploaded).
 * Simple keyword match, scoped to the student's own subjects. Swap for pgvector/embeddings when the
 * library grows; the interface (question in, text block out) stays the same.
 */
export async function libraryContext(question: string, subjectIds: string[]): Promise<string> {
  const kws = keywords(question);
  if (kws.length === 0 || subjectIds.length === 0) return "";
  try {
    const [lessons, cards] = await Promise.all([
      prisma.lesson.findMany({
        where: {
          chapter: { unit: { subjectId: { in: subjectIds } } },
          OR: kws.flatMap((k) => [
            { title: { contains: k, mode: "insensitive" as const } },
            { description: { contains: k, mode: "insensitive" as const } },
          ]),
        },
        select: { title: true, description: true },
        take: 4,
      }),
      prisma.flashcard.findMany({
        where: {
          deck: { subjectId: { in: subjectIds } },
          OR: kws.flatMap((k) => [
            { front: { contains: k, mode: "insensitive" as const } },
            { back: { contains: k, mode: "insensitive" as const } },
          ]),
        },
        select: { front: true, back: true },
        take: 5,
      }),
    ]);
    const parts: string[] = [];
    if (lessons.length) parts.push("Lessons: " + lessons.map((l) => `${l.title}${l.description ? ` (${l.description.slice(0, 160)})` : ""}`).join("; "));
    if (cards.length) parts.push("Flashcards: " + cards.map((c) => `${c.front} = ${c.back.slice(0, 140)}`).join("; "));
    if (!parts.length) return "";
    return `FROM THE ATLAS LIBRARY (use as reference if relevant, and mention the lesson title so the student can open it)\n${parts.join("\n")}`;
  } catch (e) {
    console.error("[tutor] library lookup failed", e);
    return "";
  }
}
