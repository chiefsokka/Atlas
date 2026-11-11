import bcrypt from "bcryptjs";
import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { parseBody, handler } from "@/lib/validation";
import { enforceRateLimit, clientIp } from "@/lib/rate-limit";

const schema = z.object({ email: z.string().email(), password: z.string().min(1), revokeId: z.string().optional() });

/**
 * Used by the login screen when the 3-device limit is hit. Proves the password, lists the devices the account is
 * signed in on, and can sign one of them out so this device can take its place.
 */
export const POST = handler(async (req: Request) => {
  await enforceRateLimit(`devices:${clientIp(req)}`, 15, 60_000);
  const { email, password, revokeId } = await parseBody(req, schema);
  const user = await prisma.user.findUnique({ where: { email: email.toLowerCase().trim() }, select: { id: true, passwordHash: true, deviceLimit: true } });
  if (!user?.passwordHash || !(await bcrypt.compare(password, user.passwordHash))) {
    return Response.json({ error: "Invalid email or password." }, { status: 401 });
  }
  if (revokeId) await prisma.userDevice.updateMany({ where: { id: revokeId, userId: user.id }, data: { revokedAt: new Date() } });
  const devices = await prisma.userDevice.findMany({
    where: { userId: user.id, revokedAt: null, lastSeenAt: { gt: new Date(Date.now() - 30 * 86_400_000) } },
    select: { id: true, label: true, lastSeenAt: true },
    orderBy: { lastSeenAt: "desc" },
  });
  return Response.json({ devices, limit: user.deviceLimit });
});
