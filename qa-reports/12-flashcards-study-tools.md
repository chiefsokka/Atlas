# 12 - Flashcards and study tools QA report

Scope: student flashcards hub, `[deckId]` session page, per-subject flashcards, `/api/content/flashcards` (list), `/api/content/flashcards/[deckId]/session` (GET and POST), admin deck and card CRUD, search hits for cards. Reviewed from code. Live check limited to 2 unauthenticated GETs to the two flashcard APIs; both returned an empty body in web_fetch (probably a redirect to login by middleware). I could not confirm the status code, so unauthenticated behaviour is UNVERIFIED. Nothing behind login was tested.

Files:
- app/(student)/student/flashcards/page.tsx (hub)
- app/(student)/student/flashcards/[deckId]/page.tsx (session UI)
- app/(student)/student/subjects/[subjectId]/flashcards/page.tsx
- app/api/content/flashcards/route.ts
- app/api/content/flashcards/[deckId]/session/route.ts
- lib/paywall.ts, components/student/locked-row.tsx, components/shared/paywall-modal.tsx

## Findings

### F1 - MEDIUM - Review POST failures are swallowed, so progress is lost silently
`app/(student)/student/flashcards/[deckId]/page.tsx:45-49`: `fetch(...POST...).catch(() => {})`. The response status is never checked, and only network errors are caught. A 401 (JWT expired or device revoked, see the 5-minute device check in lib/auth.ts:95-100), 403, 404 or 500 is ignored. The card is already advanced and counted in `done`, so the student sees "Session complete" while nothing was saved. On reload the same cards come back as due. There is no retry, queue or error toast. Reproduce: start a session, expire the session cookie in another tab (or sign out of this device from another device), then review cards. All reviews are dropped with no message.
Fix: check `res.ok`; on failure keep the card marked "unsaved", retry with backoff, and show a "Progress not saved, check connection or sign in again" banner. For 401 redirect to login. Also use `keepalive: true` so the last review survives a tab close.

### F2 - MEDIUM - Not idempotent and no due-check: double-fire or repeat POSTs corrupt the schedule
`session/route.ts:44-80`. The POST does a read-then-upsert with no transaction, no check that the card is actually due, and no request id.
- Two near-simultaneous POSTs for the same card (key auto-repeat, a double tap before React re-renders, a retry, or two tabs) both read `repetitions = 0` and both write 1, or read 0 then 1 and write 2. Sequential double "known" gives `repetitions` 2 and `intervalDays` 3 days after one real review.
- Any client can POST "known" for any card in any deck at any time, so the interval grows without a due check.
- No upper bound on `easeFactor` (line 66 is `+0.1` forever) or on `intervalDays` (line 62). After about 20 to 25 consecutive known POSTs the interval exceeds the Postgres `Int` range (2^31). `intervalDays * 86_400_000` also exceeds the Date range (8.64e15 ms, about 1e8 days) well before that, giving `Invalid Date`. Prisma then throws and the user gets a 500. Only reachable by crafted requests, but it is unbounded input into stored state.
Fix: in the POST reject (or no-op) if `existing && existing.dueAt > now` and `intervalDays > 0`; wrap in `prisma.$transaction` with an optimistic condition (e.g. `updateMany where repetitions = previous`), or send a client-generated review id; clamp `easeFactor` to 1.3-2.8 and `intervalDays` to a max like 365.

### F3 - MEDIUM - Paywall is not enforced on review POST, and non-student roles cannot open any deck
- `session/route.ts:44-47` POST never calls `withPaywallCheck`. A student with an expired trial or CANCELED status can POST progress for premium decks (finding the cardId needs a prior GET, which is blocked, so the practical impact is small: it writes junk rows and fires `trackEvent` and `touchStreak`). It is still an inconsistent gate. Fix: load the deck, call `withPaywallCheck(deck)` in POST too.
- `session/route.ts:10` GET uses `requireRole(["STUDENT"])` only. `lib/paywall.ts:12` says teachers and admins "always pass (they need to preview content)", and the list route and search route send them to decks, but opening a deck as TEACHER/ADMIN returns 403 "Forbidden" and the page shows "Deck unavailable / Forbidden". Search links for admins and teachers go elsewhere, so this mostly bites anyone who reaches `/student/flashcards/...` while previewing. Fix: allow `["STUDENT","TEACHER","ADMIN"]` in GET and skip progress writes for non-students.
- Stale claims: subscription state comes from the JWT (`lib/auth.ts:119-127`, refreshed only on sign-in or `trigger === "update"`). A student who just paid or whose status changed keeps seeing locked decks until they re-login or the client calls `update()`. Expiry of a trial is handled (it compares `trialEndsAt` at request time, `auth.ts:178-184`), but an ACTIVE to CANCELED/PAST_DUE change is not seen until re-login. UNVERIFIED whether the billing webhook calls session update.

### F4 - MEDIUM - Empty deck (zero cards) shows a misleading "scheduled for later" message and is still listed
- `[deckId]/page.tsx:83-92`: when the queue is empty and `sessionTotal === 0` the page says "Nothing due right now / All cards are scheduled for later - spaced repetition at work." This is also shown for a deck with `stats.total === 0` (no cards at all), where nothing is scheduled. Header shows "0 cards due - 0 total" and a 0% mastery ring.
- The hub and subject list (`flashcards/page.tsx:61-71`, `subjects/[subjectId]/flashcards/page.tsx:50-63`) list decks with `_count.cards === 0` as normal clickable rows ("0 cards"). Admin can create a deck before cards (admin flashcards page says "create a deck first").
Fix: in the page branch on `data.stats.total === 0` ("This deck has no cards yet"); in the list API or the lists, hide or grey out zero-card decks for students.

### F5 - MEDIUM - Keyboard handling bugs
`[deckId]/page.tsx:53-66`
- No modifier check: Ctrl/Cmd+1 and Ctrl/Cmd+2 (browser tab switching) also trigger `review(false)`/`review(true)` while a card is flipped. A student switching tabs marks a card. Fix: `if (e.ctrlKey || e.metaKey || e.altKey) return;`.
- Space is `preventDefault`-ed and toggles flip even when focus is on a button. If focus is on the card button (after a mouse click, it keeps focus) or on "Know it"/"Still learning", Space runs the window handler (flip) and, depending on browser, the button's own keyup activation as well (flip again, or submits a review). Result: Space does nothing or double-toggles on the focused card, or Space on "Know it" both un-flips and submits. UNVERIFIED across browsers (Firefox cancels click on keydown preventDefault, Chrome does not). Fix: ignore the key when `t.closest("button, a, [role=button]")` unless it is the card, and `return` for the buttons.
- No `e.repeat` guard: holding Space flips the card at key-repeat rate (flashing, with a 0.18s x2 exit/enter animation each time). Fix: `if (e.repeat) return;`.
- Handler also fires while Pip helper or other panels are open if their input is not an INPUT/TEXTAREA/SELECT (e.g. contenteditable, the equation editor in components/answer). Only INPUT/TEXTAREA/SELECT are exempted (line 56). Fix: also skip `t.isContentEditable` and `[role=dialog]` open state.
- Keys are 1 and 2 only. No Enter to flip, no arrow keys, no undo of a mis-press. A wrong keypress cannot be corrected (progress already POSTed). Consider an "Undo last" button.

### F6 - LOW/MEDIUM - Rapid flips and answer buttons appear before the back is shown
`[deckId]/page.tsx:99-125`. `flipped` flips immediately, so the "Still learning / Know it" buttons render at once, while the card face change waits for the exit animation (`mode="wait"`, 0.18s exit then 0.18s enter, about 0.36s). A fast Space then 2 (or a double tap) can submit a review before the back text is visible. Rapid flips also keep remounting the button (key changes with `flipped`), so repeated clicks during exit land on the exiting element and are lost; this can feel like a missed click. The answer buttons appearing and disappearing also shifts layout under the thumb on mobile.
Fix: gate review on a `revealed` state set in `onAnimationComplete`; reserve the buttons' space with `invisible` rather than conditional render; keep the same element and animate `rotateY` instead of remounting.

### F7 - LOW/MEDIUM - Scheduling math and UX problems (SM-2 simplification)
`session/route.ts:55-70`
- Lapse is brutal: "Still learning" on a mastered card sets `repetitions = 0` and `intervalDays = 0`. Mastery % (`repetitions >= 3`, line 28) drops, and the next success restarts at 1 day, then 3 days. Reasonable for SM-2 but the UI has only two grades, so one mis-tap destroys a long interval (no undo, see F5).
- Third repetition uses `existing.intervalDays` (the previous stored interval). After a lapse `intervalDays` is 0, then rep1=1, rep2=3, rep3 = `round(3 * ease)`: correct. But if `existing.intervalDays` is 0 and repetitions >= 3 cannot happen, fine. No bug found in the formula itself.
- `easeFactor` goes down 0.2 per lapse and up 0.1 per success with no ceiling (see F2); standard SM-2 uses quality-based updates and a floor of 1.3, which is kept.
- `dueAt = now + N * 24h` (line 70), not start-of-day. A card reviewed at 9pm with a 1-day interval is not due at 8pm the next day, so the student sees "Nothing due right now / Come back tomorrow" while having studied "yesterday". UTC vs local timezone also matters for `touchStreak` (activity.ts:25-44 uses UTC days), so the streak and due logic disagree with the student's local midnight. Fix: round `dueAt` down to start of the student's local day (or minus a few hours of slack).
- "Still learning" cards get `dueAt = now`, so they reappear on every reload and the "due" count never reaches 0 until marked known; fine by design, but the completion text "Come back tomorrow for the next batch" (page line 90) is wrong if some cards were also marked unknown earlier and not finished.
- Counter `"{done + 1} / {sessionTotal}"` (line 96): `sessionTotal` is the initial due count and `done` only counts known answers, so once a card is re-queued the counter appears to stay on the same number. It is never wrong in a harmful way, but there is no indicator of how many unknown cards remain. Minor.

### F8 - LOW - Progress persistence and loading edge cases
- The whole session queue lives in component state (`[deckId]/page.tsx:24`); a refresh refetches only cards still due, so progress persists server-side as long as POSTs succeeded (see F1). There is no in-session resume of the "unknown" re-queue order.
- GET returns every due card with full front and back in one response (`session/route.ts:24-34`) and the response includes the full `deck.cards` object spread (Prisma rows incl. `deckId`, `order`). For a big deck this is one large payload and no cap on the session length (e.g. 500 new cards at once on first visit; first visit makes every card due). Suggest a session cap (e.g. 20 to 30 new cards per day).
- Page fetch `useEffect` has no cancel on `deckId` change; navigating between decks quickly can show the older deck's data (setData from a stale response). Low risk since the page remounts on route change.
- `apiFetch` errors show raw server message in "Deck unavailable" (e.g. "Unauthorized", "Forbidden", "Request failed (500)"); a paywall 403 shows the modal AND the "Deck unavailable - This content requires a premium subscription" empty state behind it. After closing the modal the student sits on a dead page with no CTA or back link besides the header back link. Fix: render a "Unlock this deck" button in that state.

### F9 - LOW - Hub and list pages: silent failures and no response checks
- `flashcards/page.tsx:28-38`: `fetch("/api/student/profile").then(r => r.json())` with no `r.ok` check; a 401/500 returns `{error}`, `prof.profile` is undefined, so subjects is `[]` and the UI says "No decks available yet - Decks appear here once administrators publish them". Network errors also hit `catch` and show the same message. The student cannot tell an outage from a real empty state. Fix: separate error state with a retry button.
- One request per selected subject (N+1 from the client; about 8 subjects, 8 parallel calls) and `Promise.all` fails entirely if one `json()` throws. Suggest a single API with `subjectIds`.
- The hub shows no due count or mastery per deck, so students cannot tell which decks need review. `/api/content/flashcards` (route.ts:12-15) only returns `_count.cards`.
- `subjects/[subjectId]/flashcards/page.tsx:27-30` also has no `r.ok` check; an invalid `subjectId` returns an empty list ("No decks published yet").
- `LockedRow` (`components/student/locked-row.tsx:28-41`) is a `<button>` with no `type` attribute and no `aria-label` or locked state announcement for screen readers; locked items are conveyed only by the Premium badge (which also shows for unlocked premium users, since `isPremium` is true for subscribers too, so subscribers see a Premium lock icon on decks they can open). Minor UX: show the Lock only when `locked`, a "Premium" label otherwise.

### F10 - LOW - Authorization / data exposure on list and search
- `api/content/flashcards/route.ts:10-15`: any logged-in user (including STUDENT) can list decks for any `subjectId`, not only their selected subjects. Titles and card counts only, low risk. No `subjectId` format validation (any string just returns empty).
- `api/search/route.ts:41-45` and `:82-86`: flashcard search matches card `front`/`back` text and returns the card `front` as the hit title for every logged-in user, with no premium check. Fronts (questions) of premium decks are therefore readable by free or expired users via search, and the hit links into a deck that will be paywalled. Fix: add `deck: { isPremium: false }` for non-subscribers or omit the front text for premium decks. (Confirm `student` var and subscription state in that file.)
- Deck rows from `markLocked` for locked premium decks still include full title and counts; acceptable.

### F11 - LOW - Admin content validation for decks and cards
`app/api/admin/content/[type]/route.ts:67-79`
- `cards.front/back: z.string().min(1)` has no `.trim()` and no `.max()`: whitespace-only cards pass, and arbitrarily long text (MBs) can be stored and then sent to every student in the session payload. The session page renders text with no `break-words`/overflow handling (`[deckId]/page.tsx:107-110`), so a long unbroken string overflows the card on mobile. Fix: `.trim().min(1).max(2000)` on front and back (and title `max(160)`), and add `break-words` to the card span.
- `decks.title: z.string().min(1)` (no trim or max).
- Admin GET with no `orderBy` for `cards` (line 140-ish: `orderBy` undefined for cards/decks) returns up to 500 cards in arbitrary order, so admin cannot rely on `order`; the student session orders by `order asc` only (ties are unordered because `order` defaults to 0 for all cards, so card order for default-0 cards is not guaranteed stable between loads). Fix: add `{ order: "asc" }, { id: "asc" }` as tiebreak in `session/route.ts:13` and admin list.
- No bulk import for cards (one POST per card); not a bug, but slows content creation.

### F12 - LOW - Mobile and gestures
- No swipe gestures at all (no swipe right = know it, swipe left = still learning, no tap-to-flip other than clicking the card). The on-screen hint (`[deckId]/page.tsx:114`) tells phone users to "press Space" and "press 1 / 2", which do not exist on touch devices. Fix: show the keyboard hint only on `(hover: hover)` devices; consider optional swipe with `framer-motion` drag.
- Answer buttons appear below the card; on small screens with a tall card (`min-h-[260px]` plus long text) they can sit below the fold, so the student must scroll after every flip. Fix: sticky bottom action bar on mobile.
- Card is a `motion.button` with no `touch-action: manipulation`, so rapid double taps to flip can trigger browser double-tap zoom on some mobile browsers (UNVERIFIED on device). 3D `perspective` plus `rotateY` with no `backface-visibility` handling is fine here because the content swaps, but there is no reduced-motion handling (`prefers-reduced-motion`); the flip always animates.
- Accessibility: the card button `aria-label` says "Card front/back - click to flip" and replaces the visible text as the accessible name, so screen readers never read the card content (the aria-label overrides the inner span). Fix: remove the aria-label and use `aria-pressed` or an `aria-live` region with the card text.

## Checked and fine
- `known: z.boolean()` and `flashcardId: z.string()` validated with zod; unknown card in another deck returns 404 (`findFirst` by id and deckId).
- Nonexistent deck returns 404 (page shows "Deck unavailable - Not found").
- Progress rows are scoped to `session.user.id`; `@@unique([userId, flashcardId])` prevents duplicate rows; cascade deletes configured in prisma/schema.prisma:435-452.
- Paywall on GET session for premium decks is enforced server-side (`withPaywallCheck`), not just in the UI; list route returns `locked` computed server-side.
- Mastery calculation guards division by zero (`deck.cards.length ? ... : 0`).
- Trial expiry handled at request time (`hasActiveSubscription`), though TRIALING with null `trialEndsAt` is treated as active forever (`lib/auth.ts:180-181`); check that trials always set `trialEndsAt`.

## Not tested
Anything behind login (no credentials, per brief). Live unauthenticated API status codes (empty body returned). Real-device touch behaviour and cross-browser Space-key behaviour (F5, F12).

## Counts
CRITICAL 0, HIGH 0, MEDIUM 5 (F1, F2, F3, F4, F5), LOW/MEDIUM 2 (F6, F7), LOW 5 (F8-F12).
