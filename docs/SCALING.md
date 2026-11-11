# Scaling Atlas: what to ask, what breaks, what to do

Today: Next.js on Vercel (serverless), Prisma + Neon Postgres, NextAuth JWT, Gemini, Stripe. Built so far: DB-backed rate limits on costly routes, per-user AI caps, parallelised dashboard and question-bank queries, polling that pauses when hidden.

## The questions to ask at every size
1. Where does state live? Anything in server memory is per-instance on Vercel, so it does not scale (our in-memory limiter is only a soft throttle).
2. Which request costs most per user per day (AI calls, big queries)? Multiply it by 100.
3. What runs on a timer or per open tab? Multiply by users (that is how polling kills a server).
4. What happens if it fails halfway? Is a retry safe?
5. What is the single point of failure: one database, one AI key, one email sender, one region, one person with the passwords?
6. Can we restore? When did we last actually try?

## Ladder
- 10 to 100 users: fine. Do the backup (Neon branch + PITR) and a spend alert on Gemini and Vercel.
- 1,000: apply the pending Neon settings (pooled URL with `pgbouncer=true&connection_limit=5`, function region = Neon region), add indexes (below), add `/api/health` + an uptime ping, global daily AI ceiling, move `StoredFile` blobs out of Postgres to object storage (Vercel Blob / R2) because file reads hold pooled connections.
- 10,000: cache anything identical for everyone (subjects, pricing, counts) with `revalidate`; chunk the nightly purge cron with a lock; Neon compute autoscaling raised; run AI marking in the background and let the page poll one status endpoint.
- 100,000: read replica for dashboards/analytics, a queue for AI work, Redis (Upstash) for rate limits, Cloudflare in front, push updates (SSE/Supabase Realtime) instead of polling. Not built now; this is the order to build it in.

## Pending changes only you can apply (an agent must not touch these)
- Indexes (additive, safe, `prisma db push`): `QuestionAttempt(studentId, createdAt)`, `QuestionAttempt(studentId, isCorrect)`, `TopicalQuestion(unitId, difficulty)`, `Assignment(dueDate)`.
- Vercel env `DATABASE_URL`: add `?pgbouncer=true&connection_limit=5` (not 1: that serialises parallel queries). Keep `DATABASE_URL_UNPOOLED` for migrations.
- Vercel function region = your Neon region (check it in the Neon console first), via Project Settings, Functions.

## Backups
- Neon: confirm the point-in-time-restore window (free tier is short, about 6 hours) and create a manual branch before risky work.
- Weekly logical dump (`pg_dump`) stored OFF the repo and off the laptop (dumps contain student data). `.gitignore` already blocks `*.dump`, `*.sql`.
- Restore drill: restore a dump into a fresh Neon branch and load the site against it once per quarter.

## Realtime
Vercel functions cannot hold open connections, so true push needs a separate service. Until then, `lib/use-poll.ts` is the only allowed polling (hidden = silent, back-off when nothing changes). If you move to Supabase Realtime or Pusher later, replace usePoll call sites one at a time (SessionGuard, notifications bell, teacher-pending).

## Load testing
Only against a Neon branch plus a preview deployment, never against production (it burns quota and Gemini spend).
