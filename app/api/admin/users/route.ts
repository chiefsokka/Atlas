import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { parseBody, handler } from "@/lib/validation";
import { setAdminPlan } from "@/lib/billing";

export const GET = handler(async (req: Request) => {
  await requireRole(["ADMIN"]);
  const url = new URL(req.url);
  const role = url.searchParams.get("role");
  const q = url.searchParams.get("q");
  const page = Math.max(1, Number(url.searchParams.get("page") ?? 1));
  const pageSize = 50;

  const where = {
    ...(role ? { role: role as never } : {}),
    ...(q
      ? { OR: [{ email: { contains: q, mode: "insensitive" as const } }, { name: { contains: q, mode: "insensitive" as const } }] }
      : {}),
  };

  const [users, total] = await Promise.all([
    prisma.user.findMany({
      where,
      select: {
        id: true,
        email: true,
        name: true,
        role: true,
        subscriptionStatus: true,
        package: true,
        deviceLimit: true,
        school: true,
        schoolCountry: true,
        createdAt: true,
        institution: { select: { name: true } },
        _count: { select: { devices: { where: { revokedAt: null, lastSeenAt: { gt: new Date(Date.now() - 30 * 86_400_000) } } } } },
      },
      orderBy: { createdAt: "desc" },
      skip: (page - 1) * pageSize,
      take: pageSize,
    }),
    prisma.user.count({ where }),
  ]);

  const rows = users.map(({ _count, ...u }) => ({ ...u, devices: _count.devices }));
  return Response.json({ users: rows, total, page, pageSize });
});

const updateSchema = z.object({
  userId: z.string(),
  role: z.enum(["STUDENT", "TEACHER", "ADMIN", "INSTITUTION_ADMIN"]).optional(),
  subscriptionStatus: z.enum(["NONE", "TRIALING", "ACTIVE", "PAST_DUE", "CANCELED"]).optional(),
  institutionId: z.string().nullable().optional(),
  package: z.enum(["FREE", "PREMIUM", "PRO"]).optional(),
  resetDevices: z.boolean().optional(),
  deviceLimit: z.number().int().min(0).max(100).optional(), // 0 = unlimited
});

export const PATCH = handler(async (req: Request) => {
  await requireRole(["ADMIN"]);
  const data = await parseBody(req, updateSchema);
  const { userId, resetDevices, ...fields } = data;
  if (resetDevices) {
    await prisma.userDevice.updateMany({ where: { userId, revokedAt: null }, data: { revokedAt: new Date() } });
    await prisma.user.update({ where: { id: userId }, data: { tokenVersion: { increment: 1 } } });
    if (!Object.keys(fields).length) return Response.json({ ok: true });
  }
  // Plans live per subject (SubjectPlan). A package choice here applies that plan to all of the student's subjects.
  const { package: pkg, ...rest } = fields;
  if (pkg) await setAdminPlan(userId, "ALL", pkg === "PREMIUM" ? "PLUS" : pkg);
  const user = await prisma.user.update({ where: { id: userId }, data: rest });
  return Response.json({ user: { id: user.id, role: user.role, subscriptionStatus: user.subscriptionStatus, package: user.package } });
});
