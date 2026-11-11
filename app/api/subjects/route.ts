import { prisma } from "@/lib/prisma";
import { handler } from "@/lib/validation";

// Subjects change at runtime (admins add them), so this must never be prerendered at build time or cached.
export const dynamic = "force-dynamic";
export const revalidate = 0;

/** Public: list all subjects (used by signup/onboarding and marketing). */
export const GET = handler(async () => {
  const subjects = await prisma.subject.findMany({
    orderBy: [{ order: "asc" }, { name: "asc" }],
    select: { id: true, name: true, group: true, color: true, icon: true },
  });
  return Response.json({ subjects }, { headers: { "Cache-Control": "no-store" } });
});
