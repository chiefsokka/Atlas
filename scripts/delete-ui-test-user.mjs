// Removes the throwaway account created while testing the new UI.
import { PrismaClient } from "@prisma/client";
const p = new PrismaClient();
const email = "uitest.student@atlas.test";
const r = await p.user.deleteMany({ where: { email } });
console.log("deleted users:", r.count);
await p.$disconnect();
