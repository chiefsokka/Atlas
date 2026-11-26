// READ-ONLY. Lists every account whose name contains one of the search words. Deletes nothing.
import { PrismaClient } from "@prisma/client";
const p = new PrismaClient();
const words = ["affan", "affanayesha", "mendez", "nadia", "yivbvi"];
const PROTECT_EMAILS = ["raphaelchy@gmail.com", "drdewanchoudhury@gmail.com", "atlasmyp@gmail.com", "affantariq010808@gmail.com"];

const users = await p.user.findMany({
  where: { OR: words.map((w) => ({ name: { contains: w, mode: "insensitive" } })) },
  select: { id: true, name: true, email: true, role: true, createdAt: true, stripeCustomerId: true },
  orderBy: { createdAt: "asc" },
});

console.log(`MATCHES: ${users.length}\n`);
for (const u of users) {
  const flags = [];
  if (u.role === "ADMIN") flags.push("ADMIN - would be skipped");
  if (PROTECT_EMAILS.includes((u.email || "").toLowerCase())) flags.push("PROTECTED (yours / supervisor)");
  if (u.stripeCustomerId) flags.push("has Stripe customer");
  console.log(`${u.id} | ${u.name} | ${u.email} | ${u.role} | joined ${u.createdAt.toISOString().slice(0, 10)}${flags.length ? " | " + flags.join("; ") : ""}`);
}
console.log("\nNothing was deleted.");
await p.$disconnect();
