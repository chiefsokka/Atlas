# Atlas — IB MYP Study & Revision Platform

A full-stack, subscription-based study platform for the IB Middle Years Programme. Four portals (Student / Teacher / Admin / Institution), AI tooling powered by Claude, Stripe billing, and an integration framework for an external eAssessment simulator.

**The platform ships with zero academic content by design.** All questions, papers, lessons, flashcards, and books are uploaded by administrators after deployment.

## Tech stack

Next.js 14 (App Router) · TypeScript (strict) · Tailwind CSS · shadcn-style components · Framer Motion · Zustand · React Hook Form + Zod · PostgreSQL via Prisma · NextAuth.js (JWT, role-aware) · Gemini and Claude APIs · Stripe · Neon Postgres on Vercel.

## Local setup

Prerequisites: Node 20+, Docker Desktop.

```bash
# 1. Install dependencies
npm install

# 2. Environment
cp .env.example .env
# Set at minimum: NEXTAUTH_SECRET (openssl rand -base64 32)
# Optional but recommended: ANTHROPIC_API_KEY (AI features), STRIPE keys (billing)

# 3. Start Postgres + Redis
docker compose up -d db redis

# 4. Create the schema and seed structural data
npx prisma migrate dev --name init
npm run db:seed

# 5. Run
npm run dev
```

Open http://localhost:3000.

**Admin account:** there is no default password. Set `ADMIN_EMAIL` and `ADMIN_PASSWORD` (at least 12 characters) before running `npx prisma db seed`; the seed refuses to run without them.

To run the app itself in Docker too: `docker compose --profile full up --build`.

## Environment variables

| Variable | Purpose |
|---|---|
| `DATABASE_URL` | Postgres connection string (docker default works out of the box) |
| `NEXTAUTH_SECRET` / `NEXTAUTH_URL` | Auth signing secret and canonical URL |
| `GOOGLE_CLIENT_ID/SECRET` | Optional Google OAuth (SSO readiness); provider auto-enables when set |
| `ANTHROPIC_API_KEY` / `ANTHROPIC_MODEL` | Claude API for assistant, coursework checker, diagnostics, study plans. Without a key, AI features degrade gracefully (clear errors; onboarding still works) |
| `STRIPE_SECRET_KEY` / `STRIPE_WEBHOOK_SECRET` / `NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY` | Billing. Without keys, checkout returns 503 and the rest of the app works |
| `STORAGE_DRIVER` | `local` (default, stores in ./uploads) or `s3` (stub — see lib/storage.ts) |
| `S3_*` | Bucket credentials for the S3 driver |
| `NEXT_PUBLIC_SIMULATOR_URL` | External eAssessment simulator URL (see below) |
| `SIMULATOR_WEBHOOK_SECRET` | HMAC secret shared with the simulator |
| `RESEND_API_KEY` or `SMTP_*` | Transactional email; falls back to console logging in dev |
| `REDIS_URL` | Reserved for production rate limiting/caching (in-memory fallback included) |

## Connecting the eAssessment simulator

1. Set `NEXT_PUBLIC_SIMULATOR_URL` and `SIMULATOR_WEBHOOK_SECRET` in both systems.
2. **Launch:** students hit "Start mock exam" → `POST /api/mock-exams/launch` creates a pending `MockExam` and returns a launch URL containing `studentId`, `examId`, and a signed `token` (HMAC-SHA256, 4h expiry). The page embeds this URL in an iframe.
3. **Results:** on completion, your simulator POSTs to `POST /api/mock-exams/result` with header `x-atlas-signature: hex(hmac_sha256(rawBody, SIMULATOR_WEBHOOK_SECRET))` and body:

```json
{
  "studentId": "…", "subjectId": "…",
  "score": 42, "maxScore": 60,
  "breakdown": [{ "topicId": "t1", "topicName": "Algebra", "score": 10, "maxScore": 15 }],
  "completedAt": "2026-06-12T10:00:00.000Z",
  "externalSessionId": "your-session-id"
}
```

The webhook is idempotent on `externalSessionId`, notifies the student's teachers, and auto-triggers an AI diagnostic. For local testing without the simulator, POST the same body (as an admin, no signature needed) to `/api/mock-exams/result/test`.

## Stripe setup

1. Create Products + Prices in the Stripe dashboard for Premium Monthly / Premium Annual / Ultimate.
2. In Atlas: `/admin/subscriptions` → Edit each plan → paste the `price_…` ID.
3. Add a webhook endpoint pointing to `/api/stripe/webhook` for `customer.subscription.created|updated|deleted`; copy the signing secret to `STRIPE_WEBHOOK_SECRET`.
4. Local testing: `stripe listen --forward-to localhost:3000/api/stripe/webhook`.

Subscription state lives on `User.subscriptionStatus` + `UserSubscription`; the paywall (`lib/paywall.ts`) reads it from the JWT on every premium-content request and returns `403 { paywalled: true }`, which the frontend turns into a subscription modal.

## Architecture notes

- **Role security** is enforced twice: globally in `middleware.ts` (route prefixes per role) and per-endpoint via `requireRole()` in every API handler. Admins may view all portals.
- **Paywall**: every content model carries `isPremium`; list endpoints strip premium URLs from locked items (`markLocked`), detail endpoints hard-block (`withPaywallCheck`). Admin toggles live at `/admin/paywall`.
- **AI service layer** (`lib/anthropic.ts`): all Claude calls go through one module; the admin panel controls model, daily limits, and prompt overrides at runtime via `PlatformSetting`. A RAG hook is marked for grounding the assistant in uploaded content.
- **Analytics** ride on a lightweight `ActivityEvent` stream; dashboards aggregate it with grouped queries.
- **File storage** is abstracted in `lib/storage.ts` (local now, S3 stub with a single TODO). Uploads are served auth-gated via `/api/files/[...key]`, never from /public.
- **Rate limiting** is in-memory with an async interface so Redis can be dropped in for multi-instance deployments.
- **Spaced repetition** is a simplified SM-2 (`/api/content/flashcards/[deckId]/session`).

## Deployment (Vercel + Railway)

1. **Railway**: provision PostgreSQL; copy `DATABASE_URL`.
2. **Vercel**: import the repo, set all env vars (`NEXTAUTH_URL` = your production domain). Build runs `prisma generate` via postinstall; run `npx prisma migrate deploy && npm run db:seed` once against the production DB.
3. Point the Stripe webhook and the simulator webhook at the production domain.
4. Swap `STORAGE_DRIVER` to `s3` once the S3 driver is implemented (uploads on Vercel's filesystem are ephemeral — keep local driver only for self-hosted/Docker deployments).

## Known TODOs (scaffolded, clearly marked in code)

- `lib/storage.ts` — S3/R2 driver (`PutObjectCommand` + presigned URLs).
- `app/api/ai/coursework-check/route.ts` — binary PDF/DOCX text extraction (pdf-parse + mammoth); a `textContent` field is accepted meanwhile.
- `lib/anthropic.ts` — RAG retrieval over uploaded content for the assistant.
- Institutional Stripe checkout (per-seat) — plans and seat tracking exist; checkout flow is direct-invoice for now.


## Plans and payments

Students are on Free by default. Plans are per subject, per month, paid by card through Stripe Checkout:

| Plan | Price | Includes |
|------|-------|----------|
| Free | $0 | 25 questions per subject, flashcards |
| Plus | $5 | 200 questions per subject, flashcards |
| Pro | $10 | Full question bank, AI coursework checker, exemplars, diagnostics, practice tests, study planner, video solutions, mock exams, Personal Project planner, consultancy |

Prices and limits live in `lib/plans.ts`; access rules in `lib/entitlement.ts` (every API route checks them on the server). Prices are created inline at checkout, so there are no Stripe products to set up. Stripe webhook events to enable: `checkout.session.completed`, `customer.subscription.created`, `customer.subscription.updated`, `customer.subscription.deleted`, `invoice.payment_failed`.
