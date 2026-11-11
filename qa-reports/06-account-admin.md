# 06 - /account and Admin portal stress test (code review only)

Scope: app/account/page.tsx, app/api/account/**, app/(admin)/admin/**, app/api/admin/**, plus lib/auth.ts, middleware.ts, stripe webhook, storage, prisma/schema.prisma. No live requests were made. Nothing was run.

Counts: CRITICAL 0, HIGH 5, MEDIUM 8, LOW 6.

What is fine: every app/api/admin/** route calls requireRole(["ADMIN"]) as its first line (analytics, content GET/POST/PATCH/DELETE, coursework, exemplars, institutions, plans, settings, upload, users). No unguarded admin route found. Prisma cascades cover all User relations (section B). Content PATCH uses a field allowlist. marketingOptOut is honoured by the only marketing email that exists.

---------------------------------------------------------------------
## A. HIGH

### H1. Revoked device keeps full API access; revocation only blocks page navigations, and only after up to 5 minutes
- lib/auth.ts:77-83 sets token.revoked, but the session callback (lib/auth.ts:121-130) never exposes it, and requireAuth/requireRole (lib/auth.ts:158-175) only check session.user. The only consumer is middleware.ts:48 (`authorized: !token.revoked`), and the middleware matcher (middleware.ts:79-91) covers page routes only, not /api/*.
- Result: user clicks "Sign out" on a device (app/account/page.tsx:176) or admin clicks "Reset" (admin/users/page.tsx:167). The revoked browser can still call every /api/* route (chat, uploads, account PATCH, delete) for the rest of the 30-day JWT. Pages redirect to login only after the 5-minute recheck (lib/auth.ts:76) runs on a request. This undermines the 3-device limit and the stolen-device case that "Sign out" is meant to fix.
- Fix: in the session callback copy `session.user.revoked = token.revoked`, and throw 401 in requireAuth/requireRole when set. Treat `dev === null` (row missing) as revoked. For account/delete/admin routes do a direct userDevice lookup instead of waiting for the 5-minute recheck.

### H2. Admin role/package changes do not reach the target's JWT; a demoted admin stays admin for up to 30 days
- admin/users/route.ts:66 updates the DB only. The JWT refreshes role/package only on sign-in or `trigger === "update"` (lib/auth.ts:86-110). requireRole reads session.user.role from the JWT. Demoting an ADMIN (or any role change) has no effect until the token expires (maxAge 30 days, auth.ts:20) or the user triggers session update. Middleware also uses the JWT role.
- Same for package/subscriptionStatus: admin sets FREE (ends access) but the user's JWT still says ACTIVE. Not verified whether lib/paywall.ts reads the JWT or the DB, which decides how bad this is.
- Fix: in requireRole re-read `role` from the DB (one indexed lookup) for admin routes, or add a `tokenVersion` on User, bump it on admin changes and compare it in the jwt callback.

### H3. No self-protection or last-admin protection on role change; no confirm; response ignored
- admin/users/route.ts:55-66 and users/page.tsx:50-57,137-146. An admin can change their own role, or the only other admin's role, from a `<select>` whose onChange fires immediately with no confirmation. One misclick demotes the account; after the token refreshes or on re-login, nobody can open /admin.
- users/page.tsx:51-56 does an optimistic update and never checks `res.ok`, so a 403/500 leaves a role displayed that was not saved. Same in changePackage (59-66) and resetDevices (68-76).
- Fix: server side reject `userId === session.user.id && role !== "ADMIN"` and any change that would leave zero admins; client side confirm() for role changes, check `res.ok`, revert on failure.

### H4. Account deletion swallows a Stripe failure, then erases the user
- app/api/account/delete/route.ts:25-29: `subscriptions.cancel` failure is only console.error'd, then `prisma.user.delete` runs. stripeSubscriptionId and stripeCustomerId vanish with the row, so the subscription can no longer be cancelled from Atlas, the customer keeps being billed, and the webhook logs "unknown customer" forever (webhook/route.ts:34). If `stripeConfigured()` is false in an environment holding real subs the cancel is skipped silently.
- Fix: if the cancel fails (except `resource_missing`), return 502 and do not delete. Optionally delete the Stripe customer too.

### H5. `package` is not tied to Stripe; admin and Stripe overwrite each other
- Admin PATCH (admin/users/route.ts:64-65) sets package and subscriptionStatus together (PREMIUM/PRO -> ACTIVE, FREE -> NONE + trialEndsAt null). The Stripe webhook (webhook/route.ts:50) writes only subscriptionStatus, never package. A paying Stripe customer stays package FREE (account page and admin show "FREE plan" while status is ACTIVE). An admin-granted user gets their status overwritten by the next Stripe event for that customer while package still says PREMIUM.
- `package` was not found used for gating anywhere in lib/app/components (gating uses hasActiveSubscription), so package is a label plus a side effect on subscriptionStatus.
- Setting FREE does not cancel an existing Stripe subscription: the user keeps being charged, and the next webhook flips status back to ACTIVE, undoing the admin action.
- Fix: map plan to Package in the webhook and write both in the same transaction. When admin sets FREE and a stripeSubscriptionId exists, cancel in Stripe or refuse with a message. Mark admin grants (e.g. a `packageSource` column or a UserSubscription row) so the webhook does not clobber them.

---------------------------------------------------------------------
## B. MEDIUM

### M1. Deletion leaves uploaded files behind
- StoredFile (schema.prisma:788) has no owner and no relation. Files are referenced only by URL strings: CourseWorkSubmission.fileUrl (schema:688), submissions (api/classrooms/[id]/submissions/route.ts:25), consultancy (api/consultancy/route.ts:39), coursework checker (api/ai/coursework-check/route.ts:56), User.image. delete/route.ts:29 only does `user.delete`. The rows cascade; the file bytes (up to 25 MB each) stay in Postgres or ./uploads forever and remain fetchable via /api/files/<key> by any logged-in user who has the key. The page promises "permanently erases your account, progress and files" (account/page.tsx:143), which is false for files.
- Fix: before the user delete, collect the user's file URLs (CourseWorkSubmission, AssignmentSubmission, ConsultancyRequest, image), derive keys and `storedFile.deleteMany({ where: { key: { in: keys } } })` plus unlink local files. Better: add `ownerId` to StoredFile with onDelete Cascade.

### M2. Other deletion leftovers and side effects
- OtpCode rows (keyed by email only, schema.prisma:819) are not removed; they keep the deleted user's address. Add `otpCode.deleteMany({ where: { email } })`.
- Teacher deletion: Classroom.teacherId cascades (schema:247), taking ClassEnrollments, assignments and the students' submissions/attendance with it. Account page gives no warning for a TEACHER with a populated class. Announcement.authorId also cascades. INSTITUTION_ADMIN deletion leaves the institution adminless (institutionId is SetNull, no check).
- Other devices' JWTs stay valid for up to 30 days after deletion (no DB existence check in requireAuth). Writes referencing the deleted id fail with FK errors and surface as 500s. Fix: in the jwt recheck, if the user row no longer exists, set token.revoked.
- DB cascade audit against schema.prisma: every User relation is Cascade or SetNull (Account, Session, StudentProfile, Classroom, ClassEnrollment, Announcement, FlashcardProgress, QuestionAttempt, PerformanceProfile, PracticeTest, MockExam, AssignmentSubmission, Attendance, UserSubscription, CourseWorkSubmission, DiagnosticReport, ConsultancyRequest (consultant SetNull), ChatMessage, ActivityEvent, Notification, PersonalProject, UserDevice). Complete at DB level. SubjectSelection and ScheduleSlot were not checked for a user link.

### M3. Delete flow double-click and no in-flight guard
- account/page.tsx:180 `startDelete` has no busy state; each click issues a DELETE OTP email (delete/route.ts:19). A second click can return 429 and show an error note while the code form is open. Same for 2FA "Turn off" (page.tsx:162, toggle2fa line 101) which sends a LOGIN OTP per click. Fix: disable buttons while a request is pending.
- Delete step 1 needs only a session, no password. A hijacked session (see H1) plus mailbox access is required, so MEDIUM.

### M4. Account page treats failed responses as success or as "Loading..." forever
- account/page.tsx:92: `fetch("/api/account").then(r => r.json())`. On 401 or 500 the body is `{error}`, `d.me` is undefined, `me` stays falsy and the page shows "Loading…" forever (the catch fires only on network failure). Fix: check `r.ok`, show the error, redirect to /login on 401.
- page.tsx:103: enabling 2FA ignores the response and always shows "2-step login is on."
- page.tsx:123-128 unsubscribe() ignores `r.ok`. On 401/500 it shows "Marketing emails are off. You have no paid plan to cancel." which is wrong. When Stripe throws, unsubscribe/route.ts:13-15 still returns `ok:true, cancelled:false`, so a paying user is told they have no plan to cancel while still being billed. Fix: return an explicit error flag and show "We couldn't cancel your plan, try again".
- page.tsx:176 revoke device: result ignored, no busy state, errors invisible.

### M5. "Unsubscribe" is destructive, unconfirmed and irreversible in the UI
- page.tsx:167-169: one click sets marketingOptOut and schedules Stripe cancellation at period end, no confirm. Nothing in the UI sends `marketingOptOut:false` (PATCH supports it, account/route.ts:31), and there is no un-cancel. A user who only wants fewer emails loses their plan. For admin-granted plans (no stripeSubscriptionId) the button does nothing to the plan but says "no paid plan to cancel". Fix: split into a "Marketing emails" on/off toggle and a separate "Cancel plan" button with confirm.

### M6. marketingOptOut is honoured, but there is no public unsubscribe path
- Only lib/welcome.ts:24 checks the flag. Other sends (lib/otp.ts, api/consultancy/[id]/route.ts:41) are transactional, so nothing violates the opt-out today. But no email carries an unsubscribe link and the only endpoint (/api/account/unsubscribe) needs a login. Any future marketing mail will lack one-click opt-out. Informational/MEDIUM.

### M7. 2FA gaps
- lib/auth.ts:46-51 enforces twoFactorEnabled only in the Credentials authorize(). The Google provider path never checks it, so an account with 2FA on can be entered through Google without a code. Fix: in signIn callback for non-credentials providers, refuse (or require OTP) when twoFactorEnabled.
- account/route.ts:44: turning 2FA ON needs no proof and no check that the email is deliverable; a wrong address locks the user into an OTP_REQUIRED loop. Fix: require an emailed code to enable, as for disable.
- account/route.ts:36-41: the off flow uses OTP purpose "LOGIN", so a login-screen code can disable 2FA and requesting an off-code competes with a login code in progress. Use a dedicated purpose (OtpPurpose enum not inspected).
- account/route.ts:47: `revokeDeviceId` is handled after the `needsCode` early return, so a combined request silently drops the revoke. UI never combines them (LOW).

### M8. Admin users API validation and list issues
- admin/users/route.ts:15 `role as never` accepts any ?role= text; invalid value makes Prisma throw (500, not 400). Line 11 `Number("abc")` is NaN, `Math.max(1, NaN)` is NaN, `skip: NaN` -> 500. Fix: validate with zod.
- `q` has no length cap/trim; `contains` insensitive on email and name has no trigram index (full scan per search; debounced 300 ms in users/page.tsx:46).
- users/page.tsx:36-42: no `r.ok` check; a 401/500 JSON has no `users`, so `setUsers(undefined)` and `users.map` at line 130 throws a client exception (`users === null` check does not catch undefined).
- Rapid select changes fire concurrent PATCHes with no in-flight guard; last server write wins regardless of UI order.
- institutionId (route.ts:50) and userId are not checked to exist: P2003/P2025 become generic 500s. Catch and return 404/409.
- Device count semantics agree across places (revokedAt null and lastSeenAt within 30 days: admin/users/route.ts:33, auth.ts:50, account/route.ts:13). Caveat: lastSeenAt updates only at login and in the 5-minute recheck, and only when `token.did` exists; browsers with cookies blocked never get a row. Admin "Reset" revokes rows but revoked browsers keep API access (H1).
- Pagination math is correct (50/page, setPage(1) on filter change). No N+1: device count uses a relation `_count`; institution name is included in one query.

---------------------------------------------------------------------
## C. LOW

- L1. api/admin/upload/route.ts:10 `folder` is sanitised in storage.ts:55 (no traversal) but a folder of only symbols becomes "", key "/uuid.ext". Deleting content rows ([id]/route.ts:243-257) never deletes the uploaded file, so StoredFile rows pile up in Postgres.
- L2. api/files/[...key]/route.ts:13-27: any logged-in user can read any StoredFile by key, including other students' coursework. Keys are UUIDs so not guessable, but not authorised either. Relevant to M1 because leftover files stay fetchable. Fix: owner column plus check.
- L3. Content delete confirm (content-manager.tsx:185) says "cannot be undone" but not how many children cascade when deleting a Subject/Unit/Chapter/Deck. Show a child count. Confirms exist for content, questions, exemplars and device reset; role/package/institution/plan/settings changes have none.
- L4. Content GET (route.ts:142) and exemplars GET (exemplars/route.ts:198) cap at 500 with no pagination or total; beyond that, items are unreachable in admin.
- L5. Content PATCH ([id]/route.ts:223-231) allowlists field names but does not validate values. `{"order":"abc"}` -> 500 "Could not save"; `{"title":""}` or huge strings accepted. Reuse `SCHEMAS[type].partial()`.
- L6. POST schemas (route.ts:34-75) allow whitespace-only titles (no trim) and unbounded length on several types. `videos.url` (line 29), `books.pdfUrl`, `questions.videoSolutionUrl` accept any string, including `javascript:` URLs. Admin-only input, but if rendered in href or iframe src it is stored XSS against students. Use `z.string().url()` restricted to https.
- Also: institutions PATCH lets `seats` drop below current user count (admin/institutions/route.ts:170); settings PUT accepts any key with arbitrary JSON (admin/settings/route.ts:125); analytics loads all ACTIVE UserSubscription rows to sum MRR (api/admin/analytics/route.ts:301, use groupBy) and counts UserSubscription.status ACTIVE only, so admin-granted PREMIUM users are not in "active subscriptions" or MRR.

---------------------------------------------------------------------
## D. Role enforcement summary (verified in code)
| Route | Guard |
| --- | --- |
| admin/users GET, PATCH | requireRole(["ADMIN"]) |
| admin/plans GET, PATCH | ADMIN |
| admin/settings GET, PUT | ADMIN |
| admin/upload POST | ADMIN |
| admin/institutions GET, PATCH | ADMIN |
| admin/exemplars GET, POST; [id] DELETE | ADMIN |
| admin/coursework/[id] PATCH | ADMIN |
| admin/analytics GET | ADMIN |
| admin/content/[type] GET, POST; [id] PATCH, DELETE | ADMIN |
| account GET, PATCH; account/delete; account/unsubscribe | requireAuth, all queries scoped to session.user.id; revokeDeviceId is scoped by userId, so no IDOR |

Admin pages are guarded by the middleware prefix check for /admin (role ADMIN only). /account is in the matcher (needs a token) with no role check, which is correct. All of this relies on the JWT role (see H2). Admin accounts cannot be deleted from /account (delete/route.ts:17).

## E. Not verified
- lib/paywall.ts: whether premium gating reads the JWT or the DB (affects H2 severity).
- lib/validation.ts handler(): assumed unknown Prisma errors become 500.
- OtpPurpose enum, lib/otp.ts rate limits and consume semantics; SubjectSelection/ScheduleSlot user links.
- Admin pages paywall, subscriptions, settings, consultancy, institutions were not read for confirm dialogs or error handling; their routes have no destructive verbs.
