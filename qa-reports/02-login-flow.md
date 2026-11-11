# QA 02: Login flow stress test

Scope: app/(public)/login/page.tsx, lib/auth.ts, middleware.ts, types/next-auth.d.ts, plus the files they call (lib/otp.ts, components/shared/otp-verify.tsx, components/shared/device-id.tsx, app/api/auth/devices, app/api/auth/otp/*).
Method: code review only. One live GET (/api/auth/providers, shows only the credentials provider is enabled, so Google paths are dormant in production). No login attempted. next-auth installed version 4.24.14, Next 14.2.x.
Items marked (unverified in browser) were reasoned from code and library source, not executed.

## Summary
CRITICAL 0 | HIGH 4 | MEDIUM 7 | LOW 6

---

## HIGH

### H1. Open redirect through callbackUrl (login/page.tsx:44-47)
`safeCb` only checks `startsWith("/")`, not `startsWith("//")`, not `/login`. Backslash and whitespace variants pass:
- `/login?callbackUrl=/\evil.example`  (browsers parse `\` as `/`, so the URL becomes `//evil.example`)
- `/login?callbackUrl=/%09/evil.example` (the decoded tab is stripped by the URL parser, giving `//evil.example`)
After a successful login, `router.push(safeCb)` resolves to a different origin. Next's app router treats that as an external URL and does a hard navigation. A phishing link on the real login page, followed by a real login, then lands the victim on an attacker site that can say "session expired, log in again".
Fix: validate by parsing, not by string prefix:
```ts
function safePath(cb: string | null) {
  if (!cb) return null;
  try {
    const u = new URL(cb, window.location.origin);
    if (u.origin !== window.location.origin) return null;
    if (u.pathname.startsWith("/login")) return null;
    return u.pathname + u.search + u.hash;
  } catch { return null; }
}
```
Also reject any value containing `\` or control characters before parsing.

### H2. A revoked device gets an infinite redirect loop and cannot log in again (middleware.ts:53,59-73)
Flow: the user signs out a device (account page, /api/auth/devices, or admin resetDevices) -> within 5 minutes that device's session refresh sets `token.revoked = true` in its cookie (lib/auth.ts:84-87, written back by /api/auth/session). From then on:
1. User opens /login or / -> `SIGNED_OUT_ONLY` branch sees any token and redirects to `/student/dashboard`.
2. `/student/dashboard` goes through `withAuth`, `authorized` returns false for `revoked` -> redirect to `/login?callbackUrl=...`.
3. Back to step 1. Browser shows ERR_TOO_MANY_REDIRECTS. Nothing ever calls signOut, so the cookie stays until the user manually clears site data (up to 30 days).
Fix: in the SIGNED_OUT_ONLY branch, ignore tokens with `token.revoked` (`if (token && !token.revoked)`), and let /login render. On /login, when the session is revoked, call `signOut({redirect:false})` to clear the cookie. Better: also clear the cookie in middleware (`res.cookies.delete("__Secure-next-auth.session-token")` and the non-secure name) when `revoked`.

### H3. Revocation is only enforced by middleware page matcher; APIs and server components keep working (middleware.ts:78-91, lib/auth.ts:84-87,144-165)
`config.matcher` excludes /api/*. `requireRole`, `requireAuth`, `auth()` and `session` callback never look at `token.revoked`; the session callback does not even copy it. A device that was signed out (or an account that the admin "reset devices" on, app/api/admin/users/route.ts:59-60) can still call every /api route with its old cookie for the full 30 days. Server pages outside the matcher (any non-portal page using auth()) are also not blocked. Also, `revoked` is only written to the cookie when the client fetches /api/auth/session; getServerSession cannot set cookies, so a user who never loads a client page never gets flagged.
Fix: expose `session.user.revoked` (or make the session callback return null-ish) and have `auth()`/`requireAuth()`/`requireRole()` throw 401 when revoked. Do the device lookup in `auth()` itself on every API call (it is one indexed query), or at minimum every 5 minutes per token as now, but enforced in the helper, not just the middleware.

### H4. 2FA users who hit the 3-device limit are locked out with no way to manage devices (login/page.tsx:84-96, lib/auth.ts:34-49 vs 62-84)
Order inside login is: password -> OTP check (in `authorize`, consumes the code) -> device check (in `signIn` callback). For a 2FA account on a 4th device:
1. Password OK -> OTP_REQUIRED -> OTP card.
2. User enters the correct code -> code is consumed -> `signIn` callback throws DEVICE_LIMIT -> `verify()` returns the string "Already signed in on 3 devices. Sign out of one first." and the card clears.
3. The OTP card has no device list. "Back to log in" and re-submitting just sends another code (OTP_REQUIRED) and the same dead end. `showLimit()` (the device list) is only reached from `onSubmit`, which never sees DEVICE_LIMIT for 2FA users because OTP_REQUIRED fires first.
Each retry also burns one of the 5 emails/hour (lib/otp.ts:19). The only escape is to sign out another device elsewhere.
Related bug in the non-2FA-at-first-step path: `showLimit(..., revokeId)` after revoking calls `attempt(email,password)` (login/page.tsx:78); for a 2FA account that returns OTP_REQUIRED, `!err` is false, and the screen redisplays the limit list showing "2 of 3" with no way forward.
Fix: check the device limit before consuming the OTP. Easiest: in `authorize`, after the password check and before OTP handling, run the same count query and throw DEVICE_LIMIT early; then the existing `showLimit` flow works. Keep the signIn-callback check as a safety net. In `verify()`, on DEVICE_LIMIT call `showLimit(step.email, step.password)` and `setStep(null)` instead of a text message (and keep the code unconsumed, or after revoking, re-run the full 2FA step).

---

## MEDIUM

### M1. OtpVerify can freeze forever on a network error (login/page.tsx:84-96, otp-verify.tsx:44-57)
`verify()` has no try/catch around `fetch("/api/auth/otp/verify")` (line 87). If the request rejects (offline, DNS, aborted on mobile network switch), `onVerify` rejects, `submit()` never leaves `state === "checking"`, and every box is `disabled` (otp-verify.tsx:111). The card is dead; only "Back to log in" works. Same for `proceed()` called via `setTimeout(onSuccess, 1300)`: if `getSession()` throws, the card stays on "Verified successfully / Taking you in..." forever with no error.
Fix: wrap `verify` and `submit` in try/catch -> `setState("bad")` with "Network problem, try again". Wrap `proceed` in try/catch and fall back to `router.push(PORTAL.STUDENT)` or `window.location.assign("/")`.

### M2. Network failure reported as "That code isn't right" (login/page.tsx:52,90-95)
`attempt()` returns "NETWORK" on a thrown signIn, but `verify()` maps every unknown error (including NETWORK, EMAIL_NOT_VERIFIED, generic) to `false`, which `OtpVerify` shows as "That code isn't right. Try again." A user with a good code on a flaky connection keeps retyping a correct code. Fix: return a specific string for NETWORK, and in `onSubmit` add an explicit `NETWORK` message (it currently shows "Couldn't sign you in (NETWORK)").

### M3. Internal error text leaks to the UI (lib/auth.ts:29-52, login/page.tsx:70)
`authorize` has no try/catch. If Prisma, the email sender or `issueOtp` throws (Neon cold start, connection limit), next-auth turns `error.message` into `?error=<message>` and the page renders `Couldn't sign you in (Invalid \`prisma.user.findUnique()\` invocation ...)`. Leaks query shape/DB hints and is unreadable to students. Fix: wrap authorize body; rethrow only the known codes (EMAIL_NOT_VERIFIED, OTP_REQUIRED, OTP_INVALID, OTP_LIMIT, DEVICE_LIMIT); otherwise log and throw `new Error("SERVER_ERROR")`. In the page, map unknown codes to a generic sentence.

### M4. "Too many codes" shown when the email simply failed to send (lib/auth.ts:42-44, lib/otp.ts:47-50)
`if (!sent.ok && !sent.wait) throw new Error("OTP_LIMIT")`. In production `issueOtp` also returns `{ok:false}` with no `wait` when `sendEmail` fails (provider down, bad key, bounce). The user sees "Too many codes requested. Please wait a little" and never gets the real cause. The hourly-limit case has the same effect on a user who already has a valid unexpired code in their inbox: they cannot reach the OTP box at all (OTP_LIMIT is thrown before the card) so the good code is useless. Fix: return distinct codes (OTP_LIMIT vs OTP_SEND_FAILED) and, for the hourly limit, still throw OTP_REQUIRED so the user can type the code they already have.

### M5. Cookie-blocked / session-less browsers loop silently back to the login page (login/page.tsx:40-48)
If the browser refuses the session cookie, `signIn(... redirect:false)` still resolves without `error`; `getSession()` returns null; `role` defaults to "STUDENT"; `router.push("/student/dashboard")`; middleware bounces to `/login?callbackUrl=%2Fstudent%2Fdashboard`. The form reappears with no message, so the user thinks the password is wrong. (Also hits teachers/admins: wrong portal guess.) Fix: in `proceed`, if `session` is null show "Your browser blocked sign-in cookies. Enable cookies for this site and try again." Do not default to STUDENT.

### M6. Device seats are consumed by sign-out-less usage, Safari and shared computers (components/shared/device-id.tsx:9-12, lib/auth.ts:62-70)
- Signing out (portal-shell.tsx:355 `signOut`) does not revoke the UserDevice row; the seat is held for 30 days after `lastSeenAt`. Students on school lab/library PCs that log out properly still use up seats; the 4th computer hits the limit. (Likely common for an MYP school product.)
- The id cookie is written by JS (`document.cookie`). Safari/iOS (ITP) caps script-written cookies to 7 days and nothing refreshes it (`if cookie exists return`). After a week the same iPad becomes a new device, while the old row sits for 30 days. A student using one iPad can hit DEVICE_LIMIT on their own device in about 3 weeks of re-logins. (unverified in browser; known ITP behaviour)
- Private windows/cleared cookies each create a new device row.
Fix: on explicit sign-out, call an endpoint that sets `revokedAt` for the current `did`; set the cookie from the server (Set-Cookie in middleware or a route handler, HttpOnly, 400 days) instead of JS; re-set it on each visit to extend it; consider counting only devices seen in the last 7-14 days.

### M7. No rate limit on the credentials callback (lib/auth.ts:29-52, app/api/auth/[...nextauth]/route.ts)
/api/auth/devices has `enforceRateLimit` (15/min/IP) and OTP routes do, but password guessing against `/api/auth/callback/credentials` has none (the OTP rate limits only protect the code step, which is reached after a correct password). bcrypt cost slows it but does not stop it. Also the OTP counter is not atomic: `verifyOtp` reads `attempts`, compares, then increments (lib/otp.ts:50-61), so N parallel requests all see attempts=0 and each tests a different guess; the 5-try cap can be exceeded by parallelism. 4-digit code, 10000 possibilities. Needs the password first, so exploitation is limited to someone who already has the password, but that is exactly the 2FA threat model. Fix: wrap the NextAuth route handler with `enforceRateLimit` per IP and per email; make the attempt count atomic (`updateMany({where:{id, attempts:{lt:MAX_TRIES}}, data:{attempts:{increment:1}}})` before comparing, and fail if count is 0).

---

## LOW

### L1. Concurrent logins can exceed 3 devices (lib/auth.ts:62-72)
Count-then-upsert is not atomic. Two new devices logging in at the same moment with 2 existing seats both pass. Fix: do the check and insert in a `$transaction` with a serializable level, or lock on the user row.

### L2. Device limit is bypassable by sending no atlas-did cookie (lib/auth.ts:59)
`if (!did) return true`. Anyone sharing an account can script `/api/auth/callback/credentials` without the cookie and get unlimited sessions that are never tracked or revokable. Also `did` is client-chosen with no format check, so any value is accepted. Fix: if the cookie is missing, mint one server-side and set it; validate `/^[0-9a-f]{32}$/`.

### L3. Google sign-in path would show a raw next-auth error page for DEVICE_LIMIT (lib/auth.ts:67, login/page.tsx:34,53)
OAuth flows redirect to `/api/auth/error?error=DEVICE_LIMIT` (no `pages.error` set); the login page only handles lowercase `?error=device_limit`. Dormant today (live /api/auth/providers lists credentials only). Fix: add `pages: { error: "/login" }` and compare case-insensitively.

### L4. Unknown-user timing (lib/auth.ts:31-34)
Missing user returns before `bcrypt.compare`, so response time reveals whether an email is registered. Fix: compare against a dummy hash when the user or hash is missing.

### L5. Unhandled rejection / no feedback in the unverified-email branch and after success (login/page.tsx:57-71)
- `await fetch("/api/auth/otp/send"...)` (line 64) has no catch and ignores 429/errors; a network failure throws out of the RHF submit handler and nothing is shown.
- After success `setLoading(false)` runs before `proceed()`, so the button is clickable again while the dashboard compiles/loads (1-3 s). A second click fires a second signIn. Fix: keep `loading` true until navigation (set false only on error).

### L6. Middleware/role edge cases (middleware.ts:43,66-69; types/next-auth.d.ts:7-14)
- Token without `role` (user deleted or `dbUser` null at sign-in) -> `home = "/login"` -> redirect to `/login/dashboard` (404, not a matched route).
- JWT claims (role, package, subscription, mustChangePassword, deleted user) refresh only on sign-in or `update()`; an admin changing a role/package or a deleted account stays stale up to 30 days. Password change/reset does not invalidate other sessions.
- `Session.user` type lacks `package` (cast at auth.ts:139) and `revoked`; token `package` is typed as a union that `dbUser.package` must match. Add them to the Session type.
- jwt callback DB queries (auth.ts:84-89) have no try/catch outside `.catch` on update; a DB blip makes `/api/auth/session` return 500 and the client appears signed-out.

---

## Branches checked and found OK
- Wrong password / unknown email: both `return null` -> CredentialsSignin -> "Invalid email or password." Correct, no enumeration in message.
- Unverified account: EMAIL_NOT_VERIFIED -> sends code -> OTP card -> `/api/auth/otp/verify` -> `attempt` again. Works. Legacy accounts with `termsAcceptedAt = null` skip verification by design (auth.ts:35); they also can enable 2FA independently. No crash.
- OTP_INVALID/OTP_REQUIRED/OTP_LIMIT: mapped (OTP_LIMIT only text on step 1; see M4).
- Resend in 2FA mode re-runs `attempt` and treats OTP_REQUIRED as success; correct, though the cooldown case (server returns `wait`, no new email) still tells the user "A new code is on its way".
- Role routing: PORTAL map and middleware map agree for all four roles; ADMIN may view all portals; wrong-portal users go to their own dashboard.
- mustChangePassword: both `proceed` and middleware redirect to /change-password; change-password page calls `update()` then reads a fresh session. /api routes are not blocked for such users (acceptable).
- Middleware callbackUrl is a relative path in next-auth 4.24.14 (node_modules/next-auth/next/middleware.js:46), so deep links survive `safeCb`.
- signOut on portal shell uses `callbackUrl: "/"`, which lands on the public home. Fine.
