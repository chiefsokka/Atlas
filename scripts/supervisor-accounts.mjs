// One-off: supervisor review accounts (verified email, no codes, no 2FA). Teacher: raphaelchy@gmail.com. Student: drdewanchoudhury@gmail.com.
import { PrismaClient } from "@prisma/client";
import bcrypt from "bcryptjs";
const p = new PrismaClient();
const PASSWORD = "A123456#";
const now = new Date();
const passwordHash = await bcrypt.hash(PASSWORD, 10);
const canon = (e) => { const [l, d] = e.toLowerCase().split("@"); const dom = d === "googlemail.com" ? "gmail.com" : d; return `${dom === "gmail.com" ? l.split("+")[0].replace(/\./g, "") : l.split("+")[0]}@${dom}`; };
const common = { passwordHash, emailVerified: now, mustChangePassword: false, twoFactorEnabled: false, termsAcceptedAt: now, termsVersion: "supervisor", ageConfirmedAt: now, tokenVersion: { increment: 1 } };

async function upsert(email, role, name) {
  const existing = await p.user.findFirst({ where: { OR: [{ email }, { emailCanonical: canon(email) }] } });
  if (existing) {
    if (existing.role === "ADMIN") { console.log("SKIPPED (admin account):", email); return; }
    await p.user.update({ where: { id: existing.id }, data: { ...common, role } });
    console.log("UPDATED", email, existing.role, "->", role);
    return existing.id;
  }
  const { tokenVersion, ...create } = common;
  const u = await p.user.create({ data: { ...create, email, emailCanonical: canon(email), name, role, ...(role === "STUDENT" ? { studentProfile: { create: {} } } : {}) } });
  console.log("CREATED", email, role);
  return u.id;
}

const tid = await upsert("raphaelchy@gmail.com", "TEACHER", "Raphael Choudhury");
if (tid) {
  const row = await p.platformSetting.findUnique({ where: { key: `teacher:${tid}` } });
  if (row) {
    await p.platformSetting.update({ where: { key: `teacher:${tid}` }, data: { value: { ...row.value, status: "APPROVED", decidedAt: now.toISOString(), decidedBy: "admin (supervisor account)" } } });
    console.log("teacher verification: APPROVED");
  }
}
await upsert("drdewanchoudhury@gmail.com", "STUDENT", "Dr Dewan Choudhury");
await p.$disconnect();
