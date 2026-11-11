import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { parseBody, handler } from "@/lib/validation";

export const GET = handler(async () => {
  await requireRole(["ADMIN"]);
  const [studentPlans, institutionPlans] = await Promise.all([
    prisma.subscriptionPlan.findMany({ orderBy: { priceCents: "asc" } }),
    prisma.institutionPlan.findMany({ orderBy: { minSeats: "asc" } }),
  ]);
  return Response.json({ studentPlans, institutionPlans });
});

const updateSchema = z.object({
  planId: z.string(),
  kind: z.enum(["student", "institution"]).default("student"),
  priceCents: z.number().int().min(0).optional(),
  stripeProductId: z.string().nullable().optional(),
  stripePriceId: z.string().nullable().optional(),
  isActive: z.boolean().optional(),
  trialDays: z.number().int().min(0).max(90).optional(),
  features: z.array(z.string()).optional(),
});

/** Update plan pricing / Stripe linkage / trial period / active flag. */
export const PATCH = handler(async (req: Request) => {
  await requireRole(["ADMIN"]);
  const { planId, kind, ...fields } = await parseBody(req, updateSchema);

  if (kind === "institution") {
    const { stripePriceId: _ignored, trialDays: _ignored2, priceCents, ...rest } = fields;
    const plan = await prisma.institutionPlan.update({
      where: { id: planId },
      data: { ...rest, ...(priceCents !== undefined ? { pricePerSeatCents: priceCents } : {}) },
    });
    return Response.json({ plan });
  }

  const plan = await prisma.subscriptionPlan.update({ where: { id: planId }, data: fields });
  return Response.json({ plan });
});
