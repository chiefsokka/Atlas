# 17 - Payments / paywall, Teacher portal, Institution portal (code review)

Scope: lib/paywall.ts, lib/stripe.ts, lib/auth.ts (claims), app/api/stripe/*, app/api/subscription/status, app/api/content/*, app/api/classrooms/**, app/api/teacher/*, app/api/institution/overview, app/api/auth/signup, app/api/admin/users, teacher and institution pages.
Method: code review only. Live checks: 3 unauthenticated GETs (webhook, subscription/status, classrooms) returned empty bodies through the fetch tool, so I could not read the status codes; nothing was learned from them. No auth, no writes. Stripe behaviour is reasoned from code, not tested against Stripe.

Line numbers are within each file; where I only have a function name I say so.

## Summary

| Severity | Count |
|---|---|
| CRITICAL | 1 |
| HIGH | 4 |
| MEDIUM | 7 |
| LOW | 5 |

Top issues: (1) any INSTITUTION_ADMIN can read and use any classroom in any institution, (2) JWT claims never refresh after a Stripe webhook, so paying users stay locked and cancelled users stay unlocked for up to 30 days, (3) self-signup as TEACHER or INSTITUTION_ADMIN gives free premium content forever.

---

## CRITICAL

### C1. Cross-tenant classroom access for every INSTITUTION_ADMIN
File: lib/classroom.ts, authorizeClassroom, lines ~25-27 (`const isInstAdmin = role === "INSTITUTION_ADMIN"; if (!isTeacher && !isStudent && role !== "ADMIN" && !isInstAdmin) throw 403`).
Problem: the check only tests the role. It never compares `classroom.institutionId` with the caller's `institutionId`. Anyone can self-register as INSTITUTION_ADMIN (signupSchema allows it; app/api/auth/signup/route.ts creates a fresh institution, no verification, no payment). Such a user can then call, with any classroom id:
- GET /api/classrooms/{id}: returns every enrolled student's name and email, teacher email, announcements.
- GET /api/classrooms/{id}/assignments: all submissions with student names.
- GET /api/classrooms/{id}/grades: grades, feedback, rubric scores for every student.
- GET /api/classrooms/{id}/attendance: attendance records.
Further, the write routes use `authorizeClassroom` first and then check `teacherId === user` or ADMIN, so writes are blocked. Reads are not.
Also, GET /api/classrooms for INSTITUTION_ADMIN with `institutionId` null uses `"__none__"`, which is fine. The hole is only the by-id path.
Repro: sign up as institution admin, learn a classroom cuid (appears in notification links, join flow responses, shared URLs), request the endpoints above.
Fix: in authorizeClassroom, for INSTITUTION_ADMIN require `classroom.institutionId && classroom.institutionId === sessionInstitutionId` (pass institutionId into the helper). Also stop returning student emails to other students (see M3).
Mitigating factor: ids are cuids, not guessable. Practical risk is leaked ids (notification URLs, screenshots, a teacher's own link). Still a missing authorization check on student grade data of minors, so CRITICAL.

---

## HIGH

### H1. JWT subscription claims are frozen; Stripe webhook and admin changes do not reach the user
Files: lib/auth.ts lines ~100-130 (jwt callback refreshes DB claims only when `user?.id || trigger === "update"`); app/api/stripe/webhook/route.ts (updates DB only); app/api/admin/users/route.ts PATCH; session maxAge 30 days (auth.ts line 20).
Problem: every paywall check (lib/paywall.ts, all /api/content/*, /api/ai/*, check-answer) reads `session.user.subscriptionStatus` and `trialEndsAt` from the token. After Checkout succeeds the webhook sets the DB row, but the user's token still says TRIALING-expired or NONE. Result:
- A student who just paid is still paywalled until they sign out and in. Success URL `/student/subscription?success=1` does not call `useSession().update()` (I did not find it in the page's fetch code; unverified beyond a grep of fetch calls).
- A student who cancels or whose payment fails (webhook sets CANCELED or PAST_DUE) keeps premium for up to 30 days because the token still says ACTIVE.
- Admin "package" changes (admin/users PATCH) have the same delay for the target user. The 5-minute device re-check in the jwt callback (`chk`) deliberately skips the claim refresh.
Fix: in the jwt callback, on the existing 5-minute `chk` branch also reload `role, subscriptionStatus, trialEndsAt, package, institutionId` (one extra select, same query tick). Additionally call `update()` from the subscription page when `?success=1` is present. For paywall decisions on expensive endpoints (AI), read from DB rather than the token.

### H2. Free premium for any self-signed-up TEACHER or INSTITUTION_ADMIN
Files: lib/paywall.ts line 22 (`role === "ADMIN" || "TEACHER" || "INSTITUTION_ADMIN"` returns the item); app/api/content/question-bank/route.ts line ~40 (`canAccess = !isStudent || hasActiveSubscription(...)`), same shape in books, flashcards, past-papers, questions, videos routes.
Problem: signup (lib/validation.ts line 13) lets anyone pick TEACHER or INSTITUTION_ADMIN with only an OTP-verified email. No school domain check, no admin approval. Premium content, including answers and file URLs the paywall hides from students, is then unlocked permanently with no trial limit. This also defeats trial-farming controls: a student just registers as a teacher.
Fix: either gate teacher/institution signup behind admin approval or institution invite code (required `institutionCode` for TEACHER, validated), or restrict the premium bypass to teachers with a verified `institutionId` whose institution has a plan. At minimum, do not bypass for institutions with `planId` null.
Note: I did not verify whether the AI routes (ai/chat etc.) apply the same bypass; they call hasActiveSubscription without role exceptions, which would make teachers blocked from AI but able to read premium content. Inconsistent either way.

### H3. Stripe-trial users are paywalled because `trialEndsAt` is never updated by the webhook
Files: app/api/stripe/checkout/route.ts line ~40 (`trial_period_days: plan.trialDays`), app/api/stripe/webhook/route.ts lines ~29-71, lib/auth.ts hasActiveSubscription lines ~178-184.
Problem: Stripe status `trialing` maps to TRIALING, but the webhook never writes `trial_end` into `User.trialEndsAt`. The signup trial (7 days) has already expired by the time most users subscribe, so `hasActiveSubscription("TRIALING", expiredDate)` returns false. A user who starts a plan with trialDays > 0 pays nothing and gets no access until Stripe flips to active. If the old trialEndsAt is null (non-student), access is unlimited instead.
Also the reverse: a student with 3 days of signup trial left who buys gets two overlapping trials, and plan.trialDays can stack with the free 7 days.
Fix: in the webhook set `trialEndsAt: sub.trial_end ? new Date(sub.trial_end*1000) : null` and treat Stripe as the source of truth for TRIALING while subscribed. Don't offer `trial_period_days` to a user who has already had the signup trial.

### H4. Webhook is not idempotent, not order-safe, and handles only subscription.* events
File: app/api/stripe/webhook/route.ts.
Problems:
1. No event-id store. Stripe retries and manual replays reprocess each event. The writes are upserts so mostly harmless, but see 2.
2. Out-of-order delivery: `customer.subscription.updated` arriving after `.deleted` (or an old `updated` replayed) overwrites CANCELED with ACTIVE. The code uses the event payload, never re-fetches the subscription, never compares `event.created`.
3. Unknown plan: when `stripePriceId` matches no `SubscriptionPlan` the user's `subscriptionStatus` is still updated (transaction runs the user.update) but no UserSubscription row is written, so User.subscriptionStatus and UserSubscription drift (status page then shows subscription null with premium on).
4. `subscription.deleted` hard-sets CANCELED even if the user holds a different, still-active subscription (checkout allows a second subscription, see M1).
5. `User.package` is never touched by the webhook. A paying customer shows `package: FREE` on /account, and a cancelled one keeps `PREMIUM` set by an admin. Package and subscriptionStatus are two unsynchronised sources of truth; only subscriptionStatus is ever used for gating (grep shows `package` is only displayed, never enforced).
Positive: signature is verified with the raw body via constructEvent (correct, runtime nodejs); missing secret returns 503; invalid signature 400. Unknown customer is acknowledged with 200 (good).
Fix: store processed `event.id` (small table, unique) and skip repeats; on each event `stripe.subscriptions.retrieve(sub.id)` or compare `event.created` against a stored `lastStripeEventAt`; sync `package` from plan on write; only set CANCELED if `sub.id === existing.stripeSubscriptionId`.

---

## MEDIUM

### M1. Checkout allows multiple concurrent subscriptions and has no idempotency
app/api/stripe/checkout/route.ts lines ~9-45. No check for an existing ACTIVE/TRIALING subscription; a double click or two tabs creates two Checkout sessions, and a user can pay twice. `UserSubscription.userId` is unique so the second subscription overwrites the first row while both bill. Also `customers.create` happens before the DB write; two parallel requests can create two Stripe customers and the later write wins (orphaned customer). Fix: refuse (or redirect to the portal) if the user is already active; pass an idempotency key like `checkout:${userId}:${planId}` to Stripe; lock customer creation with a conditional update.

### M2. Checkout `success_url` relies on `NEXTAUTH_URL` being set
checkout line ~41-42, portal line ~12. If env is unset it builds `undefined/student/subscription...` and Stripe returns a 500 surfaced as generic error. Fail fast with a clear message or fall back to the request origin.

### M3. Students can read every classmate's email
lib/classroom.ts include `enrollments: { include: { student: { select: { id, name, email } } } }` returned verbatim by GET /api/classrooms/{id} to any enrolled student; attendance GET also returns `students` (id, name) list. Fix: strip email (and for students, possibly the whole roster) unless caller is the teacher or admin.

### M4. Attendance POST accepts any studentId
app/api/classrooms/[id]/attendance/route.ts POST. `records[].studentId` is not checked against the class enrolments, so a teacher can write attendance rows for arbitrary users (FK errors give an unhandled 500 for non-existent ids; real ids from other schools succeed and become visible in that student's data). `date` is `new Date(string)` with no yyyy-mm-dd validation, so invalid input produces Invalid Date and a 500; datetime strings produce duplicate rows per time of day, because the unique key includes `date`. Fix: validate `/^\d{4}-\d{2}-\d{2}$/`, normalise to UTC midnight, and filter records to enrolled student ids.

### M5. Grades are not bounded by the assignment's points
lib/validation.ts gradeSchema: `grade: z.number().min(0)` with no max. PATCH /grades does not compare against `assignment.points`, so a teacher typo (e.g. 850/100) is stored and distorts analytics averages. Same for `rubricScores[].points`. Fix: load the assignment and reject grade > points.

### M6. Institution portal shows no students (design gap)
app/api/institution/overview/route.ts lines ~17-21 and app/api/auth/signup/route.ts. Students are queried by `user.institutionId`, but student signup never sets institutionId and there is no student join-by-institution flow (only teachers use `institutionCode`; admin PATCH can set it manually). The institution students page, seat counter (`seatsUsed = students.length`), billing seat bar and recent mock exams will be empty for every real institution, and the badge always reads "Within licence". Fix: derive students from classroom enrolments in institution classrooms (`enrollments some classroom.institutionId`) or set the student's institutionId when they join a class belonging to an institution.

### M7. Seats and plan are never enforced; institution join code is guessable and unrate-limited
Institution.seats default 50 is displayed but not checked anywhere (no check on teacher signup or class join). Teacher join code is `generateJoinCode(8)` using `Math.random` (lib/utils.ts line 12-15): 32^8 space is large, but Math.random is not cryptographically secure, signup has no per-code attempt limit that I could see, and any teacher who knows the code joins that institution instantly and appears in the admin's roster and (via C1-style logic) in institution-wide reports. Classroom join codes are only 6 chars (32^6 ~ 1.07e9) with `/api/classrooms/join` having no rate limit (the rate limiter in lib/rate-limit.ts is in-memory per instance, and the join route does not call it). Fix: `crypto.randomInt` for codes, `enforceRateLimit` on /classrooms/join and signup institution lookup, enforce seats on join, make rate limiting durable (Redis/Upstash) because serverless instances do not share the Map.

---

## LOW

- L1. app/api/classrooms/join/route.ts: schema allows code length 4-12 but codes are 6 (classrooms) so shorter inputs just 404; a student can rejoin after being removed (upsert) and teachers get a "New student joined" notification on every re-join with no dedupe. No teacher UI route to remove a student was found in the teacher pages (the students page is read-only), so there is no way to kick someone who joins with a leaked code except archiving the whole class.
- L2. POST /api/classrooms: `subjectId` is not validated to exist (FK violation gives 500); `institutionId` comes from the JWT, so a teacher whose institution changed keeps stamping the old id until token refresh. ADMIN-created classrooms are owned by the admin user.
- L3. GET /api/classrooms for ADMIN returns archived classrooms too (the `archived:false` is only in the non-admin branch) and INSTITUTION_ADMIN branch returns archived rooms as well; the UI may show deleted classes.
- L4. DELETE /api/classrooms/{id} is a soft archive, and there is no restore endpoint. Archived classes still pass authorizeClassroom, so students can still hit all read endpoints on an archived class.
- L5. Empty states: teacher analytics, coursework and mock-results return empty arrays with 200 (good). `/api/teacher/mock-results` and `/coursework` cap at 200/100 rows with no pagination, so busy teachers silently lose older results. Billing page text contains a visible developer note: "Stripe institutional checkout: TODO" (app/(institution)/institution/billing/page.tsx line 38).

---

## Verified OK (no action needed)

- Stripe webhook verifies signature against the raw body; checkout and portal are authenticated; portal uses the caller's own stripeCustomerId (no IDOR); checkout is STUDENT-only and the price comes from the DB plan, not from the client (client cannot choose price).
- Trial expiry is evaluated at request time via `trialEndsAt` (hasActiveSubscription), so an expired trial does lock premium even though DB status stays TRIALING. Trial is 7 days, set server-side at signup.
- Content list routes strip premium URLs via markLocked and the item routes call hasActiveSubscription server-side; the paywall is not client-only (the modal only reacts to 403 `paywalled`).
- Teacher analytics, coursework, mock-results are scoped to students in the caller's own classrooms; ADMIN sees all.
- Role checks in middleware plus requireRole in API; classroom write routes require class owner or ADMIN.
- Join code hidden from students in GET /classrooms/{id}.
- Email canonicalisation (gmail dots/plus) plus disposable-domain list limits trivial trial farming with one inbox; it does not stop farming with many real addresses or custom domains (no IP/device throttle on signup was seen; the in-memory limiter is per serverless instance).

## Not verified

- Whether the student subscription page refreshes the session on `?success=1`.
- Real HTTP status codes of the live API endpoints (fetch tool returned empty bodies).
- Whether Stripe test/live keys and the webhook endpoint are configured in production, and the actual plan prices on /pricing (rendered by components/marketing/pricing-preview, not reviewed).
- AI route role bypass behaviour for teachers.
