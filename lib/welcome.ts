import { prisma } from "@/lib/prisma";
import { emailConfigured, sendEmail, welcomeEmail } from "@/lib/email";

/**
 * Sends the welcome email at most once per user. Called after registration and after sign-in
 * (so accounts created any other way, e.g. by an admin, are welcomed on their first login).
 * Never throws: a mail problem must not break signing up or logging in.
 */
export async function sendWelcomeEmailOnce(userId: string): Promise<void> {
  try {
    if (!emailConfigured()) return; // nothing to send with; try again on a later login once configured

    // Atomically claim the send so two parallel requests cannot both email the user.
    const claimed = await prisma.user.updateMany({
      where: { id: userId, welcomedAt: null },
      data: { welcomedAt: new Date() },
    });
    if (claimed.count === 0) return;

    const user = await prisma.user.findUnique({
      where: { id: userId },
      select: { email: true, name: true, role: true, marketingOptOut: true },
    });
    if (!user || user.marketingOptOut) return;

    const base = (process.env.NEXTAUTH_URL ?? "http://localhost:3000").replace(/\/$/, "");
    const mail = welcomeEmail(user.name, user.role, base);
    const ok = await sendEmail({ to: user.email, ...mail });
    if (!ok) {
      // Release the claim so a later attempt can retry.
      await prisma.user.update({ where: { id: userId }, data: { welcomedAt: null } });
    }
  } catch (err) {
    console.error("[welcome] failed:", err);
  }
}
