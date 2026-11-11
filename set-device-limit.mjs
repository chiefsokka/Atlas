import { PrismaClient } from "@prisma/client";
const prisma = new PrismaClient();
const email = "affantariq010808@gmail.com";
try {
  const r = await prisma.user.updateMany({ where: { email }, data: { deviceLimit: 0 } });
  console.log("Set unlimited devices for", email, "- accounts updated:", r.count);
} catch (e) { console.log("ERROR:", e.message); }
await prisma.$disconnect();
