// One-off: approve the teacher account raphaelchy@gmail.com after checking the emailed code matches the stored one.
import { PrismaClient } from "@prisma/client";
const p = new PrismaClient();
const email = "raphaelchy@gmail.com";
const code = "ATL-VHENY9";
const user = await p.user.findFirst({ where: { OR: [{ email }, { emailCanonical: email }] }, select: { id: true, email: true, role: true } });
console.log("user:", JSON.stringify(user));
if (!user) { console.log("NO SUCH USER - nothing changed"); process.exit(0); }
if (user.role !== "TEACHER") { console.log("NOT A TEACHER ACCOUNT - nothing changed"); process.exit(0); }
const key = `teacher:${user.id}`;
const row = await p.platformSetting.findUnique({ where: { key } });
const v = row?.value;
console.log("current:", JSON.stringify(v ? { status: v.status, codeMatches: v.code === code } : null));
if (!v) { console.log("No verification record (already counts as approved) - nothing changed"); }
else if (v.code !== code) { console.log("CODE DOES NOT MATCH - nothing changed"); }
else {
  await p.platformSetting.update({ where: { key }, data: { value: { ...v, status: "APPROVED", decidedAt: new Date().toISOString(), decidedBy: "admin (via script)", note: "Approved by admin after emailed code" } } });
  console.log("APPROVED", user.email);
}
await p.$disconnect();
