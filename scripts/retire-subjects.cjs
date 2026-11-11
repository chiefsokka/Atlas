// Removes Economics and Business Management (not MYP subjects). A subject is deleted only if nothing hangs off it
// (no units, papers, decks, books, classrooms, student selections, mocks, diagnostics, plans); otherwise it is kept and reported.
const { PrismaClient } = require("@prisma/client");
const db = new PrismaClient();
(async () => {
  for (const name of ["Economics", "Business Management"]) {
    const row = await db.subject.findUnique({
      where: { name },
      include: { _count: { select: { units: true, videos: true, pastPapers: true, flashcardDecks: true, books: true, classrooms: true, selections: true, mockExams: true, diagnostics: true, plans: true } } },
    });
    if (!row) { console.log(`${name}: not in database`); continue; }
    const used = Object.entries(row._count).filter(([, n]) => n > 0);
    if (used.length) { console.log(`${name}: KEPT, in use ->`, JSON.stringify(Object.fromEntries(used))); continue; }
    await db.subject.delete({ where: { id: row.id } });
    console.log(`${name}: deleted`);
  }
  await db.$disconnect();
})().catch((e) => { console.error(e); process.exit(1); });
