/**
 * Atlas seed script.
 * Seeds ONLY structural data — the 8 MYP subject groups, subscription plans,
 * and a default admin. NO academic content is seeded (admin uploads it).
 *
 * Run: npm run db:seed
 */
import { PrismaClient } from "@prisma/client";
import bcrypt from "bcryptjs";

const prisma = new PrismaClient();

import { allMypSubjects, LEGACY_GROUP_SUBJECT_NAMES } from "../lib/myp-subjects";

const SUBJECTS = allMypSubjects();

// Placeholder prices — update real values in the Stripe dashboard and sync
// stripePriceId/stripeProductId via /admin/subscriptions.
const STUDENT_PLANS = [
  {
    name: "Starter",
    description: "Free-tier access with limited resources and basic analytics.",
    priceCents: 0,
    interval: "month",
    trialDays: 0,
    features: ["Limited free resources", "Basic progress analytics", "1 flashcard deck per subject"],
  },
  {
    name: "Premium Monthly",
    description: "Full resource access, AI tools, study planner, diagnostics.",
    priceCents: 1900, // $19 placeholder
    interval: "month",
    trialDays: 7,
    features: ["All premium content", "AI assistant & coursework checker", "Study planner", "Diagnostic reviews"],
  },
  {
    name: "Premium Annual",
    description: "Everything in Premium, billed yearly (~20% off).",
    priceCents: 18200, // $182 placeholder (~20% off)
    interval: "year",
    trialDays: 7,
    features: ["All premium content", "AI assistant & coursework checker", "Study planner", "Diagnostic reviews", "Save ~20%"],
  },
  {
    name: "Ultimate",
    description: "Everything included plus consultancy discounts.",
    priceCents: 2900, // $29 placeholder
    interval: "month",
    trialDays: 7,
    features: ["Everything in Premium", "Priority AI usage", "Consultancy discounts"],
  },
];

const INSTITUTION_PLANS = [
  { name: "Starter School", pricePerSeatCents: 500, minSeats: 1, maxSeats: 50, features: ["Up to 50 students", "Teacher portal", "Classroom analytics"] },
  { name: "Growth School", pricePerSeatCents: 400, minSeats: 51, maxSeats: 200, features: ["Up to 200 students", "Institution dashboard", "Priority support"] },
  { name: "Large School", pricePerSeatCents: 300, minSeats: 201, maxSeats: 1000, features: ["Up to 1000 students", "SSO readiness", "Dedicated onboarding"] },
  { name: "Enterprise", pricePerSeatCents: 0, minSeats: 1001, maxSeats: null, features: ["Unlimited students", "Custom contract", "Contact sales"] },
];

async function main() {
  console.log("Seeding subjects…");
  for (const s of SUBJECTS) {
    await prisma.subject.upsert({
      where: { name: s.name },
      update: { color: s.color, group: s.group, icon: s.icon, order: s.order },
      create: s,
    });
  }
  // Retire the old group-level rows ("Sciences", "Arts", ...) unless something already hangs off them.
  const keep = new Set(SUBJECTS.map((s) => s.name));
  for (const name of LEGACY_GROUP_SUBJECT_NAMES.filter((n) => !keep.has(n))) {
    const row = await prisma.subject.findUnique({
      where: { name },
      include: { _count: { select: { units: true, pastPapers: true, flashcardDecks: true, books: true, selections: true } } },
    });
    if (!row) continue;
    const used = Object.values(row._count).some((n) => n > 0);
    if (used) console.log(`  kept legacy subject "${name}" (it has content or students)`);
    else await prisma.subject.delete({ where: { id: row.id } });
  }

  console.log("Seeding student plans…");
  for (const p of STUDENT_PLANS) {
    await prisma.subscriptionPlan.upsert({
      where: { name: p.name },
      update: { priceCents: p.priceCents, features: p.features, trialDays: p.trialDays },
      create: p,
    });
  }

  console.log("Seeding institution plans…");
  for (const p of INSTITUTION_PLANS) {
    await prisma.institutionPlan.upsert({
      where: { name: p.name },
      update: { pricePerSeatCents: p.pricePerSeatCents, features: p.features },
      create: p,
    });
  }

  console.log("Seeding default admin…");
  // ADMIN_EMAIL / ADMIN_PASSWORD / ADMIN_NAME override the defaults (use them for any real deployment).
  const adminEmail = (process.env.ADMIN_EMAIL ?? "admin@platform.com").toLowerCase().trim();
  const adminPassword = process.env.ADMIN_PASSWORD;
  if (!adminPassword || adminPassword.length < 12) {
    throw new Error("Set ADMIN_PASSWORD (at least 12 characters) before seeding. There is no default admin password.");
  }
  const passwordHash = await bcrypt.hash(adminPassword, 12);
  await prisma.user.upsert({
    where: { email: adminEmail },
    update: process.env.ADMIN_RESET === "1" ? { passwordHash, role: "ADMIN", mustChangePassword: true } : {},
    create: {
      email: adminEmail,
      name: process.env.ADMIN_NAME ?? "Platform Admin",
      passwordHash,
      role: "ADMIN",
      emailVerified: new Date(),
      mustChangePassword: true, // forced password change on first login
    },
  });

  console.log("Seeding default platform settings…");
  await prisma.platformSetting.upsert({
    where: { key: "ai" },
    update: {},
    create: {
      key: "ai",
      value: {
        model: "claude-sonnet-4-6",
        dailyMessageLimit: 50,
        courseworkCheckLimit: 5,
        systemPromptOverride: null,
      },
    },
  });
  await prisma.platformSetting.upsert({
    where: { key: "branding" },
    update: {},
    create: {
      key: "branding",
      value: { platformName: "Atlas", tagline: "The smartest way to prepare for MYP." },
    },
  });
  await prisma.platformSetting.upsert({
    where: { key: "features" },
    update: {},
    create: {
      key: "features",
      value: { aiAssistant: true, courseworkChecker: true, diagnostics: true, consultancy: true, mockExams: true },
    },
  });

  console.log("Seed complete. NO academic content was seeded by design.");
}

main()
  .catch((e) => {
    console.error(e);
    process.exit(1);
  })
  .finally(() => prisma.$disconnect());
