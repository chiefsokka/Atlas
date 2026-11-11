// Deletes number-swapped duplicate bank questions (and all Economics / Business Management bank questions)
// listed in question-bank/delete-bankids.json. SAFE: a question that already has student attempts is KEPT.
const fs = require("fs");
const path = require("path");
const { PrismaClient } = require("@prisma/client");
const db = new PrismaClient();

(async () => {
  const map = JSON.parse(fs.readFileSync(path.join(__dirname, "..", "question-bank", "delete-bankids.json"), "utf8"));
  const ids = Object.values(map).flat();
  console.log("bank ids listed:", ids.length);
  const rows = await db.$queryRawUnsafe(
    `SELECT q.id, q.content->>'bankId' AS b,
            (SELECT count(*)::int FROM "QuestionAttempt" a WHERE a."questionId" = q.id) AS n
       FROM "TopicalQuestion" q WHERE q.content->>'bankId' = ANY($1::text[])`, ids);
  const del = rows.filter((r) => r.n === 0).map((r) => r.id);
  const kept = rows.filter((r) => r.n > 0);
  console.log("found in db:", rows.length, "| with attempts (kept):", kept.length, "| to delete:", del.length);
  let gone = 0;
  for (let i = 0; i < del.length; i += 500) {
    const r = await db.topicalQuestion.deleteMany({ where: { id: { in: del.slice(i, i + 500) } } });
    gone += r.count;
  }
  console.log("DELETED", gone);
  await db.$disconnect();
})().catch((e) => { console.error("FAILED", e); process.exit(1); });
