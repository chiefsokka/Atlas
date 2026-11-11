# 04 - Forgot / reset / change password QA

Scope: app/(public)/forgot-password/page.tsx, app/api/auth/password/forgot/route.ts, app/api/auth/password/reset/route.ts, app/api/auth/change-password/route.ts, app/change-password/page.tsx, plus the code they depend on (lib/otp.ts, lib/auth.ts, lib/rate-limit.ts, components/shared/otp-verify.tsx, login page).
Method: code review. Live site: 2 unauthenticated GETs only (the /forgot-password page renders and shows the form; GET on the forgot API returns an empty body). I did not POST to the live API, because that would either email a real address or add nothing for a non-existent one. Everything below is from code unless marked "unverified live".

Summary: 1 HIGH-severity chain (OTP brute force) plus 2 more HIGH, 5 MEDIUM, 5 LOW.

---

## HIGH

### H1. 4-digit reset code can be brute-forced; the "5 tries" limit is race-prone and the IP rate limit is ineffective on Vercel
Files: lib/otp.ts:53-64, lib/rate-limit.ts:7-24, app/api/auth/password/reset/route.ts:16-20.
- A reset code is only 10,000 possibilities. The only per-code defence is `row.attempts >= MAX_TRIES` (otp.ts:57). That is a read-then-write: `attempts` is read, compared, and only later incremented (otp.ts:63) in a separate query. N parallel requests all read `attempts = 0` and all get evaluated. The cap is therefore "5 sequential" not "5 total".
- The route rate limit (`pw-reset:${ip}`, 15/min) uses an in-memory Map (rate-limit.ts:7). On Vercel serverless every instance/cold start has its own Map, so concurrent requests are spread across instances and the limit is effectively not enforced. The comment in rate-limit.ts:2-5 admits Redis is needed. `clientIp` also trusts the first `x-forwarded-for` value (rate-limit.ts:35), which a client can prepend to, so even a single instance can be bypassed by rotating a spoofed header (Vercel overwrites XFF at its edge, so this is likely mitigated there; the per-instance Map problem is not).
- Result: an attacker who knows only a victim's email calls /api/auth/password/forgot (this sends the victim an email), then fires hundreds or thousands of parallel POSTs to /api/auth/password/reset with different codes and a password of their choice. Each code has a ~0.01% chance per guess, so ~1,000 parallel guesses is about a 10% chance per issued code, and the attacker can request 5 codes per hour (PER_HOUR). The result is account takeover (any role, including ADMIN, since there is no role check).
- Unverified live: I did not attempt this (it would need a real account and mail). It follows directly from the code.
Severity: HIGH (account takeover with email only; low per-attempt probability but cheap to repeat).
Fix: (1) Make the attempt counter atomic: `updateMany({ where: { id, attempts: { lt: MAX_TRIES } }, data: { attempts: { increment: 1 } } })` before comparing, and treat count 0 as failure; or use a single `UPDATE ... RETURNING`. (2) Replace the Map limiter with a DB- or Redis/Upstash-backed limiter (Upstash ratelimit is the usual Vercel choice) and also rate-limit per email (e.g. 10 reset attempts per email per hour regardless of code row). (3) Consider 6 digits for reset codes (change the regex in reset/route.ts:10, otp.ts:39 and OtpVerify's 4 boxes), or a long single-use token link for password reset.

### H2. Resetting (or changing) a password does not sign out any existing session or device
Files: app/api/auth/password/reset/route.ts:23-26, app/api/auth/change-password/route.ts:23-26, lib/auth.ts:20, 94-104, prisma/schema.prisma (User has no passwordChangedAt/tokenVersion).
- Sessions are JWT with a 30-day maxAge (auth.ts:20). The jwt callback only checks `UserDevice.revokedAt` (auth.ts:98-102), and neither password route touches UserDevice or any version field.
- Scenario: someone's account is compromised (shared computer, stolen session, a friend who knew the password). The owner does "Forgot password", sets a new one, and the attacker's browser stays logged in for up to 30 days. The "Password updated" success message gives a false sense of recovery.
- Same for /api/auth/change-password.
Severity: HIGH.
Fix: in both routes, in the same transaction as the password update, `prisma.userDevice.updateMany({ where: { userId, revokedAt: null }, data: { revokedAt: new Date() } })`. For the change-password flow, exclude the current device (`deviceId` from the `atlas-did` cookie) so the user stays signed in. Better and more robust: add `User.passwordChangedAt` (or `sessionVersion`), copy it into the token on sign-in and reject tokens older than it in the jwt callback. Note the jwt callback re-checks devices only every 5 minutes (auth.ts:98), so revocation takes up to 5 min to bite; acceptable, but the `chk` interval could be shortened for this case.

### H3. Account enumeration through response differences in /api/auth/password/forgot, despite the "same answer" comment
File: app/api/auth/password/forgot/route.ts:14-18, lib/otp.ts:34-37, 46.
The route comment (line 9) claims it cannot be used to probe. It can:
1. Cooldown/limit responses: for an existing password account, a second request within 30 s returns HTTP 429 with "Please wait a moment before asking for another code." and a `wait` number (otp.ts:35); after 5 in an hour it returns 429 "Too many codes requested". For a non-existent or Google-only email the route returns 200 `{ok:true}` every time (line 15). Call twice quickly: 200+429 = account exists with a password; 200+200 = does not.
2. Email-send failure: on SMTP failure the route returns the 429 with the error text (route line 17) for existing accounts only.
3. Timing: existing accounts do 2-3 extra DB queries plus an SMTP send (hundreds of ms to seconds) vs one query for unknown ones.
- Unverified live (requires POSTs to a real address). The branch logic is unambiguous in code.
Severity: HIGH for a user-base-sensitive product (students, minors); an attacker can confirm whether any email is registered and whether it uses password login (vs Google).
Fix: always return the identical 200 body and status for all outcomes, including cooldown and limit cases (the UI can keep its own 30 s client timer, which OtpVerify already does at otp-verify.tsx:33). Do the issuing in the background (`waitUntil` / `after()`), or pad the response time. Do not return `r.error`/`wait`. Note the signup route still returns an explicit 409 "An account with this email already exists" (app/api/auth/signup/route.ts:30), which makes the protection here moot; that is a design decision to be aware of (belongs to the signup report).

---

## MEDIUM

### M1. Google-only (no password) accounts hit a dead end with no explanation
Files: app/api/auth/password/forgot/route.ts:15, app/(public)/forgot-password/page.tsx:29-32.
For an account created via Google (passwordHash null), forgot returns `{ok:true}` silently and sends nothing. The page moves to "Set a new password / Enter the code we emailed you" and the user waits for an email that never comes. Same for a typo'd email. The only way out is the small "Use a different email" link. There is also no way for a Google user to ever add a password: change-password returns "Password login not enabled for this account." (change-password/route.ts:17-19) and the change-password page shows only that error, with a "Current password" field they cannot fill.
Severity: MEDIUM (UX dead end; no security impact).
Fix: Because of H3 you cannot reveal existence in the response. Instead (a) change the copy on step 2 to "If an account exists for this email, a code is on its way. Signed up with Google? Use 'Continue with Google' on the login page." and (b) for Google-only accounts send an email saying "this account uses Google sign-in" so the user is informed through the inbox. Optionally allow forgot-password to set a first password for a verified Google account (the emailed code proves inbox ownership), which also gives an escape if Google access is lost.

### M2. Reset codes and login/2FA codes share one purpose ("LOGIN"), so they invalidate each other and are interchangeable
Files: app/api/auth/password/forgot/route.ts:16, app/api/auth/password/reset/route.ts:20, lib/auth.ts:44-48, app/api/account/route.ts:37-41, lib/otp.ts:40.
- `issueOtp` consumes ALL unconsumed codes for the same (email, purpose) (otp.ts:40). Requesting a reset code while a 2FA login code is pending (or vice versa) kills the other. The 30 s cooldown is also shared: after "Send code" a 2FA user who logs in within 30 s gets OTP_REQUIRED but no new code is sent (auth.ts:44-46, `wait` is set so no error), and they can't tell why.
- A code emailed for "log in to Atlas" can be used to reset the password, and a reset code can disable 2FA (account route:41). The email text differs, but the cryptographic binding does not. For an attacker who has guessed or phished one code type, it works for all.
- 5/hour per (email, LOGIN) is shared across login, reset and 2FA-disable, so an attacker can exhaust the quota and block a 2FA user from logging in (see L1).
Severity: MEDIUM.
Fix: add `PASSWORD_RESET` (and `TWO_FACTOR_OFF`) to the OtpPurpose enum (needs a migration; do not run db push from a QA task) and use them in forgot/reset and account routes. Hash already includes the purpose, so no other change.

### M3. Reset while 2FA is on needs only the email code; no step-up and the hash/ownership check is the same factor
Files: app/api/auth/password/reset/route.ts:19-26, lib/auth.ts:41-49.
With `twoFactorEnabled`, login requires password + email code. Password reset requires only the email code. Because the second factor is the same email inbox, this does not weaken things relative to the design (inbox compromise already defeats 2FA), but it means: (a) the user is not told on the forgot page that 2FA stays on and they will need another code on next login; (b) no notification email "your password was changed" is sent. Combined with H1/H2 a silent takeover leaves no trace for the owner.
Severity: MEDIUM.
Fix: send a "Your Atlas password was changed" email to the address (with time and device/IP) after a successful reset and after change-password; mention 2-step login on the success screen.

### M4. Verbose internal email error leaks to unauthenticated clients
File: lib/otp.ts:46, route forgot/route.ts:17.
On SMTP failure in production, the response body is "We couldn't send the email just now... (<lastEmailError>)" where `lastEmailError` is the SMTP code, response code and the first 120 chars of the SMTP server response (email.ts:58). It is returned to anyone calling /api/auth/password/forgot (and signup/otp send). It also leaks that the account exists (see H3). `lastEmailError` is also a module-level variable shared across concurrent requests in one instance, so one user can see another request's error text.
Severity: MEDIUM.
Fix: return a generic message to clients; log `lastEmailError` server side only. Return the error string from `sendEmail` instead of using a module global.

### M5. Change-password endpoint has no rate limit and no new-vs-current check; "force change" flow validation is weaker on the client
Files: app/api/auth/change-password/route.ts:12-29, app/change-password/page.tsx:51-64.
- No `enforceRateLimit` (every other auth route has one). A holder of a stolen session cookie can guess the current password unlimitedly (bcrypt cost 12 slows it, but unlimited and no lockout), and the password is the key that H2 says survives a reset.
- `newPassword` may equal `currentPassword`, which defeats the point of the forced first-login change (`mustChangePassword`, e.g. admin-created accounts with a temporary password): the user can "change" to the same temporary password and the flag clears.
- Client page only uses `minLength={8}` (page.tsx:58). It never checks letter/number, so a password like "aaaaaaaa" posts and the server answers `{error:"Validation failed", details:{...}}`. The page shows `body.error` = "Validation failed" (page.tsx:29) and ignores `details`. The user gets no idea what is wrong even though the hint text is under the field.
Severity: MEDIUM.
Fix: add `enforceRateLimit(\`pw-change:${session.user.id}\`, 5, 60_000)` (with a DB-backed limiter); `.refine(d => d.newPassword !== d.currentPassword, "Choose a different password")`; share one password zod schema (export `passwordSchema` from lib/validation.ts - signupSchema already has the same chain at validation.ts:44-48) and mirror it on the client; make parseBody errors human readable (return first issue message in `error`).

---

## LOW

### L1. Anyone can burn a victim's code quota / spam their inbox
File: forgot/route.ts:11-16, lib/otp.ts:15, 37.
Unauthenticated, one call per 30 s per email issues a real email to the victim (5/hour), and the 5/hour cap is shared with 2FA login (M2). An attacker can lock a 2FA user out of login ("Too many codes requested" -> OTP_LIMIT, auth.ts:45) for an hour at a time. Also the code resets any in-progress legitimate code (otp.ts:40).
Fix: separate purpose per M2; consider CAPTCHA/Turnstile on forgot-password; do not let a reset request invalidate an existing unexpired code if it was issued < N seconds ago.

### L2. Client vs server email validation mismatch
Files: forgot-password/page.tsx:27 vs forgot/route.ts:7.
Client regex `^\S+@\S+\.\S+$` accepts strings such as `a@b..c` or `a@b.c`-style addresses that zod's `.email()` rejects; the server replies `{error:"Validation failed"}` and the page shows that raw text ("Validation failed") under the field (page.tsx:31). Conversely a pasted email with a trailing space is rejected client-side ("Enter a valid email") although the server trims; many mobile keyboards add a trailing space. 
Fix: `email.trim()` before test and send; use the same zod schema on the client; map server validation errors to friendly text.

### L3. No password confirm / show-password on the reset step; typo locks the user out
File: forgot-password/page.tsx:49-52.
One password field, type=password, no reveal toggle, no confirmation. A typo sets a password the user doesn't know and the code is already consumed (verifyOtp consumes it before the update, reset/route.ts:20 then 23). They must start again (and the 30 s cooldown / 5 per hour apply).
Fix: add a reveal toggle (or confirm field); also order the DB work so a code is only consumed in the same transaction as the password write.

### L4. Weak passwords accepted
Files: reset/route.ts:11, change-password/route.ts:9, validation.ts:44-48.
Policy is 8+ chars with a letter and a number, so `password1`, `12345678a`, `qwerty123` and the user's own email are accepted. No max length either: bcryptjs only uses the first 72 bytes, so a 1 MB password costs hashing time for no benefit, and passwords > 72 bytes silently ignore the tail.
Fix: add `.max(72)` (or 128 with pre-hash), reject a small list of top common passwords and passwords containing the email local part; do it in the shared schema.

### L5. UX details around the success and error states
- Wrong code and "the code is correct but password rule failed" both shake and clear the boxes (otp-verify.tsx:49-53). In forgot-password/page.tsx:36 the password rule is checked after the user has typed the 4th digit, so a user who types the code first (the box is auto-focused at otp-verify.tsx:36, and the password field is above it, so the natural flow is code first) gets the message and has to re-type the code; the code itself is not consumed since the check is client side, but the boxes are cleared.
- After success the user is pushed to /login with no "Password updated, log in" banner or email prefill (page.tsx:59); fine but easy to improve.
- "Use a different email" (page.tsx:62) keeps the typed password in state and does not tell the user the previous code is still active for 10 minutes.
- Server `Validation failed` text is surfaced verbatim by OtpVerify (`typeof r === "string"`).
Fix: autofocus the password field first, disable the code boxes until the password is valid, and map server errors to friendly strings.

---

## Checked and OK (no finding)
- Code reuse: verifyOtp sets `consumedAt` on success (otp.ts:60) and the lookup requires `consumedAt: null`, so a used code cannot be replayed; issuing a new code consumes older ones (otp.ts:40). Expiry 10 minutes enforced in the query.
- Code storage: HMAC-SHA256 keyed with NEXTAUTH_SECRET, compared with timingSafeEqual on equal-length hex. (Fallback key `"atlas"` at otp.ts:24 if the env var is missing; make that a hard error in production.)
- Unverified accounts: a successful reset also sets emailVerified (reset/route.ts:25), which is reasonable since the code proves inbox ownership. mustChangePassword is cleared too. An unverified account is still blocked from signing in only if `termsAcceptedAt` is set, fine.
- Google-only: reset cannot be used to take over a Google-only account (forgot refuses to issue a code without passwordHash, and reset needs a valid code), but see M1 for UX.
- Email is lowercased/trimmed server-side in both routes; reset route returns a single generic message for unknown email and wrong code (no enumeration there).
- No password in URLs or logs. Only dev logs the OTP in non-production (otp.ts:45). Make sure NODE_ENV is "production" on preview deployments or codes get logged (Vercel sets it).
- /forgot-password and the two API routes are not in the middleware matcher, so they stay reachable when logged out (intended). A logged-in user can also open it (harmless).

## Priorities
1. H1 (atomic attempts + real rate limiting) and H2 (revoke devices on password change/reset).
2. H3 (uniform forgot response) + M4 (stop leaking SMTP errors).
3. M2 (separate OTP purposes), M5 (rate limit and policy on change-password), M1 (Google-only copy).
