import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireAuth } from "@/lib/auth";
import { parseBody, handler } from "@/lib/validation";
import { issueOtp, verifyOtp } from "@/lib/otp";
import { cleanSchool } from "@/lib/school";

export const GET = handler(async () => {
  const s = await requireAuth();
  const me = await prisma.user.findUnique({
    where: { id: s.user.id },
    select: {
      email: true, name: true, role: true, package: true, deviceLimit: true, school: true, schoolCountry: true, twoFactorEnabled: true, marketingOptOut: true, subscriptionStatus: true, createdAt: true,
      devices: { where: { revokedAt: null, lastSeenAt: { gt: new Date(Date.now() - 30 * 86400_000) } }, select: { id: true, deviceId: true, label: true, lastSeenAt: true }, orderBy: { lastSeenAt: "desc" } },
    },
  });
  return Response.json({ me });
});

const patch = z.object({
  marketingOptOut: z.boolean().optional(),
  twoFactor: z.boolean().optional(),
  code: z.string().regex(/^\d{4}$/).optional(),
  revokeDeviceId: z.string().optional(),
  school: z.string().max(200).optional(),
  schoolCountry: z.string().max(100).nullable().optional(),
});

/** Preferences. Turning 2-step login OFF needs a fresh emailed code; turning it on does not. */
export const PATCH = handler(async (req: Request) => {
  const s = await requireAuth();
  const d = await parseBody(req, patch);
  const data: { marketingOptOut?: boolean; twoFactorEnabled?: boolean; school?: string; schoolCountry?: string | null } = {};
  if (d.marketingOptOut !== undefined) data.marketingOptOut = d.marketingOptOut;
  if (d.school !== undefined) {
    const sc = cleanSchool(d.school, d.schoolCountry);
    if (!sc) return Response.json({ error: "Choose a school from the list, or Other." }, { status: 400 });
    data.school = sc.school; data.schoolCountry = sc.schoolCountry;
  }
  if (d.twoFactor !== undefined) {
    if (d.twoFactor === false) {
      const me = await prisma.user.findUnique({ where: { id: s.user.id }, select: { email: true, twoFactorEnabled: true } });
      if (me?.twoFactorEnabled) {
        if (!d.code) {
          const r = await issueOtp(me.email, "LOGIN");
          if (!r.ok) return Response.json({ error: r.error }, { status: 429 });
          return Response.json({ needsCode: true });
        }
        if (!(await verifyOtp(me.email, "LOGIN", d.code))) return Response.json({ error: "That code isn't right, or it has expired." }, { status: 400 });
      }
    }
    data.twoFactorEnabled = d.twoFactor;
  }
  if (Object.keys(data).length) await prisma.user.update({ where: { id: s.user.id }, data });
  if (d.revokeDeviceId) {
    await prisma.userDevice.updateMany({ where: { userId: s.user.id, id: d.revokeDeviceId }, data: { revokedAt: new Date() } });
  }
  return Response.json({ ok: true });
});
