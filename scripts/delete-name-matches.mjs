// PERMANENT. Deletes accounts whose name contains one of the words, EXCEPT the keep-list, admins and the supervisor accounts.
// Prints the exact list first and only proceeds if you type DELETE. Saves a backup of who was deleted.
import { PrismaClient } from "@prisma/client";
import { createInterface } from "node:readline/promises";
import { writeFileSync } from "node:fs";

const p = new PrismaClient();
const words = ["affan", "affanayesha", "mendez", "nadia", "yivbvi"];
const KEEP = ["affanayesha010808@gmail.com", "raphaelchy@gmail.com", "drdewanchoudhury@gmail.com"].map((e) => e.toLowerCase());

const all = await p.user.findMany({
  where: { OR: words.map((w) => ({ name: { contains: w, mode: "insensitive" } })) },
  select: { id: true, name: true, email: true, emailCanonical: true, role: true, createdAt: true, stripeCustomerId: true },
  orderBy: { createdAt: "asc" },
});

const isKept = (u) => u.role === "ADMIN" || KEEP.includes((u.email || "").toLowerCase()) || KEEP.includes((u.emailCanonical || "").toLowerCase());
const keep = all.filter(isKept);
const del = all.filter((u) => !isKept(u));

console.log(`\nKEEPING (${keep.length}):`);
for (const u of keep) console.log(`  keep  ${u.name} | ${u.email} | ${u.role}`);
console.log(`\nWILL BE PERMANENTLY DELETED (${del.length}):`);
for (const u of del) console.log(`  DELETE ${u.name} | ${u.email} | ${u.role} | joined ${u.createdAt.toISOString().slice(0, 10)}${u.stripeCustomerId ? " | HAS STRIPE CUSTOMER (not cancelled here)" : ""}`);

if (del.length === 0) { console.log("\nNothing to delete."); await p.$disconnect(); process.exit(0); }

const rl = createInterface({ input: process.stdin, output: process.stdout });
const answer = (await rl.question(`\nThis cannot be undone. Type DELETE to remove these ${del.length} accounts, anything else to cancel: `)).trim();
rl.close();
if (answer !== "DELETE") { console.log("Cancelled. Nothing was deleted."); await p.$disconnect(); process.exit(0); }

const stamp = new Date().toISOString().replace(/[:.]/g, "-");
writeFileSync(`deleted-accounts-${stamp}.json`, JSON.stringify(del, null, 2));
console.log(`Saved a record of these accounts to deleted-accounts-${stamp}.json`);

let done = 0;
for (const u of del) {
  try {
    await p.otpCode.deleteMany({ where: { email: u.email } }).catch(() => {});
    await p.platformSetting.deleteMany({ where: { key: `teacher:${u.id}` } }).catch(() => {});
    await p.user.delete({ where: { id: u.id } });
    done++;
    console.log("deleted", u.email);
  } catch (e) {
    console.log("FAILED", u.email, "-", e?.message?.split("\n").pop());
  }
}
console.log(`\nDeleted ${done} of ${del.length}.`);
await p.$disconnect();
