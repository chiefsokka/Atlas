import { auth, hasPremiumAccess } from "@/lib/auth";

/**
 * Paywall check — the single gate for premium content.
 *
 * Flow:
 * 1. Content item has `isPremium: true`
 * 2. Check session subscriptionStatus (+ trial expiry)
 * 3. No access → throw 403 `{ paywalled: true }`
 * 4. Frontend intercepts 403+paywalled and renders <PaywallModal />
 *
 * Teachers/admins always pass (they need to preview content).
 */
export async function withPaywallCheck<T extends { isPremium: boolean }>(item: T): Promise<T> {
  if (!item.isPremium) return item;

  const session = await auth();
  if (!session?.user) {
    throw Response.json({ error: "Unauthorized", paywalled: true }, { status: 401 });
  }
  // Admins and VERIFIED teachers preview everything; students need a plan; an unverified "teacher" gets no free access.
  if (await hasPremiumAccess(session.user)) return item;

  throw Response.json(
    { error: "This content requires a premium subscription.", paywalled: true },
    { status: 403 }
  );
}

/**
 * List variant: instead of blocking, mark locked items so the UI can render
 * lock badges. Strips premium-only fields (URLs) from locked items.
 */
export function markLocked<T extends { isPremium: boolean }>(
  items: T[],
  canAccessPremium: boolean,
  premiumFields: (keyof T)[] = []
): (T & { locked: boolean })[] {
  return items.map((item) => {
    const locked = item.isPremium && !canAccessPremium;
    const copy: T & { locked: boolean } = { ...item, locked };
    if (locked) {
      for (const f of premiumFields) {
        (copy as Record<keyof T, unknown>)[f] = null;
      }
    }
    return copy;
  });
}
