# 01 - Sign-up flow stress test

Scope: app/(public)/signup/page.tsx, app/api/auth/signup/route.ts, lib/email-guard.ts, lib/validation.ts, lib/otp.ts. I also read app/api/auth/otp/send/route.ts, app/api/auth/otp/verify/route.ts, components/shared/otp-verify.tsx, lib/auth.ts (authorize), lib/rate-limit.ts, lib/email.ts and the login page's EMAIL_NOT_VERIFIED handling, because the sign-up flow depends on them.

Method: code-path reasoning. Live probe: web_fetch can only send GET. A GET to https://atlas-myp.vercel.app/api/auth/signup returned an empty body (consistent with 405, since only POST is exported). I could not send POST payloads, so malformed JSON and missing fields are verified from code only. parseBody returns 400 for invalid JSON and 400 with flattened details for schema failures. That is correct.

Counts: HIGH 2, MEDIUM 7, LOW 11.

---

## HIGH

### H1. "Abandoned account" takeover check is always true, so any unverified sign-up can be hijacked by anyone
- File: app/api/auth/signup/route.ts:28
- Code: `const abandoned = !existing.emailVerified && existing.termsAcceptedAt && now.getTime() - existing.createdAt.getTime() > 0;`
- Problem: `now - createdAt > 0` is true for any existing row. There is no real age threshold, so every unverified new-style account counts as abandoned the moment it exists.
- Reproduce (attack): Victim submits sign-up with their own email and is on the code screen. The attacker POSTs /api/auth/signup with the victim's email and the attacker's chosen password. Lines 32-35 overwrite passwordHash, name and twoFactorEnabled before `issueOtp` runs. `issueOtp` then hits the 30 s cooldown and the route returns 429, but the overwrite has already been committed. The victim enters the code they received, and /api/auth/otp/verify marks the account verified. The victim's `finish()` sign-in fails (password no longer matches), so they are sent to /login?verified=1. The attacker logs in with their password to an account now bound to the victim's verified email, and can also switch 2-step login on or off.
- Impact: account takeover of any in-progress sign-up. A second effect is that the victim cannot log in and has to use "forgot password".
- Fix: do not mutate the existing row until the new owner proves inbox control. Either (a) leave the existing row untouched and issue the OTP only (store the new password hash and name in a pending table or on the OtpCode row, and apply them inside `/otp/verify`), or (b) require the existing row to be older than a real window (for example 24 h) AND skip the overwrite if an unconsumed, unexpired SIGNUP OTP exists. Option (a) is the safe one.

### H2. The overwrite happens before the OTP is issued, so a failed send or rate limit leaves the password changed with no feedback
- File: app/api/auth/signup/route.ts:32-37
- Reproduce: Same as H1, but also happens innocently. A user on the OTP screen clicks "Go back", corrects their password and submits again within 30 s. The password is overwritten (line 32), `issueOtp` returns the cooldown error, the user sees "Please wait a moment" and stays on the form. They resubmit after 30 s, which also works, but the row was mutated in a failed request. If the email provider is down, every retry mutates the row and fails.
- Fix: the same as H1(a), or at minimum issue the OTP first and update the row only when `sent.ok`. Also run it in a transaction.

---

## MEDIUM

### M1. 4-digit OTP can be brute-forced; attempt limit has a race and the per-code limit resets on every new code
- Files: lib/otp.ts:51-65 (`verifyOtp`), lib/otp.ts:12-15, app/api/auth/otp/verify/route.ts:10-11, lib/rate-limit.ts:7
- Problems:
  1. `verifyOtp` reads `row.attempts`, checks `>= MAX_TRIES`, then increments in a separate query. Concurrent requests (N parallel POSTs) all read attempts < 5 and all get a guess. The attempt cap is a check-then-act race.
  2. Each new code resets attempts to zero. An attacker who knows the victim's email can request a code (via signup takeover, H1, or /otp/send) every 30 s, up to 5 per hour, and burst guesses against each.
  3. The route rate limit (20/min per IP) uses an in-memory Map, so on Vercel it is per serverless instance and is bypassed by concurrency or multiple IPs.
- Impact: with 10,000 possible codes, an attacker can realistically verify an inbox they do not own (e.g. over several hours or days, with parallel bursts), which gives them a verified account bound to the victim's email (pre-registration/squatting). Success chance per hour is low per IP, but the design relies entirely on this code as proof of inbox.
- Fix: make the attempt increment atomic and conditional: `updateMany({ where: { id, consumedAt: null, attempts: { lt: MAX_TRIES } }, data: { attempts: { increment: 1 } } })` and treat count 0 as failure before comparing; or compare inside a transaction. Add a per-email attempt cap across codes (for example 10 failed verifies per email per hour, stored in DB). Use 6 digits. Move the rate limiter to a shared store (Upstash/Redis, or a DB-backed counter).

### M2. In-memory rate limiter is ineffective on Vercel; signup and OTP can be abused for email bombing and row spam
- Files: lib/rate-limit.ts:7, app/api/auth/signup/route.ts:11
- Problem: `buckets` is a module-level Map. On serverless every cold instance has its own empty bucket, so the "10 per minute per IP" limit is not enforced globally. There is also no CAPTCHA/bot check. A script can create unlimited unverified User rows (each with a bcrypt cost-12 hash, so also CPU cost) and send up to 5 verification emails per hour to any third-party address (the only cap is the per-address OTP quota).
- Fix: shared-store rate limit; per-email and per-IP caps in the DB; add Turnstile/hCaptcha on sign-up. Note `clientIp` trusts the first `x-forwarded-for` value; on Vercel that is platform-set, but fall back to `x-real-ip` and never use "unknown" as a shared bucket for all clients (currently all requests without the header share one bucket).

### M3. Network failure during sign-up submit leaves the form stuck in loading forever
- File: app/(public)/signup/page.tsx:44-61
- Problem: `await fetch(...)` is not in try/catch. If the request fails (offline, DNS, timeout, Vercel 504 with non-JSON is handled but a thrown TypeError is not), the promise rejects, `setLoading(false)` is never reached and the button spins permanently with no error message. The user must reload and re-enter everything.
- Fix: wrap in try/catch/finally; on catch `setError("Network problem. Check your connection and try again.")`; always `setLoading(false)` in finally.

### M4. Network failure during OTP verify freezes the code boxes
- File: components/shared/otp-verify.tsx:42-53 and app/(public)/signup/page.tsx:63-72
- Problem: `onVerify` (the `verify` function) awaits `fetch` without try/catch. A thrown error leaves `state === "checking"`, and the inputs are `disabled={state === "checking"}` (line ~112). The card never recovers and there is no message. Reloading loses `pending` (it is only in React state), so the user cannot re-enter the code and must restart sign-up (which then triggers H2 and the cooldown).
- Fix: try/catch in `submit` (set state "bad" with a "Network problem" message and re-enable). Also persist the pending email in sessionStorage, or give the login page a clear "enter your code" path (it already has one via EMAIL_NOT_VERIFIED, so surface a link: "Already signed up? Log in to finish verifying").

### M5. Refresh or browser Back on the OTP screen loses state, with no in-page way back to the code screen
- File: app/(public)/signup/page.tsx:34, 95-105
- Problem: `pending` is plain React state. Refresh, the browser Back button, or accidental navigation drops it. The user's account already exists (unverified) and a valid code is in their inbox, but the sign-up page offers no way to enter it. Re-submitting the form triggers the takeover branch (H1/H2), which overwrites the password and usually returns the 30 s cooldown error. The only graceful route is Log in, which works (login page sends a code on EMAIL_NOT_VERIFIED) but the sign-up page never tells the user that.
- Fix: keep `pending` in sessionStorage and restore it on mount; show a "Already got a code? Log in to verify" hint; push a history entry when entering the OTP step so Back returns to the form rather than leaving the page.

### M6. Email-send failure after user creation: account is created, user sees a misleading 429 error, and quota is burned
- Files: app/api/auth/signup/route.ts:60-81, lib/otp.ts:40-47
- Problems:
  1. The User row is created (and for INSTITUTION_ADMIN an Institution row) before the email is sent. If sending fails, the response is 429 with "We couldn't send the email...", a wrong status for a provider failure (should be 502/503). The client shows the error and stays on the form with an existing unverified account.
  2. `issueOtp` invalidates all previous unconsumed codes (line 40) and creates the new row (line 41) BEFORE sending. If the send fails, the old, possibly valid, code in the user's inbox is already dead and the failed attempt counts toward the 5-per-hour limit (`recent.length >= PER_HOUR`) and starts the 30 s cooldown. Five provider failures lock the address for an hour.
  3. In production, when `lastEmailError` is set, line 46 appends it to the user-facing message. It can contain the SMTP error code and response text (up to 120 chars, e.g. auth or host details). This leaks provider internals to anonymous users.
  4. If no provider is configured in production (neither RESEND_API_KEY nor SMTP_HOST), `sendEmail` returns false and every sign-up returns this error while still creating a user row each time.
- Fix: send first, then persist the new code and invalidate old ones only on success (or create the row, send, and delete the row and restore the old codes on failure); return 503 with a generic message; drop `lastEmailError` from the response (log it server-side); do not count failed sends toward the hourly quota; check `emailConfigured()` at the top of the route.

### M7. Takeover path ignores role, institution code and institution name
- File: app/api/auth/signup/route.ts:26-39 versus 41-56
- Problems: The existing-row branch returns before the institution/role logic, so:
  - A teacher who typed a wrong institution code on attempt 1 (400 returned before `user.create`, so no row exists, fine) is OK. But if attempt 1 failed at email send (M6), then attempt 2 with a different or corrected code hits the takeover branch and the code is never validated or applied. The teacher ends up with `institutionId` null (or the old value) with no error.
  - Role is never updated. If attempt 1 was the Institution tab and the user then switches to Student, the account stays INSTITUTION_ADMIN; `finish()` then pushes to `/onboarding` or the tab's dashboard (signup/page.tsx:92) and middleware redirects them somewhere else, and trial fields are not set. The reverse (Student to Institution) leaves a TRIALING student with no institution.
  - Each retry of the Institution tab path that gets past line 52 creates a new Institution row (join code generated), and nothing deletes the orphan if the user create fails or the account is never verified.
- Fix: share one code path for validation and apply role/institution only on first verified creation (or inside the transaction in `otp/verify`); wrap institution + user create in `prisma.$transaction`.

---

## LOW

### L1. Concurrent double submit returns a 500 and can orphan an Institution
- File: app/api/auth/signup/route.ts:22, 52-60
- Two near-simultaneous requests (double click before React re-renders the disabled button, or two tabs) both see no existing user, both create. The second `user.create` throws a unique violation (P2002 on `email` or `emailCanonical`), which `handler` converts to `{"error":"Internal server error"}`. For an Institution sign-up the Institution row was created at line 52 before the failing user create and is left orphaned. Also two OTP emails can go out because `issueOtp` check-then-create is not atomic (otp.ts:29-41), and the second call invalidates the first emailed code, so the user may type the first email's code and be told it is wrong.
- Fix: catch P2002 and respond 409 (or fall through to the resend flow); wrap institution + user creation in a transaction; make the cooldown check atomic (single `createMany ... where not exists` or an advisory lock).

### L2. Email enumeration through sign-up and resend
- Files: app/api/auth/signup/route.ts:30, app/api/auth/otp/send/route.ts:15-17
- Sign-up returns 409 "An account with this email already exists" for verified accounts, while otp/send's own comment says it aims to avoid probing. Also otp/send returns 429 for pending accounts during cooldown but 200 for unknown ones, which reveals pending sign-ups. Some enumeration on sign-up is common and may be an accepted tradeoff; flagging because the codebase intends otherwise.
- Fix: accept and respond "check your email" in both cases (and send a "you already have an account" email), or accept the risk knowingly.

### L3. Gmail canonicalisation: plus-stripping applied to every domain and edge cases
- File: lib/email-guard.ts:9
- `local0.split("+")[0]` runs for all domains. Many providers treat `+` as a literal character or as a distinct mailbox (some school/Workspace setups), so `ana+teacher@school.org` and `ana@school.org` are wrongly treated as one inbox and the second user gets "account already exists". Also an address like `+x@gmail.com` (valid for zod) canonicalises to `@gmail.com`, so every such address collides on the unique `emailCanonical` column.
- Fix: strip `+tag` and dots only for gmail.com/googlemail.com; reject or leave unchanged if the resulting local part is empty.

### L4. Legacy accounts have null emailCanonical, so dotted/plus variants bypass the one-per-inbox rule
- File: app/api/auth/signup/route.ts:22 with prisma/schema.prisma:110 (`emailCanonical String? @unique`)
- Accounts created before this feature have `emailCanonical` null. A new sign-up as `a.b@gmail.com` does not match an old `ab@gmail.com` row, so a second account for the same inbox can be created. I could not verify whether a backfill ran. Fix: backfill `emailCanonical` for all users and make it non-null.

### L5. Users must log in with the exact spelling they signed up with
- Files: signup/route.ts:14, lib/auth.ts:32
- Case is normalised (uppercase emails are fine). But a user who signs up as `a.b+x@gmail.com` cannot log in as `ab@gmail.com`; login looks up the exact lowercased string. Not a bug on its own but surprising next to the "same inbox" messaging. Consider a note in the form, or look up by `emailCanonical` for Gmail too.

### L6. Accounts that enable 2-step login get a second, unexpected code email right after verification
- File: app/(public)/signup/page.tsx:81-93 with lib/auth.ts:41-48
- `finish()` calls `signIn("credentials", {email, password})` without an `otp`. When `twoFactorEnabled` is true, `authorize` issues a LOGIN code and throws OTP_REQUIRED. The user receives a second email seconds after the first and is sent to `/login?verified=1`, where they have to wait or enter that code. The login page's OTP step likely works, but the user has just proven inbox ownership. Fix: skip the 2-step requirement for the first login immediately after SIGNUP verification (for example mark a short-lived "just verified" flag, or `recentlyVerified(email, "SIGNUP", 2)` in authorize).

### L7. Wrong-code messaging: after 5 wrong tries the correct code is also rejected with "isn't right"
- Files: lib/otp.ts:57, app/api/auth/otp/verify/route.ts:12
- When `attempts >= 5` the function returns false without telling the user the code is locked. A user who mistypes five times, then types the right code, sees the same "That code isn't right, or it has expired" message and will keep retrying. Expired codes and locked codes share the same message too. Fix: return a distinct reason (`locked`, `expired`) and show "Too many tries. Request a new code."

### L8. Password and field validation gaps
- File: lib/validation.ts:5-19
  - No maximum password length. bcrypt (bcryptjs) uses only the first 72 bytes, so two different long passwords can be equal, and a multi-MB password is hashed/parsed anyway. Add `.max(72)`.
  - Email has no `.max(254)`; arbitrary long strings go to DNS lookup and the DB.
  - Policy accepts `password1`, `12345678a`, and the user's own email/name. Consider a short deny-list.
  - `name` is not trimmed: `"  "` (two spaces) passes `min(2)` and gets stored. Same for `institutionName` ("   " is truthy, so the "name is required" check at signup/route.ts:49 is bypassed). Use `.trim()` before `.min(...)`.
  - zod `.email()` rejects leading/trailing whitespace; mobile keyboards often append a space, producing "Enter a valid email". Add `.trim()` before `.email()` (and `.toLowerCase()`).

### L9. Teacher institution code is case- and whitespace-sensitive
- Files: signup/route.ts:44, signup/page.tsx:158
- The placeholder shows uppercase `AB3K9XQ2`, but `findUnique({ joinCode })` is exact. A lowercase or space-padded code returns "Invalid institution code." Fix: `.trim().toUpperCase()` on the server (and in the schema transform).
- Also (needs product decision, unverified impact): a teacher with a valid code is attached to the institution at creation time, before email verification and with no admin approval. Check what institution admins can see about attached teachers.

### L10. Institution tab: empty name is only caught on the server after expensive work
- Files: signup/page.tsx:19 (`institutionName` optional in the client schema), signup/route.ts:23, 48-51
- The client does not mark the field required, so the request is sent, DNS lookup and a bcrypt cost-12 hash run, and only then the server returns 400. Add a client check (or conditional schema) and move the check ahead of the bcrypt hash. Also hashing before the 409 branch means duplicate-email requests cost a full bcrypt: move line 23 after the `existing` check (and after cheap validations).

### L11. Smaller issues
- Disposable-domain list is only ~40 entries and matches exact domain only (lib/email-guard.ts:15-27); subdomains and the many other providers pass. The OTP is the real control, so low priority.
- MX check accepts a null MX record (`.`, RFC 7505) because `mx.length` is 1 (email-guard.ts:33). DNS errors other than ENOTFOUND/ENODATA (timeouts, SERVFAIL) are accepted by design (line 40).
- The 3 s DNS timeout `setTimeout` is never cleared (email-guard.ts:31), a small leak per request.
- Stale-closure: clicking "Go back" during the 1.3 s success animation (otp-verify.tsx:44) still runs `finish()` with the old `pending`, so the user is signed in even though they backed out. Harmless but odd.
- `resend` resets the 30 s timer and the message even on error (otp-verify.tsx:79-83); when the server says "try again in an hour", the UI still shows "Resend in 30s" repeatedly. The 429 `wait` value returned by the API is ignored by both signup/page.tsx:53-57 and the resend handler.
- OTP HMAC key falls back to the literal "atlas" if NEXTAUTH_SECRET is unset (lib/otp.ts:24). A 4-digit space hashed with a public key is trivially reversible from any DB read. Fail hard in production if the secret is missing.
- OtpCode and unverified User rows are never cleaned up (no job or TTL deletion found in the files I read); `OtpCode` grows with every request and unverified users stay forever. Add a scheduled purge (for example unverified users older than 7 days, and used/expired codes).
- Accessibility: role="tablist" buttons have no `aria-controls`/tabpanel or arrow-key handling (signup/page.tsx:114-131); error paragraphs (`text-error`) have no `role="alert"` or `aria-describedby`, so screen readers do not announce failures; the checkbox error appears only at the bottom of the form, away from the checkboxes.

---

## Checked and working as intended
- Uppercase email: lower-cased and trimmed server-side in signup, otp/send, otp/verify, issueOtp, verifyOtp and authorize.
- Missing terms/age checkbox: blocked on the client (page.tsx:45) and enforced on the server by `z.literal(true)` (validation.ts:16-17); direct API calls without them get 400.
- Role escalation: the `role` enum excludes ADMIN; the server never trusts a role outside STUDENT/TEACHER/INSTITUTION_ADMIN. (Self-registering as INSTITUTION_ADMIN with any name is open by design.)
- Gmail dot/plus variants and googlemail.com for NEW accounts: collapsed correctly and blocked with 409 when the original is verified.
- Invalid JSON and missing fields: 400 via `parseBody`.
- Unverified accounts cannot log in: `authorize` throws EMAIL_NOT_VERIFIED, and the login page re-sends a code (login/page.tsx:63-66).
- Tab-switching in the form: values for other tabs are kept in react-hook-form but ignored by the server, so no wrong data is stored for a new account.

## Not verified
- POST behaviour of the live API (web_fetch is GET-only); everything above comes from code.
- Whether a backfill of `emailCanonical` exists, whether a cleanup job exists elsewhere, and what Google sign-in does when it meets an existing unverified password account (PrismaAdapter default; `allowDangerousEmailAccountLinking` was not found in lib/auth.ts).
