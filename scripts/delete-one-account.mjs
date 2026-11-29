// PERMANENT. Deletes the Atlas account with the given email (cascades through its profile, attempts, devices, etc.).
// Usage: node scripts/delete-one-account.mjs someone@example.com
// Shows the account first and only proceeds when you type DELETE. An ADMIN account needs the email typed in full instead.
import { PrismaClient } from "@prisma/client";
import { createInterface } from "node:readline/promises";
import { writeFileSync } from "node:fs";

const email = (process.argv[2] || "").trim().toLowerCase();
if (!email.includes("@")) { console.log("Give an email address, e.g. node scripts/delete-one-account.mjs someone@example.com"); process.exit(1); }

const p = new PrismaClient();
const users = await p.user.findMany({
  where: { OR: [{ email: { equals: email, mode: "insensitive" } }, { emailCanonical: email }] },
  select: { id: true, name: true, email: true, role: true, createdAt: true, stripeCustomerId: true },
});
if (users.length === 0) { console.log(`No Atlas account found for ${email}. Nothing to delete.`); await p.$disconnect(); process.exit(0); }

const adminCount = await p.user.count({ where: { role: "ADMIN" } });
for (const u of users) {
  console.log(`\nAccount: ${u.name} | ${u.email} | ${u.role} | joined ${u.createdAt.toISOString().slice(0, 10)}${u.stripeCustomerId ? " | HAS STRIPE CUSTOMER (not cancelled here)" : ""}`);
  if (u.role === "ADMIN") {
    console.log(`  !! This is an ADMIN account. There ${adminCount === 1 ? "is only ONE admin, so you would lose access to the admin portal" : `are ${adminCount} admins`}.`);
  }
}

const rl = createInterface({ input: process.stdin, output: process.stdout });
const needsEmail = users.some((u) => u.role === "ADMIN");
const prompt = needsEmail
  ? `\nThis cannot be undone and includes an ADMIN account. Type the email (${email}) to confirm, anything else cancels: `
  : `\nThis cannot be undone. Type DELETE to confirm, anything else cancels: `;
const answer = (await rl.question(prompt)).trim();
rl.close();
if (answer !== (needsEmail ? email : "DELETE")) { console.log("Cancelled. Nothing was deleted."); await p.$disconnect(); process.exit(0); }

const stamp = new Date().toISOString().replace(/[:.]/g, "-");
writeFileSync(`deleted-account-${stamp}.json`, JSON.stringify(users, null, 2));
for (const u of users) {
  await p.otpCode.deleteMany({ where: { email: u.email } }).catch(() => {});
  await p.platformSetting.deleteMany({ where: { key: `teacher:${u.id}` } }).catch(() => {});
  await p.user.delete({ where: { id: u.id } });
  console.log("deleted", u.email);
}
console.log("Done.");
await p.$disconnect();
