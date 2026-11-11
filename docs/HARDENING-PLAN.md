# Atlas hardening plan (v3, after five independent reviews)

Stack: Next.js 14 on Vercel (serverless), Prisma on Neon Postgres, NextAuth (JWT), Gemini, Stripe, DB-backed rate limits.
Reviews so far: performance/SRE, security/abuse, red-team. Their verdict on v1 was "no" (no rollback, no smoke test, no backup first,
rate-limit lockout risk, obfuscator risk). v2 fixes that. Anything not marked DO NOW is deferred on purpose.

## Rules for every step (definition of done)
1. One subsystem per deploy so a bad change can be bisected. Restore point tag first (already a habit).
2. Before the step: write down the current production deployment URL (for `vercel rollback`/`promote`).
3. After code changes: `npx tsc --noEmit`, then a real `next build` on the user's machine (typecheck alone can pass while the build fails).
4. Deploy, then run the smoke list: landing 200, `/login` 200, `/pricing` 200, `/api/health` 200, `/api/subjects` 200, signed-in dashboard loads, one question-bank fetch, one AI call. Watch Vercel runtime logs for 5xx for 10 minutes.
5. If anything fails: revert to the restore tag, report. Never stack a second fix on a failed first one.
6. Agents never edit Vercel env vars or the live database schema; they prepare the change and the user applies it.
7. Deploy script safety: `ship-nogit.bat` must refuse to run if `.git-hidden` exists (a crash would otherwise leave the repo "missing").

## Step 0: backup before anything (user action, 10 min)
Neon console: confirm the PITR window and create a branch "pre-hardening" (instant copy). Optional `pg_dump` kept OFF the repo (dumps contain student data; `.gitignore` gets `*.dump`, `*.sql.gz`).

## Step 1: write the rules down (E) — DO NOW, zero risk
`docs/AGENT-RULES.md` + CONTRIBUTING.md: replace in place; no fallbacks/backwards-compat in NEW code unless asked; legacy auth/billing paths that real users depend on stay until the user says otherwise; delete the replaced code in the same change; no `await` inside loops or serial independent awaits; every outbound call has a timeout; every list has `take`; one source of truth. Dead-code removal: grep-proven zero references, list shown to the user first, never auto-deleted.

## Step 2: polling (D) — DO NOW
Findings: `SessionGuard` 15 s/tab calls `/api/auth/alive` which runs 2 DB queries (`requireRole` -> `assertSessionLive`). Bell 60 s. teacher-pending 20 s.
- Shared `usePoll` hook: pause when hidden, resume + immediate run on visibility/focus/online, jitter, back-off when nothing changes.
- Session guard keeps revocation correct: still checked on every focus/visibility; interval 15 s -> 45 s while visible. `/api/auth/alive` result cached 20 s per instance by user+device (revocation lag max 20 s + 45 s, acceptable; documented).
- Bell 60 s -> 120 s visible only. teacher-pending stays 20 s while visible (UX), back-off to 60 s after 5 min.
Verify: idle visible tab ~1-2 req/min each; hidden tab 0.

## Step 3: server speed (A) — DO NOW (code only, no schema)
Concrete, from the real code: dashboard route (N subjects x 2 joined counts -> one `groupBy`; run perf profile / tierMap / study plan in the same `Promise.all`), question-bank route (parallel selection + tierMap, count + findMany together, remove `await` in loop, units + grouping together), JWT callback (parallelise independent awaits where safe), `Promise.all` in `assertSessionLive`. Gemini total budget capped ~20 s. Measure DB round-trips per request before/after, not "await counts". Behaviour identical (tests: compare JSON output before/after for a seeded student where possible).
Needs user to apply (not agent): indexes `QuestionAttempt(studentId, createdAt)`, `QuestionAttempt(studentId, isCorrect)`, `TopicalQuestion(unitId, difficulty)`, `Assignment(dueDate)` via `prisma db push` (additive, safe); Neon pooled URL `pgbouncer=true&connection_limit=5` (NOT 1: it would serialise Promise.all); Vercel function region = Neon region (verify in Neon console first).

## Step 4: rate limiting (G) — DO NOW in report-only first
Review corrections: there is no `/api` middleware; content endpoints (`question-bank`, `questions`, `books`, `videos`, `flashcards`, `exemplars`) have none; non-listed keys use per-instance memory; `clientIp` fallback is spoofable; per-email login lock can be abused.
- Shared (DB) counters by default for everything except a tiny allowlist; fail OPEN if the DB counter is down (never site-wide 429).
- Key by user id when signed in, IP only when anonymous (a school shares one IP, so no blanket per-IP limit for signed-in users).
- New limits: content endpoints (per-user 120/min, plus a per-user daily extraction cap on the question bank page size/offset), exemplars, `/api/auth/alive` exempt from blanket rules, Stripe webhook and cron exempt.
- Login: per-email limit keeps, but add per-IP+email pair so a stranger cannot lock out someone else from their own device.
- Run 24 h in log-only mode (counts logged, no blocking) before enforcing on new endpoints.
- Cloudflare: not code. `docs/CLOUDFLARE.md` ready for when the domain exists: per-IP 300/min global is NOT used (NAT); login 10/min, signup 5/min, OTP 8/10 min, AI 30/min, Turnstile on signup/login, use `cf-connecting-ip`.

## Step 5: signup/OTP verification (H) — DO NOW (small)
Traced: the server blocks login until `emailVerified`, but the gate is `termsAcceptedAt && !emailVerified`; the OTP is 4 digits with ~25 guesses/hour/address. Fixes: gate on `!emailVerified` alone (after a backfill check of existing users so nobody is locked out), 6-digit code, per-email lifetime guess cap, delete dead `/api/auth/verify-email`. Lite mode: confirm auto detection + toggle on the login page; no change unless broken.

## Step 6: anti-cloning (C) — DO NOW, honest scope
Obfuscation is deterrence only. Real protection: server-side logic/prompts/entitlements (already), no source maps (default off, verify), tier-gated question content (already), per-user extraction caps (step 4), canary questions, ToS clause.
- Exemplar PDFs in `public/exemplars` are downloadable without login: move behind an authenticated, tier-checked route. This changes URLs, so it's a separate decision and deploy; the user approves first.
- "black" tool: read its source, run only on a COPY of the build output in an isolated folder with no `.env`, compare behaviour in a preview deploy and parse time on a low-end device. Adopt only if it passes all three. Default is no.

## Step 7: reliability extras — DEFERRED / DOCS
`/api/health`, uptime ping, Sentry decision, chunked `purge` cron with lock, Gemini global daily spend ceiling with kill-switch, files out of Postgres (`StoredFile`) to object storage, scheduled off-platform backup, restore drill, `docs/SCALING.md` (questions to ask at 100 / 1k / 10k, 100k ladder is documentation only: read replicas, queues, Redis are NOT built now), load test only against a Neon branch + preview.

## Step 8: AI pillars (F) — AFTER 1-6
`docs/AI-PILLARS.md` mapping Perceive/Reason/Act/Learn per feature; smallest Learn hook (thumbs up/down stored) only if the user wants it.

Verdict criteria: plan executes if each step has restore tag, smoke list, rollback and one-subsystem scope. No step changes the schema, billing or auth semantics without user approval.

---
## v3 amendments (after round 2: feasibility + adversarial review; all five reviewers now agree each step is safe as amended)

Deviations from your asks, stated plainly so nothing is silently dropped:
- Push instead of polling: Vercel serverless cannot hold open connections, and Supabase/Convex means migrating off Neon (you chose to stay). So: polling is cut to the minimum (hidden = zero, visible = slow, back-off) and a push migration note is kept in `docs/SCALING.md`. This is a reduction, not full push.
- Cloudflare: needs your domain; docs only until then. In-code limits cover the gap.
- "black": default NO. Client JS cannot be hidden, only made costly to read; it can break hydration and slows low-end devices. It is evaluated on a copy of the build only. Real protection = server-side logic, tier-gated content, extraction caps, canaries.
- 100k users: documentation and a ladder of questions, not infrastructure we build now.
- Agent pillars: documentation plus a thumbs up/down "Learn" hook only if you say so.

Changes to the steps:
- Step 2: NO cache inside `assertSessionLive`. The alive route simply runs every 45 s visible + on focus (revocation lag <= ~50 s), no per-instance cache (it would not hold on serverless anyway). `ephemeral-session` (test account) also uses `usePoll`.
- Step 3: JWT-callback queries stay in their current order (`isTeacherPending` dependency); only provably independent awaits move into `Promise.all`. Verification = same JSON for the same inputs, checked by reading the code diff and a before/after of the route's query list (no seeded fixture exists). Gemini total budget 20 s. A global daily AI-call ceiling (one cheap counter per AI call, switches AI to "busy" instead of billing without limit) moves up to this step.
- Step 4: NO database write on content endpoints (extra load defeats the purpose). Content endpoints get a cheap in-memory limiter that fails open, plus a hard page-size cap (question bank 300 -> 100 rows) as the extraction control. DB counters stay only for sensitive/costly routes. IP limits for anonymous auth routes are raised so a classroom on one IP is not blocked (signup 10 -> 40/min, otp-send 12 -> 40/min, otp-verify 20 -> 60/min, login:ip 80 -> 300/15 min), and the bare per-email login limit is replaced by an IP+email pair limit plus a generous per-email ceiling (stops a stranger locking someone out). Log-only phase for 24 h is replaced by conservative limits because the new ones only protect, never block normal use.
- Step 5: the `!emailVerified` gate change is DROPPED (signup always stamps terms, so it adds nothing and could lock out legacy rows). The 6-digit OTP is DROPPED (touches ~15 files and the deploy window). Instead: cap OTP guessing per email per hour across all codes and lower code re-issues, no UI change. `/api/auth/verify-email` is inspected first; deleted only if proven unused and not a verification hole.
- Enforcement of rule 1: `scripts/check-perf-rules.cjs` flags `await` inside loops and 3+ serial independent awaits in `app/api` and `lib`; run before every deploy.
- Deploy mechanics: Vercel builds with `next build` on deploy and keeps the previous production deployment live if the build fails, so a failed build cannot take the site down; a bad runtime change is rolled back with the restore tag + redeploy, or `vercel rollback`.
- Lite-mode test checklist for you: Chrome DevTools > Performance > CPU 4x slowdown, throttle network, and `?lite=1` style toggle; confirm no WebGL and no blur layers.
