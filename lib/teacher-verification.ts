import crypto from "crypto";
import { prisma } from "@/lib/prisma";
import { notify } from "@/lib/activity";
import { sendEmail, teacherApprovedEmail } from "@/lib/email";
import { SITE_URL } from "@/lib/site";

/**
 * Teacher verification.
 *
 * Anyone can register as a teacher, but a teacher account does nothing (no classrooms, no free premium content) until an
 * admin approves it. The flow:
 *   1. The teacher signs up and confirms their email as usual. A personal code (ATL-XXXXXX) is created for them.
 *   2. They sign in and see it on the "waiting for verification" page, which is the only place it is shown.
 *   3. They email that code to the Atlas contact address FROM their school or work email address.
 *   4. An admin checks that the message really comes from a school / work address and that the code matches, then types the
 *      code from the email into the admin screen to approve. The code is never shown to admins in the list, so approval
 *      cannot be clicked through without the email.
 *
 * Stored as a PlatformSetting row "teacher:<userId>" (no schema change). A teacher with NO row (accounts that existed before
 * this feature, or teachers created by an admin) counts as approved.
 */
export type VerificationStatus = "PENDING" | "APPROVED" | "REJECTED";

export interface TeacherVerification {
  status: VerificationStatus;
  code: string;
  requestedAt: string;
  decidedAt?: string;
  decidedBy?: string;
  note?: string;
  /** How the approval happened: the AI ID check, or an admin. */
  method?: "AI" | "ADMIN";
  /** Result of the latest ID-card check. The image itself is never stored. */
  idCheck?: { at: string; result: "APPROVED" | "SENT_FOR_REVIEW"; reason: string };
}

export const teacherKey = (userId: string) => `teacher:${userId}`;

// no 0/O/1/I/L: the code is read out of an email and typed back in
const ALPHABET = "ABCDEFGHJKMNPQRSTUVWXYZ23456789";
export function newVerificationCode(): string {
  let s = "";
  for (let i = 0; i < 6; i++) s += ALPHABET[crypto.randomInt(0, ALPHABET.length)];
  return `ATL-${s}`;
}

export function normaliseCode(input: string): string {
  return input.trim().toUpperCase().replace(/\s+/g, "");
}

export async function getVerification(userId: string): Promise<TeacherVerification | null> {
  const row = await prisma.platformSetting.findUnique({ where: { key: teacherKey(userId) } });
  return (row?.value as unknown as TeacherVerification | undefined) ?? null;
}

/** True when this teacher has a verification record that is not APPROVED. No record means approved (legacy / admin-made). */
export async function isTeacherPending(userId: string): Promise<boolean> {
  const v = await getVerification(userId);
  return Boolean(v && v.status !== "APPROVED");
}

export async function createVerification(userId: string): Promise<TeacherVerification> {
  const value: TeacherVerification = { status: "PENDING", code: newVerificationCode(), requestedAt: new Date().toISOString() };
  await prisma.platformSetting.upsert({
    where: { key: teacherKey(userId) },
    update: { value: value as unknown as object },
    create: { key: teacherKey(userId), value: value as unknown as object },
  });
  return value;
}

export async function setVerification(userId: string, patch: Partial<TeacherVerification>): Promise<TeacherVerification | null> {
  const current = await getVerification(userId);
  if (!current) return null;
  const value = { ...current, ...patch };
  await prisma.platformSetting.update({ where: { key: teacherKey(userId) }, data: { value: value as unknown as object } });
  return value;
}

/* ── Signed review links (emailed to the admin) ───────────────────────────────────────────────────────────────────────
 * A link carries the teacher's id, an expiry and an HMAC of (id, current code, expiry). It cannot be forged without the
 * server secret, stops working when the teacher's code changes or after 14 days, and only opens a confirmation page: the
 * decision itself is a button press (POST), so mail scanners that pre-open links can never approve anyone by accident. */
const LINK_TTL_MS = 14 * 24 * 3600_000;
function linkSecret(): string {
  return process.env.NEXTAUTH_SECRET || process.env.AUTH_SECRET || "";
}
function sign(userId: string, code: string, exp: number): string {
  return crypto.createHmac("sha256", linkSecret()).update(`tv|${userId}|${code}|${exp}`).digest("base64url");
}
/** Query-string params for a review link, or null if the server has no secret configured. */
export function reviewLinkParams(userId: string, code: string): { u: string; e: string; s: string } | null {
  if (!linkSecret()) return null;
  const exp = Date.now() + LINK_TTL_MS;
  return { u: userId, e: String(exp), s: sign(userId, code, exp) };
}
export function reviewLinkValid(userId: string, code: string, e: string, s: string): "ok" | "expired" | "invalid" {
  if (!linkSecret() || !userId || !e || !s) return "invalid";
  const exp = Number(e);
  if (!Number.isFinite(exp)) return "invalid";
  const want = Buffer.from(sign(userId, code, exp));
  const got = Buffer.from(s);
  if (want.length !== got.length || !crypto.timingSafeEqual(want, got)) return "invalid";
  return Date.now() > exp ? "expired" : "ok";
}

/**
 * The one place a teacher gets approved (AI check, admin button, emailed link). Marks them approved, adds the in-app
 * notification and emails them that they're in. Safe to call twice: an already-approved teacher is left alone.
 */
export async function approveTeacher(
  userId: string,
  by: { decidedBy: string; method: "AI" | "ADMIN"; idCheck?: TeacherVerification["idCheck"] }
): Promise<{ ok: true; already?: boolean } | { ok: false; error: string; status: number }> {
  const v = await getVerification(userId);
  if (!v) return { ok: false, error: "That teacher has no verification request.", status: 404 };
  if (v.status === "APPROVED") return { ok: true, already: true };
  const teacher = await prisma.user.findUnique({ where: { id: userId }, select: { role: true, emailVerified: true, name: true, email: true } });
  if (!teacher || teacher.role !== "TEACHER") return { ok: false, error: "That account isn't a teacher.", status: 400 };
  if (!teacher.emailVerified) return { ok: false, error: "This teacher hasn't confirmed their email address yet.", status: 400 };

  await setVerification(userId, {
    status: "APPROVED", decidedAt: new Date().toISOString(), decidedBy: by.decidedBy, method: by.method, note: undefined,
    ...(by.idCheck ? { idCheck: by.idCheck } : {}),
  });
  await notify(userId, "Your teacher account is verified", "You can now create classrooms and use the teacher tools.", "/teacher/dashboard");
  const mail = teacherApprovedEmail(teacher.name, SITE_URL);
  // never let a mail problem undo the approval
  await sendEmail({ to: teacher.email, subject: mail.subject, html: mail.html, text: mail.text }).catch(() => false);
  return { ok: true };
}

export async function rejectTeacher(userId: string, decidedBy: string, note?: string): Promise<boolean> {
  const v = await getVerification(userId);
  if (!v) return false;
  await setVerification(userId, { status: "REJECTED", decidedAt: new Date().toISOString(), decidedBy, note });
  await notify(userId, "Teacher verification not approved", note ?? "Email us if you think this is a mistake.", "/teacher-pending");
  return true;
}

/** Mail providers anyone can sign up for. A teacher writing from one of these needs extra checking by the admin. */
const FREE_MAIL = new Set([
  "gmail.com", "googlemail.com", "yahoo.com", "yahoo.co.uk", "outlook.com", "hotmail.com", "hotmail.co.uk", "live.com", "msn.com",
  "icloud.com", "me.com", "aol.com", "proton.me", "protonmail.com", "gmx.com", "gmx.net", "mail.com", "yandex.com", "zoho.com",
]);
export function isFreeMailAddress(email: string): boolean {
  return FREE_MAIL.has(email.split("@")[1]?.toLowerCase() ?? "");
}
