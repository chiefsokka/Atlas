import { requireRole } from "@/lib/auth";
import { handler } from "@/lib/validation";
import * as email from "@/lib/email";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

/**
 * Admin-only: sends a test code email to the signed-in admin and reports how long the provider took to accept it.
 * Open /api/admin/email-test while logged in as the admin. If "providerMs" is small but the email still arrives late,
 * the delay is inside the receiving inbox (spam filtering / greylisting), not in Atlas.
 */
export const GET = handler(async () => {
  const session = await requireRole(["ADMIN"]);
  const to = session.user.email;
  if (!to) return Response.json({ error: "Your account has no email address." }, { status: 400 });
  const provider = process.env.RESEND_API_KEY ? "resend" : process.env.SMTP_HOST ? "smtp" : "none";
  const t0 = Date.now();
  const mail = email.otpEmail("0000", "test the Atlas email setup");
  const ok = await email.sendEmail({ to, ...mail });
  return Response.json({
    ok,
    provider,
    sentTo: to,
    providerMs: email.lastEmailMs,
    totalMs: Date.now() - t0,
    error: ok ? null : email.lastEmailError || "not configured",
    note: "The code in this test mail is not a real code. Check how long it takes to reach the inbox.",
  });
});
