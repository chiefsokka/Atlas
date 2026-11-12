import crypto from "crypto";
import { prisma } from "@/lib/prisma";
import { sendEmail, otpEmail } from "@/lib/email";
import * as emailMod from "@/lib/email";
import type { OtpPurpose } from "@prisma/client";

/**
 * One-time codes sent by email. 4 digits, valid 10 minutes, 5 tries per code, a new code at most every 30 seconds
 * and 5 per hour per address. Codes are stored only as a keyed hash. State lives in the database, so it works
 * across serverless instances.
 */
const TTL_MS = 10 * 60_000;
const MAX_TRIES = 5;
const COOLDOWN_MS = 30_000;
const PER_HOUR = 5;
/** Total wrong guesses allowed per address and purpose per hour, across ALL codes issued in that hour (a 4-digit code must not be guessable by asking for fresh codes). */
const MAX_GUESSES_PER_HOUR = 15;

const LABEL: Record<OtpPurpose, string> = {
  SIGNUP: "confirm your email address",
  LOGIN: "log in to Atlas",
  DELETE: "delete your Atlas account",
};

const hash = (email: string, purpose: string, code: string) => {
  const secret = process.env.NEXTAUTH_SECRET;
  if (!secret) throw new Error("NEXTAUTH_SECRET is not set");
  return crypto.createHmac("sha256", secret).update(`${email}|${purpose}|${code}`).digest("hex");
};

export async function issueOtp(emailRaw: string, purpose: OtpPurpose, label?: string): Promise<{ ok: true } | { ok: false; error: string; wait?: number; mailFailed?: boolean }> {
  const email = emailRaw.toLowerCase().trim();
  const now = Date.now();
  const recent = await prisma.otpCode.findMany({
    where: { email, purpose, createdAt: { gt: new Date(now - 3_600_000) } },
    orderBy: { createdAt: "desc" },
    select: { createdAt: true },
  });
  if (recent[0] && now - recent[0].createdAt.getTime() < COOLDOWN_MS) {
    return { ok: false, error: "Please wait a moment before asking for another code.", wait: Math.ceil((COOLDOWN_MS - (now - recent[0].createdAt.getTime())) / 1000) };
  }
  if (recent.length >= PER_HOUR) return { ok: false, error: "Too many codes requested. Try again in an hour." };

  const code = String(crypto.randomInt(0, 10_000)).padStart(4, "0");
  await prisma.$transaction([
    prisma.otpCode.updateMany({ where: { email, purpose, consumedAt: null }, data: { consumedAt: new Date(0) } }),
    prisma.otpCode.create({ data: { email, purpose, codeHash: hash(email, purpose, code), expiresAt: new Date(now + TTL_MS) } }),
  ]);
  const mail = otpEmail(code, label ?? LABEL[purpose]);
  const sent = await sendEmail({ to: email, ...mail });
  if (!sent) {
    if (process.env.NODE_ENV !== "production") { console.log(`[otp:dev] ${purpose} code for ${email}: ${code}`); return { ok: true }; }
    return { ok: false, error: `We couldn't send the email just now. Please try again in a minute.${emailMod.lastEmailError ? ` (${emailMod.lastEmailError})` : ""}`, mailFailed: true };
  }
  return { ok: true };
}

export async function verifyOtp(emailRaw: string, purpose: OtpPurpose, code: string): Promise<boolean> {
  const email = emailRaw.toLowerCase().trim();
  const row = await prisma.otpCode.findFirst({
    where: { email, purpose, consumedAt: null, expiresAt: { gt: new Date() } },
    orderBy: { createdAt: "desc" },
  });
  if (!row) return false;
  const spent = await prisma.otpCode.aggregate({ where: { email, purpose, createdAt: { gt: new Date(Date.now() - 3_600_000) } }, _sum: { attempts: true } });
  if ((spent._sum.attempts ?? 0) >= MAX_GUESSES_PER_HOUR) return false;
  // Claim one attempt atomically BEFORE comparing, so parallel guesses can't beat the cap.
  const claimed = await prisma.otpCode.updateMany({ where: { id: row.id, consumedAt: null, attempts: { lt: MAX_TRIES } }, data: { attempts: { increment: 1 } } });
  if (claimed.count === 0) return false;
  const ok = crypto.timingSafeEqual(Buffer.from(row.codeHash), Buffer.from(hash(email, purpose, String(code).trim())));
  if (!ok) return false;
  // Consume atomically so one code can only ever be used once.
  const used = await prisma.otpCode.updateMany({ where: { id: row.id, consumedAt: null }, data: { consumedAt: new Date() } });
  return used.count === 1;
}

/** True when a LOGIN code was successfully used for this address within the last `mins` minutes. */
export async function recentlyVerified(emailRaw: string, purpose: OtpPurpose, mins = 15): Promise<boolean> {
  const email = emailRaw.toLowerCase().trim();
  const n = await prisma.otpCode.count({ where: { email, purpose, consumedAt: { gt: new Date(Date.now() - mins * 60_000) } } });
  return n > 0;
}
