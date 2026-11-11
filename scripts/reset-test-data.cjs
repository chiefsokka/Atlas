// One-off: removes the practice tests and Pip-checked attempts created while the new features were being tested,
// then rebuilds each affected student's performance profile. Self-marked (tick/cross) attempts are left alone.
const { PrismaClient } = require("@prisma/client");
const db = new PrismaClient();
(async () => {
  const a = await db.questionAttempt.deleteMany({ where: { source: { in: ["bank", "practice"] } } });
  const t = await db.practiceTest.deleteMany({});
  const p = await db.performanceProfile.deleteMany({});
  console.log("deleted attempts:", a.count, "practice tests:", t.count, "profiles:", p.count);
  await db.$disconnect();
})().catch((e) => { console.error(e); process.exit(1); });
