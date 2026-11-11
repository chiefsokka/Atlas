import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { parseBody, handler } from "@/lib/validation";
import { setAdminPlan } from "@/lib/billing";

export const dynamic = "force-dynamic";

/** A student's subjects with the plan they have on each. */
export const GET = handler(async (req: Request) => {
  await requireRole(["ADMIN"]);
  const userId = new URL(req.url).searchParams.get("userId");
  if (!userId) return Response.json({ error: "userId required" }, { status: 400 });
  const [sel, plans] = await Promise.all([
    prisma.subjectSelection.findMany({ where: { studentProfile: { userId } }, select: { subject: { select: { id: true, name: true } } } }),
    prisma.subjectPlan.findMany({ where: { userId }, select: { subjectId: true, tier: true, status: true, stripeSubscriptionId: true, subject: { select: { id: true, name: true } } } }),
  ]);
  const map = new Map<string, { id: string; name: string; tier: string; viaStripe: boolean }>();
  for (const s of sel) map.set(s.subject.id, { ...s.subject, tier: "FREE", viaStripe: false });
  for (const p of plans) map.set(p.subjectId, { ...p.subject, tier: p.tier, viaStripe: Boolean(p.stripeSubscriptionId) });
  return Response.json({ subjects: [...map.values()].sort((a, b) => a.name.localeCompare(b.name)) });
});

/** Set a student's plan on one subject, or "ALL" of their subjects. */
export const PATCH = handler(async (req: Request) => {
  await requireRole(["ADMIN"]);
  const { userId, subjectId, tier } = await parseBody(req, z.object({ userId: z.string(), subjectId: z.string(), tier: z.enum(["FREE", "PLUS", "PRO"]) }));
  await setAdminPlan(userId, subjectId, tier);
  return Response.json({ ok: true });
});
