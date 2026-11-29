// READ-ONLY. Shows accounts that signed in with Google, plus every account sharing the same inbox. Changes nothing.
import { PrismaClient } from "@prisma/client";
const p = new PrismaClient();

const links = await p.account.findMany({
  where: { provider: "google" },
  select: { userId: true, user: { select: { id: true, name: true, email: true, role: true, createdAt: true } } },
});
console.log(`GOOGLE-LINKED ACCOUNTS: ${links.length}\n`);
for (const l of links) {
  const u = l.user;
  console.log(`${u.id} | ${u.name} | ${u.email} | ${u.role} | joined ${u.createdAt.toISOString()}`);
}

console.log("\nADMINS:");
for (const u of await p.user.findMany({ where: { role: "ADMIN" }, select: { id: true, name: true, email: true, createdAt: true } })) {
  console.log(`${u.id} | ${u.name} | ${u.email} | joined ${u.createdAt.toISOString().slice(0, 10)}`);
}

console.log("\nACCOUNTS WITH 'affan' IN THE EMAIL:");
for (const u of await p.user.findMany({ where: { email: { contains: "affan", mode: "insensitive" } }, select: { id: true, name: true, email: true, role: true, createdAt: true } })) {
  console.log(`${u.id} | ${u.name} | ${u.email} | ${u.role} | joined ${u.createdAt.toISOString()}`);
}
console.log("\nNothing was changed.");
await p.$disconnect();
