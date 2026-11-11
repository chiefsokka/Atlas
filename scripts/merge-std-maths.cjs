const { PrismaClient } = require("@prisma/client");
const db = new PrismaClient();
(async () => {
  const std = await db.subject.findUnique({ where: { name: "Standard Mathematics" } });
  const base = await db.subject.findUnique({ where: { name: "Mathematics" } });
  if (!std || !base) { console.log("nothing to merge", !!std, !!base); return; }
  const r = await db.unit.updateMany({ where: { subjectId: std.id }, data: { subjectId: base.id } });
  await db.subject.delete({ where: { id: std.id } });
  console.log("MERGED units:", r.count);
  const counts = {};
  for (const n of ["Mathematics", "Mathematics: Extended", "Physics", "Chemistry"]) {
    const s = await db.subject.findUnique({ where: { name: n } });
    counts[n] = await db.topicalQuestion.count({ where: { unit: { subjectId: s.id } } });
  }
  console.log("QUESTION COUNTS", JSON.stringify(counts));
})().finally(() => db.$disconnect());
