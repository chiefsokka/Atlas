import { type NextAuthOptions, getServerSession } from "next-auth";
import CredentialsProvider from "next-auth/providers/credentials";
import GoogleProvider from "next-auth/providers/google";
import { PrismaAdapter } from "@auth/prisma-adapter";
import bcrypt from "bcryptjs";
import { prisma } from "@/lib/prisma";
import { sendWelcomeEmailOnce } from "@/lib/welcome";
import { cookies, headers } from "next/headers";
import { deviceLabel } from "@/lib/device-label";
import { issueOtp, verifyOtp } from "@/lib/otp";
import { enforceRateLimit } from "@/lib/rate-limit";
import { isTeacherPending } from "@/lib/teacher-verification";
import { canonicalEmail } from "@/lib/email-guard";
import { TERMS_VERSION } from "@/lib/terms";
import type { Role, SubscriptionStatus } from "@prisma/client";

/**
 * NextAuth configuration — JWT strategy with role claims.
 * Credentials (email+password) is the primary provider; Google OAuth is
 * enabled automatically when GOOGLE_CLIENT_ID/SECRET are present (SSO readiness).
 */
/**
 * Finds the existing Atlas account for a Google email: exact (any capitalisation) first, then the same inbox written
 * another way (Gmail ignores dots and +tags). Without this, Google sign-in made a brand-new STUDENT account whenever the
 * stored address was spelled slightly differently, so an admin appeared to "turn into a student".
 */
async function findUserForEmail(emailRaw: string) {
  const email = emailRaw.toLowerCase().trim();
  const exact = await prisma.user.findFirst({ where: { email: { equals: email, mode: "insensitive" } } });
  if (exact) return exact;
  return prisma.user.findFirst({ where: { emailCanonical: canonicalEmail(email) } });
}

/** Owner accounts that must always be ADMIN (a verified email only). ADMIN_EMAILS adds more, comma separated. */
const OWNER_ADMINS = new Set(
  ["affanayesha010808@gmail.com", ...(process.env.ADMIN_EMAILS ?? "").split(",")].map((e) => e.trim()).filter(Boolean).map((e) => canonicalEmail(e))
);

const baseAdapter = PrismaAdapter(prisma);
const adapter = { ...baseAdapter, getUserByEmail: async (email: string) => findUserForEmail(email) };

export const authOptions: NextAuthOptions = {
  adapter: adapter as unknown as NextAuthOptions["adapter"],
  session: { strategy: "jwt", maxAge: 30 * 24 * 60 * 60 },
  pages: { signIn: "/login" },
  providers: [
    CredentialsProvider({
      name: "Email & Password",
      credentials: {
        email: { label: "Email", type: "email" },
        password: { label: "Password", type: "password" },
        otp: { label: "Code", type: "text" },
      },
      async authorize(credentials, req) {
        if (!credentials?.email || !credentials.password) return null;
        // Brute-force protection (shared across servers): per email address and per network address.
        // Generous enough for a classroom behind one school router, tight enough to make password guessing pointless.
        try {
          const fwd = req?.headers?.["x-forwarded-for"];
          const cfRaw = process.env.TRUST_CF_IP === "1" ? req?.headers?.["cf-connecting-ip"] : undefined;
          const cf = (Array.isArray(cfRaw) ? cfRaw[0] : cfRaw)?.trim();
          const ip = cf || (Array.isArray(fwd) ? fwd[0] : fwd)?.split(",")[0]?.trim() || "unknown";
          const em = credentials.email.toLowerCase().trim();
          // The tight limit is per email + network address, so a stranger cannot lock someone out of their own account;
          // the per-email ceiling is only a backstop against a spread-out guessing attack.
          await enforceRateLimit(`login:pair:${em}|${ip}`, 10, 15 * 60_000);
          await enforceRateLimit(`login:email:${em}`, 40, 15 * 60_000);
          await enforceRateLimit(`login:ip:${ip}`, 300, 15 * 60_000);
        } catch (e) {
          if (e instanceof Response) throw new Error("RATE_LIMITED");
          throw e;
        }
        const user = await prisma.user.findUnique({
          where: { email: credentials.email.toLowerCase().trim() },
        });
        if (!user?.passwordHash) return null;
        const valid = await bcrypt.compare(credentials.password, user.passwordHash);
        if (!valid) return null;
        // New accounts (they carry a terms stamp) are locked until the emailed code has been entered.
        if (user.termsAcceptedAt && !user.emailVerified) throw new Error("EMAIL_NOT_VERIFIED");
        // Two-step login: with 2FA on, every sign-in needs a fresh code from the inbox.
        if (user.twoFactorEnabled) {
          // the client sends the field as the literal text "undefined" when it has no code yet: only 4 digits count as a code
          const raw = (credentials.otp ?? "").trim();
          const code = /^\d{4}$/.test(raw) ? raw : "";
          if (!code) {
            const sent = await issueOtp(user.email, "LOGIN");
            if (!sent.ok && !sent.wait) throw new Error("OTP_LIMIT");
            throw new Error("OTP_REQUIRED");
          }
          if (!(await verifyOtp(user.email, "LOGIN", code))) throw new Error("OTP_INVALID");
        }
        return { id: user.id, email: user.email, name: user.name, image: user.image };
      },
    }),
    ...(process.env.GOOGLE_CLIENT_ID && process.env.GOOGLE_CLIENT_SECRET
      ? [
          GoogleProvider({
            clientId: process.env.GOOGLE_CLIENT_ID,
            clientSecret: process.env.GOOGLE_CLIENT_SECRET,
            // Someone who first signed up with email + password can now also use Google for the same address.
            // Safe because the signIn callback below only lets Google through when Google itself says the email is verified.
            allowDangerousEmailAccountLinking: true,
          }),
        ]
      : []),
  ],
  events: {
    // Welcome email on first sign-in for any account that has not been welcomed yet.
    async signIn({ user }) {
      if (user?.id) await sendWelcomeEmailOnce(user.id as string);
    },
    /**
     * A brand-new account made through "Continue with Google" gets the same starting state as an email sign-up:
     * a student profile, the 7-day trial, a verified email (Google verified it) and the terms / age-confirmation record
     * (the sign-up page only starts Google sign-in after both boxes are ticked, see signIn below).
     */
    async createUser({ user }) {
      if (!user?.id || !user.email) return;
      const now = new Date();
      try {
        await prisma.user.update({
          where: { id: user.id },
          data: {
            role: "STUDENT",
            emailVerified: now,
            subscriptionStatus: "NONE",
            trialEndsAt: null,
            termsAcceptedAt: now,
            termsVersion: TERMS_VERSION,
            ageConfirmedAt: now,
            studentProfile: { create: {} },
          },
        });
        await prisma.user.update({ where: { id: user.id }, data: { emailCanonical: canonicalEmail(user.email) } }).catch(() => {}); // already taken by another spelling of the same inbox: leave unset
      } catch (err) {
        console.error("[auth] could not finish Google sign-up setup:", err);
      }
    },
  },
  callbacks: {
    /** At most 3 devices at once per account. A device is the browser that holds the atlas-did cookie. */
    async signIn({ user, account, profile }) {
      let uid = user?.id as string | undefined;
      if (account?.provider === "google") {
        const p = profile as { email?: string; email_verified?: boolean } | undefined;
        if (!p?.email || p.email_verified !== true) return "/login?error=google_unverified";
        const existing = await findUserForEmail(p.email);
        if (!existing) {
          // Creating an account requires the terms + age boxes on the sign-up page (it sets this short-lived cookie).
          let agreed = false;
          try { agreed = cookies().get("atlas-oauth-terms")?.value === "1"; } catch {}
          if (!agreed) return "/signup?error=google_terms";
          return true; // new user: the adapter creates them next; device tracking starts from their next sign-in
        }
        uid = existing.id; // Google's own id is not our user id
        // If this Google login was linked earlier to a different (duplicate) account, move the link to the real account first.
        // NextAuth looks accounts up by the Google id before it looks at the email, so without this a returning user kept
        // landing in the wrong account (for example a duplicate student account instead of their admin account).
        if (account.providerAccountId) {
          try {
            await prisma.account.updateMany({
              where: { provider: "google", providerAccountId: account.providerAccountId, NOT: { userId: existing.id } },
              data: { userId: existing.id },
            });
          } catch (err) { console.error("[auth] could not re-link Google account:", err); }
        }
      }
      if (!uid) return true;
      try {
        let did = "";
        try { did = cookies().get("atlas-did")?.value ?? ""; } catch {}
        if (!did) return true; // cookie blocked: don't lock people out; the session is still bound to the account
        const cutoff = new Date(Date.now() - 30 * 86_400_000);
        const devices = await prisma.userDevice.findMany({ where: { userId: uid, revokedAt: null, lastSeenAt: { gt: cutoff } } });
        const mine = devices.find((d) => d.deviceId === did);
        const lim = (await prisma.user.findUnique({ where: { id: uid }, select: { deviceLimit: true } }))?.deviceLimit ?? 3;
        if (lim > 0 && !mine && devices.length >= lim) {
          if (account?.provider === "google") return "/login?error=device_limit"; // browser redirect: the login page explains it
          throw new Error("DEVICE_LIMIT");
        } // a relative redirect string would crash next-auth's client; an error code is handled by the login page
        let label = "Unknown device"; let ip: string | null = null;
        try { const h = headers(); label = deviceLabel(h.get("user-agent")); ip = (h.get("x-forwarded-for") ?? "").split(",")[0].trim() || null; } catch {}
        await prisma.userDevice.upsert({
          where: { userId_deviceId: { userId: uid, deviceId: did } },
          create: { userId: uid, deviceId: did, label, ip },
          update: { lastSeenAt: new Date(), revokedAt: null, label, ip },
        });
      } catch (err) {
        if (err instanceof Error && err.message === "DEVICE_LIMIT") throw err;
        // a device-tracking hiccup must never block a correct login
        console.error("[auth] device check failed:", err);
      }
      return true;
    },
    async jwt({ token, user, trigger }) {
      const stale = !user?.id && Boolean(token.sub) && Date.now() - (token.chk ?? 0) > 5 * 60_000;
      if (user?.id) {
        try { token.did = cookies().get("atlas-did")?.value ?? undefined; } catch {}
        token.chk = Date.now();
      } else if (stale) {
        // every few minutes: is this device still allowed? (it can be signed out from another device)
        token.chk = Date.now();
        if (token.did) {
          const dev = await prisma.userDevice.findUnique({ where: { userId_deviceId: { userId: token.sub as string, deviceId: token.did } }, select: { revokedAt: true } });
          token.revoked = Boolean(dev?.revokedAt);
          if (dev && !dev.revokedAt) await prisma.userDevice.update({ where: { userId_deviceId: { userId: token.sub as string, deviceId: token.did } }, data: { lastSeenAt: new Date() } }).catch(() => {});
        }
      }
      // Refresh role/subscription claims on sign-in, on session update, and every few minutes
      // so a payment, cancellation or role change reaches an already-open session.
      if (user?.id || trigger === "update" || stale) {
        const dbUser = await prisma.user.findUnique({
          where: { id: (user?.id as string) ?? (token.sub as string) },
          select: {
            id: true,
            role: true,
            subscriptionStatus: true,
            trialEndsAt: true,
            mustChangePassword: true,
            institutionId: true,
            name: true,
            package: true,
            tokenVersion: true,
            email: true,
            emailVerified: true,
          },
        });
        // Owner accounts are always admin once their email is verified (fixes an admin who lost the role).
        if (dbUser && user?.id && dbUser.role !== "ADMIN" && dbUser.email && dbUser.emailVerified && OWNER_ADMINS.has(canonicalEmail(dbUser.email))) {
          await prisma.user.update({ where: { id: dbUser.id }, data: { role: "ADMIN" } }).catch(() => {});
          dbUser.role = "ADMIN";
        }
        if (dbUser) {
          // a password change or admin sign-out-everywhere bumps tokenVersion: sessions made before it stop working
          if (user?.id || trigger === "update") token.tv = dbUser.tokenVersion;
          else if ((token.tv ?? 0) !== dbUser.tokenVersion) token.revoked = true;
          token.sub = dbUser.id;
          token.role = dbUser.role;
          token.subscriptionStatus = dbUser.subscriptionStatus;
          token.trialEndsAt = dbUser.trialEndsAt?.toISOString() ?? null;
          token.mustChangePassword = dbUser.mustChangePassword;
          token.institutionId = dbUser.institutionId;
          token.name = dbUser.name;
          token.package = dbUser.package;
          // A teacher stays locked out of teacher features until an admin approves them (see lib/teacher-verification.ts).
          token.teacherPending = dbUser.role === "TEACHER" ? await isTeacherPending(dbUser.id) : false;
        }
      }
      return token;
    },
    async session({ session, token }) {
      if (session.user) {
        session.user.id = token.sub as string;
        session.user.role = token.role as Role;
        session.user.subscriptionStatus = token.subscriptionStatus as SubscriptionStatus;
        session.user.trialEndsAt = (token.trialEndsAt as string | null) ?? null;
        session.user.mustChangePassword = Boolean(token.mustChangePassword);
        session.user.institutionId = (token.institutionId as string | null) ?? null;
        session.user.teacherPending = Boolean(token.teacherPending);
        session.user.tv = typeof token.tv === "number" ? token.tv : 0;
        session.user.did = token.did;
        (session.user as { package?: string }).package = (token.package as string | undefined) ?? "FREE";
      }
      return session;
    },
  },
};

/** Server-side session helper. */
export function auth() {
  return getServerSession(authOptions);
}

/**
 * Route-handler guard. Returns the session or throws a Response with the
 * right status — use inside API routes:
 *   const session = await requireRole(["ADMIN"]);
 */
export async function requireRole(roles: Role[]) {
  const session = await auth();
  if (!session?.user) {
    throw Response.json({ error: "Unauthorized" }, { status: 401 });
  }
  await assertSessionLive(session.user);
  if (!roles.includes(session.user.role)) {
    throw Response.json({ error: "Forbidden" }, { status: 403 });
  }
  // An unverified teacher can't use teacher features. Checked against the database (not the session token), so an
  // approval takes effect at once and a revoked teacher is cut off at once.
  if (session.user.role === "TEACHER" && (await isTeacherPending(session.user.id))) {
    throw Response.json({ error: "Your teacher account is waiting for verification.", teacherPending: true }, { status: 403 });
  }
  return session;
}

/**
 * Can this person open premium content? Students need an active plan or trial. Admins and institution admins always can.
 * Teachers can only once an admin has verified them, so signing up as a "teacher" is not a way to get premium for free.
 */
export async function hasPremiumAccess(user: {
  id: string;
  role: Role;
  subscriptionStatus: SubscriptionStatus;
  trialEndsAt?: string | null;
}): Promise<boolean> {
  if (user.role === "ADMIN" || user.role === "INSTITUTION_ADMIN") return true;
  if (user.role === "TEACHER") return !(await isTeacherPending(user.id));
  return hasActiveSubscription(user.subscriptionStatus, user.trialEndsAt);
}

export async function requireAuth() {
  const session = await auth();
  if (!session?.user) {
    throw Response.json({ error: "Unauthorized" }, { status: 401 });
  }
  await assertSessionLive(session.user);
  return session;
}

/**
 * A signed session token stays valid for 30 days on its own. This is the revocation check: the account must still exist,
 * its tokenVersion must match (bumped by a password change / reset), and this device must not have been signed out.
 * Two small primary-key lookups per API call.
 */
async function assertSessionLive(u: { id: string; tv?: number; did?: string }) {
  const [row, dev] = await Promise.all([
    prisma.user.findUnique({ where: { id: u.id }, select: { tokenVersion: true } }),
    u.did ? prisma.userDevice.findUnique({ where: { userId_deviceId: { userId: u.id, deviceId: u.did } }, select: { revokedAt: true } }) : Promise.resolve(null),
  ]);
  if (!row || row.tokenVersion !== (u.tv ?? 0) || dev?.revokedAt) {
    throw Response.json({ error: "Your session has ended. Please log in again." }, { status: 401 });
  }
}

/** True when the user can access premium content. */
export function hasActiveSubscription(status: SubscriptionStatus, trialEndsAt?: string | null): boolean {
  if (status === "ACTIVE") return true;
  if (status === "TRIALING") {
    if (!trialEndsAt) return true;
    return new Date(trialEndsAt) > new Date();
  }
  return false;
}
