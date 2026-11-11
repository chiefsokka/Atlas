# Atlas audit update — 2 November 2026

This report consolidates the remaining findings after rechecking the current local source. It supersedes conflicting claims in the older reports linked at the end. Application code has not been changed by this audit.

## Evidence and limits

- **Source-confirmed** means the relevant code path was inspected; it does not mean a live exploit or visual glitch was reproduced.
- **Calculated** contrast ratios below use the current CSS colour tokens, without a rendered-page measurement.
- The deployment configuration identifies `https://atlas-myp.vercel.app`. Its deployed revision was not compared with this checkout.
- The live visual audit could not run: Chrome and the in-app browser reported an unavailable browser access host. The web-fetch tool also could not access the site, and direct network requests were denied with `EACCES`.
- Signup email delivery, Google OAuth, OTP delivery, password reset completion, payments, authenticated portal behavior, mobile layout, frame rates and actual transitions remain unverified end to end. No real emails, payments, destructive account operations or paid AI test calls were initiated.
- **TypeScript:** `npm.cmd run typecheck` completed successfully.
- **Lint:** `npm.cmd run lint` opened the ESLint setup prompt and exited without running a lint audit. An unattended lint check is not configured.
- A production dependency/advisory scan was not completed. This is a findings report, not a clean security certification or an exhaustive list of every possible issue.

## Fix first

1. Reject revoked/deleted-user sessions in the shared API authorization path; enforce password-change restrictions there too.
2. Separate OTP purposes and add durable password-login throttling.
3. Authorize uploaded files against their owning record, and verify teacher privileges before granting premium access.
4. Block planner editing after a failed initial load, so autosave cannot overwrite existing work.
5. Check save responses before reporting success or clearing user input.
6. Stop the expired-test submit retry loop and make the final attempt/result writes transactional.

## Authentication and security

### S1 — High: revoked sessions remain usable through API guards

**Source-confirmed.** `lib/auth.ts:138` periodically sets `token.revoked`, but the session callback does not reject it and `requireAuth()` / `requireRole()` at lines 206–224 only check for a user and role. `middleware.ts` does not cover API routes. Password reset and device removal therefore do not establish a reliable API logout boundary. If the user row disappears, the JWT refresh leaves existing claims intact instead of invalidating the session. The API guards also do not enforce `mustChangePassword`.

**Change:** centralize session validity, user existence, revocation and required-password-change checks. Use a server-controlled session version or session record that is invalidated on security-sensitive changes.

### S2 — High: security actions share the LOGIN OTP purpose

**Source-confirmed.** `lib/auth.ts`, `app/api/auth/password/forgot/route.ts`, `app/api/auth/password/reset/route.ts` and `app/api/account/route.ts` reuse `LOGIN` for sign-in, password reset and turning off 2FA. An unconsumed code from one action can authorize another. Starting another action can invalidate the first action's pending code.

**Change:** distinct purposes and separate verification contexts for login, password reset and 2FA changes. The current four-digit code also has a small search space; atomic attempts now help, but do not replace stronger recovery tokens and account-level limits.

### S3 — High: password login has no application-level throttling

**Source-confirmed.** `lib/auth.ts:33` queries the user and compares the password without a login rate limiter or account lockout. Existing limits on signup/reset/devices do not cover this credentials flow.

**Change:** durable per-account and trusted-client limits, with bounded backoff. Apply a limit to `app/api/auth/change-password/route.ts` as well.

### S4 — Medium: existing rate limits are process-local

**Source-confirmed.** `lib/rate-limit.ts` stores buckets in a module `Map`. Independent instances and restarts have independent counters. `app/api/help/chat/route.ts` is anonymous and relies on this limiter for paid-model usage, so distributed cost controls are especially important there.

**Change:** a shared limiter and a server-side daily usage budget. Review which proxy supplies trustworthy client IP information rather than assuming arbitrary forwarded headers are authoritative.

### S5 — High: file access checks login, not ownership or entitlement

**Source-confirmed.** `app/api/files/[...key]/route.ts` calls `requireAuth()` and returns the requested stored file. It does not resolve a coursework/submission/consultancy owner, classroom permission or premium-content entitlement. Random keys reduce discoverability but do not authorize a caller who obtains the URL.

**Change:** look up the owning record and enforce the appropriate authorization before reading bytes. Retain the path traversal and Range handling already present.

### S6 — High: teacher self-signup grants premium-content privileges

**Source-confirmed.** `lib/validation.ts` allows public `TEACHER` signup; an institution code is optional in `app/api/auth/signup/route.ts`. `lib/paywall.ts` grants teachers and institution admins premium access without checking a paid subscription or approval state.

**Change:** distinguish requested roles from verified roles, and require approval or a verified institution invitation before granting elevated content access.

### S7 — Medium: device controls have bypasses and weaker authentication

**Source-confirmed.** The sign-in callback in `lib/auth.ts` skips device enforcement when the client-controlled `atlas-did` cookie is absent. `app/api/auth/devices/route.ts` accepts the password alone to list and revoke devices, even on a 2FA-enabled account. The device-count check and insert also have no shared atomic cap.

**Change:** enforce sessions independently of an optional client cookie; require completed 2FA or a narrowly scoped recovery authorization for device management; make admission atomic if the device cap is a security requirement.

### S8 — Medium: saved answer drafts cross account boundaries on shared browsers

**Source-confirmed.** `components/answer/answer-box.tsx:82` stores draft HTML under `atlas-ans:${storageKey}` and restores it using `innerHTML` at line 112. Question-bank keys use question IDs rather than the signed-in user. Question-bank flags/bookmarks/statuses are also browser-local rather than account-scoped.

**Impact:** the next student using that browser can inherit another student's draft or local study state. Raw HTML restoration is also a hardening concern if another same-origin script can modify storage; a remote injection through normal typing/paste was not demonstrated.

**Change:** user-scoped keys, explicit logout/account-switch cleanup, and structured text/equation storage or sanitized HTML restoration.

### S9 — Medium: no Content Security Policy in the application configuration

**Source-confirmed.** `next.config.mjs` sets several useful security headers but no CSP. This is a defense-in-depth gap, not proof of an exploitable injection. The older claim that math assets still come from jsDelivr is obsolete: they are now self-hosted.

**Change:** introduce a tested CSP compatible with Next.js, self-hosted math assets and the existing inline bootstrap scripts, using hashes/nonces as appropriate. Verify the actual deployed headers separately.

## Functional failures and data integrity

### F1 — High: a failed planner load can overwrite the existing project

**Source-confirmed.** `app/(student)/student/personal-project/page.tsx:238` replaces a failed GET with `normalizePP(null)` at line 248. The page becomes editable despite not loading the saved project; the next edit autosaves that blank-based project through lines 251–275.

**Change:** show a load error with Retry and keep editing/autosave disabled until a successful load. Add revision/version checks to prevent stale-tab overwrites.

### F2 — High: failed saves are displayed as successful

**Source-confirmed examples:**

- Attendance: `app/(teacher)/teacher/classrooms/[id]/attendance/page.tsx:47` sets “Saved at” without checking the response.
- Gradebook: `app/(teacher)/teacher/classrooms/[id]/gradebook/page.tsx:46` closes the editor and clears grade/feedback after any HTTP response.
- Admin settings: `app/(admin)/admin/settings/page.tsx:38` sets the saved indicator without checking `res.ok`.
- Admin users: role/package changes and device reset in `app/(admin)/admin/users/page.tsx` optimistically update without rollback or an error message.

**Change:** inspect responses, preserve input on failure, show an actionable error, and roll back optimistic changes. The device-limit setting has a partial rollback already; do not treat every admin mutation as identical.

### F3 — Medium: network failures can leave forms permanently busy

**Source-confirmed.** Signup `app/(public)/signup/page.tsx:54` and forgot-password `app/(public)/forgot-password/page.tsx:25` set loading before awaiting a fetch without `try/finally`. A rejected fetch bypasses the loading reset. Several teacher saves and practice-test start use the same pattern.

**Change:** `try/catch/finally`, preserve values, and offer Retry. Handle JSON/non-JSON failures separately from network rejection.

### F4 — Medium: 2FA plus device limit reaches an unhelpful dead end

**Source-confirmed.** `app/(public)/login/page.tsx:96` handles `DEVICE_LIMIT` during OTP verification only by returning a text error. It does not open the device-management view used by the normal password branch. The OTP has already been consumed before the sign-in callback rejects the new device.

**Change:** carry a short-lived completed-2FA authorization into the device-management flow, then resume login after the user frees a slot.

### F5 — Medium: OTP paste and delayed callbacks are inconsistent

**Source-confirmed.** `components/shared/otp-verify.tsx:105` allows four characters only in the first box; boxes two through four use `maxLength=1` with no full-code paste handler. Timers that call `onSuccess` and reset the inputs are not cleared on unmount.

**Impact:** pasting into later boxes truncates the code; leaving immediately after success can still trigger a delayed navigation.

**Change:** support full-code paste from every box, and clean up all outstanding timers.

### F6 — High: expired practice tests repeatedly auto-submit after errors

**Source-confirmed.** `app/(student)/student/practice-test/[id]/page.tsx:120` resets `autoRef` on submission failure; the expired timer effect at line 130 immediately qualifies again when submitting becomes false. Persistent 429/409/502 or network failures can cause repeated requests and flashing/busy UI.

**Change:** one automatic attempt followed by explicit Retry, or bounded exponential backoff respecting retryable responses. Preserve answers throughout.

### F7 — Medium: the practice-test deadline is not enforced by submission

**Source-confirmed.** `app/api/student/practice-test/[id]/submit/route.ts` checks ownership and submission status, but not the derived deadline or whether the test was begun. The displayed timer alone cannot enforce timed assessment behavior.

**Change:** decide and enforce server-side start/deadline rules, including an explicit grace policy for reconnecting users.

### F8 — Medium: a submission crash can still duplicate attempt writes on retry

**Source-confirmed.** The new atomic claim prevents the basic simultaneous-submit race. However, `app/api/student/practice-test/[id]/submit/route.ts:123` writes attempts before the optional debrief and final `SUBMITTED` update at line 156. A failure after attempts are written leaves a retryable test; the lock expires after two minutes and a retry can insert the attempts again.

**Change:** commit attempt rows and final test results together in a database transaction, with a uniqueness/idempotency constraint for each test/question attempt. Keep slow AI work outside the final transaction.

### F9 — Medium: flashcard reviews can be lost without telling the student

**Source-confirmed.** `app/(student)/student/flashcards/[deckId]/page.tsx:38` advances the queue and completion counter before saving. HTTP errors are never checked and network errors are swallowed.

**Change:** track pending reviews, retry or roll back on failure, and only show durable completion once saves succeed. Update the displayed mastery state as reviews complete.

### F10 — Medium: flashcard review POST omits the GET entitlement check

**Source-confirmed.** `app/api/content/flashcards/[deckId]/session/route.ts` paywall-checks GET, but POST only checks that the card belongs to the specified deck. It also has no review-rate limit or scheduling cap on repeatedly increasing intervals.

**Change:** apply entitlement checks consistently to both operations, rate-limit/reject implausible repeats, and bound scheduling values. This is a write-path gap; it does not by itself expose the card's contents.

### F11 — Medium: question-bank pagination can append obsolete results

**Source-confirmed.** `app/(student)/student/question-bank/page.tsx` guards the initial filter fetch with a stale flag, but `loadMore` at line 673 has no equivalent request key/abort check. Changing filters while pagination is in flight can append old-filter questions into the new list. It also ignores `r.ok` and silently catches failures.

**Change:** associate every response with the filter/request generation, cancel obsolete requests and deduplicate by question ID.

### F12 — Medium: errors are presented as empty content or endless loading

**Source-confirmed examples.** Question-bank initial load failures become `[]`, so errors resemble an empty bank. Practice-test GET maps every non-OK response to “could not be found,” including authorization/rate/server failures; a rejected fetch has no load error handler. Admin settings catches load failures without setting a recoverable error state.

**Change:** separate empty, unauthorized, missing, temporarily unavailable and offline states, with Retry where meaningful.

### F13 — Medium: AI streaming errors look like normal answers

**Source-confirmed.** `app/api/student/pip-explain/route.ts` writes an error sentence into the ordinary text stream. `app/api/ai/chat/route.ts` saves the user message before generation and saves the assistant only on complete success; a broken stream can leave an unanswered stored turn. The route implementations do not expose a structured completion/error event or explicit stream cancellation tied to the request.

**Change:** structured stream events, explicit failed/partial UI, Retry, partial-history handling and upstream cancellation when the consumer disconnects.

## Design consistency and accessibility

### D1 — Medium: status colours bypass the selected palette

**Source-confirmed.** Question bank, diagnostics and exemplars hard-code emerald/amber/rose/sky classes, while shared badges use `success`, `warning`, `error` and `premium` tokens. Examples: `app/(student)/student/question-bank/page.tsx:49`, `app/(student)/student/diagnostic/page.tsx:51`, `app/(student)/student/exemplars/page.tsx:15`.

**Change:** semantic status tokens, with intentional subject/criterion colours documented separately. Actual rendered combinations still need visual checking.

### D2 — Medium: several current token pairs have weak text contrast

**Calculated from current `app/themes.css`:**

| Token pair | Palette | Ratio |
|---|---|---:|
| Landing button text/accent (`--lx-on` / `--lx-a`) | crimson | 3.65:1 |
| Landing button text/accent | electric-purple | 4.30:1 |
| Warning/background | bordeaux | 3.38:1 |
| Warning/background | haze | 3.59:1 |
| Warning/background | rose | 3.61:1 |
| Warning/background | sapphire | 3.66:1 |
| Premium/background | haze | 3.80:1 |
| Premium/background | rose | 3.83:1 |
| Premium/background | sapphire | 3.85:1 |

These are token-pair calculations, not a blanket rendered-page compliance assessment. Small text using these pairs needs adjustment; translucent badges need their actual composite background evaluated too.

**Change:** darken light-palette status text or select a stronger foreground, and verify all button/label states on the real surfaces.

### D3 — Medium: controls use inconsistent styling and behavior

**Source-confirmed.** Shared buttons coexist with many hand-styled buttons and page-specific tabs. Card/button radii use 20/12px tokens, while video/content tabs use 6px, the calculator uses 5px, landing cards use 26px and dialogs use 28px. Different values are not automatically defects, but their roles are not consistently enforced.

`components/ui/button.tsx` also ignores its `disabled` and `loading` props in the `asChild` branch. Standard loading buttons do not set `aria-busy`.

**Change:** define the intended shape hierarchy and reusable variants; give shared components consistent disabled, loading, focus and press behavior, including link children.

### D4 — Medium: field errors are not associated with inputs

**Source-confirmed.** Login/signup display validation paragraphs without `aria-describedby`/`aria-invalid`. Shared `Input`/`Textarea` lack a standard invalid-state style in `components/ui/input.tsx`.

**Change:** consistent error IDs, field association, invalid styling and focus on the first invalid field.

### D5 — Low: confirmation and feedback styles differ

**Source-confirmed.** Admin content and account management still use native `window.confirm` / `window.alert`, while other flows use themed dialogs or inline messages. Login/signup also mix “Log in,” “Sign in” and “Sign out”; several landing CTAs use different wording for the same destination.

**Change:** shared confirmation/feedback patterns and a small copy vocabulary. Preserve clear differences between destructive actions and ordinary saves.

### D6 — Medium: keyboard navigation lacks a skip-to-content link

**Source-confirmed.** `components/layout/portal-shell.tsx` has `<main id="main">`, but no preceding skip link. Keyboard users must repeatedly traverse portal navigation to reach the page.

**Change:** add a focus-visible skip link to `#main` and verify focus movement after navigation.

### D7 — Medium: custom overlays do not consistently manage focus

**Source-confirmed.** ModePrompt focuses its first button but does not trap focus or lock scrolling. FirstRun now locks scrolling, but its custom dialogs do not implement a shared focus trap/inert background. The landing quiz in `components/marketing/lx/start.ts` focuses an answer on open but does not restore the trigger focus on close. Portal keyboard shortcuts also do not check whether another modal owns the interaction.

**Change:** use the shared dialog/focus primitives, restore focus, and suspend conflicting global shortcuts while overlays are open. Verify actual overlay stacking and mobile keyboard behavior in a browser.

## Smoothness, motion and transitions

### M1 — Medium: performance mode hides some graphics without stopping their JavaScript work

**Source-confirmed.** `app/atlas-fx.css:274` hides streak canvases in performance mode, but `StreakLayer` creates a non-toggleable canvas that remains enabled and ignores streak events in `components/shared/streak-bg.tsx`. The landing orb in `components/marketing/lx/start.ts` keeps scheduling animation frames and does not consult performance mode. `lib/tilt.ts` checks pointer/reduced-motion preferences rather than the app's performance state; the performance selector targets `data-tilt`, while active tilt uses `data-tilting`.

**Change:** subscribe to a common performance/motion state and stop drawing/listeners when disabled, rather than relying only on CSS visibility. Frame-time impact is not measured.

### M2 — Medium: flashcard flips bypass CSS-only motion controls

**Source-confirmed.** `app/(student)/student/flashcards/[deckId]/page.tsx` uses Framer Motion `rotateY` animations with a fixed duration. There is no local reduced-motion/performance-mode branch or provider policy in `components/shared/providers.tsx`.

**Change:** use a reduced-motion/performance state to replace the 3D flip with an immediate swap or minimal fade. Global CSS animation rules do not establish a policy for JavaScript-driven motion.

### M3 — Medium: some transitions animate layout and expensive glass layers

**Source-confirmed implementation; impact unmeasured.** `app/glass.css:234` and `:333` transition widths; landing accordions use `max-height` in `components/marketing/lx/lx.css:90`. Width-changing blur layers and layout-driven animations are candidates for uneven frames on slower devices.

**Change:** profile these first, then prefer transform/clip/reveal approaches where they preserve the desired layout. Do not claim a particular frame rate without a browser trace.

### M4 — Low: page entrances use multiple timings and a long stagger

**Source-confirmed.** `components/shared/page-transition.tsx` restarts an entrance on pathname change, while `app/glass.css:510` adds nested child entrances with 600ms animations and delays up to 350ms. A later child can therefore take roughly 950ms from its animation start to settle. Other controls use unrelated durations/easings.

**Change:** one set of motion tokens; shorten routine page/control motion and reserve long choreography for optional introductions. Verify whether nested animations visually compound on real pages.

### M5 — Low: performance-mode onboarding differs by role

**Source-confirmed.** `components/shared/mode-prompt.tsx` clears the pending prompt for teacher/admin/institution paths and only opens it for `/student`. Its copy describes a session choice, while `lib/perf-mode.ts` persists the setting in localStorage.

**Change:** decide whether the choice is per session or persistent, align the copy, and provide the intended experience consistently across roles.

### M6 — Low: the first-run “loading” sequence is scripted

**Source-confirmed.** `components/shared/first-run.tsx` shows “Authenticating,” “Question bank,” “Pip” and “Ready” as a timed visual sequence with a hard-coded 6,117-question claim. It is not driven by the completion of those operations. Landing counters also hard-code 6,117.

**Change:** present it as an optional welcome tour, or derive loading/progress and content counts from actual state. Do not imply successful initialization from elapsed time alone.

## Billing and institution behavior

### B1 — Medium: subscription status, package and trial expiry can diverge

**Source-confirmed.** `app/api/stripe/webhook/route.ts` updates `subscriptionStatus` and the subscription row, but does not synchronize `User.package` or `User.trialEndsAt`. A Stripe trial uses the user's existing local trial expiry rather than deriving it from the Stripe subscription. The UI and entitlement checks can consequently disagree about the user's plan or remaining trial.

**Change:** define one entitlement source and synchronize all fields needed by the UI; test trial-to-paid, cancellation, downgrade, renewal and payment-failure events.

### B2 — Medium: checkout and webhook processing still have concurrency/order gaps

**Source-confirmed.** Checkout now blocks an already-active subscription, but two requests before activation can still create separate customers/checkouts without an idempotency key or pending-checkout lock. Webhook processing has no event-order guard and selects the user by customer without ensuring that an old subscription's event cannot overwrite a newer subscription state. Repeated identical upserts alone are not proof of a duplicate-charge bug.

**Change:** idempotent customer/checkout creation, one pending checkout per user/plan, current-subscription identity checks and event-order-aware reconciliation. No actual duplicate charge was attempted.

### B3 — Medium: institution roster and seat totals do not follow classroom enrollment

**Source-confirmed.** `app/api/institution/overview/route.ts` queries students by `User.institutionId`, but normal student signup and classroom joining do not assign that field. An institution can have classroom students while its institution roster and seat display remain empty unless an admin links users separately. The overview caps students at 500 and sets `seatsUsed = students.length`, undercounting larger rosters. Classroom joining does not check institution seats.

**Change:** define the institution-membership model, synchronize membership through the intended join workflow, count seats independently of paginated rows, and enforce capacity where required.

The billing page also exposes “Stripe institutional checkout: TODO” in user-facing copy at `app/(institution)/institution/billing/page.tsx`. Replace it with the actual billing/contact action.

### B4 — Medium: account erasure can finish after billing cleanup fails

**Source-confirmed.** `lib/erasure.ts` attempts Stripe customer deletion, catches an error, then continues deleting the local account. If the remote deletion failed, the local account can disappear while the remote customer/subscription remains and requires reconciliation.

**Change:** make billing cleanup a recoverable job with a durable status/retry path, or stop erasure until billing cancellation has been confirmed. The older claim that erasure never attempts billing or file cleanup is no longer correct.

## Older findings already addressed or materially improved

Do not copy these older claims into an open-issues list unchanged:

| Older claim | Current source status |
|---|---|
| OTP attempts and code consumption are non-atomic | Both now use conditional atomic updates in `lib/otp.ts`. |
| Any unverified signup can immediately have its password overwritten | Signup now checks a 24-hour age and no pending live signup code. This closes the previously reported immediate takeover path; it is not a full concurrency audit. |
| Any institution admin can access any classroom | `lib/classroom.ts` now compares institution IDs. |
| Students receive classmates' and teacher's emails through the classroom helper | The helper now removes those emails for ordinary student callers. |
| AI health is available to every signed-in user | `app/api/ai/health/route.ts` now requires ADMIN and no longer returns a key prefix. |
| Production mock-result webhook skips signatures when its secret is missing | It now returns 503 in production without the secret. |
| Uploaded videos have no byte-range support | File serving now implements Range responses. |
| Dialogs have no viewport height cap or scrolling | Shared Dialog now has `100dvh` max-height and `overflow-y-auto`. Custom overlays still need individual checking. |
| Pip panel and theme picker still use the problematic old viewport sizing | They now use dynamic viewport units. |
| HSTS / Permissions-Policy / Referrer-Policy are absent | These are present in `next.config.mjs`. CSP remains absent there. Actual deployment headers still need verification. |
| MathLive and KaTeX load directly from a third-party CDN | They now load from `/vendor`. |
| Help-chat `?debug` exposes arbitrary error text | The previously reported debug branch is absent. |
| Every simultaneous practice-test submit can double-count immediately | An atomic submission claim now exists. Crash recovery still needs transactional final writes (F8). |
| Teacher grades have no assignment maximum | The grade endpoint now checks the grade and total rubric points against assignment points when configured. |
| Self-reported marks have no maximum | Marks are now clamped and self-marked attempts are tagged/weighted separately. Self-reports remain self-reports; that is a product trust decision. |
| Checkout never checks for an existing active subscription | It now blocks ACTIVE/PAST_DUE users. Concurrent pending checkouts still need review (B2). |
| No retention job or file/account cleanup exists | A protected purge route, configured cron and erasure helpers now exist. Production configuration/execution has not been verified. |
| All role/subscription changes stay stale for the full 30-day JWT lifetime | Claims now refresh after a five-minute stale interval in the JWT callback. Revocation/API validity is still incomplete (S1). |
| Forgot-password has no password-visibility control | The current form uses shared `PasswordInput`. |

## Browser checks still required

- Desktop and narrow/mobile widths, tablet landscape, zoomed text and long content.
- Actual contrast on tinted/transparent surfaces and every theme state.
- Safari/iOS keyboard, scrolling, video seeking, equation input and OTP autofill.
- Keyboard focus traps/restoration, modal stacking, search shortcut conflicts and screen-reader announcements.
- Header/sidebar/accordion transitions, theme switching, flashcard flipping and first-run skip behavior.
- Frame times, long tasks, memory growth and battery impact with the streak/orb/glass/tilt features enabled and disabled.
- Authentication with correct/wrong passwords, unverified accounts, OTP resend/expiry, 2FA plus device caps, remote sign-out and deleted accounts.
- Google OAuth provider/callback configuration and new-account initialization.
- Real email delivery and reset recovery, using disposable test accounts.
- Stripe test-mode lifecycle, retries, two-tab checkout, webhook reordering and erasure cleanup.
- Deployment headers, dependency advisories and deployed-revision parity.

## Existing detailed reports

These are historical reports from 1 November. Their individual findings have not all been revalidated. Use this update when it contradicts them; their live/performance claims were not independently reproduced in this pass.

- [Signup](01-signup-flow.md), [login](02-login-flow.md), [OTP and device limits](03-otp-device-limit.md), [password reset](04-forgot-password.md), [account and admin](06-account-admin.md).
- [Question bank, answer editor and Pip](08-questionbank-answerbox-pip.md), [coursework, tests, dashboard and planner](11-coursework-tests-dashboard-content.md), [flashcards and study tools](12-flashcards-study-tools.md).
- [Payments, teacher and institution](17-payments-teacher-institution.md), [landing, public shell and themes](19-landing-public-shell-themes.md), [forms and API routes](25-forms-and-api-routes.md).
- [Mobile, accessibility, states and data integrity](29-mobile-a11y-states-prisma.md), [design consistency](33-design-consistency.md), [authorization and sessions](38-sec-authz-sessions.md), [injection and abuse](40-sec-injection-abuse.md), [headers, secrets and encryption](42-sec-headers-secrets-encryption.md).
- [Product-quality observations](45-vibecode-detector.md), [polish and graphics](46-polish-and-graphics.md), [benchmark comparison](48-benchmark-vs-best-sites.md), [legal-copy review](49-legal-tos-privacy.md).

The benchmark and legal-copy reports contain recommendations requiring separate validation; they are not verified vulnerabilities or legal conclusions.
