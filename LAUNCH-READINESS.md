# Atlas: what's missing before launch

Scope: everything except the paywall and pricing, which you said you already have in hand. Built from a code review on 9 Nov 2026 plus the earlier QA audit (`qa-reports/MASTER-REPORT.md`). No logged-in or real-device testing was done, so items marked CHECK need a manual look.

## Already fixed since the QA audit (verified in code)
OTP attempt limit is now atomic; login has per-email and per-IP rate limits; classroom access is scoped to the same institution and hides classmates' and teachers' emails; teacher accounts need verification; HSTS and a basic CSP are set; the `dev-secret` fallbacks are gone; the cookie banner and school selector are solid; the 2-step login bug is fixed.

---

## A. Launch blockers (fix before real users)

1. **Email delivery.** Sign-up, login codes and password resets all depend on email, and you are sending through a Gmail account over SMTP. Gmail caps daily sends, flags bulk mail, and a single throttle locks out every new user. Move to a transactional provider (Resend, Postmark or SES) on your own domain with SPF, DKIM and DMARC set, and a "from" address like no-reply@yourdomain.
2. **A real domain and sender identity.** The site is `atlas-myp.vercel.app` and support is a personal Gmail (`atlasmyp@gmail.com`). Buy a domain, attach it in Vercel, set up a support mailbox, and update the Terms, Privacy, cookie policy and Pip's help text.
3. **Real rate limiting.** The limiter is an in-memory Map, so on Vercel each server instance has its own count and limits are easy to get around. Replace it with a shared store (Upstash Redis or Vercel KV). Affects login, OTP, sign-up, the AI chat endpoints and the public help chat.
4. **Sessions can't be revoked.** There is no token version or revoked flag. Changing a password, signing a device out, deleting or demoting a user, or a cancelled subscription does not end an existing 30-day login. Add a token-version check in `auth()` and in `requireRole`.
5. **Files are stored in the database.** Uploaded PDFs, videos and images live in Postgres (`StoredFile`). That gets slow and expensive fast, especially for video with range requests. Move to object storage (Cloudflare R2, S3 or Vercel Blob) and serve with signed URLs. Also check that `/api/files` enforces ownership, not just "logged in".
6. **No monitoring.** No error tracking (Sentry), no uptime check, no analytics, no product funnel. You would learn about outages and sign-up drop-off from angry users. Add Sentry, Vercel Analytics or PostHog, and an uptime monitor.
7. **Database safety.** You use `prisma db push`, not migrations, so there is no history and a bad push can drop data. Switch to `prisma migrate`, confirm Neon point-in-time restore is on for your plan, and do a test restore. Add a cleanup job for old OTP codes, devices and tokens (there is one cron, `/api/cron/purge`; CHECK what it covers).
8. **Legal and child-safety gaps.** MYP students are mostly 11 to 16, but sign-up asks for "13 or older, or parent permission" with a tick box and nothing more. Get real legal review for under-13s and under-16s (COPPA, GDPR Article 8, UK Children's Code), a parental-consent flow if you will allow them, and a data-processing agreement with each provider (AI, email, hosting, Stripe). The governing-law clause is a placeholder, the privacy policy must name every AI provider you actually call (Gemini and Claude), and you need a refund and cancellation policy, a data-retention statement and a physical or registered contact address. A school sale will also need a school data-protection agreement.
9. **Content.** The platform ships with no content by design. Decide the minimum launch library per subject (questions, mark schemes, lessons, videos, flashcards) and load it. The landing page states "6,117 questions" as fixed text; make it a live count or remove it. Content upload is still driven by scripts (`import-questions.bat`, `merge-maths.bat`); a proper admin import with preview and validation will save you.
10. **AI cost and abuse limits.** CHECK that every AI route has per-user daily caps by plan, a global spend cap, and a failure message when the provider is down. `/api/ai/health` is still public and makes paid calls; remove it or make it admin-only. Put the public Pip help chat behind a limit and a bot check (Turnstile).

## B. Should fix before launch week

11. **Billing integrity (beyond the paywall UI).** The Stripe webhook updates `subscriptionStatus` and the subscription row but not the user's `package` or trial end, and there is no event-ID check, so replays and out-of-order events can corrupt state. Make sure cancel, payment failure, refund and account deletion all end access correctly, and that a deleted account cancels its Stripe customer.
12. **Error handling.** No `global-error.tsx`; one root error page and one loading screen for the whole app, so a crash in a portal replaces everything. Add error and loading boundaries per portal and per heavy page. Many saves in the teacher and admin screens never check whether the request succeeded.
13. **Search and sharing basics.** No `sitemap.xml`, no `robots.txt`, no web manifest, no Open Graph or Twitter image, no Apple touch icon, and only an SVG favicon. Links shared in WhatsApp or Instagram will look bare. Add these, plus page titles and descriptions on login, sign-up and pricing.
14. **Email lifecycle.** Welcome email exists; add receipts, trial-ending reminder (day 5), failed-payment notice, password-changed alert, new-device sign-in alert, and an unsubscribe link on any marketing mail.
15. **Support.** No help centre or FAQ page beyond the landing questions, no contact form, no in-app feedback or bug-report button, no admin support view for looking up a user safely.
16. **Testing.** No automated tests, no CI, no staging environment. At minimum: a staging Vercel project with its own database, a smoke test of sign-up, login, 2-step login, checkout, AI check and file upload on every deploy, and a load test of logged-in and database-heavy routes (the earlier load test only covered public pages and the session route).
17. **Real-device and browser testing.** Test on iPhone Safari, Android Chrome, iPad (the rotation fix was never confirmed on a device), school Chromebooks and older laptops. The streak, glass and lite mode were designed for these but not verified on hardware.
18. **Accessibility.** Several theme colour pairs fall below contrast limits (warning and premium colours on light palettes, crimson button text), no skip-to-content link, overlays (mode prompt, school prompt, first-run) lack focus traps and scroll lock, and the command palette has wrong ARIA roles.
19. **Remaining audit items** (see the master report for detail): device limit can be bypassed by blocking the device cookie; practice test double-submit and server-side deadline; flashcard review saves fail silently; project planner can wipe saved data after a failed load; `/` shortcut triggers search while typing in the equation editor; KaTeX/MathLive loaded from a CDN without integrity checks; a full Content-Security-Policy (the current one is only a safe subset).
20. **Security housekeeping.** Production database and AI keys sit in plain `.env` and `.env.local` files on this machine: rotate them before launch and keep them only in Vercel. The seed script falls back to `admin@platform.com` / `admin123` if `ADMIN_PASSWORD` is not set: confirm the live admin password is strong and the default account does not exist. README is out of date (mentions Docker, Claude-only and the default password).

## C. Product gaps (decide: launch or later)

21. **Google sign-in:** button and provider exist, flow was postponed and is not tested end to end.
22. **Institution self-serve checkout:** school plans are "contact us"; the checkout path is marked TODO. Fine for launch if sales are manual, but you need a sales process, an invoice route and a bulk student import (CSV) for schools.
23. **Account features:** change email, change display name and avatar, parent/guardian view, notification settings, data export is present but test it.
24. **Teacher side:** CHECK that classroom, gradebook, attendance and announcements save correctly and show errors on failure.
25. **Mock exams:** depends on an external simulator and a shared secret; do not advertise until connected and tested.
26. **Growth features seen in competitor review:** social proof (testimonials, school logos once you have real ones), public sample questions without sign-up, annual plan and a comparison table, referral or sibling discount, a daily goal and streak freeze, a PWA install prompt, and a lighter navigation (the student rail has 17 items).
27. **Portal design pass:** task #27 (compare portal design with the landing) is still open.
28. **School selector data:** you now collect each student's school. Use it in the admin dashboard (users per school) and decide your policy on showing it to teachers (it should not).

## D. Clean-up before the public sees it

- Remove the hard-coded test-account auto-delete (`lib/ephemeral.ts`, `/api/ephemeral`, `ephemeral-session.tsx`) once testing is finished.
- Delete the backup and restore folders from the deploy (`_backup-*`, `_restore*`, `design-concept`, `ui-concept`, `landing-redesign`, `cloudflared.exe`, dozens of `.bat` and `.log` files) or add them to `.vercelignore`; keep them in git or a private archive instead.
- Remove debug leftovers: `?debug` on public help endpoints, logs that print email bodies when SMTP is unset, `/api/ai/health`.
- Replace "Stripe institutional checkout: TODO" and any visible placeholder text; remove unlabelled sample data in the landing hero.
- Reduce the 7.8 MB looping video and the ~35 Pip animations if page weight on phones is an issue.

## E. Suggested order

1. This week: email provider and domain, shared rate limiter, session revocation, monitoring, rotate secrets, remove `/api/ai/health`, legal review started.
2. Next: object storage for files, migrations and backups, AI spend caps, content load, error boundaries, SEO files, staging and smoke tests.
3. Before announcing: real-device testing, accessibility pass, transactional emails, support page, billing edge cases, school sales process.
4. After launch: Google sign-in, institution checkout, growth features.
