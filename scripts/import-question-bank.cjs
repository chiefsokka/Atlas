// Imports question-bank/*.json (topical questions + mark schemes) and flashcards.json into the Atlas database.
// Idempotent: questions are keyed by content.bankId and decks by (subject, title), so re-running never duplicates.
const fs = require("fs");
const path = require("path");
const { PrismaClient } = require("@prisma/client");
const db = new PrismaClient();

const FILES = [
  { file: "extended-mathematics.json", name: "Extended Mathematics", group: "mathematics", match: (n) => /extended/i.test(n) && /math/i.test(n), color: "#C7D2FE", icon: "Sigma" },
  { file: "standard-mathematics.json", name: "Standard Mathematics", group: "mathematics", match: (n) => /standard/i.test(n) || n === "Mathematics", color: "#BFDBFE", icon: "Calculator" },
  { file: "physics.json", name: "Physics", group: "sciences", match: (n) => n === "Physics", color: "#FDE68A", icon: "Atom" },
  { file: "chemistry.json", name: "Chemistry", group: "sciences", match: (n) => n === "Chemistry", color: "#BBF7D0", icon: "FlaskConical" },
  { file: "biology.json", name: "Biology", group: "sciences", match: (n) => n === "Biology", color: "#A7F3D0", icon: "Dna" },
  { file: "integrated-sciences.json", name: "Integrated Sciences", group: "sciences", match: (n) => /integrated sciences/i.test(n), color: "#FBCFE8", icon: "Microscope" },
  { file: "economics.json", name: "Economics", group: "individuals-and-societies", match: (n) => n === "Economics", color: "#FDE68A", icon: "TrendingUp" },
  { file: "business-management.json", name: "Business Management", group: "individuals-and-societies", match: (n) => n === "Business Management", color: "#BFDBFE", icon: "Briefcase" },
  { file: "geography.json", name: "Geography", group: "individuals-and-societies", match: (n) => n === "Geography", color: "#BBF7D0", icon: "Globe" },
  { file: "integrated-humanities.json", name: "Integrated Humanities", group: "individuals-and-societies", match: (n) => /integrated humanit/i.test(n), color: "#FDE68A", icon: "Landmark" },
  // Past-paper-style (context stem + lettered parts) sets, added to the same subjects
  { file: "extended-mathematics-pp.json", name: "Extended Mathematics", group: "mathematics", match: (n) => /extended/i.test(n) && /math/i.test(n), color: "#C7D2FE", icon: "Sigma" },
  { file: "standard-mathematics-pp.json", name: "Standard Mathematics", group: "mathematics", match: (n) => /standard/i.test(n) || n === "Mathematics", color: "#BFDBFE", icon: "Calculator" },
  { file: "physics-pp.json", name: "Physics", group: "sciences", match: (n) => n === "Physics", color: "#FDE68A", icon: "Atom" },
  { file: "chemistry-pp.json", name: "Chemistry", group: "sciences", match: (n) => n === "Chemistry", color: "#BBF7D0", icon: "FlaskConical" },
  { file: "biology-pp.json", name: "Biology", group: "sciences", match: (n) => n === "Biology", color: "#A7F3D0", icon: "Dna" },
  { file: "integrated-sciences-pp.json", name: "Integrated Sciences", group: "sciences", match: (n) => /integrated sciences/i.test(n), color: "#FBCFE8", icon: "Microscope" },
  { file: "history-pp.json", name: "History", group: "individuals-and-societies", match: (n) => n === "History", color: "#FDE68A", icon: "Landmark" },
  { file: "geography-pp.json", name: "Geography", group: "individuals-and-societies", match: (n) => n === "Geography", color: "#BBF7D0", icon: "Globe" },
  { file: "integrated-humanities-pp.json", name: "Integrated Humanities", group: "individuals-and-societies", match: (n) => /integrated humanit/i.test(n), color: "#FDE68A", icon: "Landmark" },
  { file: "interdisciplinary-pp.json", name: "Interdisciplinary Learning", group: "interdisciplinary", match: (n) => /interdisciplinary/i.test(n), color: "#DDD6FE", icon: "Layers" },
  { file: "language-literature-english.json", name: "Language and Literature: English", group: "language-literature", match: (n) => n === "Language and Literature: English", color: "#2B5145", icon: "book-open" },
  { file: "language-literature-bengali.json", name: "Language and Literature: Bengali", group: "language-literature", match: (n) => n === "Language and Literature: Bengali", color: "#2B5145", icon: "book-open" },
];
const read = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, "..", "question-bank", f), "utf8"));
const findSubject = (subjects, f) => subjects.find((s) => f.match(s.name));

(async () => {
  const subjects = await db.subject.findMany({ include: { units: true } });
  let total = 0, skipped = 0;
  for (const f of FILES) {
    const rows = read(f.file);
    let subj = findSubject(subjects, f);
    if (!subj) {
      console.log(`+ create subject ${f.name}`);
      subj = await db.subject.create({ data: { name: f.name, group: f.group, color: f.color, icon: f.icon, order: 50 }, include: { units: true } });
      subjects.push(subj);
    } else console.log(`= using subject "${subj.name}"`);
    const units = new Map(subj.units.map((u) => [u.title.toLowerCase(), u]));
    const existing = new Map();
    const qs = await db.topicalQuestion.findMany({ where: { unit: { subjectId: subj.id } }, select: { id: true, content: true, maxMarks: true } });
    qs.forEach((q) => q.content && q.content.bankId && existing.set(q.content.bankId, q));
    let order = subj.units.length, n = 0, upd = 0;
    const pending = [];
    for (const r of rows) {
      let unit = units.get(r.topic.toLowerCase());
      if (!unit) {
        unit = await db.unit.create({ data: { subjectId: subj.id, title: r.topic, order: order++ } });
        units.set(r.topic.toLowerCase(), unit);
      }
      const content = {
            bankId: r.id, subtopic: r.subtopic, text: r.text, options: r.options || undefined, answer: r.answer,
            markScheme: r.markScheme, explanation: r.explanation || undefined, commandTerms: r.commandTerms || [],
            criterion: r.criterion || undefined, criteria: r.criteria || undefined, calculator: !!r.calculator, format: r.format || undefined,
      };
      const old = existing.get(r.id);
      if (old) {
        if (old.content.text !== content.text || old.content.markScheme !== content.markScheme || old.content.format !== content.format || JSON.stringify(old.content.criteria) !== JSON.stringify(content.criteria) || old.maxMarks !== r.maxMarks) {
          await db.topicalQuestion.update({ where: { id: old.id }, data: { content, maxMarks: r.maxMarks, title: r.title } });
          upd++;
        } else skipped++;
        continue;
      }
      n++;
      pending.push({ unitId: unit.id, title: r.title, difficulty: r.difficulty, maxMarks: r.maxMarks, qType: r.qType, content });
    }
    for (let i = 0; i < pending.length; i += 200) await db.topicalQuestion.createMany({ data: pending.slice(i, i + 200) });
    total += n;
    console.log(`  ${f.file}: ${n} added, ${upd} updated`);
  }
  console.log(`QUESTIONS total=${total} skipped=${skipped}`);

  // ---- flashcards ----
  const decks = read("flashcards.json");
  let nd = 0, nc = 0;
  for (const d of decks) {
    const f = FILES.find((x) => x.name === d.subject);
    const subj = findSubject(subjects, f);
    if (!subj) { console.log("no subject for deck", d.subject); continue; }
    const have = await db.flashcardDeck.findFirst({ where: { subjectId: subj.id, title: d.title } });
    if (have) continue;
    const unit = subj.units.find((u) => u.title === d.title) || null;
    const deck = await db.flashcardDeck.create({ data: { subjectId: subj.id, unitId: unit ? unit.id : null, title: d.title } });
    await db.flashcard.createMany({ data: d.cards.map((c, i) => ({ deckId: deck.id, front: c.front, back: c.back, order: i })) });
    nd++; nc += d.cards.length;
  }
  console.log(`FLASHCARDS decks=${nd} cards=${nc}`);

  const counts = {};
  for (const f of FILES) {
    const s = findSubject(await db.subject.findMany(), f);
    counts[s.name] = { questions: await db.topicalQuestion.count({ where: { unit: { subjectId: s.id } } }), decks: await db.flashcardDeck.count({ where: { subjectId: s.id } }) };
  }
  console.log("DONE", JSON.stringify(counts));
  await db.$disconnect();
})().catch((e) => { console.error("FAILED", e); process.exit(1); });
