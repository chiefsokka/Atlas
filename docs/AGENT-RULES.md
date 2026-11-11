# Rules for anyone (human or AI) changing Atlas

1. **Replace, don't pile on.** When a feature changes, edit it in place and delete the code it replaces in the same change. No "v2 next to v1", no copied-and-renamed files, no feature flags left behind.
2. **No fallbacks or backwards-compatibility shims in new code** unless the user asks for one. Existing login, billing and subscription paths that real users depend on stay as they are until the user says otherwise.
3. **One source of truth.** One component/function per job. If two things do the same job, merge them.
4. **Never run work in sequence that can run together.** Independent awaits go in `Promise.all`. No `await` inside a loop over data (use `findMany({ where: { id: { in } } })` or `groupBy`). Check with `node scripts/check-perf-rules.cjs`.
5. **Every outbound call has a timeout** (AI, Stripe, email). Every list query has a `take`.
6. **No polling without `usePoll`** (`lib/use-poll.ts`): it pauses when the tab is hidden and backs off when nothing changes.
7. **Server-side stays server-side.** Prompts, scoring, entitlements and question content never go into client components.
8. **Dead code:** delete only what grep proves is unused, and show the list to the user first.
9. **Before every change** a restore point; **after** `npx tsc --noEmit`; **deploy** one subsystem at a time; smoke-test (landing, /login, /pricing, /api/subjects, dashboard, one question fetch, one AI call).
10. Agents never edit Vercel env vars or change the live database schema by themselves; they prepare it and the user applies it.
