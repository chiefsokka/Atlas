import crypto from "crypto";
import { prisma } from "@/lib/prisma";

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

/** Mail providers anyone can sign up for. A teacher writing from one of these needs extra checking by the admin. */
const FREE_MAIL = new Set([
  "gmail.com", "googlemail.com", "yahoo.com", "yahoo.co.uk", "outlook.com", "hotmail.com", "hotmail.co.uk", "live.com", "msn.com",
  "icloud.com", "me.com", "aol.com", "proton.me", "protonmail.com", "gmx.com", "gmx.net", "mail.com", "yandex.com", "zoho.com",
]);
export function isFreeMailAddress(email: string): boolean {
  return FREE_MAIL.has(email.split("@")[1]?.toLowerCase() ?? "");
}
