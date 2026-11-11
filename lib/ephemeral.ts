import { prisma } from "@/lib/prisma";
import { canonicalEmail } from "@/lib/email-guard";
import { eraseUser } from "@/lib/erasure";

/**
 * Throw-away test accounts: they exist only while the site is open in a browser tab.
 * A heartbeat keeps them alive; closing the last tab erases the account (see /api/ephemeral).
 */
export const EPHEMERAL_EMAILS = ["affantfarhan@gmail.com"];
const CANON = new Set(EPHEMERAL_EMAILS.map((e) => canonicalEmail(e)));
export const isEphemeralEmail = (email?: string | null) => Boolean(email) && CANON.has(canonicalEmail(email!.toLowerCase().trim()));

const STALE_MS = 2 * 60_000;

/** Erase test accounts whose tab is gone (browser crashed, no close signal). Never touches admins. */
export async function sweepEphemeral(): Promise<void> {
  const rows = await prisma.user.findMany({
    where: { emailCanonical: { in: [...CANON] }, role: { not: "ADMIN" } },
    select: { id: true, createdAt: true, pingAt: true },
  });
  for (const u of rows) {
    const last = (u.pingAt ?? u.createdAt).getTime();
    if (Date.now() - last > STALE_MS) await eraseUser(u.id).catch(() => {});
  }
}
