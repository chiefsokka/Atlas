import { z } from "zod";
import { prisma } from "@/lib/prisma";
import { requireRole } from "@/lib/auth";
import { parseBody, handler } from "@/lib/validation";

/** Platform settings: branding, feature flags, AI config (model, limits, prompts). */
export const GET = handler(async () => {
  await requireRole(["ADMIN"]);
  const settings = await prisma.platformSetting.findMany();
  return Response.json({
    // "rl:" rows are internal rate-limit counters, not settings
    settings: Object.fromEntries(settings.filter((s) => !s.key.startsWith("rl:")).map((s) => [s.key, s.value])),
  });
});

const schema = z.object({
  key: z.string().min(1).max(50).refine((k) => !k.startsWith("rl:"), "Reserved key"),
  value: z.record(z.unknown()),
});

export const PUT = handler(async (req: Request) => {
  await requireRole(["ADMIN"]);
  const { key, value } = await parseBody(req, schema);
  const setting = await prisma.platformSetting.upsert({
    where: { key },
    update: { value: value as object },
    create: { key, value: value as object },
  });
  return Response.json({ setting });
});
