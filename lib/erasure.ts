import { unlink } from "fs/promises";
import path from "path";
import { prisma } from "@/lib/prisma";
import { getStripe, stripeConfigured } from "@/lib/stripe";

/**
 * Account erasure. Almost every table cascades from User, but three things do not and used to be left behind:
 *   1. uploaded files (StoredFile rows / ./uploads) are only linked by URL text, never by a relation
 *   2. one-time email codes (OtpCode) are keyed by email address
 *   3. the Stripe customer record
 * eraseUser() removes all of them. Stripe keeps invoices it is legally required to hold; those stay at Stripe.
 */

/** "/api/files/submissions/abc.pdf" → "submissions/abc.pdf" */
export function fileKey(url: string | null | undefined): string | null {
  if (!url) return null;
  const m = /^\/api\/files\/(.+)$/.exec(url);
  return m ? m[1] : null;
}

/** Folders written by user uploads (see saveFile callers). Admin content folders are never touched by retention jobs. */
export const USER_UPLOAD_FOLDERS = ["submissions", "coursework", "consultancy"];

export async function deleteFiles(keys: string[]) {
  const unique = Array.from(new Set(keys.filter(Boolean)));
  if (unique.length === 0) return;
  await prisma.storedFile.deleteMany({ where: { key: { in: unique } } }).catch((e) => console.error("[erasure] db files:", e));
  const root = path.resolve(process.cwd(), "uploads");
  await Promise.all(
    unique.map(async (key) => {
      const target = path.resolve(root, ...key.split("/"));
      if (!target.startsWith(root + path.sep)) return; // never leave ./uploads
      try {
        await unlink(target);
      } catch {
        /* not on disk (db driver) or already gone */
      }
    })
  );
}

/** Every uploaded file that belongs to this user, including work students handed in to a teacher's classes. */
export async function collectUserFileKeys(userId: string): Promise<string[]> {
  const [mine, coursework, consult, inMyClasses] = await Promise.all([
    prisma.assignmentSubmission.findMany({ where: { studentId: userId, fileUrl: { not: null } }, select: { fileUrl: true } }),
    prisma.courseWorkSubmission.findMany({ where: { studentId: userId }, select: { fileUrl: true } }),
    prisma.consultancyRequest.findMany({ where: { studentId: userId, fileUrl: { not: null } }, select: { fileUrl: true } }),
    // a teacher's classes are deleted with them, which takes the submissions inside along
    prisma.assignmentSubmission.findMany({ where: { fileUrl: { not: null }, assignment: { classroom: { teacherId: userId } } }, select: { fileUrl: true } }),
  ]);
  return [...mine, ...coursework, ...consult, ...inMyClasses].map((r) => fileKey(r.fileUrl)).filter((k): k is string => Boolean(k));
}

/** Permanently erase a user and everything linked to them. Throws if the database delete fails. */
export async function eraseUser(userId: string): Promise<void> {
  const user = await prisma.user.findUnique({
    where: { id: userId },
    select: { id: true, email: true, emailCanonical: true, stripeCustomerId: true },
  });
  if (!user) return;

  const keys = await collectUserFileKeys(userId);

  // Billing first: cancel and remove the customer so nothing is charged after the account is gone.
  if (user.stripeCustomerId && stripeConfigured()) {
    try {
      await getStripe().customers.del(user.stripeCustomerId); // also cancels the customer's subscriptions
    } catch (e) {
      console.error("[erasure] stripe:", e);
    }
  }

  await prisma.user.delete({ where: { id: userId } });

  // Things that are not tied to the user row by a relation.
  await deleteFiles(keys);
  await prisma.platformSetting.deleteMany({ where: { key: `teacher:${userId}` } }).catch((e) => console.error("[erasure] teacher record:", e));
  const emails = Array.from(new Set([user.email, user.emailCanonical].filter((e): e is string => Boolean(e))));
  await prisma.otpCode.deleteMany({ where: { email: { in: emails } } }).catch((e) => console.error("[erasure] otp:", e));
}
