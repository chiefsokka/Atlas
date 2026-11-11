import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";
import { enforceRateLimit } from "@/lib/rate-limit";
import { completeJson, hasAi } from "@/lib/anthropic";

export const runtime = "nodejs";
export const maxDuration = 30;
export const dynamic = "force-dynamic";

const FALLBACK: { subject: string; fact: string }[] = [
  { subject: "MYP", fact: "The IB Middle Years Programme is taught in over 100 countries, and its final-year eAssessment and ePortfolio are moderated by the IB itself." },
  { subject: "Mathematics", fact: "Zero took centuries to be accepted as a number. Indian mathematicians such as Brahmagupta wrote down rules for calculating with it around 628 CE." },
  { subject: "Sciences", fact: "Your body holds about 37 trillion cells, and every one of them carries the same DNA, which would stretch roughly 2 metres if uncoiled." },
  { subject: "MYP", fact: "The MYP's Approaches to Learning skills (thinking, research, communication, social and self-management) are meant to carry on into everything you study, not just one subject." },
  { subject: "Physics", fact: "Light from the Sun takes about 8 minutes and 20 seconds to reach Earth, so you always see the Sun as it was a little while ago." },
  { subject: "Language and Literature", fact: "Shakespeare is credited with coining or first recording hundreds of English words, including 'eyeball', 'lonely' and 'bedroom'." },
  { subject: "Individuals and Societies", fact: "The word 'economy' comes from the Greek oikonomia, meaning the management of a household." },
  { subject: "Chemistry", fact: "Only two elements are liquid at room temperature: mercury and bromine." },
];

const BATCHES = new Map<string, { fact: string; subject: string }[]>();

/** A short, fresh fun fact from Pip each time the student lands on Today. Falls back to a stock fact if AI is unavailable. */
export const GET = handler(async (req: Request) => {
  const session = await requireRole(["STUDENT"]);
  const userId = session.user.id;
  await enforceRateLimit(`funfact:${userId}`, 30, 60_000);

  const avoid = (new URL(req.url).searchParams.get("avoid") ?? "").slice(0, 160);
  const profile = await prisma.studentProfile.findUnique({
    where: { userId },
    include: { selectedSubjects: { include: { subject: true } } },
  });
  const names = (profile?.selectedSubjects ?? []).map((s) => s.subject.name);

  // Mostly the student's own subjects, sometimes the MYP itself
  const pickSubject = names.length && Math.random() < 0.8 ? names[Math.floor(Math.random() * names.length)] : "the IB Middle Years Programme (MYP) itself: its criteria, ATL skills, global contexts, key concepts, assessment or history";
  const angles = ["a surprising number or measurement", "a short history or origin story", "a real-world application", "a common misconception, corrected", "a connection to everyday life", "a person who changed the field", "a curious word origin", "something that sounds false but is true"];
  const angle = angles[Math.floor(Math.random() * angles.length)];

  // One AI call writes a batch of facts for a subject; later visits are served from the batch.
  // This keeps the home page from using up the AI allowance that the chat, hints and marking need.
  const key = pickSubject.slice(0, 40);
  let batch = BATCHES.get(key) ?? [];
  batch = batch.filter((f) => !avoid || !avoid.startsWith(f.fact.slice(0, 40)));
  if (batch.length === 0 && hasAi()) {
    try {
      const out = await completeJson<{ facts: { fact: string; subject: string }[] }>({
        system:
          "You are Pip, a warm, curious owl who helps IB MYP students (ages 11 to 16). Write 8 different fun facts. Rules: each must be true and well established, age-appropriate, one or two sentences, under 45 words, no emoji, no markdown, no 'Did you know' opener, and each uses a different angle (a surprising number, an origin story, a real-world use, a corrected misconception, a person, a word origin). Reply as JSON only: {\"facts\": [{\"fact\": string, \"subject\": string}]} where subject is a short label like \"Biology\" or \"MYP\".",
        user: `Subject: ${pickSubject}\nFirst angle to try: ${angle}\nRandom seed: ${Math.random().toString(36).slice(2, 8)}`,
        maxTokens: 1200,
      });
      batch = (out?.facts ?? [])
        .map((f) => ({ fact: String(f?.fact ?? "").trim(), subject: String(f?.subject ?? "").slice(0, 40) || "MYP" }))
        .filter((f) => f.fact && f.fact.length < 400)
        .sort(() => Math.random() - 0.5);
    } catch (err) {
      console.error("[fun-fact]", err);
    }
  }
  if (batch.length) {
    const f = batch.pop()!;
    BATCHES.set(key, batch);
    return Response.json({ ...f, fromPip: true });
  }
  const pool = FALLBACK.filter((f) => !avoid || !avoid.startsWith(f.fact.slice(0, 40)));
  const f = pool[Math.floor(Math.random() * pool.length)];
  return Response.json({ ...f, fromPip: false });
});
