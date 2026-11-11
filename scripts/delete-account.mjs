// One-off: permanently erase the account for affantfarhan@gmail.com (cascades through profile, attempts, devices, etc.).
import { PrismaClient } from "@prisma/client";
const p = new PrismaClient();
const email = "affantfarhan@gmail.com";
const users = await p.user.findMany({ where: { OR: [{ email }, { emailCanonical: email }] }, select: { id: true, email: true, role: true, stripeCustomerId: true } });
console.log("found:", JSON.stringify(users));
for (const u of users) {
  if (u.role === "ADMIN") { console.log("SKIPPED admin account", u.email); continue; }
  const otp = await p.otpCode.deleteMany({ where: { email: u.email } }).catch(() => ({ count: 0 }));
  await p.user.delete({ where: { id: u.id } });
  console.log("deleted user", u.email, "| otp codes removed:", otp.count, "| stripe customer:", u.stripeCustomerId ?? "none");
}
console.log("remaining:", await p.user.count({ where: { OR: [{ email }, { emailCanonical: email }] } }));
await p.$disconnect();
