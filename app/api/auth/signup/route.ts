import bcrypt from "bcryptjs";
import { prisma } from "@/lib/prisma";
import { parseBody, signupSchema, handler } from "@/lib/validation";
import { enforceRateLimit, clientIp } from "@/lib/rate-limit";
import { issueOtp } from "@/lib/otp";
import { canonicalEmail, checkRealEmailDomain } from "@/lib/email-guard";
import { TERMS_VERSION } from "@/lib/terms";
import { generateJoinCode } from "@/lib/utils";
import { cleanSchool } from "@/lib/school";
import { createVerification } from "@/lib/teacher-verification";
import { notifyAdmins } from "@/lib/activity";
import { isEphemeralEmail, sweepEphemeral } from "@/lib/ephemeral";

export const POST = handler(async (req: Request) => {
  await enforceRateLimit(`signup:${clientIp(req)}`, 40, 60_000);
  const data = await parseBody(req, signupSchema);

  const email = data.email.toLowerCase().trim();
  const canonical = canonicalEmail(email);
  if (isEphemeralEmail(email)) await sweepEphemeral(); // throw-away test account left behind by a crashed tab

  // only a real, reachable address
  const real = await checkRealEmailDomain(email);
  if (!real.ok) return Response.json({ error: real.error }, { status: 400 });

  // one account per inbox (a.b+x@gmail.com and ab@gmail.com are the same inbox)
  const existing = await prisma.user.findFirst({ where: { OR: [{ email }, { emailCanonical: canonical }] } });
  const passwordHash = await bcrypt.hash(data.password, 12);
  const now = new Date();

  if (existing) {
    // An abandoned, never-verified sign-up can be taken over by the real owner of the inbox; anything else is taken.
    // Only after a real window (24h) AND with no live code pending, so nobody can overwrite the password of someone mid-signup.
    const stale = now.getTime() - existing.createdAt.getTime() > 24 * 3_600_000;
    const pending = await prisma.otpCode.count({ where: { email: existing.email, purpose: "SIGNUP", consumedAt: null, expiresAt: { gt: now } } });
    const abandoned = !existing.emailVerified && Boolean(existing.termsAcceptedAt) && stale && pending === 0;
    if (!abandoned) {
      return Response.json({ error: "An account with this email already exists. Try logging in." }, { status: 409 });
    }
    await prisma.user.update({
      where: { id: existing.id },
      data: { email, emailCanonical: canonical, name: data.name, passwordHash, twoFactorEnabled: Boolean(data.twoFactor), termsAcceptedAt: now, termsVersion: TERMS_VERSION, ageConfirmedAt: now },
    });
    const sent = await issueOtp(email, "SIGNUP");
    if (!sent.ok && !sent.mailFailed) return Response.json({ error: sent.error, wait: sent.wait }, { status: 429 });
    return Response.json({ ok: true, needsOtp: true, mailFailed: !sent.ok }, { status: 201 });
  }

  // Institution handling for teacher / institution-admin signups.
  let institutionId: string | undefined;
  if (data.role === "TEACHER" && data.institutionCode) {
    const inst = await prisma.institution.findUnique({ where: { joinCode: data.institutionCode } });
    if (!inst) return Response.json({ error: "Invalid institution code." }, { status: 400 });
    institutionId = inst.id;
  }
  if (data.role === "INSTITUTION_ADMIN" && !data.institutionName) {
    return Response.json({ error: "Institution name is required." }, { status: 400 });
  }

  const school = cleanSchool(data.school, data.schoolCountry); // optional; invalid values are simply ignored
  const trialEndsAt = null; // no free trial: students start on the free plan

  // The institution is created inside the user's own write, so a failed sign-up can't leave an orphan behind.
  const created = await prisma.user.create({
    data: {
      email,
      emailCanonical: canonical,
      name: data.name,
      passwordHash,
      role: data.role,
      ...(data.role === "INSTITUTION_ADMIN"
        ? { institution: { create: { name: data.institutionName as string, joinCode: generateJoinCode(8) } } }
        : { institutionId }),
      subscriptionStatus: "NONE",
      trialEndsAt,
      twoFactorEnabled: Boolean(data.twoFactor),
      termsAcceptedAt: now,
      termsVersion: TERMS_VERSION,
      ageConfirmedAt: now,
      ...(data.role === "STUDENT" && school ? { school: school.school, schoolCountry: school.schoolCountry } : {}),
      ...(data.role === "STUDENT" ? { studentProfile: { create: {} } } : {}),
    },
  });

  // Teachers must be verified by an admin before the account can do anything (see lib/teacher-verification.ts).
  // The verification record is created here, together with the account; if it can't be, the account is removed so a
  // teacher can never exist without one.
  if (data.role === "TEACHER") {
    try {
      await createVerification(created.id);
    } catch (err) {
      console.error("[signup] could not create teacher verification:", err);
      await prisma.user.delete({ where: { id: created.id } }).catch(() => {});
      return Response.json({ error: "We couldn't finish creating your account. Please try again." }, { status: 500 });
    }
    await notifyAdmins("New teacher awaiting verification", `${data.name} (${email})`, "/admin/teacher-verification");
  } else {
    await notifyAdmins(
      data.role === "INSTITUTION_ADMIN" ? "New institution signed up" : "New student joined",
      `${data.name} (${email})`,
      "/admin/users"
    );
  }

  // The account stays locked until the emailed code is entered.
  const sent = await issueOtp(email, "SIGNUP");
  // If only the email hand-off failed, the account exists and the code screen can resend: do not strand the person on the form
  // (a retry there would say "already exists").
  if (!sent.ok && !sent.mailFailed) return Response.json({ error: sent.error, wait: sent.wait }, { status: 429 });
  return Response.json({ ok: true, needsOtp: true, mailFailed: !sent.ok }, { status: 201 });
});
