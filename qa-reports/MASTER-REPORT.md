# Atlas QA: master report

Date: 1 Nov 2026. Scope: 17 audit agents (merged from the requested 50 checks), plus a live concurrent-user load test. Detailed per-area reports are in this folder. Everything except the load test is from code review: no agent had a login, and none attacked the live site or sent real emails.

Reports: 01 signup, 02 login, 03 OTP + device limit, 04 forgot password, 06 account + admin, 08 question bank + answer box + Pip, 11 coursework/tests/dashboard/content, 12 flashcards, 17 payments + teacher/institution, 19 landing/public/shell/themes/beam/first-run, 25 forms + all 80 API routes, 29 mobile/a11y/states/data model, 33 design consistency, 38 authz + sessions, 40 injection + abuse, 42 headers/secrets/encryption, 45 vibecode detector, 46 polish + graphics impact, 48 benchmark vs best sites, 49 legal.

## Load test (real browser, GET only)

- Public pages (CDN-cached): 1 to 50 simulated users, 200 requests, 0 failures, p50 about 90 ms, p95 under 250 ms at 50 users.
- Dynamic server routes (session, csrf, providers, dashboard redirect): up to 100 simultaneous users, 300 requests, 0 server errors (only expected 401s and redirects), p50 about 290 ms, p95 about 440 ms. Latency stayed flat as users rose, so the front door scales.
- Not tested: logged-in pages, database-heavy routes, AI routes and uploads (no credentials; AI would cost money). The in-memory rate limiter means these are the likely weak points under real load.

## URGENT: fix first (ranked)

1. Account takeover via 4-digit codes. The attempt limit is a read-then-write race, so parallel guesses beat the 5-try cap; the rate limiter is per-instance memory and does not work on Vercel; reset, 2FA, delete and signup all share one purpose. Estimated up to about 1,000 guesses per hour per account. Fix: atomic attempt increment, separate purpose per use, 6 digits or link token, shared rate limit (Upstash/Vercel KV) plus per-account DB lockout. (01, 03, 04, 40, 42)
2. Signup hijack. `abandoned` check is always true (`signup/route.ts:28`): anyone can overwrite the password of someone mid-signup, then use the victim's own code. Fix: only allow takeover after a real time window and when no code is pending; never overwrite password before the code is verified. (01)
3. Cross-tenant data leak. `authorizeClassroom` (`lib/classroom.ts`) lets any INSTITUTION_ADMIN read any classroom, and anyone can self-register as one. Fix: require matching institutionId and gate privileged roles behind approval. (17, 25, 38)
4. Free premium for anyone. TEACHER and INSTITUTION_ADMIN self-signup bypass the paywall. Fix: approval or verification for those roles. (17, 38)
5. Sessions are never revoked. Device sign-out, admin reset, password change or reset, account delete, role change and subscription change leave the 30-day JWT working on every `/api` route (middleware does not cover `/api`). A demoted admin stays admin. Fix: check a token version/revoked flag in `auth()` and `requireRole`, bump on password change. (02, 06, 38)
6. No login rate limit and no real rate limiting anywhere. Password guessing is unthrottled (tens of thousands per hour); help/chat is an open public AI proxy. Fix: shared limiter, per-account lockout, Turnstile. (40, 42)
7. Forgeable mock-exam results and weak secrets. `/api/mock-exams/result` skips signature checking if `SIMULATOR_WEBHOOK_SECRET` is unset; launch tokens fall back to `"dev-secret"`; OTP HMAC falls back to `"atlas"`. Check these env vars in Vercel now and remove the fallbacks. (11, 25, 42)
8. Private file exposure. `/api/files` only requires login, not ownership; coursework PDFs live in Postgres with no owner. Account deletion does not erase them (and the Terms say it does). (06, 11, 29, 49)
9. Data leaks to students. Question API sends answers and mark schemes for non-premium questions; `/api/student/attempts` trusts client marks (fake levels); `/api/ai/health` shows the Gemini key prefix and makes unthrottled paid calls; classroom API returns classmates' emails. (08, 25, 38)
10. Debug and logging leftovers. `?debug` on public help/chat leaks error text; `lib/email.ts:63` logs full email bodies (OTP codes, reset links) when SMTP is not configured; production DB and Gemini key sit in plaintext `.env`/`.env.local`. (42, 45)
11. Billing integrity. Stripe webhook never syncs `package` or `trialEndsAt`, no idempotency, multiple subscriptions possible; token claims go stale after payment (paid users stay locked out, cancelled keep premium up to 30 days); deleting an account can leave Stripe billing running. (06, 17, 03)
12. Legal exposure. Deletion promise vs reality (above), self-declared age with no parental-consent flow while serving 11-12 year olds (COPPA / GDPR Art 8), undisclosed `atlas-did` cookie and Google Fonts, privacy text names one AI provider but code uses two, governing law is a placeholder. Needs real legal review. (49)

## HIGH: next batch

- Login: open redirect via `callbackUrl` (`/\evil.example`); revoked device causes a redirect loop between /login and the dashboard; 2FA users at the device limit burn codes and never see the device list; `jwt` device check has no try/catch, so a database blip logs users out. (02, 03)
- 3-device limit is bypassed by blocking the `atlas-did` cookie; seats are held after sign-out; `/api/auth/devices` doubles as a password oracle. (03, 38)
- Practice test: auto-submit retry loop on 429/502, double-submit race duplicates attempts, server never checks the deadline. Personal project planner: a failed load shows empty and the next keystroke autosave wipes the stored project. (11)
- Many saves ignore failure: admin role/package/reset, admin settings, teacher attendance/gradebook/schedule/announcements update the screen first and never check `res.ok`. Several loaders show a spinner forever on error. (25, 29)
- Flashcard review saves fail silently; review POST has no checks and can overflow. (12)
- No `global-error.tsx`, one root error/loading/not-found only; a portal crash replaces the whole shell. No cleanup job for OtpCode, UserDevice, VerificationToken. (29)
- Missing CSP, HSTS, Permissions-Policy; KaTeX/MathLive loaded from jsDelivr without SRI. A ready-to-paste headers block is in report 42. (42)
- Mode pop-up only appears for students (teachers/admins never asked); landing beam and canvas ignore performance mode; tilt ignores it (data-tilt vs data-tilting mismatch). (19, 46)
- `/` shortcut opens search while typing a fraction in the equation editor. Overlays (mode pop-up, first-run) have no focus trap or scroll lock. Beam has no WebGL context-loss handling. (19, 46)

## Design consistency and polish (summary)

- More than 100 hard-coded emerald/amber/rose/sky colours in question bank, practice test, diagnostic, exemplars and project pages bypass theme tokens. Two UI kits (152 raw buttons vs 81 `<Button>`), about 25 durations and 7 easings, wording drift (Log in/Sign in, Sign up/Create account, six different landing CTAs, "Could not"/"Couldn't"). Fix list and unified rules in 33.
- Contrast: crimson landing button text 3.65:1; warning and premium colours 3.4 to 3.8:1 on five light palettes. Login/signup/forgot pages have no metadata; Skip intro sits inside aria-hidden. (19, 29)
- Mobile: dialogs have no max height or scroll; Pip panel and palette use `100vh`; `text-sm` inputs likely override the 16px rule (iOS zoom); OTP boxes 2 to 4 truncate pasted codes. No skip link; palette ARIA is wrong. (29, 03)
- Perceived speed: the dashboard is a client fetch behind a spinner; only one loading.tsx. Glass blur over the always-redrawing beam is probably the largest frame-rate cost on Chromebooks and old iPads. Adaptive low-end detection recommended. (46, 48)

## Vibecode detector (45)

Less vibe-coded than typical; real concept (map, compass, Pip). Damage concentrated in: scripted fake "system check" loader with hard-coded 6,117; "Stripe institutional checkout: TODO" shown to school admins; `?debug` on a public endpoint; email bodies logged; dead marketing kit and old `lp/` landing in the repo; about 70 clutter files at the root and `public/landing-redesign` deployed; unlabelled sample data in the hero; heavy glass/gradient use; Sparkles icon overused; stock shadcn files; about 35 Pip animations and 7.8 MB looping video. Nine things to protect are listed in the report.

## Benchmark vs best sites (48)

Atlas leads on MYP-specific criteria scoring, coursework checking, the single-column Today page, and the joined-up diagnostic to plan to practice chain. Biggest gaps: no social proof on landing, no sitemap/robots/manifest/OG image, 18-line pricing page with no annual plan or comparison table, streak is a bare number (no daily goal, freeze, summary), no public sample questions, no PWA, 17-item nav rail. 22 recommendations with effort sizes are in the report.

## What held up

Every admin API route checks ADMIN; `/api/account` only touches the caller's own data; no SQL injection; every `dangerouslySetInnerHTML` is static or sanitized KaTeX; paywall on lessons/books/papers/videos is enforced server-side; question-bank GET and check-answer held up; hoop upload has no listener leaks; iOS zoom guard exists in globals.css.

## Suggested fix order

1. Same day: items 1, 2, 5 (atomic OTP, signup takeover, session revocation) and env checks for item 7; remove debug/logging (10).
2. This week: 3, 4, 6, 8, 9 plus the shared rate limiter; headers block.
3. Next: billing sync (11), failed-save handling, error boundaries, performance-mode coverage, then design tokens and copy unification.
4. Legal review (12) in parallel; Google login after the above.

Limits of this audit: code review only, no logged-in testing, some live fetches returned empty bodies, and effort estimates are indicative. Items marked unverified in the per-area reports need a quick manual check.
