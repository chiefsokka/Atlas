import { prisma } from "@/lib/prisma";
import { tierMap } from "@/lib/entitlement";

type SessionUser = Parameters<typeof tierMap>[0];

/**
 * Exemplar access by plan:
 *   Free and Plus -> exactly one exemplar (the oldest one in the library, so the free sample never changes as new ones are added)
 *   Pro (in any subject) -> every exemplar
 * Staff (admins, institution admins, verified teachers) see everything.
 * Returns a function: given an exemplar id, can this user open it?
 */
export async function exemplarAccess(user: SessionUser): Promise<(exemplarId: string) => boolean> {
  const m = await tierMap(user);
  const pro = m.all !== null || Object.values(m.bySubject).some((t) => t === "PRO");
  if (pro) return () => true;
  const first = await prisma.exemplar.findFirst({ orderBy: [{ createdAt: "asc" }, { id: "asc" }], select: { id: true } });
  return (id: string) => id === first?.id;
}

/** Stored paths look like "/exemplars/<name>.pdf" (kept in the database); the file itself is only served by the gated route. */
export function exemplarDownloadUrl(fileUrl: string): string {
  const m = /^\/exemplars\/([a-z0-9-]+\.pdf)$/i.exec(fileUrl);
  return m ? `/api/exemplars/file/${m[1]}` : fileUrl;
}
