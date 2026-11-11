// One-off: put every STUDENT account on the free plan. Clears trials, subject plans and package flags.
// Paid Stripe subscriptions are NOT touched here (so nobody who really paid loses access): pass --include-paid to wipe those rows too.
import { PrismaClient } from "@prisma/client";
const prisma = new PrismaClient();
const includePaid = process.argv.includes("--include-paid");
const students = { role: "STUDENT" };
const plans = await prisma.subjectPlan.deleteMany({ where: { user: students, ...(includePaid ? {} : { stripeSubscriptionId: null }) } });
const paid = includePaid ? [] : (await prisma.subjectPlan.findMany({ where: { user: students }, select: { userId: true }, distinct: ["userId"] })).map((p) => p.userId);
const users = await prisma.user.updateMany({
  where: { ...students, id: { notIn: paid } },
  data: { subscriptionStatus: "NONE", trialEndsAt: null, package: "FREE" },
});
console.log(`RESET_DONE students=${users.count} plansRemoved=${plans.count} keptPaid=${paid.length}`);
await prisma.$disconnect();
