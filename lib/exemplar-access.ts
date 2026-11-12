import { prisma } from "@/lib/prisma";
import { tierMap, tierFor, hasAnyPro } from "@/lib/entitlement";

type SessionUser = Parameters<typeof tierMap>[0];

/** Exemplar PDFs are a Pro feature: Pro in that subject, or Pro in any subject when the exemplar's subject is not a catalogue subject. */
export async function exemplarAccess(user: SessionUser) {
  const [m, subs] = await Promise.all([tierMap(user), prisma.subject.findMany({ select: { id: true, name: true } })]);
  const idByName = new Map(subs.map((s) => [s.name.toLowerCase(), s.id]));
  return (subjectName: string) => {
    const sid = idByName.get(subjectName.toLowerCase());
    return sid ? tierFor(m, sid) === "PRO" : hasAnyPro(m);
  };
}

/** Stored paths look like "/exemplars/<name>.pdf" (kept in the database); the file itself is only served by the gated route. */
export function exemplarDownloadUrl(fileUrl: string): string {
  const m = /^\/exemplars\/([a-z0-9-]+\.pdf)$/i.exec(fileUrl);
  return m ? `/api/exemplars/file/${m[1]}` : fileUrl;
}
