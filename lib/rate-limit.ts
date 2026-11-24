/**
 * Simple in-memory sliding-window rate limiter.
 * ARCHITECTURE: for multi-instance production, swap the Map for Redis
 * (REDIS_URL is already provisioned in docker-compose). The interface is
 * deliberately async to make that swap drop-in.
 */
const buckets = new Map<string, number[]>();
let lastSweep = 0;
const MAX_WINDOW_MS = 3_600_000;

/** Drop keys whose hits have all expired so the Map can't grow without bound. */
function sweep(now: number) {
  if (now - lastSweep < 60_000) return;
  lastSweep = now;
  buckets.forEach((hits, key) => {
    if (hits.length === 0 || hits[hits.length - 1] < now - MAX_WINDOW_MS) buckets.delete(key);
  });
}

export async function rateLimit(opts: {
  key: string;
  limit: number;
  windowMs: number;
}): Promise<{ allowed: boolean; remaining: number }> {
  const now = Date.now();
  sweep(now);
  const windowStart = now - opts.windowMs;
  const hits = (buckets.get(opts.key) ?? []).filter((t) => t > windowStart);
  if (hits.length >= opts.limit) {
    buckets.set(opts.key, hits);
    return { allowed: false, remaining: 0 };
  }
  hits.push(now);
  buckets.set(opts.key, hits);
  return { allowed: true, remaining: opts.limit - hits.length };
}

/**
 * Limits that must hold across every server instance (sign-in, codes, AI endpoints, anything that costs money or can be
 * brute-forced) are counted in the database instead of in this instance's memory. Serverless hosts start many instances,
 * so the in-memory counter alone could be sidestepped just by sending requests faster than one instance sees them.
 * The counters live in PlatformSetting rows named "rl:<key>" (no schema change); /api/cron/purge deletes stale ones.
 */
const SHARED_PREFIXES = [
  "login:", "signup:", "otp-", "pw-", "devices:", "pip:", "export:", "mockwebhook:", "ptsubmit:",
  "attempt:", "chgpw:", "join:", "launch:", "coursework:", "chat:",
  // AI-backed and code-guessing endpoints
  "pw-tv:", "idv:", "diagnostic:", "check:", "funfact:", "perfreport:", "ppideas:", "pipq:", "ptest:", "studyplan:",
];

/** Fixed-window counter in one atomic statement. Returns the hit count for this window, or null if the database is unreachable. */
async function sharedHit(key: string, windowMs: number): Promise<number | null> {
  const now = Date.now();
  const end = now + windowMs;
  try {
    const { prisma } = await import("@/lib/prisma");
    const rows = await prisma.$queryRaw<{ c: number }[]>`
      INSERT INTO "PlatformSetting" ("key", "value", "updatedAt")
      VALUES (${"rl:" + key}, jsonb_build_object('c', 1, 't', (${String(end)}::text)::bigint), now())
      ON CONFLICT ("key") DO UPDATE SET
        "value" = CASE
          WHEN ("PlatformSetting"."value"->>'t')::bigint < (${String(now)}::text)::bigint
            THEN jsonb_build_object('c', 1, 't', (${String(end)}::text)::bigint)
          ELSE jsonb_build_object('c', (("PlatformSetting"."value"->>'c')::int) + 1, 't', ("PlatformSetting"."value"->>'t')::bigint)
        END,
        "updatedAt" = now()
      RETURNING ("value"->>'c')::int AS c`;
    return rows[0]?.c ?? null;
  } catch (err) {
    console.error("[rate-limit] shared store unavailable, using memory:", err);
    return null;
  }
}

/** Throws a 429 Response when over limit — use at the top of API routes. */
export async function enforceRateLimit(key: string, limit = 30, windowMs = 60_000) {
  if (SHARED_PREFIXES.some((p) => key.startsWith(p))) {
    const hits = await sharedHit(key, windowMs);
    if (hits !== null) {
      if (hits > limit) throw Response.json({ error: "Too many requests" }, { status: 429 });
      return;
    }
  }
  const { allowed } = await rateLimit({ key, limit, windowMs });
  if (!allowed) {
    throw Response.json({ error: "Too many requests" }, { status: 429 });
  }
}

/**
 * Best-effort caller identity. Prefers the forwarded IP; when no IP header is present (so everyone would otherwise
 * share one "unknown" bucket and a single heavy user could lock the rest out) it falls back to a hash of the
 * User-Agent + Accept-Language so unrelated clients land in different buckets.
 */
export function clientIp(req: Request): string {
  // Behind Cloudflare the real visitor address is cf-connecting-ip. It can be forged on a site that is not proxied,
  // so it is only trusted once TRUST_CF_IP=1 is set in the environment (after the domain is proxied).
  const cf = process.env.TRUST_CF_IP === "1" ? req.headers.get("cf-connecting-ip")?.trim() : "";
  const ip = cf || req.headers.get("x-forwarded-for")?.split(",")[0]?.trim() || req.headers.get("x-real-ip")?.trim();
  if (ip) return ip;
  const sig = `${req.headers.get("user-agent") ?? ""}|${req.headers.get("accept-language") ?? ""}`;
  let h = 5381;
  for (let i = 0; i < sig.length; i++) h = ((h << 5) + h + sig.charCodeAt(i)) | 0;
  return `anon-${(h >>> 0).toString(36)}`;
}
