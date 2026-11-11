# Atlas QA swarm: common brief (read fully before starting)

Atlas = IB MYP revision platform. Live: https://atlas-myp.vercel.app. Code: C:\Users\affan\Downloads\Atlas (Next.js 14 app router, Prisma + Neon Postgres, NextAuth v4 JWT, Vercel, Tailwind, custom CSS in app/*.css and components/marketing/lx).
Roles: STUDENT, TEACHER, ADMIN, INSTITUTION_ADMIN. Portals: app/(student)/student/*, (teacher), (admin), (institution), public pages in app/(public), /account, /onboarding.
Recently built (extra scrutiny welcome): email OTP signup (lib/otp.ts, components/shared/otp-verify.tsx), forgot password, 2-step login, 3-device limit (lib/auth.ts signIn callback, UserDevice), account page (/account), admin package control + device counts, performance mode (lib/perf-mode.ts, components/shared/mode-prompt.tsx), GPU WebGL streak beam (lib/streak-gl.ts), first-login map (components/shared/first-run.tsx), basketball upload (components/shared/hoop-upload.tsx), themes (app/themes.css), Pip AI helper.

## Rules (hard)
- READ-ONLY on source: do NOT edit, create or delete any file under the Atlas folder except your own report file in C:\Users\affan\Downloads\Atlas\qa-reports\. Never run deploy scripts, db push, seeds or anything that changes the live site or database.
- You have NO login credentials. Do not try to guess, brute force or create real accounts, do not send emails/OTPs to real people, do not enter credentials anywhere. Test the live site only unauthenticated, lightly (at most ~40 HTTP requests total, no flooding/DoS), using the web_fetch tool. Everything behind login is reviewed from the code. Never attempt to access other people's data.
- Bash sees the project at /sessions/*/mnt/Atlas (use `ls /sessions/*/mnt/Atlas`). Avoid `grep -r` over node_modules/.next/_backup* dirs (hangs); search app, components, lib, prisma, middleware.ts, types, public only, with `timeout 60`. Ignore folders named _backup*, .next, node_modules, qa-reports.
- Be concrete: every finding needs file:line (or URL), what is wrong, how to reproduce / why it breaks, severity (CRITICAL / HIGH / MEDIUM / LOW), and a specific suggested fix. No vague advice, no padding, no invented issues. If you could not verify something, say so. Prefer fewer real findings over many speculative ones.
- Write your full detailed report to C:\Users\affan\Downloads\Atlas\qa-reports\<NN>-<slug>.md (NN/slug given in your task). Your final chat message must be a SHORT summary (max 250 words): file path of report, counts by severity, and the top 3 issues.
- Write in plain direct English, no emojis.
