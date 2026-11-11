# QA 11: coursework checker, practice tests, mock exams, dashboard, content, planner

Scope: code review only (no credentials; no live requests were needed). Files are under C:\Users\affan\Downloads\Atlas. Line numbers are approximate; function names are given so each spot is easy to find.

Counts: CRITICAL 0, HIGH 5 (1.1, 2.1, 2.2, 2.7, 5.1), MEDIUM 9, LOW 12.

---

## 1. Coursework checker and hoop upload

### 1.1 HIGH: AI cost limits are per-lambda memory, so they do not hold on Vercel
`lib/rate-limit.ts` keeps hits in a module-level `Map`. On Vercel each warm instance has its own Map and cold starts reset it. The coursework daily cap (`courseworkCheckLimit`, default 5 per 24 h, `lib/anthropic.ts:31`), practice-test submit (4/min), study-plan (3/h), Pip ideas (6/min) and diagnostic (5/day) are therefore soft. A student (or a script with one valid cookie) can send concurrent requests and get many more than the limit, each sending a PDF of up to 25 MB as base64 to Claude (`app/api/ai/coursework-check/route.ts`, `pdfs` branch).
Fix: back the limiter with Upstash/Redis or a Postgres counter. For the coursework cap, count `CourseWorkSubmission` rows from the last 24 h instead; the data is already stored.

### 1.2 MEDIUM: uploaded files are readable by any logged-in user who has the key
`app/api/files/[...key]/route.ts` only calls `requireAuth()`; no ownership or role check. Coursework PDFs are stored as `coursework/<uuid>.pdf` (`lib/storage.ts`) and the URL is saved in `CourseWorkSubmission.fileUrl`. UUIDs are not guessable, but any leaked URL (shared screenshot, history on a shared computer, logs) opens a student's work for every account, and premium books/papers for free users. The paywall for files is "URL stripping", not enforcement.
Fix: for `coursework/` allow only the owner, that student's teachers and admins (look up by `fileUrl`). For premium content resolve the owning Book/PastPaper/Video and run `withPaywallCheck`.

### 1.3 MEDIUM: file is stored before the AI call succeeds
`coursework-check/route.ts`: `saveFile()` runs, then `completeJson`. On failure it returns 502 but the `StoredFile` row (up to 25 MB bytea in Neon) stays, and the rate-limit slot is spent. The limiter is also called before validation, so a 400 costs a slot. Retrying during an AI outage fills the DB.
Fix: validate, call the AI, then save the file and create the submission (or delete the stored file in the catch). Call `enforceRateLimit` after validation.

### 1.4 MEDIUM: upload validation is name/type only; big files fail with a vague error
- `isPdf` trusts `upload.type` or the `.pdf` extension (route and `HoopUpload.acceptFile`). No `%PDF-` magic-byte check and no client size check. A renamed non-PDF is stored, sent to Claude as a document, and fails with a generic 502.
- Server limit is 25 MB, but Vercel rejects bodies over about 4.5 MB before the route runs, with a non-JSON 413. The page does `res.json().catch(() => ({}))` and shows only "Upload failed." The student plays the hoop game with a 20 MB file, then fails at submit.
Fix: reject files over 4 MB in `acceptFile` with a clear message, check the first 5 bytes for `%PDF-` on both sides, and map status 413 to a friendly message in the page.

### 1.5 LOW: `maxDuration = 120` is above the Vercel Hobby limit (60 s)
`coursework-check/route.ts:9`. If the project is on Hobby, long PDFs time out at the platform and the client gets a non-JSON response. I could not confirm the plan.

### 1.6 LOW: "tap to shoot" does not work for a tap on the ball
In `hoop-upload.tsx` the `up` handler: a tap on the ball leaves `aimAt` at the ball's home position, so `thUser = atan2(0,0) = 0`. That is more than 45 degrees from `thRim`, so it launches a flat non-perfect shot and misses. The hint says "tap or release to shoot". The canvas `aria-label` says "Drag back from the ball", but the code aims toward the pointer (no slingshot).
Fix: if the pointer moved less than about 12 px between down and up, call the auto shot; align the copy with the real mechanic.

### 1.7 LOW: touch behaviour
`.hu-canvas` is `inset:0` with `touch-action:none` (atlas-fx.css:195) and covers the whole zone while a file is pending, so a vertical swipe starting there cannot scroll the page. Pointer capture is used correctly, but `pointercancel` is wired to the same handler as `pointerup`, so an OS cancel (edge swipe, incoming call) fires a real shot.
Fix: give `pointercancel` its own handler that resets `state = "rest"`; limit the hit area to a box around `home()`.

### 1.8 LOW: performance mode only partly honoured
`html[data-perf="on"] * { animation:none !important }` (atlas-fx.css:273) does not stop the Web Animations API, so the chip flight (`c.animate(...)` in the `[file]` effect) still runs, and that effect only checks `prefers-reduced-motion`. The rAF game loop also runs (acceptable as the game is interactive).
Fix: also check `document.documentElement.dataset.perf === "on"` beside `reduce`.

### 1.9 LOW: rAF / listener hygiene (checked, no leak found) and two fragilities
Cleanup cancels rAF, disconnects the ResizeObserver and removes all four canvas listeners; the `done` branch cancels and then calls `attachNow`. Fragilities: (a) the game effect depends on `attachNow`, which depends on the `onFile` prop. The checker passes the stable `setFile`, but any caller passing an inline function would reset the ball on every re-render; store `onFile` in a ref. (b) `onDrop` has no `busy` guard, so a file can be swapped mid-check although the remove button is disabled; add `if (busy) return`. Extra dropped files are silently ignored.

### 1.10 LOW: PDF and text both sent
If both are sent the PDF is stored but only the text is graded (`pdfs` is undefined when `textContent` is non-empty), so the stored file is linked to feedback that never read it.

---

## 2. Practice tests and mock exams

### 2.1 HIGH: auto-submit retry loop on any server error
`practice-test/[id]/page.tsx`: when time is up the effect calls `submit()`. In the catch it sets `autoRef.current = false`, and `finally` sets `submitting` false. The effect depends on `submitting`/`remaining`, so it fires again immediately. During an AI outage (the route returns 502 "press Submit again") or after a 429 from the 4/min limiter, the client re-posts continuously, and each 502 attempt has already spent the parallel marking calls. I did not run it, this is from reading the effect.
Fix: do not reset `autoRef` on failure; set a `retryAt` (30-60 s, with backoff) and show a "Retry now" button.

### 2.2 HIGH: double submit race gives duplicate attempts and inflated performance
`submit/route.ts` reads `test.status`, runs the long AI marking (up to 60 s), and only at the end writes `SUBMITTED`. The 409 check is read-then-write. Two overlapping requests (two tabs, auto-submit plus the Hand in button, or the loop in 2.1) both pass it, both run `questionAttempt.createMany` (duplicate rows for the same `practiceTestId`) and both call `updatePerformance`, inflating attempts and ascent score. The `submitting` flag protects only one tab.
Fix: claim first: `prisma.practiceTest.updateMany({ where: { id, studentId, status: "IN_PROGRESS" }, data: { status: "SUBMITTING" } })`; if count is 0 return 409; restore to `IN_PROGRESS` if marking fails. Add a unique index on `(practiceTestId, questionId)`.

### 2.3 MEDIUM: timer is advisory only; server never rejects late submissions
GET returns `endsAt`; the client counts down as `endsAt - Date.now()`. `submit/route.ts` never compares to `startedAt + durationMin`. A student can set the device clock back, keep the tab open past the deadline, or call the API hours later. `timeSpentSec` is client-supplied and trusted. Tab sleep and refresh are handled well: the countdown recomputes from `Date.now()`, `begun` is persisted in `rationale`, and mark schemes/answers are not sent until `SUBMITTED`.
Fix: in submit, compare now to `startedAt + durationMin*60000 + grace`; reject or flag `late: true`. Derive `timeSpentSec` on the server. Send a server time offset to the client to blunt clock tamper.

### 2.4 MEDIUM: expired tests stay open and reviewable
`practice-test/route.ts` POST: a begun test past its deadline is skipped and a new test is built, but the old row stays `IN_PROGRESS` forever. Its URL still returns the questions and still accepts a submit (2.3), so the paper can be reviewed after time is up and handed in with no penalty.
Fix: mark expired tests auto-submitted/`EXPIRED` when creating the next one, and make GET return that state past the grace window.

### 2.5 LOW: answers live only in localStorage
Keys `atlas-pt:<id>` and `atlas-ans:pt-<id>-<q>` never reach the server. Switching device or clearing storage mid-test loses everything, and the deadline auto-submit then sends blanks. On shared computers the next user sees drafts (not cleared at sign-out).
Fix: debounce-save drafts server-side; clear on sign-out.

### 2.6 LOW: submit validation gaps
`picked` is limited to 0-9 but not to `options.length - 1`, so `picked: 9` on a 4-option MCQ records "J. " as the submitted answer. The `answers` record has no key-count cap (unknown ids are ignored).
Fix: reject `picked >= options.length`; cap keys at 100.

### 2.7 HIGH (depends on env): mock-exam result webhook is open when the secret is unset
`app/api/mock-exams/result/route.ts`: with `SIMULATOR_WEBHOOK_SECRET` unset the signature check is skipped, with no `NODE_ENV` guard. Anyone who reaches the URL can POST a result for any student id: it writes `MockExam`, notifies teachers and triggers a diagnostic. `launch/route.ts` separately falls back to the literal secret `"dev-secret"`. I cannot see the Vercel env, so verify this first. (I did not call the live endpoint.)
Fix: in production without a secret return 503; remove the `"dev-secret"` fallback. Add `score <= maxScore` to `mockExamResultSchema` (today 500/60 is accepted and shown as 833%).

### 2.8 MEDIUM: webhook ignores the launch token and exam row; replay and overwrite
Launch creates a `MockExam` and signs `studentId.examId.expiry`, but the result handler never uses `examId` or the token. It upserts on `externalSessionId`, and the update branch does not check the existing row's `studentId`, so a reused session id rewrites another student's result. The HMAC has no timestamp, so a captured signed body replays forever. `launch` has no rate limit (unbounded pending `MockExam` rows), no `subjectId` validation and no subscription check.
Fix: include `examId` in the payload and update that row; check `existing.studentId === data.studentId`; sign `timestamp.body` with a 5-minute window; validate `subjectId`; rate-limit launch.

### 2.9 LOW: mock-exams page behaviour
After the simulator finishes inside the iframe the "Recent results" list is not refreshed (the webhook is async), and a refresh loses `launchUrl`. History comes from `/api/student/dashboard`, which runs 7+ queries and may call `updatePerformance`, to read three rows. The iframe has no `sandbox` and no failure fallback besides "Open full screen". `fetch("/api/subjects").then(r => r.json())` has no `.catch`.
Fix: poll history every 10 s while the iframe is open; add a small mock-exams list route.

---

## 3. Dashboard, study plan, diagnostic, profile

### 3.1 MEDIUM: streak uses UTC days and never decays on display
`lib/activity.ts touchStreak` uses `Math.floor(ms / 86400000)`, i.e. UTC midnight. In UTC+6 the day rolls over at 06:00 local, so activity at 05:30 and 07:30 on the same local day counts as two days (streak +1), and a missed local day can look consecutive. In UTC-5/-8 evening study straddles midnight UTC the other way. Also `dashboard/route.ts` returns the stored `streakDays`, so a student inactive for 10 days still sees the old number until their next activity.
Also: `void touchStreak(...)`, `void trackEvent(...)` and `void generateDiagnostic(...)` are not awaited in route handlers (lessons, practice submit, coursework, mock webhook). On serverless the work can be cut off once the response is sent.
Fix: store a timezone per user (client sends `Intl.DateTimeFormat().resolvedOptions().timeZone`) and compute day keys in it; in the dashboard return 0 when `lastActiveAt` is before the start of yesterday in that zone; use `after()`/`waitUntil` or `await` for background work.

### 3.2 LOW: dashboard GET writes data; new-student case is safe
`dashboard/route.ts` calls `updatePerformance()` on first view when no row exists (a write in a GET; parallel tabs can race). For a new student the empties are handled: `accuracy` is null when `total` is 0, `streakDays ?? 0`, arrays default empty, and the page prints "–". No NaN found.

### 3.3 LOW: diagnostic and study plan
`Trend` guards `points.length < 2` before dividing by `length - 1`, and `pct()` guards `possible` 0: no divide-by-zero. `POST /api/student/study-plan/regenerate` has no premium check, unlike diagnostic and Pip ideas (please confirm the intent; its 3/h limit is in-memory, see 1.1). Ticked tasks are stored under one key `atlas-plan-checked` per browser, not per user or per plan, so a regenerated plan reuses old ticks and users on a shared browser share them.
Fix: key by user id and plan timestamp.

### 3.4 LOW: profile
`updateSchema` silently drops invalid target grades and names shorter than 2 characters, so the save looks successful but did nothing. `examDate` accepts past dates.

---

## 4. Subjects, lessons, books, past papers, videos

### 4.1 MEDIUM: invalid subject ids render as a normal empty page
`subjects/[subjectId]/page.tsx`: the units API returns 404 for an unknown id, but the page catches it and sets `units = []`, so `/student/subjects/anything` shows a "Subject" page with working-looking links to lessons, books and flashcards. Books and lessons pages do the same. No crash or leak, but there is no not-found state.
Fix: on 404 show "Subject not found" with a link back.

### 4.2 Paywall via direct URL / API: mostly sound
- Lessons: `GET /api/content/lessons/[id]` runs `withPaywallCheck` server-side (403 `paywalled`); `videoUrl` only appears there. Good.
- Books, past papers, videos, question bank, flashcards: `markLocked` strips `pdfUrl`, `markSchemeUrl`, `url`, `content` on the server for locked items. Good.
- MEDIUM, access tied to JWT: the decision uses `subscriptionStatus` from the JWT (30-day maxAge; refreshed only at login or `update()`, `lib/auth.ts` jwt callback). A cancelled or admin-downgraded student keeps access until refresh, and a newly paying one may not get it. I did not verify that the Stripe webhook or admin package change forces a refresh.
- Uploaded premium files are served by `/api/files/<key>` with login only (1.2).
- `/api/content/books` and `/past-papers` do not set `Cache-Control: no-store` (videos does).

### 4.3 LOW: embed failures
`lib/video-embed.ts` handles watch/embed/youtu.be but not `shorts/`, `live/`, `m.youtube.com`, and drops the hash of private Vimeo links (`vimeo.com/123/abcd`), which then fail inside the iframe. There is no "Open in new tab" fallback under the iframe, so a removed or private video shows YouTube's error in a black box. Uploaded clips use `<video src="/api/files/...">`, and the files route sends the whole body with no `Range` support: seeking fails and iOS Safari often will not play it.
Fix: add `Accept-Ranges`/206 to `app/api/files/[...key]/route.ts`; always show an "Open link" fallback; add the missing URL shapes.

### 4.4 LOW: external URL opening
Books use `window.open(b.pdfUrl, "_blank")` without `noopener`, and admin-entered URLs are not restricted to http(s) or `/api/files/` (see 5.4).

---

## 5. Personal project planner and exemplars

### 5.1 HIGH: a failed load lets autosave overwrite the real project with a blank one
`personal-project/page.tsx` (~line 238): `.catch(() => setData(normalizePP(null)))`. If the GET fails (offline, 500, expired session), the student sees an empty planner, and the first edit autosaves after 900 ms with `PUT`, which fully replaces `data` (`upsert update`). One keystroke wipes the stored plan. There is also no version check, so two tabs/devices overwrite each other (last write wins).
Fix: show an error with Retry and keep the editor disabled until a load succeeds; send `baseUpdatedAt` and return 409 on a stale write; optionally keep one previous revision.

### 5.2 MEDIUM: `keepalive: true` saves fail above 64 KB
`flush()` uses `keepalive: true`. Browsers reject keepalive bodies over 64 KB, while the server accepts 400,000 characters. A long journal (up to 200 rows) makes every save fail ("error"), including the `pagehide` flush, and `dirty` is only retried on the next edit.
Fix: use `keepalive` only below about 60 KB; add a retry timer when `save === "error"` and a `beforeunload` warning when `dirty`.

### 5.3 LOW: shallow server normalisation
`normalizePP` clamps array lengths but not row contents, so a crafted PUT (own account only) can store objects where the UI expects strings and crash that student's own page. Add a zod schema per row type.

### 5.4 MEDIUM: exemplar `fileUrl` accepts any string
`app/api/admin/exemplars/route.ts`: `fileUrl: z.string().min(3).max(500)` accepts `javascript:` and `data:` URLs, and students get `<a href={it.fileUrl} target="_blank">` / `<img src>` in `student/exemplars/page.tsx`. It needs an admin (or a hijacked admin session) to enter it, but then it runs for every student who clicks. `isImage` is decided by extension only.
Fix: `refine(u => /^(https:\/\/|\/api\/files\/)/.test(u))` and `rel="noopener noreferrer"`.

### 5.5 LOW: exemplar filters and access
The subject filter is a case-insensitive `contains`, so short terms match unrelated names; `grade` and `kind` are validated correctly. `GET /api/exemplars` needs login only, with no premium check (confirm that exemplars are meant to be free). Admin delete swallows errors (`.catch(() => null)`) and returns `ok` for unknown ids. Admin upload relies on `/api/admin/upload` and the extension allow-list in `lib/storage.ts`, with no magic-byte check (as in 1.4); I did not review `/api/admin/upload` itself.

### 5.6 LOW: Pip ideas
Premium-gated, answers truncated to 600 characters, output sanitised and capped at 4 ideas. The only issue is the in-memory limiter (1.1).

---

## Suggested fix order
1. Verify `SIMULATOR_WEBHOOK_SECRET` on Vercel; make webhook and launch refuse to run without it (2.7).
2. Fix the auto-submit retry loop and add an atomic claim on submit (2.1, 2.2).
3. Planner: block editing after a failed load, add the version check (5.1, 5.2).
4. Shared rate limiter; coursework cap from DB rows (1.1).
5. Ownership checks on `/api/files` (1.2); server deadline on submit (2.3, 2.4).
6. Timezone-aware streak (3.1), then the LOW items.
