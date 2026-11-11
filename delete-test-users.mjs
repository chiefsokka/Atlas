import { PrismaClient } from "@prisma/client";
const prisma = new PrismaClient();
const emails = ["farhanapoly@gmail.com"];
try {
  const found = await prisma.user.findMany({ where: { email: { in: emails } }, select: { email: true } });
  console.log("Found:", found.map((u) => u.email).join(", ") || "none");
  const r = await prisma.user.deleteMany({ where: { email: { in: emails } } });
  console.log("Deleted users:", r.count);
  const o = await prisma.otpCode.deleteMany({ where: { email: { in: emails } } });
  console.log("Deleted codes:", o.count);
} catch (e) {
  console.log("ERROR:", e.message);
}
await prisma.$disconnect();
