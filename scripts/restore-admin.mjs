// Restores ADMIN on the owner account. It changes only the role of the one account whose email matches (any capitalisation /
// Gmail-dot spelling). It prints what it found first. Nothing is deleted.
import { PrismaClient } from "@prisma/client";
const p = new PrismaClient();
const TARGET = "affanayesha010808@gmail.com";
const canon = (e) => {
  const [l0, d0] = e.toLowerCase().trim().split("@");
  let l = l0.split("+")[0]; let d = d0 === "googlemail.com" ? "gmail.com" : d0;
  if (d === "gmail.com") l = l.replace(/\./g, "");
  return `${l}@${d}`;
};

const all = await p.user.findMany({ select: { id: true, name: true, email: true, role: true, createdAt: true, emailCanonical: true } });
const matches = all.filter((u) => u.email && canon(u.email) === canon(TARGET));
console.log(`Accounts matching ${TARGET}: ${matches.length}`);
for (const u of matches) console.log(`  ${u.id} | ${u.name} | ${u.email} | ${u.role} | joined ${u.createdAt.toISOString()}`);

if (matches.length === 0) { console.log("No account found. Nothing changed."); }
else {
  // the oldest matching account is the original one
  const keep = [...matches].sort((a, b) => a.createdAt - b.createdAt)[0];
  if (keep.role !== "ADMIN") {
    await p.user.update({ where: { id: keep.id }, data: { role: "ADMIN", tokenVersion: { increment: 1 } } });
    console.log(`\nRestored ADMIN on ${keep.email} (${keep.id}). Log out and back in.`);
  } else console.log(`\n${keep.email} is already ADMIN.`);
  if (matches.length > 1) console.log("More than one account shares this inbox. The extra one(s) were NOT touched; tell Claude if you want them removed.");
}
await p.$disconnect();
