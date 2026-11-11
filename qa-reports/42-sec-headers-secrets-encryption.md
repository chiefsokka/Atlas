# 42 - Security part 3: HTTP hardening, secrets/supply chain, encryption/privacy

Scope: next.config.mjs, middleware.ts, lib/otp.ts, lib/email.ts, lib/auth.ts, lib/rate-limit.ts, root scripts and logs, .vercelignore, .gitignore, package.json, public/. Read-only review.

Limits of verification (be aware):
- The bash sandbox has no outbound network (curl returned a proxy 403 allowlist error). Only web_fetch could reach the live site.
- web_fetch returned EMPTY bodies and no headers for https://atlas-myp.vercel.app/landing-redesign/index.html and /robots.txt, and the earlier fetches of / and /login were deduplicated (no headers are exposed by the tool in any case). Therefore ALL live response-header statements below are derived from next.config.mjs / code, not observed on the wire. Please confirm once with `curl -sI https://atlas-myp.vercel.app/login` from your PC.
- No credentials used; no brute force; about 4 live requests.

## Severity counts
CRITICAL 0, HIGH 3, MEDIUM 7, LOW 6.

---

## A. HTTP hardening

Current headers (next.config.mjs:34-45, applied to /(.*)): only X-Frame-Options SAMEORIGIN, X-Content-Type-Options nosniff, Referrer-Policy strict-origin-when-cross-origin. poweredByHeader is false (good). vercel.json does not exist. middleware.ts adds no headers and its matcher covers only /, /login, /signup, portals, /onboarding, /change-password, /account (not /api/*).

| # | Sev | Finding | Evidence | Fix |
|---|-----|---------|----------|-----|
| A1 | HIGH | No Content-Security-Policy at all. Any XSS becomes session/page takeover; app uses dangerouslySetInnerHTML in app/(public)/page.tsx:16, app/layout.tsx:53/58/61, components/marketing/site-footer.tsx:12, components/answer/calculator-panel.tsx:57, equation-editor.tsx:13, contour.tsx:28, mascot.tsx:28. Most inputs are static, but the KaTeX call renders student-typed LaTeX (renderLatex), and Pip/AI text is rendered in the UI. | next.config.mjs | Add CSP (block below). Start with Report-Only for a week. Needs 'unsafe-inline' for styles/inline theme scripts in layout.tsx unless you move to nonces. |
| A2 | MEDIUM | No HSTS in app config. Vercel adds `Strict-Transport-Security: max-age=63072000` on *.vercel.app by default, but it is not under your control and will not exist on a custom domain you add later unless set. Not observed (see limits). | next.config.mjs | Set `max-age=63072000; includeSubDomains; preload` explicitly. Only add `preload` once every subdomain is HTTPS. |
| A3 | MEDIUM | frame-ancestors absent; clickjacking protection rests on legacy X-Frame-Options SAMEORIGIN. Fine today, but CSP frame-ancestors 'self' is the modern control. Note: the mock-exam simulator is embedded as an iframe (app/(student)/student/mock-exams/page.tsx uses NEXT_PUBLIC_SIMULATOR_URL), so `frame-src` must allow that origin when you set it. | | Add `frame-ancestors 'self'` and `frame-src 'self' <simulator origin>`. |
| A4 | MEDIUM | No Permissions-Policy. Site is used by children (cameras/mic/geolocation not needed; basketball upload uses file input, not camera - verify components/shared/hoop-upload.tsx does not use getUserMedia). | | `camera=(), microphone=(), geolocation=(), payment=(self), interest-cohort=()`. Loosen camera only if hoop-upload needs it. |
| A5 | MEDIUM | Authenticated API responses: only some routes set `Cache-Control: no-store` (app/api/search, subjects, content/*). Most others set nothing. Next.js route handlers using getServerSession/cookies are dynamic and Vercel does not cache them by default, so risk is low, but explicit headers protect against shared proxies/browsers back-button after logout on a school computer. app/api/files/[...key]/route.ts:19 sends `Cache-Control: private, max-age=3600` with Content-Disposition inline for uploaded user files: after logout a shared school PC still shows the file from disk cache for up to an hour. | | Add `Cache-Control: no-store` on /api/* and on /student,/teacher,/admin,/institution,/account pages via headers() (block below). Change files route to `private, no-cache` for coursework/student files. |
| A6 | MEDIUM | Inline-served user uploads: files route serves any StoredFile as `Content-Disposition: inline` with the stored MIME. If an allowed extension is .html/.svg, an uploaded file becomes same-origin XSS. Check ALLOWED_EXTENSIONS in lib/storage.ts (I saw the check at storage.ts:47-49 but did not enumerate the list). | app/api/files/[...key]/route.ts:17-20 | Ensure .svg/.html/.xml are not allowed, or serve with `Content-Security-Policy: sandbox` and `Content-Disposition: attachment` for non-image/non-pdf types. |
| A7 | LOW | CORS: no Access-Control-* headers anywhere in app or lib (grep clean). Default same-origin behaviour = good. No wildcard. Keep it that way; the Stripe and simulator webhooks are server-to-server and need no CORS. | | None. Do not add `Access-Control-Allow-Origin: *` in headers(). |
| A8 | LOW | Source maps: next.config.mjs does not set productionBrowserSourceMaps (default false), so no .map files are shipped. Not verified on live site. | | Leave unset. |
| A9 | LOW | Public mockup deployed: public/landing-redesign/index.html (+README.txt, project.json) is served at /landing-redesign/index.html. Root `landing-redesign/` is in .vercelignore but public/landing-redesign is not, so the unfinished design is public and indexable. Fetch returned empty body so I could not confirm it is live. It loads Google Fonts only; no secrets. | public/landing-redesign | Delete from public/ or add `X-Robots-Tag: noindex` for `/landing-redesign/:path*`; remove README.txt/project.json. |
| A10 | MEDIUM | Third-party scripts without SRI: components/answer/math-assets.ts:24-50 loads KaTeX css/js and MathLive ESM from cdn.jsdelivr.net. Version is pinned (KATEX_VERSION / MATHLIVE_VERSION) which helps, but there is no `integrity=` and MathLive is loaded by dynamic import() (SRI is impossible for dynamic import). A jsDelivr/npm compromise runs arbitrary JS in the origin of students logged in on the answer page. | math-assets.ts:24,29,44,50 | Best fix: `npm i katex mathlive` and self-host (copy katex.min.css/js and fonts into public/vendor, import mathlive normally). Interim: add integrity + crossorigin="anonymous" to the KaTeX link/script (get hashes with `curl -s URL | openssl dgst -sha384 -binary | openssl base64 -A`) and allow only that host in CSP script-src. |
| A11 | LOW | Google Fonts at app/layout.tsx:45-49 sends visitors' (children's) IPs to Google; third-party CSS without SRI. Privacy rather than exploit. | | Use `next/font/google` (self-hosts at build time) for Cormorant Garamond and Jost; drop the preconnects and the fonts.googleapis/gstatic CSP entries. |
| A12 | LOW | images.remotePatterns allows `**.amazonaws.com` and `**.r2.cloudflarestorage.com`: any bucket on the planet can be proxied through /_next/image (bandwidth abuse / image-optimizer cost, mild SSRF to public hosts only). | next.config.mjs:10-12 | Replace with your exact bucket hostname, or remove until S3 is connected. |

### Ready-to-paste headers() block (replace the existing one in next.config.mjs)

```js
async headers() {
  const isDev = process.env.NODE_ENV !== "production";
  const csp = [
    "default-src 'self'",
    // 'unsafe-inline' is needed today for the inline theme/perf scripts in app/layout.tsx. Move to nonces later.
    `script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net${isDev ? " 'unsafe-eval'" : ""}`,
    "style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net https://fonts.googleapis.com",
    "font-src 'self' data: https://cdn.jsdelivr.net https://fonts.gstatic.com",
    "img-src 'self' data: blob: https://*.amazonaws.com https://*.r2.cloudflarestorage.com",
    "media-src 'self' blob: data:",
    "connect-src 'self' https://cdn.jsdelivr.net https://api.stripe.com",
    "worker-src 'self' blob:",
    // add the simulator origin (NEXT_PUBLIC_SIMULATOR_URL) here
    "frame-src 'self' https://js.stripe.com https://checkout.stripe.com",
    "frame-ancestors 'self'",
    "object-src 'none'",
    "base-uri 'self'",
    "form-action 'self'",
    "upgrade-insecure-requests",
  ].join("; ");

  const security = [
    // switch the key to "Content-Security-Policy" after a week with no violations in the console
    { key: "Content-Security-Policy-Report-Only", value: csp },
    { key: "Strict-Transport-Security", value: "max-age=63072000; includeSubDomains; preload" },
    { key: "X-Content-Type-Options", value: "nosniff" },
    { key: "X-Frame-Options", value: "SAMEORIGIN" },
    { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
    { key: "Permissions-Policy", value: "camera=(), microphone=(), geolocation=(), interest-cohort=(), payment=(self)" },
    { key: "Cross-Origin-Opener-Policy", value: "same-origin-allow-popups" },
    { key: "X-DNS-Prefetch-Control", value: "off" },
  ];

  const noStore = [{ key: "Cache-Control", value: "no-store, max-age=0" }];

  return [
    { source: "/(.*)", headers: security },
    { source: "/api/:path*", headers: noStore },
    { source: "/(student|teacher|admin|institution)/:path*", headers: noStore },
    { source: "/(account|onboarding|change-password|login|signup)", headers: noStore },
    { source: "/landing-redesign/:path*", headers: [{ key: "X-Robots-Tag", value: "noindex, nofollow" }] },
  ];
},
```
Notes: the /api no-store rule would override the explicit `private, max-age=3600` in app/api/files; that is intended. Do not use COEP (would break jsDelivr/Google Fonts without CORP). If Stripe Checkout is a full redirect (not iframe) the frame-src Stripe entries are harmless.

---

## B. Secrets and supply chain

### B1 (HIGH) Mock-exam result webhook accepts unsigned requests in production
- app/api/mock-exams/result/route.ts:44-54: if SIMULATOR_WEBHOOK_SECRET is unset the HMAC check is skipped (only a console.warn). `vercel env ls production` in setup-email2.log (lines ~33-43) lists production variables: SMTP_*, GEMINI_*, ANTHROPIC_MODEL, NEXTAUTH_URL, NEXTAUTH_SECRET, DATABASE_URL(+UNPOOLED). SIMULATOR_WEBHOOK_SECRET is NOT among them (list may predate later changes; verify).
- Consequence: anyone on the internet can POST forged results for any studentId (the route also notifies teachers and triggers the AI diagnostic), limited only by the in-memory 60/min limiter.
- The launch route (app/api/mock-exams/launch/route.ts:30) signs tokens with the literal fallback "dev-secret" - anyone can forge a launch token for any student.
- Fix: set a 32+ byte SIMULATOR_WEBHOOK_SECRET in Vercel (Sensitive), and change both routes to fail closed: `if (!secret) return Response.json({error:"Not configured"},{status:503})` with no "dev-secret" fallback. Until the simulator exists, return 404 from the webhook.

### B2 (MEDIUM) Plaintext production database credential and keys on disk in the project folder
- .env holds a real Neon DATABASE_URL and DATABASE_URL_UNPOOLED (user and password present; values redacted here) and a NEXTAUTH_SECRET (43 chars, adequate length, assumed random). .env.local holds VERCEL_OIDC_TOKEN and GEMINI_API_KEY (plaintext). Folder is C:\Users\affan\Downloads\Atlas - a Downloads folder is commonly synced, zipped, and shared. There is no .git, so nothing is committed yet, but .gitignore lists .env, .env.local, .env* (ok) and .neon, .vercel.
- Is the .env database the production one? The dbpush logs show host ep-wild-poetry-b4yqfodp (Neon us-east-2) and the same DB is the Vercel DATABASE_URL, so local dev and "ship" scripts write to production. Any dev mistake (seed, reset-test-data.cjs, delete-test-users.mjs) hits live children's data.
- Fix: create a separate Neon branch for dev; rotate the Neon password and GEMINI_API_KEY now if this folder was ever uploaded/zipped/shared (this QA swarm read it); never zip the folder with .env included.

### B3 (MEDIUM) Logs and helper scripts in project root not covered by ignore files
- Root has ~25 *.log and neon-live-err.txt/neon-live-out.txt. .vercelignore excludes *.bat/*.ps1 and some logs but NOT *.log, *.txt, *.mjs, *.cjs, scripts/, .neon, .vercel, cleanup, qa-reports; .gitignore excludes none of the *.log files. If you later `git init && git add .`, the logs go in.
- I grep-scanned all logs for key patterns. No live secret values found. setup-email2.log shows env var names with "Hidden" (good, the --sensitive flag worked). Exposed items (type/location only): neon-setup.log:23 owner email address and local Windows path; dbpush.log, dbpush-auth.log, push-only.log:7 Neon host and DB name (not a credential); tunnel.log (84 lines) contains a trycloudflare.com quick-tunnel hostname (expired, low value); deploy logs contain Vercel inspect URLs.
- Scripts: setup-email.bat/setup-email2.bat read the Gmail app password with `set /p PW=` (visible on screen, and shell history) then `(echo %PW%)| vercel env add`; password is not written to logs (verified by grep of the logs: only "Hidden"). setup-email.bat (first version) added SMTP_PASS without --sensitive; superseded by setup-email2.bat, which re-added with --sensitive. Fine, but delete the first version.
- docker-compose.yml:9,36: local Postgres user/password "atlas"/"atlas" and .env.example:5 same. Dev-only; make sure docker's 5432 is not bound to 0.0.0.0 on shared Wi-Fi (use `127.0.0.1:5432:5432`).
- Fix: add to .gitignore and .vercelignore: `*.log`, `neon-live-*.txt`, `.neon`, `scripts/`, `qa-reports/`, `*.mjs` (root only: `/*.mjs`), `_backup*/`, `_restore*/`, `public/landing-redesign`. Delete the logs.

### B4 (MEDIUM) Backup folders and restore snapshots
- _backup-pre-landing-v2, _backup-pre-liquidglass, _backup-pre-newui, _backup-pre-streak, _backup-pre-themes, _restore, _restore-question-bank-v1 exist at repo root. .vercelignore covers all except `_backup-pre-liquidglass` (missing) and it lacks a wildcard; tsconfig.json:22 excludes all but `_backup-pre-liquidglass`, so `tsc`/`next build` type-checks it and any API route copy in it. Backup folders are not under app/, so they are not routed, but an old copy of an auth route could confuse a future refactor and the folder is uploaded to Vercel.
- Fix: replace by `_backup*` and `_restore*` globs in .vercelignore and tsconfig exclude (tsconfig supports globs: "_backup*", "_restore*").

### B5 (MEDIUM) OTP/email body logged
- lib/email.ts:63: `console.log("[email:dev] To: ... \n body")` runs whenever neither RESEND_API_KEY nor SMTP_HOST is set, with NO NODE_ENV guard. In production that prints the recipient email address and the full email text including the 4-digit OTP into Vercel runtime logs (which retain for days and are visible to everyone with project access). Today SMTP_HOST is set in production (setup-email2.log), so it is dormant, but if the SMTP vars are deleted/rotated the OTP and children's emails leak to logs. Also note `return false` follows, so OTP issue returns an error, but the code is already logged.
- lib/otp.ts:45 is correctly guarded by NODE_ENV !== "production".
- lib/email.ts:59 `console.error("[email] send failed:", err)` logs the nodemailer error object, which can include the SMTP host and to/from address (not the password). Trim to code/message.
- lib/otp.ts:48 returns `lastEmailError` (SMTP response snippet up to 120 chars, e.g. "EAUTH 535 ...") to the end user in the HTTP response. It "contains no secrets" but discloses mail provider state to anonymous callers. Fix: log server-side, show generic text.
- Fix: wrap line 63 in `if (process.env.NODE_ENV !== "production")` and drop `opts.text ?? opts.html` from the log.

### B6 (LOW) NEXT_PUBLIC leaks
- Only NEXT_PUBLIC_SIMULATOR_URL, NEXT_PUBLIC_APP_URL (lib/gemini.ts:44), and NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY (publishable by design) are used. No secrets in NEXT_PUBLIC_ variables. Pass.
- Secret scan across app, components, lib, prisma, scripts, public: no hard-coded sk_/AIza/re_/npg_/ghp_/private-key strings. Literal fallbacks that are weak: "atlas" (lib/otp.ts:24) and "dev-secret" (launch route) - see B1/C2.

### B7 (MEDIUM) Dependencies (package.json, caret ranges; no lockfile audit possible offline)
- next ^14.2.23: the 14.2.x line has had multiple security advisories (middleware auth bypass CVE-2025-29927 fixed in 14.2.25; cache-poisoning/DoS/SSRF items fixed in later 14.2.x). Installed version is whatever package-lock.json pins; check `npm ls next`. Anything below 14.2.25 is vulnerable to bypassing middleware.ts entirely via the x-middleware-subrequest header (every portal guard in middleware.ts depends on it). Vercel-hosted apps were not affected by that specific CVE, but upgrade anyway. Fix: `npm i next@14.2.35 eslint-config-next@14.2.35` (latest 14.2.x), run `npm audit`.
- next-auth ^4.24.11: OK for v4; set an explicit NEXTAUTH_URL (already set in prod). v4 is maintenance only (Auth.js v5 is the way forward) - plan, not urgent.
- nodemailer ^7.0.7: current major, fine.
- prisma / @prisma/client ^6.3.0 resolves to 6.19.3 (dbpush log); fine. Both Prisma CLI notices say a newer major exists.
- @neon/config ^1.9.4 and @neon/env ^1.6.5 are listed in dependencies but are not imported by app code as far as I saw (neon.ts at root, neon-setup.ps1 failure "neon config init" in neon-live-err.txt:3). Unused packages enlarge supply-chain surface: remove them if unused (`grep -r "@neon/" app lib`). I did not verify these package names exist on npm; verify they are the intended publisher (typosquat check).
- @anthropic-ai/sdk ^0.39 is old; stripe ^17.5.0 is two majors behind (webhook verify is correct in app/api/stripe/webhook/route.ts:24).
- Fix: pin exact versions (or rely on package-lock + `npm ci` in deploy), enable Dependabot/Renovate, run `npm audit --omit=dev` weekly.

---

## C. Encryption and privacy

| # | Sev | Finding | Evidence | Fix |
|---|-----|---------|----------|-----|
| C1 | LOW | TLS: Vercel terminates TLS 1.2/1.3 and redirects http to https; no app-level redirect needed. Neon connection uses `sslmode=require` on both URLs (verified in .env, flags only). Prefer `sslmode=verify-full` with Prisma (supports it) - require does not verify the certificate chain in libpq semantics. | .env | Change to `sslmode=verify-full` in Vercel DATABASE_URL after a test deploy. |
| C2 | HIGH | OTP is only 4 digits (lib/otp.ts:39, 10,000 values) and is used for signup confirmation, 2FA login, password reset (route imports issueOtp) and account deletion. Guard rails: 5 tries per code, 5 codes per hour per email+purpose (DB-backed, good), 30 s cooldown. Max online guessing per target address: 25 guesses/hour ≈ 0.25 %/hour ≈ 6 % per day, rising to ~35 % in a week of sustained attempts; the attacker needs no IP rotation because the limits are per email. Because each new code replaces the old one and 5 codes/hour is the only throttle, a persistent attacker eventually wins against any known email. Where the OTP is the sole factor (password reset) this is account takeover with a few weeks of patience; for 2FA login it is a second factor after the password. | lib/otp.ts:12-14,39 | Use 6 digits (1e6): 25/hour then needs ~40,000 hours. Also add a longer lock: after 15 failed attempts in 24 h per email+purpose, block for 24 h and email the owner. Optionally bind reset to a link token with 128-bit entropy. |
| C3 | MEDIUM | OTP HMAC key is `process.env.NEXTAUTH_SECRET ?? "atlas"` (lib/otp.ts:24). With the secret set in production this is fine, but (a) the fallback silently downgrades to a public key if NEXTAUTH_SECRET is ever missing (e.g. preview deployments - Vercel env list shows NEXTAUTH_SECRET only for Production), then a DB-read attacker can brute-force 10,000 codes offline per email in microseconds; (b) even with a strong key, if the otpCode table leaks together with the secret, codes are trivially reversible (4 digits). (c) Reusing one secret for JWT signing, OTP hashing and middleware widens blast radius. | | Throw at startup if NEXTAUTH_SECRET is missing; derive a separate key: `crypto.createHmac("sha256", NEXTAUTH_SECRET).update("otp-v1").digest()`; or set OTP_SECRET. Add a length compare guard before timingSafeEqual (both are 64-hex, so it will not throw, ok). |
| C4 | HIGH | No effective rate limiting on the password login endpoint (NextAuth credentials callback /api/auth/callback/credentials, lib/auth.ts:29-50). The only limiter in the repo (lib/rate-limit.ts) is an in-memory Map per serverless instance: on Vercel each cold/parallel instance has its own empty Map, so the "10 per minute" on /api/auth/signup, otp/send, otp/verify, password/forgot, reset and devices is effectively unenforced under concurrent load, and resets every cold start. Credential stuffing against /api/auth/callback/credentials has no limit at all (no per-account lockout, no IP limit, no CAPTCHA). Cost is bounded only by bcrypt cost 12 (~200-300 ms CPU per guess). Also user enumeration by timing: `findUnique` miss returns before bcrypt, noticeably faster than a hit. | lib/rate-limit.ts:1-30; lib/auth.ts:33-36 | (1) Replace Map with Upstash Redis / Vercel KV (`@upstash/ratelimit`, sliding window), keyed by IP and by email. (2) Add failed-login counter on User (failedLogins, lockedUntil): 5 failures -> 15 min lock; reset on success. (3) Run a dummy bcrypt.compare against a fixed hash when the user is missing. (4) Turn on Vercel WAF rate-limit rule for POST /api/auth/* (below). |
| C5 | MEDIUM | JWT: NextAuth v4 HS256-signed with NEXTAUTH_SECRET, maxAge 30 days (lib/auth.ts:20), cookie `__Secure-next-auth.session-token` HttpOnly SameSite=Lax by default on https. Tokens are stateless; revocation only via `token.revoked` in middleware. A stolen cookie is valid up to 30 days; children's shared school devices raise this risk. No session `updateAge`/idle logic seen. Role/package claims refreshed only on sign-in/update. Middleware.ts adds no header; the `atlas-did` device cookie flags not reviewed here. | lib/auth.ts:20,94-141; middleware.ts:52 | maxAge 7 days for students, 1 day for ADMIN; set `updateAge: 24*3600`; on each privileged API call recheck role from DB for ADMIN; set `useSecureCookies: true` explicitly; verify `atlas-did` is HttpOnly, Secure, SameSite=Lax, 1-year. |
| C6 | LOW | bcrypt cost 12 everywhere (change-password:25, reset:25, signup:23, seed:105) with bcryptjs (pure JS, ~2-3x slower than native: 12 rounds ~ 250-400 ms on a serverless CPU). Acceptable; no change needed. bcryptjs truncates passwords at 72 bytes - ensure the zod schema has a max of 72 chars to avoid silent truncation. | | Check signup/reset zod password `.max(72)`. |
| C7 | MEDIUM | PII at rest (children's data): User (name, email, image, password hash, grade/school likely), OtpCode (email, hash), UserDevice (device ids / UA / IP likely), AI chat and coursework text, StoredFile blobs (student uploads incl. basketball video/photos stored in Postgres bytea, files route), subscription/Stripe ids. Neon encrypts storage at rest (AES-256) and TLS in transit by default; nothing is encrypted at the application level; admin/teacher/institution pages can read all of it by design. No data-retention job found for OtpCode (expired rows kept), device history or deleted accounts (DELETE purpose exists: verify it hard-deletes dependent rows). | prisma/schema.prisma (OtpCode, UserDevice, StoredFile) | Add a daily cron (Vercel Cron) deleting OtpCode older than 24 h and UserDevice not seen in 180 d; confirm account delete cascades; for under-13 users document parental consent (COPPA/GDPR-K) - see report 49 (legal). |
| C8 | MEDIUM | What logs contain PII: lib/email.ts:63 (email address + body + OTP when unconfigured, B5), lib/email.ts:59 (email error object), Resend error text (line 31, may echo recipient), devices route, unfiltered `console.error(err)` in the `handler()` wrapper (lib/validation.ts - not reviewed; Prisma errors can include query params such as email). Vercel keeps runtime logs 1 hour (Hobby) to 3 days (Pro); local files like server.log, dev.log and run.log contain dev data. | | Add a `redact()` helper for error logging; never log request bodies. |
| C9 | LOW | Backups: Neon point-in-time restore (free plan 6 h-1 day history, paid up to 30 d) is the only backup; no export/offsite copy or restore test is documented. Local `_backup*` folders are source only (no DB dumps found by name). No pg_dump files seen at root. | | Schedule weekly `pg_dump` to encrypted storage (age/gpg) and test a restore once. |
| C10 | LOW | Vercel Firewall / WAF / bot protection not evidenced in repo (no vercel.json). | | See hardening checklist. |

Vercel options that apply (settings, not code): Project -> Firewall: (1) Rate limiting rule: path starts with /api/auth/ AND method POST: 10 requests / 60 s per IP, action "Deny 429" (available on Pro; Hobby has the basic managed rule set and a custom-rule allowance - check your plan); (2) rule for `/api/ai/*`: 20/min per IP; (3) Attack Challenge Mode ON while testing under attack; (4) Bot Protection (managed ruleset: challenge) in "Log" first then "Challenge"; (5) block countries you do not serve; (6) IP block list for repeated offenders; (7) Enable Vercel "Deployment Protection" for preview URLs (preview builds currently hit the production database if env is shared - check).

---

## Other items noticed in passing
- MEDIUM: middleware.ts withAuth authorizes any token that is not `revoked`; the `required` check uses `path.startsWith("/admin")` - correct, but /api/* routes are not in the matcher, so each API route must call requireRole/requireAuth. Routes found use `requireRole`/`requireAuth` via `handler()` (files, launch). Not exhaustively audited here (see report 25).
- LOW: Admins may open any portal (middleware.ts:38), so one stolen ADMIN session = all portals; admin accounts should have 2FA mandatory and a shorter session (C5).
- LOW: mock-exams/result/test/route.ts correctly 404s in production and requires ADMIN. Good.
- No SSRF sinks with user-controlled URLs: fetch() calls go to fixed hosts (Resend, Gemini) or an env-configured URL (lib/anthropic.ts:83 customUrl from env). Pass.
- Stripe webhook verifies signatures and fails when secret missing (stripe/webhook/route.ts:15-26). Pass.
- Path traversal on /api/files/[...key] is correctly blocked (resolve + startsWith). Pass. Note `requireAuth()` only: any logged-in user who guesses a UUID key can read any file (key is crypto.randomUUID so unguessable, but keys might be exposed in shared pages); no ownership check. Low/medium IDOR depending on what the key leaks.

---

## Ranked attack tree

1. Forge mock-exam results / launch tokens (B1) - HIGH, trivial, unauthenticated, only if SIMULATOR_WEBHOOK_SECRET is indeed unset. Impact: integrity of student records, teacher notifications, AI cost. Fix in minutes.
2. Credential stuffing on /api/auth/callback/credentials (C4) - HIGH likelihood; students reuse passwords; no limiter, no lockout, no CAPTCHA, in-memory limiter ineffective on serverless. Mitigate with durable rate limit + lockout + WAF + breached-password check at signup.
3. OTP brute force / reset takeover (C2, C3) - HIGH for password reset: 4-digit code, 25 guesses/hour per target, no IP dependence; ~6 %/day. Move to 6 digits + 24 h lock.
4. XSS to session theft (A1, A6, A10) - MEDIUM-HIGH impact, lower likelihood: no CSP, CDN scripts without SRI, KaTeX output via dangerouslySetInnerHTML, inline file serving. Session cookie is HttpOnly so tokens cannot be read directly, but XSS can act as the user (admin actions, read children's data). Add CSP, self-host KaTeX/MathLive, restrict upload types.
5. Supply chain (B7, A10, jsDelivr) - MEDIUM: caret ranges, unaudited next 14.2.x, CDN code executed in-origin. Pin, audit, self-host.
6. IDOR on files and API objects (other-notes) - MEDIUM: /api/files/* has auth but no ownership check; other API routes covered by reports 25/17.
7. Admin takeover - MEDIUM: ADMIN reachable via credential stuffing/OTP-guess like any user; middleware lets ADMIN into all portals; 30-day JWT. Enforce mandatory 2FA, 1-day sessions, IP allowlist on /admin in Vercel Firewall.
8. SSRF - LOW: no user-controlled outbound URL found; image optimizer wildcard (A12) is the only soft spot.
9. Secrets exfil from the dev machine (B2, B3) - MEDIUM and real: production DB URL and keys sit in plaintext in a Downloads folder and the same DB is used for dev. Rotate and separate.

## Hardening checklist (concrete)

Do today
1. Vercel env: add SIMULATOR_WEBHOOK_SECRET (openssl rand -hex 32, Sensitive); remove "dev-secret" fallback in launch/route.ts:30 and make result/route.ts return 503 if unset.
2. lib/email.ts:63 -> wrap in NODE_ENV !== "production" and stop logging body; lib/otp.ts:48 stop returning lastEmailError to client.
3. Paste the headers() block (CSP in Report-Only), redeploy, check the browser console for violations for a week, then rename to Content-Security-Policy.
4. Delete public/landing-redesign (or noindex) and old setup-email.bat; delete root *.log and neon-live-*.txt; add `*.log`, `neon-live-*.txt`, `_backup*`, `_restore*`, `scripts`, `qa-reports`, `.neon`, `public/landing-redesign` to .vercelignore; `_backup*` to tsconfig exclude.
5. Vercel Firewall: rate limit POST /api/auth/* at 10/min/IP, /api/ai/* 20/min/IP, enable Bot Protection (log then challenge).

This week
6. OTP: 6 digits, separate OTP_SECRET with no fallback (throw if missing), 24 h lockout after 15 failures per email+purpose.
7. Replace lib/rate-limit.ts with Upstash Redis `@upstash/ratelimit` (sliding window), keyed by IP and email; add failedLogins/lockedUntil on User and a dummy bcrypt compare for unknown users.
8. Upgrade `next` to the latest 14.2.x, run `npm audit --omit=dev`, pin versions, enable Dependabot; remove unused @neon/* packages.
9. Self-host KaTeX/MathLive (npm packages) and use next/font for Google Fonts; then tighten CSP to remove jsdelivr/googleapis/gstatic.
10. Restrict images.remotePatterns to the exact bucket hostname.
11. Separate Neon dev branch; rotate the production Neon password and GEMINI_API_KEY; switch DATABASE_URL to sslmode=verify-full.

This month
12. Sessions: maxAge 7 days (students) / 1 day (ADMIN), updateAge 24 h, mandatory 2FA for ADMIN and TEACHER, re-check role in DB for admin APIs.
13. Retention cron: delete OtpCode > 24 h, UserDevice unseen > 180 d; verify account deletion cascades; write privacy policy sections on children's data (report 49).
14. Files: ownership check on /api/files for private uploads, block .svg/.html uploads, `Content-Disposition: attachment` for non-media.
15. Weekly encrypted pg_dump off-Neon with a tested restore; centralise log redaction.
16. Add security.txt at /.well-known/security.txt and an abuse contact for reports.
