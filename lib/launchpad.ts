import crypto from "crypto";

/**
 * Launchpad is the separate mock-exam simulator (its own site and database). Atlas never copies its code: it links to it.
 * Both sides share LAUNCHPAD_SSO_SECRET. Atlas signs a short-lived token for the signed-in student; Launchpad checks it,
 * links or creates the matching Launchpad account by email, and opens the exam (in Safe Exam Browser when the exam requires it).
 */
export const LAUNCHPAD_URL = (process.env.LAUNCHPAD_URL || "https://practice-exams-dusky.vercel.app").replace(/\/$/, "");

function secret() {
  const s = process.env.LAUNCHPAD_SSO_SECRET;
  if (!s) throw Response.json({ error: "Launchpad is not connected yet." }, { status: 503 });
  return s;
}

const b64 = (s: string) => Buffer.from(s).toString("base64url");
const sign = (data: string) => crypto.createHmac("sha256", secret()).update(data).digest("hex");

/** Ten-minute, single-use sign-in token for one student (and optionally one exam). */
export function signLaunchToken(user: { id: string; email: string; name?: string | null }, assignmentId?: string) {
  const payload = b64(JSON.stringify({ sub: user.id, email: user.email, name: user.name ?? "", aid: assignmentId ?? null, jti: crypto.randomUUID(), exp: Date.now() + 10 * 60_000 }));
  return `${payload}.${sign(payload)}`;
}

/** Signed server-to-server GET (bundle list, results). The signature covers the path and timestamp. */
export async function launchpadGet<T>(path: string): Promise<T> {
  const ts = String(Date.now());
  const res = await fetch(`${LAUNCHPAD_URL}${path}`, {
    headers: { "x-atlas-timestamp": ts, "x-atlas-signature": sign(`${ts}.${path}`) },
    cache: "no-store",
  });
  if (!res.ok) throw Response.json({ error: "Launchpad did not answer. Try again shortly." }, { status: 502 });
  return (await res.json()) as T;
}

/** Signed server-to-server POST. The signature covers the timestamp, path and a hash of the body. */
export async function launchpadPost<T>(path: string, body: unknown): Promise<T> {
  const ts = String(Date.now());
  const raw = JSON.stringify(body);
  const res = await fetch(`${LAUNCHPAD_URL}${path}`, {
    method: "POST",
    headers: { "content-type": "application/json", "x-atlas-timestamp": ts, "x-atlas-signature": sign(`${ts}.${path}.${crypto.createHash("sha256").update(raw).digest("hex")}`) },
    body: raw,
    cache: "no-store",
  });
  if (!res.ok) throw Response.json({ error: "Launchpad did not answer. Try again shortly." }, { status: 502 });
  return (await res.json()) as T;
}

/** Links (and creates where missing) Launchpad accounts for these Atlas students, matched by email. */
export const syncStudentsToLaunchpad = (users: { id: string; email: string; name: string | null }[]) =>
  launchpadPost<{ linked: number; skipped: { email: string; reason: string }[] }>("/api/atlas/sync-users", { users: users.map((u) => ({ id: u.id, email: u.email, name: u.name ?? "" })) });

export interface BundleExam {
  assignmentId: string;
  title: string;
  subject: string;
  durationMinutes: number;
  requireSeb: boolean;
}
