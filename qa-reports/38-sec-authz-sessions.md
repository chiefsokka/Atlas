# 38 - Security part 1: authorization, authentication, sessions

Scope: every file under app/api (about 75 route handlers), middleware.ts, lib/auth.ts, lib/classroom.ts, lib/otp.ts, lib/paywall.ts, lib/storage.ts, signup/login flow. Method: code review only. No requests were sent to the live site. Items marked "reasoned" were not executed.

## Summary

| Severity | Count |
|---|---|
| HIGH | 5 |
| MEDIUM | 8 |
| LOW | 7 |

Top issues:
1. Sessions are never really revoked. Device sign-out, password reset/change, account deletion, role change and subscription change all leave the old 30-day JWT fully working on every /api route (A1).
2. Teacher and institution-admin roles are self-selectable at signup and bypass the paywall (free premium content), and INSTITUTION_ADMIN can read any classroom in any institution (A2, A3).
3. Credential sign-in has no rate limit and 4-digit email codes can be ground down over days (B1, B2).

---

## Part A - Authorization

### A.0 Architecture finding that shapes everything

middleware.ts matcher covers only `/`, `/login`, `/signup`, `/student|teacher|admin|institution/:path*`, `/onboarding/:path*`, `/change-password`, `/account`. **No /api route is behind middleware.** Every handler must self-guard, which they do (requireAuth/requireRole), except the public ones listed below. All portal pages are `"use client"` components (no server-side auth/ownership check in page.tsx; I confirmed for student/classroom/[classroomId] and teacher/classrooms/[id]/*), so real enforcement is the API layer only. That is acceptable, but it means every claim in lib/auth.ts that "middleware blocks revoked sessions" does not hold for the data (see A1).

Consequences of the matcher:
- `mustChangePassword` is enforced only for page navigation (middleware.ts:30). A user with the flag can call every API route directly. LOW.
- Role mismatch redirects only apply to pages. Fine.
- Public pages (/about, /pricing, /trial, /forgot-password) correctly not covered.

### A.1 Route table

Legend: R = role check, O = ownership/tenant check. "ok" = adequate.

| Route | Who may call | R | O | Verdict |
|---|---|---|---|---|
| auth/[...nextauth] | public | n/a | n/a | No rate limit on credentials callback (B1) |
| auth/signup | public | n/a | n/a | role self-select (A2); 409 enumeration (B5); rate limited 10/min/IP |
| auth/otp/send, otp/verify, password/forgot, password/reset | public | n/a | n/a | rate limited per IP; 4-digit code weakness (B2) |
| auth/devices | public (needs password) | n/a | ok (userId from password) | ok |
| auth/verify-email | public (legacy token) | n/a | token+identifier match | ok |
| auth/change-password | any signed in | ok | ok (session id) | ok, but no session revocation (A1) |
| account, account/delete, account/unsubscribe | any signed in | ok | ok (session id) | ok; delete needs email OTP |
| ai/chat, ai/coursework-check, ai/diagnostic | STUDENT | ok | session id | ok |
| ai/health | any role incl. STUDENT | too wide | n/a | **FAIL** (A6) |
| help/chat | public | none | n/a | LOW: `?debug` echoes error text to anonymous callers (help/chat/route.ts:40) |
| admin/* (analytics, content, coursework, exemplars, institutions, plans, settings, upload, users) | ADMIN | ok | n/a | ok, but ADMIN claim is a stale JWT claim (A1) |
| consultancy GET | any signed in | ok | student sees own, ADMIN all | ok (a TEACHER/INSTITUTION_ADMIN gets own list = empty) |
| consultancy POST | STUDENT | ok | own | ok |
| consultancy/[id] PATCH | ADMIN | ok | n/a | ok |
| content/* (books, flashcards, lessons, past-papers, question-bank, questions, videos) | any signed in | n/a | n/a | paywall bypass for non-students (A3); paywall uses stale claim (A5) |
| exemplars, search, subjects/[id]/units | any signed in | n/a | n/a | not fully reviewed for premium leakage; unverified |
| subjects | public | n/a | n/a | ok (names only) |
| files/[...key] | any signed in | none | **none** | **FAIL** (A4) |
| classrooms GET/POST | all / TEACHER+ADMIN | ok | list scoped by teacherId/enrolment/institutionId | ok |
| classrooms/join | STUDENT | ok | by code | no rate limit on code guesses (A9) |
| classrooms/[id] GET | via authorizeClassroom | partial | **no institution check** | **FAIL** (A2) |
| classrooms/[id] DELETE (archive) | owner teacher or ADMIN | ok | ok | ok |
| classrooms/[id]/announcements POST | owner/ADMIN | ok | ok | ok |
| classrooms/[id]/assignments GET | teacher, enrolled student, ADMIN, any INSTITUTION_ADMIN | | | **FAIL** for INSTITUTION_ADMIN (A2) |
| classrooms/[id]/assignments POST | owner/ADMIN | ok | ok | ok |
| classrooms/[id]/attendance GET/POST | as above | ok | studentId in POST body not checked as enrolled | LOW (A8) |
| classrooms/[id]/grades GET/PATCH | as above; PATCH owner/ADMIN | ok | submission scoped to classroom | GET **FAIL** for INSTITUTION_ADMIN; PATCH ok |
| classrooms/[id]/schedule | as above | ok | | same authorizeClassroom gap |
| classrooms/[id]/submissions POST | enrolled STUDENT | ok | assignment scoped to classroom | ok |
| institution/overview | INSTITUTION_ADMIN, ADMIN | ok | institutionId from JWT | ok (JWT claim stale after move, A1). ADMIN has no institution so gets 404 |
| mock-exams/launch | STUDENT | ok | own | falls back to secret "dev-secret" (A7) |
| mock-exams/result | public webhook | HMAC | n/a | fail-open when secret unset (A7) |
| mock-exams/result/test | ADMIN | ok | | ok |
| notifications | any signed in | ok | own | ok |
| stripe/checkout | STUDENT | ok | own | ok |
| stripe/portal | any signed in | ok | own customer id | ok |
| stripe/webhook | Stripe | signature | | ok, fails closed |
| subscription/status | any signed in | ok | own | ok |
| student/* (attempts, check-answer, dashboard, fun-fact, onboarding, performance, personal-project, pip-explain, profile, study-plan) | STUDENT (pip-explain: any signed in) | ok | all keyed on session.user.id | ok |
| student/practice-test/[id], [id]/submit | STUDENT | ok | `test.studentId !== session.user.id` returns 404 | ok (good model for the rest) |
| teacher/analytics, coursework, mock-results | TEACHER, ADMIN | ok | scoped to classrooms where teacherId = self | ok; scope is broader than the class (A10) |

I found no IDOR on attemptId, practice-test id, or userId parameters. Student routes never accept a userId from the client. No route accepts `userId` except admin/users PATCH (ADMIN only).

### A.2 Findings

**A2 - HIGH - authorizeClassroom has no tenant check; INSTITUTION_ADMIN is self-selectable.**
lib/classroom.ts:26-28: `isInstAdmin = role === "INSTITUTION_ADMIN"` grants access to any classroom with no `classroom.institutionId === user.institutionId` test. Confirmed. Affected: GET classrooms/[id] (returns enrolments with student names and emails, teacher email, schedule, announcements), assignments GET (all submissions with student names, `fileUrl`), grades GET (all grades and feedback), attendance GET, schedule GET. All writes are guarded by teacherId or ADMIN, so impact is read-only.
Exploit (reason only): sign up with role INSTITUTION_ADMIN and any institution name (api/auth/signup/route.ts:50-56 creates an institution for free, no vetting), verify email, then call `GET /api/classrooms/<any classroom id>/grades`. Classroom ids are cuids (not enumerable), but they appear in notification links, URLs shared in chats and screenshots, so the barrier is knowledge of one id.
Fix: in authorizeClassroom load `classroom.institutionId` and require `role !== "INSTITUTION_ADMIN" || (classroom.institutionId && classroom.institutionId === sessionInstitutionId)`; pass institutionId as a fourth argument. Also require a vetted admin to create institutions (see A3).

**A1 - HIGH - No effective session revocation (design flaw in lib/auth.ts).**
Facts:
- JWT lives 30 days (auth.ts:23). `requireAuth/requireRole` trust only the token claims; nothing re-reads the user row.
- The only revocation signal is `token.revoked`, computed in the jwt callback from UserDevice.revokedAt (auth.ts:98-104). It is read in exactly one place: the middleware `authorized` callback (middleware.ts:57), which uses `getToken` on the raw cookie. The jwt callback is not run by middleware, so `revoked` only reaches middleware if a prior `/api/auth/session` call rewrote the cookie. `session()` (auth.ts:140) ignores `revoked`, so `/api/*` and all `getServerSession` paths ignore it entirely. Also, in route handlers `getServerSession` cannot persist the updated token, so `chk` never advances there and the DB query for the device runs on every call.
- No `tokenVersion`/`passwordChangedAt` exists. Password reset (password/reset/route.ts), change-password, account delete, admin resetDevices, admin role change, admin package change do not invalidate any token.
- Sessions with no `atlas-did` cookie (auth.ts:96, 104 requires `token.did`) are never checked at all.
Impact: a stolen laptop or cookie keeps full API access for up to 30 days even after "sign out device", "reset password", or admin "reset devices". A demoted ADMIN keeps `role: "ADMIN"` and full /api/admin/* (users PATCH can re-promote anyone) until the token expires; `token.role` is refreshed only at sign-in or `update()`. A deleted user's token still passes requireAuth (writes then fail on foreign keys with 500 instead of 401).
Repro (reason): sign in on browser A, revoke it from browser B via /account, call `GET /api/notifications` from A with the same cookie: succeeds.
Fix: add `User.sessionVersion Int`, put it in the token at sign-in, and in `session()` (or in requireAuth) compare against DB (cache 60 s). Increment on password change/reset, delete, role/institution/package change, and "sign out everywhere". In requireAuth also reject when `token.revoked` is true, and recompute role from DB for admin routes (`requireRole(["ADMIN"])` should hit the DB once).

**A3 - HIGH (business) - Role self-selection gives free premium.**
lib/validation.ts:13 allows `role: STUDENT|TEACHER|INSTITUTION_ADMIN` from an unauthenticated form. lib/paywall.ts:22 and content/books/route.ts:13, question-bank/route.ts:40 treat any non-STUDENT as fully entitled (`role !== "STUDENT" || hasActiveSubscription`). Net effect: a student signs up as TEACHER (no institution code needed, signup/route.ts:42-47 only validates a code if given) and gets all premium books, past papers, videos, lessons, flashcards and question bank for free, forever. Not a classic privilege escalation, but the entire paid tier is bypassed with one dropdown.
Fix: only auto-grant premium preview to ADMIN; make TEACHER and INSTITUTION_ADMIN accounts `pending` until an ADMIN approves (or tie them to a paid institution plan); require institutionCode for TEACHER; create the Institution only after approval.

**A4 - MEDIUM - /api/files has no ownership check (confirmed).**
files/[...key]/route.ts:14 only calls `requireAuth()`. Any logged-in user (including a free STUDENT) can fetch any StoredFile by key, including other students' assignment submissions (`submissions/<uuid>.pdf`), consultancy attachments and coursework files. Mitigation: keys contain `crypto.randomUUID()` (storage.ts:62) so they are not guessable; exposure requires the URL. URLs are returned in API payloads to teachers, INSTITUTION_ADMIN (A2) and admins, and appear in browser history and shared screenshots. Also premium PDFs under `books/` and `past-papers/` are not paywalled at the file layer, so any free user who is given or obtains a premium `pdfUrl` (e.g. from a TEACHER account, A3) can download it; `markLocked` nulls the URL only in list responses.
Exploit: user B obtains `/api/files/submissions/<uuid>.pdf` from any source and loads it while logged in.
Fix: add `ownerId` and `scope` columns to StoredFile, check (owner, teacher of the related classroom, ADMIN) for private folders, and (paywall check) for premium folders. Add `X-Content-Type-Options: nosniff`.

**A5 - MEDIUM - Subscription and package claims are stale for 30 days.**
`token.subscriptionStatus/package/trialEndsAt` are written only at sign-in or `update()` (auth.ts:108-132). I found only one caller of `update()` (app/change-password/page.tsx:33). So: Stripe `customer.subscription.deleted` or an admin setting package FREE does not remove access until expiry or re-login (a paying cancel/refund user keeps premium up to 30 days); conversely a new payer may not get access until re-login. Fix: read subscription state from the DB in `withPaywallCheck` (one indexed lookup) instead of the token, or rotate the token via `update()` after checkout success.

**A6 - MEDIUM - ai/health open to every role and unthrottled.**
ai/health/route.ts:11 lets any logged-in user (a free student) call it; each call fires one live Gemini request per model in the chain (up to the 9 s timeout each) with the server's key, with no rate limit. It also returns `keyLength`, `keyPrefix` (3 chars) and the model name, plus 160 chars of Google's response body. The prefix leak is trivial ("AIz"), but the quota burn / cost abuse is real: a loop of calls exhausts the Gemini quota and breaks Pip and marking for everyone. Fix: `requireRole(["ADMIN"])`, drop keyPrefix/keyLength, rate limit 3/min.

**A7 - MEDIUM - Mock-exam webhook fails open.**
mock-exams/result/route.ts:42-51: when `SIMULATOR_WEBHOOK_SECRET` is unset the HMAC check is skipped (comment says dev only; no NODE_ENV guard). If the Vercel env var is missing, anyone can POST forged scores for any student id and trigger teacher notifications plus Gemini diagnostics. launch/route.ts:30 falls back to the literal secret "dev-secret", so tokens would be forgeable too. Fix: return 503 when the secret is unset in production. I could not check Vercel env.

**A8 - LOW - Attendance POST accepts any studentId.**
attendance/route.ts:44 upserts rows for `records[].studentId` without checking enrolment. A teacher can create attendance rows for arbitrary user ids; GET then returns `student {id,name}` for them, leaking the name for a known user id. Fix: validate ids against `classroom.enrollments`.

**A9 - LOW - classrooms/join has no rate limit** (classrooms/join/route.ts). Code length 4-12; brute-forcing would enroll the attacker in a class and reveal teacher and classmate emails (A11). Add `enforceRateLimit` per user.

**A10 - LOW - Teacher scope is broader than the class.** teacher/coursework and teacher/mock-results and analytics expose all coursework submissions, mock exams and diagnostics of any student who joined any of the teacher's classes, across all subjects and other teachers. Because TEACHER is self-selectable (A3) and creating a class and handing out the join code is trivial, a stranger who persuades a student to join a code can see that student's whole record. Fix: vet teachers, and limit to subject of the class or require explicit student consent.

**A11 - LOW - Students can read classmates' emails.** classrooms/[id] GET returns `enrollments.student.email` and `teacher.email` to any enrolled student (lib/classroom.ts includes them; the route strips only joinCode). Strip email for STUDENT role.

**A12 - LOW - Admin guards.** admin/users PATCH has no protection against an admin demoting themselves or the last admin; `institutionId` is not validated (500 on bad id). No auth impact.

---

## Part B - Authentication and sessions

**B1 - HIGH - No rate limiting or lockout on password sign-in.**
All custom endpoints call `enforceRateLimit`, but NextAuth's `/api/auth/callback/credentials` (authorize, auth.ts:33-57) does not. An attacker can run unlimited online guesses against any account. bcrypt cost 12 (about 250 ms) is the only brake. Password policy is only 8 chars + letter + digit (validation.ts:8-12; reset/change same), no common-password check, so a credential-stuffing list works well. Also timing: unknown user returns without bcrypt (`!user?.passwordHash` at auth.ts:40) while a known user pays about 250 ms, giving a timing user-enumeration oracle (reasoned). Fix: wrap authorize with `enforceRateLimit` keyed on email AND IP, add exponential lockout counters on User, run a dummy bcrypt compare for unknown users, ban top-10k passwords.

**B2 - MEDIUM - 4-digit codes allow slow brute force.**
otp.ts: 10,000 possibilities, 5 tries per code, a new code every 30 s, 5 per hour per (email, purpose). That is 25 guesses/hour per purpose, about 600/day, roughly 6% per day for one account, and the cap is not cumulative (no lockout). Where it matters:
- Password reset (`purpose LOGIN`): anyone can request a reset for a victim email and guess. Success = full account takeover, since reset sets a new password and then they sign in. Ten days of patient guessing is about 45%.
- 2FA login code, when the attacker already knows the password: bypasses 2FA at the same rate.
- Signup code: an attacker who registers a victim's email can eventually verify it and own an account bound to that inbox.
Also the single `LOGIN` purpose is shared by login 2FA, password reset and "turn 2FA off" (account/route.ts:36-39), so a code issued for one is valid for the others.
Fix: 6 digits, add a cumulative per-email failure counter (lock 1 h after 10 wrong), separate OtpPurpose values (RESET, TWOFA, DISABLE_2FA), and also rate limit verify per email, not only per IP.

**B3 - MEDIUM - Password reset and change do not end other sessions** (see A1). Reset also marks an unverified email as verified (reset/route.ts:25), which is correct, but a stolen session survives it.

**B4 - MEDIUM - Device limit is client controlled and easy to evade.**
`atlas-did` is a JavaScript-set cookie (components/shared/device-id.tsx:12), not HttpOnly, value chosen by the client. If absent, `signIn` returns true with no limit (auth.ts:75) and the session is never revocation-checked. Anyone sharing an account can simply block that cookie (or call the NextAuth endpoint with curl) to get unlimited concurrent sessions. Fix: set the device id server-side (HttpOnly) on the first response, and treat a missing id on sign-in as a new device that counts toward the limit.

**B5 - LOW - Account enumeration at signup.** signup/route.ts:~33 returns 409 "An account with this email already exists". otp/send, forgot and the login error text are properly uniform. Rate limited to 10/min/IP. Accept or return the same message with "check your inbox".

**B6 - LOW/MEDIUM - Open redirect via callbackUrl (reasoned, not executed).**
login/page.tsx:46 allows values that start with "/" and not "//". Browsers (and Next's router URL resolution) treat `/\evil.com` as `//evil.com`, and a leading `/` followed by a tab/newline/CR then `/` is stripped by the URL parser into `//evil.com`. `router.push` then performs a hard navigation to the external origin after a successful login. Needs a victim to log in from a crafted link, so it is a phishing helper. Fix: parse with `new URL(cb, location.origin)` and require `url.origin === location.origin`, then push `pathname+search`.

**B7 - LOW - "Abandoned signup" overwrite is immediate.** signup/route.ts:30: `now - createdAt > 0` is always true, so anyone can overwrite name, password hash and 2FA flag of any unverified pending account and reset its codes, evicting a legitimate user mid-signup. They still cannot verify without the inbox, so impact is griefing. The original role and institution are preserved, so an attacker cannot gain a role this way. Fix: require 15+ minutes of age.

**B8 - LOW - Email-verification grandfathering.** authorize (auth.ts:43) enforces verification only when `termsAcceptedAt` is set. I found no API path that lets a new user have `termsAcceptedAt = null` (signup always sets it), so no live bypass; but any legacy or admin-created row with null terms and an unverified, possibly mistyped email can sign in and receive 2FA and reset codes at an unverified address. Google-created users also have no terms stamp (adapter createUser never sets it). Fix: backfill `emailVerified` or force the OTP step for rows without a stamp, and record terms on first Google login.

**B9 - LOW - 2FA not enforced for Google.** When Google OAuth is enabled, the 2FA check lives only in Credentials `authorize` (auth.ts:46-54), so Google sign-in skips it. Practical bypass is narrow: NextAuth refuses to link a Google login to an existing password account (no `allowDangerousEmailAccountLinking`), so only Google-created accounts are affected, but /account lets them switch 2FA on with no effect. Fix: either hide the 2FA toggle for accounts without a password or enforce OTP in the `signIn` callback for all providers.

**B10 - INFO - Cookies/CSRF.** NextAuth session cookie defaults are used (HttpOnly, SameSite=Lax, Secure on https). I found no cookie overrides. NextAuth's own POSTs carry a CSRF token. Custom JSON/multipart API routes have no CSRF token and no Origin check; protection relies solely on SameSite=Lax (cross-site POSTs do not carry the cookie). vercel.app is on the public suffix list so sibling-site cookie attacks are not applicable. Recommend an `Origin` check in `handler()` for non-GET requests as defense in depth. `atlas-did` is not a secret. OTP HMAC key falls back to the literal "atlas" if NEXTAUTH_SECRET is unset (otp.ts:24); NextAuth would also refuse to run in production without it, so low risk.

**B11 - LOW - Code-burning DoS.** Anyone can burn the 5 attempts of a victim's active reset or signup code with wrong guesses and re-trigger requests every 30 s, preventing the victim from completing a reset (per-IP limit only). Same fix as B2 (cumulative per-email counters with per-IP attribution).

## What looks good
Student routes, practice tests, notifications, account and device revocation APIs consistently scope by `session.user.id`; admin routes all use `requireRole(["ADMIN"])`; Stripe webhook is signature-checked and fails closed; `jwt` callback `update()` ignores client-supplied data; bcrypt cost 12; OTPs are stored hashed; the "forgot" and "send" endpoints do not reveal whether an email exists; file path traversal is blocked; upload extensions are whitelisted and MIME is derived from extension.

## Not verified
Premium leakage in exemplars/search/subjects units; the classroom join-code length; whether `SIMULATOR_WEBHOOK_SECRET` and `STRIPE_WEBHOOK_SECRET` are set in production; whether rate limiting (lib/rate-limit.ts) is DB or memory backed on serverless; all `open redirect` and timing items are reasoned, not tested.
