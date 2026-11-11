# 25 - Forms and API routes review

Scope: all 80 route.ts files under app/api, plus every form / mutating fetch in app and components (37 files). Read from code only. Nothing was tested live. "Unverified" marks things that depend on production env vars.

Shared facts used below:
- requireAuth / requireRole (lib/auth.ts:158-175) only check the session. Role and ownership are checked per route.
- middleware.ts does not cover /api. Every route is self-guarded.
- Rate limiter (lib/rate-limit.ts:7) is an in-memory Map per serverless instance, so on Vercel it is best-effort only.

## Part 1: Route table

G = guard. V = validation (zod = parseBody/safeParse, manual = hand checks, none). Verdict: OK, WARN (minor), FIX (see details).

| Route | G | V | Verdict |
|---|---|---|---|
| auth/[...nextauth] | NextAuth | n/a | OK |
| auth/signup | public, RL 10/min/IP | zod | WARN (F9, F13) |
| auth/otp/send | public, RL | zod | WARN (F13) |
| auth/otp/verify | public, RL 20/min | zod | WARN (F6) |
| auth/password/forgot | public, RL | zod | WARN (F6, F13) |
| auth/password/reset | public, RL | zod | WARN (F6) |
| auth/devices | public (email+password), RL 15/min | zod | WARN (F6) |
| auth/change-password | requireAuth | zod | WARN (no RL, F18) |
| auth/verify-email | public token | manual | OK (legacy link flow) |
| account GET/PATCH | requireAuth | zod | OK |
| account/delete | requireAuth + OTP | zod | OK |
| account/unsubscribe | requireAuth | none needed | OK |
| student/onboarding | STUDENT | zod | OK |
| student/profile | STUDENT | zod | OK |
| student/dashboard | STUDENT | none | OK |
| student/attempts | STUDENT | zod | FIX (F4) |
| student/check-answer | STUDENT, RL | zod | OK |
| student/pip-explain | requireAuth (any role), RL | zod | WARN (F14) |
| student/fun-fact | STUDENT, RL | none | OK |
| student/performance GET | STUDENT | none | WARN (writes on GET) |
| student/performance/report | STUDENT, RL | none | OK |
| student/practice-test GET/POST | STUDENT, RL | zod | OK |
| student/practice-test/[id] GET/PATCH | STUDENT + owner | none | OK |
| student/practice-test/[id]/submit | STUDENT + owner, RL | zod | FIX (F5) |
| student/study-plan GET | STUDENT | none | OK |
| student/study-plan/regenerate | STUDENT, RL 3/h | none | WARN (F15) |
| student/personal-project GET/PUT | STUDENT | manual, 400 KB cap | OK |
| student/personal-project/ideas | STUDENT, premium, RL | manual | OK |
| ai/chat GET/POST/DELETE | STUDENT, premium, RL + daily | zod | OK |
| ai/coursework-check | STUDENT, premium, RL (daily) | manual | FIX (F10) |
| ai/diagnostic | STUDENT, premium, RL | none | OK |
| ai/health | any signed-in role | none | FIX (F3) |
| help/chat | PUBLIC, RL by IP | zod | FIX (F8) |
| content/books | requireAuth | manual | WARN (F11) |
| content/past-papers | requireAuth | manual | WARN (F11) |
| content/flashcards | requireAuth | manual | WARN (F11) |
| content/flashcards/[deckId]/session | STUDENT | zod | OK |
| content/lessons/[id] | requireAuth + withPaywallCheck | none | OK |
| content/questions | requireAuth | cast only | FIX (F11) |
| content/question-bank | requireAuth, scoped to chosen subjects | manual, caps | WARN (F12) |
| content/videos | requireAuth | manual, take 500 | OK |
| exemplars | requireAuth | manual, take 300 | OK |
| subjects | public (by design) | none | OK |
| subjects/[id]/units | requireAuth | none | OK |
| search | requireAuth, no RL | manual | WARN (F16) |
| notifications | requireAuth + owner | none | OK |
| subscription/status | requireAuth | none | WARN (F17) |
| stripe/checkout | STUDENT | zod | WARN (F19) |
| stripe/portal | requireAuth + owner | none | OK |
| stripe/webhook | Stripe signature | signature | OK |
| mock-exams/launch | STUDENT | manual | WARN (F7) |
| mock-exams/result | HMAC, RL 60/min | zod | FIX (F7, unverified) |
| mock-exams/result/test | ADMIN, disabled in prod | none | OK |
| classrooms GET/POST | auth / TEACHER+ADMIN | zod | WARN (F2) |
| classrooms/join | STUDENT, no RL | zod | FIX (F20) |
| classrooms/[id] GET/DELETE | authorizeClassroom / owner | none | FIX (F1, F2) |
| classrooms/[id]/announcements | owner/ADMIN | zod | FIX (F1) |
| classrooms/[id]/assignments | member / owner | zod | FIX (F1) |
| classrooms/[id]/attendance | member / owner | zod, weak | FIX (F1, F2) |
| classrooms/[id]/grades | member / owner | zod, no upper bound | WARN (F21) |
| classrooms/[id]/schedule | owner | zod | WARN (F23) |
| classrooms/[id]/submissions | STUDENT, member | manual | WARN (F10) |
| consultancy GET/POST | requireAuth / STUDENT | zod | WARN (F22) |
| consultancy/[id] | ADMIN | zod | WARN (F23) |
| teacher/analytics | TEACHER, ADMIN | none | OK |
| teacher/coursework | TEACHER, ADMIN, scoped | none | OK |
| teacher/mock-results | TEACHER, ADMIN, scoped | none | OK |
| institution/overview | INST_ADMIN, ADMIN | none | WARN (F23) |
| files/[...key] | requireAuth, no ownership | n/a | FIX (F9b) |
| admin/analytics | ADMIN | none | OK |
| admin/users GET/PATCH | ADMIN | zod (GET manual) | WARN (F23) |
| admin/institutions | ADMIN | zod | WARN (F23) |
| admin/plans | ADMIN | zod | OK |
| admin/settings | ADMIN | zod, any key | WARN (F23) |
| admin/upload | ADMIN | saveFile | OK |
| admin/content/[type] GET/POST | ADMIN | zod | OK |
| admin/content/[type]/[id] | ADMIN | allowlist, no type check | WARN (F23) |
| admin/coursework/[id] | ADMIN | zod | WARN (F23) |
| admin/exemplars GET/POST | ADMIN | zod | OK |
| admin/exemplars/[id] | ADMIN | none | OK |

## Part 2: Findings (routes)

### F1. HIGH - Students can read classmates' emails; any institution admin can read any classroom
- lib/classroom.ts:13 includes `student: { id, name, email }` for every enrollment and teacher email. It returns the whole object, and nothing is stripped for students.
- app/api/classrooms/[id]/route.ts:15 returns `{...classroom}` to a student member. The attendance GET (attendance/route.ts:24) returns `students` with emails to students too.
- Repro: enrolled student calls GET /api/classrooms/<id> and reads `enrollments[].student.email`. These are minors' addresses.
- lib/classroom.ts:26-27: any INSTITUTION_ADMIN passes for any classroom id. There is no `classroom.institutionId === user.institutionId` check. Institution signup is open to anyone (signup route, role enum), so a throwaway account is enough. ids are cuids, so it needs a leaked id. It still gives read access to rosters, assignments and attendance across tenants.
- Fix: in authorizeClassroom, for INSTITUTION_ADMIN require `classroom.institutionId === session.user.institutionId`. Return a role-shaped payload. Students get no `email` and only names. Teachers get emails.

### F2. MEDIUM - Attendance accepts arbitrary student ids and dates
- attendance/route.ts:36-43 upserts `studentId` straight from the body. It never checks enrollment. A teacher can write rows for any user id, and a non-existent id gives an FK 500.
- `new Date(data.date)` (line 36) and `new Date(date)` in GET (line 14) with an invalid string throw a Prisma error and return 500. The schema is only `z.string()` (lib/validation.ts:50).
- Fix: filter `records` to enrolled ids and 400 on the rest. Use `z.string().regex(/^\d{4}-\d{2}-\d{2}$/)`. Also add `take` to the GET for ADMIN or institution lists.
- classrooms POST does not validate `subjectId` (FK 500). Same class of bug.

### F3. HIGH - /api/ai/health leaks key details and burns AI quota for any signed-in user
- ai/health/route.ts:11 allows STUDENT, TEACHER, ADMIN and INSTITUTION_ADMIN. It returns `keyLength` and `keyPrefix` (first 3 characters) of GEMINI_API_KEY, the model name, and the raw upstream response body (160 chars). It then makes one Gemini call per model in the chain with no rate limit.
- Impact: any self-registered account can probe repeatedly. It leaks key format, costs money, and can exhaust quota for every student.
- Fix: `requireRole(["ADMIN"])`, drop keyPrefix and keyLength, add enforceRateLimit.

### F4. MEDIUM - Client-reported marks are trusted
- student/attempts/route.ts:11-12,27 stores `isCorrect` and `marksAwarded` as sent. `marksAwarded` has no upper bound and no link to the question's maxMarks. `updatePerformance` then feeds these into the level and ascent score, so a student can forge level-ups.
- Fix: drop these fields from the schema. Compute from the question server-side (as check-answer does), or clamp to `question.maxMarks` and ignore `isCorrect`.

### F5. MEDIUM - Practice test submit is not atomic (double submit duplicates attempts)
- practice-test/[id]/submit/route.ts:47 checks `status === "SUBMITTED"`, then marks (slow AI), then createMany (line 109) and update (line 142). Two parallel POSTs (the rate limit is 4/min and per instance) both pass the check. Each writes a full set of QuestionAttempt rows and inflates attempts and the level. The client guards with `submitting`, but a double tap before state flush or two tabs bypass it.
- Time limit is also not enforced server-side. A test can be submitted after `endsAt`.
- Fix: claim first with `updateMany({where:{id, studentId, status:"IN_PROGRESS"}, data:{status:"SUBMITTING"}})` and abort if count is 0. Reject if now > endsAt plus a grace period.

### F6. MEDIUM - 4-digit OTP is brute-forceable over time; limits are per instance; attempts check is racy
- lib/otp.ts: 10,000 codes, 5 tries per code, 5 new codes per hour per email. This is about 25 guesses an hour per target, roughly 0.25% per hour and about 6% per day if an attacker keeps requesting. That is enough for a persistent attack on password reset (forgot/reset use purpose LOGIN) or on account deletion.
- verifyOtp (lines 51-57) reads `attempts` then increments non-atomically. Parallel requests can exceed MAX_TRIES.
- IP rate limits (lib/rate-limit.ts) do not hold across Vercel instances.
- Fix: make the attempt claim atomic with `updateMany({where:{id, attempts:{lt:MAX_TRIES}}, data:{attempts:{increment:1}}})` and use the count. Lock out reset for the email after N failures in 1 hour. Use 6 digits for reset and delete. Move rate limiting to the DB or Upstash.
- Minor: `process.env.NEXTAUTH_SECRET ?? "atlas"` (otp.ts:24) is a weak fallback. Send errors leak `lastEmailError` to the client (otp.ts:41).

### F7. HIGH if env is missing (unverified) - Mock exam webhook skips signature when secret unset
- mock-exams/result/route.ts:44,52: if SIMULATOR_WEBHOOK_SECRET is unset, the signature check is skipped, in production too. Anyone could POST results for any student id. This notifies teachers and triggers AI diagnostics. launch/route.ts:30 falls back to "dev-secret", and the issued token is never verified anywhere in Atlas.
- Not testable without a signature. I did not send test requests.
- Fix: in production, return 503 if the secret is missing. Validate `score <= maxScore`. Check that `subjectId` exists.
- launch also creates an unbounded number of pending MockExam rows with no rate limit and an unvalidated `subjectId` (FK 500).

### F8. MEDIUM - Public Pip help chat: cost abuse and debug leak
- help/chat/route.ts:19-20: unauthenticated, only 12 requests/min per IP in memory. Each request can send 12 turns of 2000 chars to the model, so AI cost is open to bots across instances.
- Line 38: `?debug` appends `String(err).slice(0,300)` to the response for anyone. Upstream errors can contain request URLs, project ids or key fragments.
- Fix: remove the `debug` branch, add a global daily cap, add Turnstile or require login for long conversations.

### F9. MEDIUM - Signup takeover logic and enumeration
- signup/route.ts:28: `abandoned` is true for any unverified account, since `now - createdAt > 0` is always true. Anyone who knows an unverified address can overwrite its name, password hash and 2FA flag. The "abandoned" notion has no time window. A user mid-signup (code not yet entered) can be locked out by anyone who re-posts that email.
- signup returns 409 "An account with this email already exists" (line 30). Together with F13 this allows enumeration.
- Fix: only allow takeover if `createdAt` is older than about 30 minutes, and keep the old OTP invalid.
- Teachers: `institutionCode` is matched case-sensitively (signup/route.ts, `findUnique({joinCode})`), but the placeholder shows upper-case codes and classroom join uppercases. A user typing lower-case gets "Invalid institution code".

### F9b. MEDIUM - File downloads have no ownership check, and no Range support
- files/[...key]/route.ts:14 is `requireAuth()` only. Any logged-in user, including a fresh self-signup, can download any stored file if they know the key. Keys are UUIDs, so this is a bearer-URL model. Student submissions, coursework PDFs and consultancy files all sit under it. It is safe only as long as URLs never leak, and URLs are shown to teachers, admins and in notifications.
- Serves the whole DB blob in one response with no `Accept-Ranges`. iOS Safari will not play mp4 without Range support, so admin-uploaded videos (up to 4 MB in DB mode) will not play on iPhone.
- Fix: look up the owning record (submission, coursework, consultancy, content) and authorise. Add `X-Content-Type-Options: nosniff` and Range support.

### F10. MEDIUM - Upload endpoints lack size and field limits; formData failures are 500
- ai/coursework-check/route.ts:35-38: `title` and `textContent` have no max length. The whole text goes to the model (cost) and into the DB. `req.formData()` on a non-multipart body throws and returns a generic 500. Daily limit is in memory.
- classrooms/[id]/submissions/route.ts:13-15 and consultancy/route.ts:26: same unbounded `textAnswer`, same 500, no deadline check, no rate limit. Resubmitting after grading keeps the old grade while the work changes.
- storage.ts documents a 25 MB limit, but Vercel rejects over about 4.5 MB before the code runs, so the user sees a platform error page instead of JSON. Only the admin content manager shows a "about 4 MB" message (content-manager.tsx:133). The student upload forms do not.
- Fix: cap text fields (for example 50k chars), wrap formData in try/catch returning 400, and enforce 4 MB client-side with a clear message.

### F11. MEDIUM - Content list routes: unbounded and not subject-scoped
- content/questions/route.ts:14-17: no `take`, so an entire unit's questions load. `difficulty as "EASY"|...` is an unchecked cast, so `?difficulty=foo` gives a Prisma 500. It has no subject scoping, unlike question-bank.
- books, past-papers and flashcards are all unbounded and not limited to the student's chosen subjects (unlike question-bank).
- Fix: validate enums, add `take`.

### F12. MEDIUM - Question bank sends answers and mark schemes to the browser
- question-bank/route.ts:96 only strips `content` for locked premium items. For free or unlocked questions, `content` includes `answer` and `markScheme` (check-answer reads `c.answer` / `c.markScheme` from the same field). The student UI uses `.answer` / `.markScheme` (question-bank/page.tsx, practice-test/[id]/page.tsx).
- Impact: a student can read answers via DevTools before attempting. During a timed practice test the test GET (practice-test/[id]/route.ts) correctly hides them, but the question-bank API gives the same questions with answers.
- Also each call runs 6 queries including up to 3000 units, uncached.
- Fix: send only `text`, `options`, `criteria` until the attempt is checked. Reveal the mark scheme from a separate endpoint after an attempt.

### F13. LOW - Account enumeration through the 429 branch
- otp/send, password/forgot return a generic `ok` for unknown or ineligible emails, but an existing eligible account returns 429 with `wait` on the second call within 30 s (otp.ts:30). Two quick calls separate real from non-existent. The comments claim this is prevented. Fix: return ok in the cooldown branch too, silently skipping the send.

### F14. LOW - Pip explain: history injection and free AI use
- pip-explain/route.ts:17: `history` roles are client-supplied, so a user can forge assistant turns, and the system prompt contains the CONFIDENTIAL answer and mark scheme. This invites prompt-injection to extract the mark scheme. `mode:"full"` gives the final answer even during an in-progress practice test.
- Non-premium questions are usable by expired-trial users (rate limit 20/min only). Intended or not, it spends AI quota.
- Fix: cap history to the last N server-stored turns, or disallow assistant role.

### F15. LOW - study-plan/regenerate has no AI or premium check
- regenerate/route.ts:48: no `hasAi()` or `hasActiveSubscription`. A failed model call returns a generic 500. Wrap in try/catch and return 503, and add the premium check (its sibling endpoints have it).

### F16. LOW - search: no RL, leaks premium flashcards
- search/route.ts:43 matches flashcard `back` text and returns the `front`, with no `isPremium` check, for every subject (not just chosen ones). That gives a yes/no oracle on premium card answers. Eight queries per keystroke with no rate limit. Fix: filter `deck.isPremium` for non-premium users and add a rate limit.

### F17. LOW - subscription/status returns full plan rows
- subscription/status/route.ts:13-15 includes `plan: true` and all plan rows, which include `stripePriceId` / `stripeProductId`. Not secret, but there is no need to send them to students. Use `select`.

### F18. LOW - change-password has no rate limit
- Current-password guesses are unlimited for a stolen session. Add RL by user id. Also no check that new differs from current.

### F19. LOW - Stripe checkout can create a second subscription
- stripe/checkout/route.ts:36 does not check for an existing active subscription or the user's current `subscriptionStatus`. A double click or a second tab creates two checkout sessions and possibly two live subscriptions. The webhook then overwrites `userSubscription`. Add a guard, an idempotency key, and block if already ACTIVE.

### F20. MEDIUM - Classroom join code is guessable; no rate limit
- classrooms/join/route.ts: 6-character code (lib/utils.ts:12), no rate limit, and a student can join any class including other schools'. 404 for bad codes lets automated guessing work. Add RL (for example 10/min per user) and consider requiring teacher approval.

### F21. LOW - Grading has no upper bound
- validation.ts:59-61: `grade` and `rubricScores[].points` are only `min(0)`, so a teacher can enter 9999 against 10 points. The gradebook form sends Number(grade) with no max. The gradebook, assignment and attendance saves ignore failures (see Part 3).

### F22. LOW - Consultancy
- consultancy/route.ts: every request notifies every admin (N inserts), no rate limit, `category` is free text and is interpolated into an HTML email in consultancy/[id]/route.ts (sent only to the same student, so low impact).

### F23. LOW - Misc robustness, admin routes
- admin/users: `role as never` (invalid role gives 500), `Number(page)` gives NaN for junk and a 500. PATCH has no guard against an admin demoting themselves or the last admin, and no check that `institutionId` exists. A role change does not invalidate existing JWTs (role is in the token), so a demoted admin stays admin until the token refreshes. Also changing a user to STUDENT does not create a studentProfile.
- admin/settings: any `key` (1-50 chars) and any JSON object is accepted. Add an allowlist of keys and per-key schemas. Bad AI limits (negative or zero) will break the chat gate.
- admin/content/[type]/[id] PATCH: allowlist is good, but values are not type-checked. Wrong types give 500 with a generic message. Free-text URL fields (`pdfUrl`, `url`, exemplar `fileUrl`) accept any scheme. If rendered as href, `javascript:` is possible, though admin-only.
- admin/institutions, admin/coursework: P2025 on a missing id gives 500 instead of 404. `seats`/`name` have no max.
- institution/overview: students capped at 500 but `seatsUsed` is `students.length` (wrong above 500). ADMIN without institutionId gets 404. Teachers list is unbounded.
- classrooms GET (ADMIN / INSTITUTION_ADMIN) is unbounded. Students/teachers see only theirs.
- performance GET writes to the DB on every read (updatePerformance). Heavy for a GET and called from several pages.
- fun-fact: module-level BATCHES Map is per instance, harmless.

## Part 3: Forms

All forms use the shared `Input` / `Textarea`. iOS zoom: PASS. app/globals.css:540 sets `input,textarea,select{font-size:max(16px,1em)}` unlayered, so it beats the `text-sm` utility on touch screens. `.otp-box` is 24px. Labels: login, signup, forgot, change-password and the teacher forms use `<Label htmlFor>`. Autocomplete is set on login, signup and forgot (email, current-password, new-password, name, one-time-code).

| Form | Validation parity | Error display | Double submit | Notes |
|---|---|---|---|---|
| login | zod shared, OK | inline + banner | Button loading | P1 |
| signup | zod shared (minus terms/age/institutionName) | banner | Button loading | P2 |
| forgot password | hand-rolled regexes, matches server | banner | loading | P3 |
| OTP boxes | n/a | shake + msg | disabled while checking | P4 |
| change-password | native `required/minLength`, no letter+number check | server error only | loading | P5 |
| account page | n/a | one `note` line | none | P6 |
| teacher: attendance | none | NONE | busy | P7 |
| teacher: gradebook | none | NONE | busy | P7 |
| teacher: announcement | none | NONE | busy | P7 |
| teacher: schedule | none | NONE | busy | P7 |
| teacher: assignment, classroom create | server errors shown | banner | busy | OK |
| student: join class, submission, consultancy, coursework | server errors shown | banner | busy | P8 |
| admin: users, settings, plans, consultancy | none | NONE | partial | P7 |
| practice test, personal project, question bank, Pip, AI chat | handled | handled | guarded | OK |
| onboarding, profile | server | banner | busy | OK |

### P1. LOW - login: fire-and-forget fetch
- login/page.tsx: the `/api/auth/otp/send` call in `onSubmit` for EMAIL_NOT_VERIFIED is not awaited safely. A network error throws and `loading` was already reset, but the user sees no message. `showLimit` has no try/catch either.

### P2. MEDIUM - signup: spinner stuck on network failure; hidden fields; client misses a server rule
- signup/page.tsx:48-60: `fetch` is not in try/catch. On a network error (or a 502 HTML page) `res.json()` is guarded but the throw from fetch itself leaves `loading` true forever, so the button spins and the user must reload (and loses the form). Wrap in try/catch/finally.
- Institution name is required server-side only (signup/route.ts:46-48). The client shows no inline error.
- Terms and age checkboxes are outside react-hook-form and report one generic banner (`Please accept...`), at the bottom of a long form, with no `aria-invalid`. On a phone the error can be off-screen. Scroll to it or mark the boxes.
- Values typed in the Teacher/Institution fields remain registered when the tab is switched back to Student and are posted (harmless but sent).

### P3. LOW - forgot password
- The new password is collected before the code, and its rules are only checked when the 4th digit lands (forgot-password/page.tsx `verify`), which then clears the digits and shows an error. Better to validate on blur or disable the OTP step until valid. No show-password toggle or confirmation field, so a typo locks the user out of the new password. `post` has no try/catch (loading stuck on network failure).

### P4. LOW - OTP component
- otp-verify.tsx:48: `setTimeout(onSuccess, 1300)` is not cleared on unmount. If the user clicks "Back to log in" or "Go back" in that window, the redirect still fires.
- Line 105: `maxLength` is 1 on boxes 2-4, so pasting a code into box 2-4 keeps one digit. Only box 1 accepts a full paste or autofill. Backspace on an empty box moves back but does not clear the previous digit.

### P5. LOW - change-password
- change-password/page.tsx:54,58: no `autoComplete` (current-password / new-password), so password managers cannot fill or save. `noValidate` is not set, so native validation tooltips replace the app's styling. No letter+number rule on the client (server rejects with a generic "Validation failed", not the specific message, because parseBody returns `details` that the page ignores).
- `await update()` failure is unhandled; the middleware would loop the user back to /change-password.

### P6. LOW - account page
- account/page.tsx:72,117,60: the Unsubscribe, 2-step toggle, Delete account and device sign-out buttons have no busy/disabled state. Double click sends two requests (a second delete-start returns 429 and shows an error over a working flow). `load()` does `r.json()` without `.ok`, so a 401 leaves "Loading..." forever. Unsubscribe has no confirm and cancels a paid plan on one click.

### P7. MEDIUM - Silent failures on teacher and admin save forms
These save, then show success or close the editor without ever looking at `res.ok`, so a 403, 400 or 500 looks like it worked and the user's input is cleared or the optimistic state stays:
- teacher attendance: attendance/page.tsx:49-60 ("Optimistic" comment). Sets "Saved at HH:mm" even on failure.
- gradebook: gradebook/page.tsx:46-64 clears grade and feedback and closes the dialog regardless. A rejected grade is lost (lost input).
- announcement: classrooms/[id]/page.tsx:42-54 clears title and body regardless.
- schedule: schedule/page.tsx:34-52 sets `saved` regardless.
- admin users (users/page.tsx:50-76) role, package, device reset use optimistic updates and never roll back on failure. admin settings (settings/page.tsx:38-48) shows "saved" on failure. admin plans (subscriptions/page.tsx:56-72) closes the editor on failure. admin consultancy (consultancy/page.tsx:56-64) ignores failure.
- Fix: check `res.ok`, show the server error, and only clear fields on success. Also the gradebook has no `max` on the score input (see F21).

### P8. LOW - student upload forms
- Student classroom submission, consultancy and coursework forms do show errors and disable on busy. None of them warns about the real ~4.5 MB hosting limit (see F10), so a larger file gives a non-JSON platform error and the generic "failed" text. Text typed is kept on error (good).

### What passed
- Practice test: answers persisted to localStorage and cleared only after success; `submitting` guard; error keeps answers.
- Personal project: debounced autosave with dirty flag, retry state, `keepalive`.
- Question bank, Pip helper, AI chat: busy guards present, errors shown.
- Server checks present on all student AI routes (premium + RL), practice test ownership, notifications ownership, Stripe webhook signature.

## Summary of counts
- CRITICAL: 0
- HIGH: 3 (F1, F3, F7 which is conditional/unverified)
- MEDIUM: 11 (F2, F4, F5, F6, F8, F9, F9b, F10, F11, F12, F20) plus form findings P2, P7
- LOW: remaining

Top fixes in order: F1 (classroom payload and institution check), F3 (lock down ai/health), F7 (fail closed on webhook secret), then F12 and F4 (stop trusting or leaking marks), then P7 (silent failures).
