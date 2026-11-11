# 29 - Mobile/tablet, accessibility, loading/error/empty states, Prisma integrity

Scope: code/CSS review of app, components, lib, prisma plus 2 light unauthenticated fetches of the live site (the /login fetch was deduplicated by the tool; /this-page-does-not-exist returned a near-empty body). Nothing behind login was tested live. No dynamic/device testing was done, so mobile findings are from code reading and flagged where unverified.

Counts: CRITICAL 0, HIGH 5, MEDIUM 11, LOW 6.

---

## A. Prisma / data integrity

### A1 [HIGH] Deleted users leave uploaded files orphaned forever (StoredFile has no owner)
- prisma/schema.prisma `StoredFile` (about line 745): fields are only key, mime, size, data (Bytes), createdAt. No userId, no relation.
- app/api/account/delete/route.ts:30 does `prisma.user.delete` and relies on cascades. Cascades remove CourseWorkSubmission, AssignmentSubmission, ConsultancyRequest rows, but the files they point to (`fileUrl`) live in StoredFile (lib/storage.ts:73, default "db" driver on Vercel) and are never deleted.
- Impact: account deletion does not actually delete a student's coursework PDFs/images (privacy/GDPR-style problem, and these are minors' documents). Bytes in Neon also grow without bound, which costs money and slows backups.
- Fix: add `ownerId String?` plus index to StoredFile (set on upload), and in the delete route delete StoredFile rows whose key is referenced by the user's `fileUrl` fields before `user.delete` (or in a `$transaction`). Add a periodic job for orphan StoredFiles (no referencing row).

### A2 [HIGH] No cleanup anywhere for OtpCode, UserDevice, VerificationToken
- Grep of app/lib/api shows zero `deleteMany` on otpCode, userDevice or verificationToken, and no vercel.json (no cron) exists.
- OtpCode: every issueOtp (lib/otp.ts:41) inserts a row and never removes it. Rate limit is 5/hour/email/purpose, but OTP email is not tied to a User, so anyone can create rows for arbitrary emails (signup send, forgot password) at 5/hour per address with unlimited addresses. Rows also survive user deletion (they are keyed by email string, not FK), so deleted-account OTP hashes persist.
- UserDevice: one row per `atlas-did` cookie value. Revoked or stale (>30 days) rows are never deleted. `upsert` at lib/auth.ts:82 only resets revokedAt. Clearing cookies creates a new row each login, so rows grow per login for heavy cookie-clearers. The signIn check is bounded (filters on lastSeenAt/revokedAt) but the table is not.
- Fix: a Vercel cron (vercel.json `crons` + a CRON_SECRET-guarded route) that runs daily: delete OtpCode where expiresAt < now - 1 day; delete UserDevice where lastSeenAt < now - 90 days or revokedAt < now - 30 days; delete expired VerificationToken and Session rows.

### A3 [MEDIUM] Package vs subscriptionStatus duplication, and only one of them is enforced
- schema.prisma User has both `package` (FREE/PREMIUM/PRO, line ~109) and `subscriptionStatus` (+ trialEndsAt), plus a separate `UserSubscription.status`. Three sources of truth for "paid".
- Access checks (lib/paywall.ts:21-23, app/api/ai/chat/route.ts:35, content/books, flashcards, past-papers routes) use only subscriptionStatus/trialEndsAt via hasActiveSubscription. Repo-wide grep finds `package` only in auth.ts (copied to the token), account/admin UI display and admin write. PREMIUM vs PRO therefore gives no different entitlement; package is cosmetic.
- Admin side effect: app/api/admin/users/route.ts:64-65 sets FREE => status NONE + trialEndsAt null; any other package => ACTIVE with no `currentPeriodEnd`, no UserSubscription row. A Stripe webhook later sets status from Stripe, so an admin grant can be silently overwritten (or an admin FREE downgrade can disagree with a live Stripe sub that is still billing). Also `subscriptionStatus: ACTIVE` for an admin-granted package never expires.
- Fix: pick one source of truth. Derive entitlement in one function (`entitlement(user)`) that reads package AND a nullable `packageGrantedUntil`, and have Stripe webhooks write package. Or drop `package` and keep a plan relation. Minimum: add an expiry to admin grants and make the webhook not overwrite an admin grant.

### A4 [MEDIUM] Deleting a teacher cascades away other users' data
- schema.prisma Classroom.teacher `onDelete: Cascade` (line ~207), and Classroom -> ClassEnrollment, Assignment -> AssignmentSubmission, Attendance, Announcement, ScheduleSlot all cascade. Deleting a teacher account (self-delete via /account or admin) permanently deletes every student's submissions, grades, feedback, and attendance in that teacher's classes. Students' own accounts remain but lose graded work.
- Also `Announcement.author` cascade deletes announcements from other classrooms' history if an author leaves.
- Fix: make teacherId nullable with SetNull plus `archived = true` on teacher deletion, or block self-delete for teachers with active classrooms and require reassignment.

### A5 [MEDIUM] Missing indexes on foreign keys that are queried by FK
Postgres does not auto-index FKs. Missing (checked in schema): Session.userId, Account.userId (cascade on user delete does a scan), ClassEnrollment.classroomId (the unique is (studentId, classroomId), so lookups by classroom only are unindexed), AssignmentSubmission.studentId, Attendance.studentId, Announcement.classroomId, ScheduleSlot.classroomId, Chapter.unitId, Lesson.chapterId, FlashcardDeck.subjectId/unitId, Flashcard.deckId, FlashcardProgress.(userId, dueAt) (spaced repetition "due" query), Book.subjectId, Video.unitId, CourseWorkSubmission/ConsultancyRequest.studentId (ConsultancyRequest has only status), QuestionAttempt.(studentId, createdAt), Notification list ordered by createdAt (index is (userId, readAt)), ChatMessage OK. At current scale this is fine; it hurts on user delete (cascade scans) and as content grows.
- Fix: add `@@index([...])` for the above; `@@index([userId, dueAt])` on FlashcardProgress is the most useful.

### A6 [MEDIUM] OtpCode: email not constrained, no FK, 4-digit code
- OtpCode.email is a free string (lib/otp.ts lowercases it, but there is no emailCanonical handling like User.emailCanonical for gmail dots/plus aliases), so `a.b@gmail.com` and `ab@gmail.com` get separate rate-limit buckets: the 5/hour limit is trivially multiplied by aliases for email-bomb abuse of the OTP mailer.
- Code is 4 digits (`randomInt(0, 10_000)`, otp.ts:39), MAX_TRIES 5 per row, but a new row can be requested 5x/hour, 10-minute TTL: roughly 25 guesses/hour in 10_000 space against one known email (about 0.25%/hour, 6% over a day for login OTP/2FA, delete OTP). Brute force is feasible for an account whose password is known (LOGIN purpose). Note: this is another reviewer's area too; flagged because it is schema-adjacent.
- Fix: rate-limit by canonical email and IP; consider 6 digits; lock after N failed rows per hour.

### A7 [LOW] Unbounded lists
Spot-checked: admin users list is paginated (good, route.ts:20-37); devices, chat history capped via take. Findings without `take` in the grep (low risk now): content routes (books, past-papers, flashcards, videos, questions), app/api/classrooms/[id]/grades (all submissions of a class), app/api/teacher/mock-results, app/api/teacher/coursework, app/api/exemplars, app/api/admin/analytics activeSubs. `ChatMessage` is only trimmed on explicit DELETE (chat route:26), so history in the prompt context (route:49) depends on a take I did not verify. ActivityEvent has no retention (lib/activity.ts) and is written on every action; add a 180-day purge to the same cron.

### A8 [LOW] Other schema notes
- `User.emailCanonical` is unique and nullable: older rows with NULL bypass the alias uniqueness. Backfill and make required.
- `Institution.subscriptionTier` string and `planId` FK both exist (duplication, same pattern as A3).
- `Exemplar.kind` / `TopicalQuestion.qType` / `PracticeTest.status` are free strings, not enums. Typos silently pass.
- Account/Session tables exist but NextAuth is JWT; Session rows are dead schema (harmless).
- schema.prisma line 22 comment banner at "Account security" has a corrupted box-drawing line (encoding), cosmetic.

---

## B. Loading / error / empty states

### B1 [HIGH] No global-error.tsx, and error.tsx exists only at app root
- `find app -name error.tsx` => only app/error.tsx; no app/global-error.tsx; loading.tsx only at app/loading.tsx; not-found.tsx only at root. Route groups (student), (teacher), (admin), (institution), (public) have none of their own.
- Consequence: a throw in app/layout.tsx or a provider (ThemeFx, Providers, OrientationFix etc.) renders Next's bare default error page. A throw inside a portal page replaces the entire app root, so the sidebar/shell (PortalShell is in the group layouts, which sit below app/error.tsx) disappears; the user sees the generic card with "Back home" pointing to `/` instead of their portal. app/error.tsx also calls the component `GlobalError` and does not log `error`/digest.
- app/loading.tsx is a root fallback, so route changes inside a portal show a full-page 60vh spinner instead of keeping the shell. The shell stays (layout persists) but the main area flashes the big Pip loader on every navigation; there are no per-section skeletons.
- Fix: add app/global-error.tsx (must render its own `<html><body>`), add error.tsx in each of app/(student)/student, (teacher)/teacher, (admin)/admin, (institution)/institution so the shell survives and the "home" link goes to the portal, and role-appropriate not-found.tsx. Log `error.digest`.

### B2 [HIGH] Many client fetches never check res.ok; failures look like success or hang
Of 174 `await fetch/.then` sites in app+components, only about 62 reference `.ok`. Concrete no-check writes:
- app/(admin)/admin/users/page.tsx:52-77 changeRole / changePackage / resetDevices: UI is updated optimistically first, then fetch result is ignored. If the API returns 400/403/500 (e.g. validation, or the session expired) the admin sees the new role/package/"devices 0" while the DB did not change. For a package/role control this is a correctness and trust problem. Fix: await, check `r.ok`, revert state and toast on failure.
- app/(admin)/admin/settings/page.tsx:41-48: `setSaved(key)` runs even on error response, and a thrown network error leaves `busy` set forever (no try/finally), so the Save button stays disabled/spinning.
- app/(admin)/admin/subscriptions/page.tsx:60, consultancy/page.tsx:57, content/exemplars/page.tsx:76, teacher attendance:50, gradebook:50, classrooms/[id]/schedule:38, announcements:45: same fire-and-forget pattern. Teacher attendance (attendance/page.tsx:46-56) comment says "Optimistic": a failed save looks saved, and teachers lose a day's register.
- Fix: a shared `api()` helper that throws on !ok and returns parsed JSON, used with try/catch/finally.

### B3 [MEDIUM] Spinners that never resolve on network error
- app/(student)/student/practice-test/[id]/page.tsx:75-80: `load()` only handles a non-ok response; a thrown fetch (offline) is an unhandled rejection (`void load()`), `test` stays null, loading UI forever.
- app/(teacher)/teacher/classrooms/[id]/attendance/page.tsx:31: `.then(r => r.json())` has no ok check, so a 401/500 HTML or `{error}` body makes `d.students` undefined and `setStudents(d.students)` leaves undefined, `for ... of d.records` throws, caught only by `.catch(() => setStudents([]))`, which then shows an empty roster as if the class had no students (error shown as empty state).
- app/(student)/student/flashcards/page.tsx:28-37: `.then(r => r.json())` with no ok check; failure becomes `groups = []` => "no decks" empty state with no error or retry. Same pattern for every hub that catches into an empty array.
- Fix: distinguish `error` from `empty` states (an error panel with Retry), not `[]`.

### B4 [LOW] Loading component a11y
components/shared/loading.tsx:7-10: role=status with aria-label="Loading" has no live text read reliably, fine; Skeleton is aria-hidden with no associated busy state. Minor.

---

## C. Accessibility (WCAG 2.2 AA)

### C1 [HIGH] No skip link; portal sidebar precedes main on every page
grep for "skip" in app/layout.tsx and shell finds nothing. portal-shell.tsx has `<main id="main">` (line 368) but nothing links to it. Keyboard users tab through the whole rail and header on every route (WCAG 2.4.1 Bypass Blocks). Fix: first element in the shell: `<a href="#main" className="sr-only focus:not-sr-only ...">Skip to content</a>`, and add the same plus `id="main"` target to public/account/onboarding.

### C2 [MEDIUM] Landmarks missing on /account, onboarding, change-password, login
Only app/(public)/layout.tsx:11 (main), app/account/page.tsx, and portal-shell have `<main>`. Not verified for login/signup/onboarding/change-password (they use AuthShell; I did not open it). If AuthShell lacks `<main>`, these screens have no landmark. Please verify components/auth. Heading order: no check performed beyond h1/h2 base styles in globals.css.

### C3 [MEDIUM] Dialog (Radix) content has no height cap, no scroll: tall modals cut off on phones/landscape
components/ui/dialog.tsx:21: `fixed left-1/2 top-1/2 ... -translate-y-1/2` with no `max-h` or `overflow-y-auto`. Only components/admin/content-manager.tsx:249 adds `max-h-[85vh] overflow-y-auto`. Others using plain `<DialogContent>`: admin consultancy:137, subscriptions:153, teacher classrooms:123, assignments:111, gradebook:120, student classroom/[classroomId]:186 (assignment submission form). On a 667px-high iPhone SE or any phone in landscape with the keyboard open (visual viewport ~300px) the top and bottom (title, Submit button) are unreachable because the page behind is scroll-locked and the translate centring pushes content off both ends. 100vh vs dynamic toolbar compounds this. Fix: in DialogContent add `max-h-[calc(100dvh-2rem)] overflow-y-auto overscroll-contain`.
Same for the search palette (portal-shell.tsx:375) `top-[16%]` + results `max-h-[55vh]`: 16% + 55vh + input exceeds small landscape heights and `vh` ignores the keyboard. Use dvh.

### C4 [MEDIUM] Search/command palette has wrong ARIA model
portal-shell.tsx:400-404: `<ul role="listbox">` > `<li role="option" aria-selected>` > `<button>` : options contain interactive buttons (invalid nesting, screen readers announce the button, not the option). The input has no `role="combobox"`, `aria-controls`, `aria-expanded`, `aria-activedescendant`; arrow-key selection is therefore invisible to screen reader users (WCAG 4.1.2). There is also no live announcement of result count ("Nothing found" is not role=status). Fix: input role=combobox + aria-activedescendant pointing to option ids; make the `li` option the click target (no inner button); add `aria-live="polite"` count.

### C5 [MEDIUM] OTP boxes
components/shared/otp-verify.tsx:
- Four separate `aria-label="Digit n"` inputs without `aria-describedby` to the instructions; the group label is "One-time code" (OK). Screen reader users are not told the code length.
- Line 95: `maxLength={i === 0 ? 4 : 1}`: pasting a 4-digit code into boxes 2-4 truncates to 1 digit (only box 1 handles paste/autofill), and Android keyboards offering SMS/email autofill target the focused box. Fix: handle `onPaste` on every box.
- Lines 56-58 / 45-48: on wrong code, error text is set, then at 700ms digits cleared and focus returned; `role="status"` is polite and may be cut by the focus move; use `role="alert"` for the failure. `state="checking"` disables all four inputs, which drops focus to body (focus loss mid-flow, WCAG 2.4.3); use `readOnly` + `aria-busy` instead.
- Success path (line 41-44): `window.setTimeout(onSuccess, 1300)` with no unmount cleanup (state update/navigation after unmount; minor).
- Resend countdown re-renders the button label every second; it is disabled-with-text, which is fine, but "Resend in 29s" is not announced. OK.
- `.otp-box` has `outline: none` (atlas-fx.css:240) replaced by `border-color` + 4px 18%-alpha box-shadow on :focus (line 241). Border colour contrast vs surroundings is accent on translucent; the 18% glow is not a reliable 3:1 indicator (WCAG 2.4.11/1.4.11). Make the focused border a solid accent at 3:1 against bg.

### C6 [MEDIUM] Focus ring is removed in several custom controls
globals.css:122-124 gives a global `:focus-visible` ring (good). But: glass.css:460/471/474 `outline: none` on math field and `.atlas-answer:focus` with no replacement shown (verify visually; the answer editor is the main input of question-bank); portal-shell.tsx:394 search `<input>` `outline-none` (container has no ring); atlas-fx.css:240 otp-box. The global ring uses `ring-offset-bg` which is a box-shadow; Windows high-contrast/forced-colors mode erases box-shadows, so the ring vanishes. Add `@media (forced-colors: active) { :focus-visible { outline: 2px solid Highlight } }` or use real `outline` instead of ring.

### C7 [MEDIUM] Modals: focus management is hand-rolled and inconsistent
- mode-prompt.tsx:48 and first-run.tsx:61/435 are `role="dialog" aria-modal="true"` custom divs, not Radix: no focus trap, no Escape handling, background not inert; Tab escapes into the page behind a "modal" (WCAG 2.4.3, 2.1.2 style failures). Mode prompt does focus the first button (line 41) but does not return focus. first-run map dialog has `aria-live="polite"` on the entire dialog (line 435) while its inner content is mostly `aria-hidden`: screen readers get almost nothing ("Setting up Atlas" only).
- pip-helper.tsx:257 role="dialog" with Escape (line 170) but no aria-modal/trap (acceptable for a non-modal widget; ok).
- hoop-upload.tsx:294: the basketball upload is canvas drag-to-shoot; the canvas has `aria-label` but is not focusable or keyboard operable, so keyboard/switch/screen reader users have no way to attach a file unless a separate file button exists. The lines near 261 (`Upload` icon) suggest a button path exists; I did not confirm it is always visible (it is guarded by `pending && !file` only for the canvas). Verify the fallback is always rendered and reachable.

### C8 [LOW] Reduced motion coverage is partial
Handled: streak-gl (static frame), fx classes, pip, glass. Not handled (verified by grep for prefers-reduced-motion): `.streak-video` (atlas-fx.css:225 loops a video with `mix-blend-mode: screen`; autoplay video has no pause control, WCAG 2.2.2 if it plays >5s, though it is decorative and aria-hidden presumably), `components/marketing/confetti-burst.tsx`, tilt-fx.tsx (no reduced-motion check found), page-transition.tsx. Also the performance mode prompt is not a substitute for the OS setting.

### C9 [LOW] Contrast and small text, not measurable here
66 files use `text-xs` and `text-[9px]/[10px]/[11px]` classes; many use `text-text-muted` on glass surfaces. With themes (themes.css) and translucent glass over an animated streak background, contrast varies per theme and cannot be computed statically. Needs a per-theme axe/Lighthouse pass. Also viewport themeColor is a single dark colour for both schemes (layout.tsx:36-37), harmless.

### C10 [LOW] Select component
components/ui/input.tsx Select: good (combobox/listbox, aria-activedescendant, type-ahead), but options have `aria-selected` with `onMouseEnter` highlight only and the menu closes on any scroll (`onMove`, line ~ "scroll" capture) including the page scrolling due to mobile keyboard, so on phones the menu can close immediately when the address bar resizes. Unverified on device.

---

## D. Mobile / tablet

### D1 [MEDIUM] `100vh` / `vh` units that mis-size with mobile browser chrome
- components/shared/pip-helper.tsx:260: panel `h-[min(34rem,calc(100vh-9rem-var(--pip-lift,0px)))]`. On iOS Safari `100vh` is the large viewport (toolbar hidden), so with the toolbar visible the chat panel and its input extend under the bottom bar; with the keyboard open the input can be hidden. Use `100dvh` (or visualViewport, which `--pip-lift` seems to approximate).
- components/marketing/confetti-burst.tsx:46: `canvas.style.height = "100vh"`.
- atlas-fx.css:225: `.streak-video { height: 100vh; height: 100lvh }` fixed fine (intentional, avoids resize jank).
- portal-shell.tsx:400 `max-h-[55vh]`, dialog C3 above.
Positive: glass.css:390 and lx.css use 100dvh; safe-area insets used for fx bottom elements (atlas-fx.css:17,98,101,187; lx footer; globals:347).

### D2 [LOW] Viewport meta and OrientationFix
layout.tsx:30-34 has `viewportFit: "cover"` but no `interactive-widget` setting; the Pip panel and fixed bottom elements rely on JS lift. OrientationFix (components/shared/orientation-fix.tsx) temporarily injects `maximum-scale=1` for 350ms on rotation: acceptable (not permanent, so zoom is not blocked per WCAG 1.4.4), but the code removes `maximum|minimum-scale` from base via a regex and later restores `base`, which is correct. Risk: it dispatches synthetic `resize` events twice per rotation, which also triggers every `window.addEventListener("resize", close)` (e.g. Select closes, input.tsx), so an open dropdown closes on rotation (fine) and any resize-driven canvas (first-run, hoop-upload, streak) rebuilds twice. Low impact. On Android Chrome it also runs and briefly changes zoom; not harmful.

### D3 [MEDIUM] iOS input zoom: guarded globally, but check overrides
globals.css:540-541: `input, textarea, select { font-size: max(16px, 1em) }` for touch, fine. But `.otp-box` (1.5rem), `Select` is a `<button>` (no zoom), and `Input`/`Textarea` use `text-sm` (14px), which the global rule overrides only because the Tailwind utility class has lower specificity than... actually Tailwind `text-sm` is a class (specificity 0,1,0) and the global rule is a type selector (0,0,1), so `text-sm` WINS and inputs render at 14px on phones. If the type-selector rule sits in `@layer base` it is lower still. components/ui/input.tsx:11,22 use `text-sm`; portal-shell.tsx:394 search input uses `text-[15px]`. Result: iOS Safari zooms the page when focusing any Input/Textarea (14px) and the search field (15px). I could not confirm in a browser, but the cascade logic is certain: a class selector beats a bare element selector. Fix: put `font-size: max(16px, 1em) !important` on the touch media query, or change components to `text-base md:text-sm`.

### D4 [MEDIUM] Tap targets below 44px
- Dialog close button (components/ui/dialog.tsx:30): `p-1.5` around a 16px icon = about 28px. Same in `.hu-x` 26px (atlas-fx.css:163), `.hu-ghost` 36px, `.fr-skip` 40px. WCAG 2.2 AA 2.5.8 minimum is 24px (passes), but 44px is the iOS norm; flagged as polish. Select option rows are 40px.
- OTP resend button: `padding: 4px 2px`, a tiny target for a time-critical action (atlas-fx.css:249). Raise to min-height 44px.
- Global `touch-action: manipulation` on buttons/links (globals.css:538) is good (kills double-tap delay).

### D5 [LOW] Hover-only interactions
51 files use `hover:`; my grep for `group-hover:opacity/block/flex` found none in app/components, so no hover-only reveal was found. glass.css hover transforms are cosmetic. Not an issue found.

### D6 [LOW] touch-action conflicts
- globals.css:288 `html.pip-lock body { touch-action: none }` while a lock is active; with iOS this does not stop body scroll behind sheets (needs `position: fixed` or `overscroll-behavior`, which is set). Fine, but any scrollable element inside a locked page (e.g. the Dialog with the C3 overflow fix) inherits no pan because `touch-action: none` is on body, though touch-action is not inherited by descendants' own scrolling; Chrome intersects ancestor touch-action values, so a scrollable dialog inside body with `touch-action: none` can fail to scroll by touch on Android Chrome. Verify on device: if so, apply the lock via `overflow: hidden` only and drop `touch-action: none` from body.
- hoop-upload `.hu-canvas { touch-action: none }` is correct for drag-to-shoot but traps vertical scroll in that zone (the zone has min-height 244px on phones). Acceptable but note it.
- `.pip-catcher { touch-action: pan-y }` fine.

### D7 [LOW] Fixed widths
No problematic fixed widths found in shared CSS: `.fr-log` and pip panel use min()/calc. Tables in admin pages (users, content) were not individually checked for `overflow-x-auto`; verify the admin users table on a 375px screen.

---

## E. Live checks
- GET /this-page-does-not-exist returned an essentially empty body through the fetch tool (content not rendered), so I could not confirm the custom 404 visually. Verify in a browser that app/not-found.tsx renders with a proper 404 status.
- /login fetch was deduplicated by the tool; not re-read.

## Top fixes in order
1. B2 (ignored res.ok on admin role/package/settings and teacher attendance saves).
2. A1 + A2 (orphaned StoredFile bytes on account delete; no cron cleanup of OtpCode/UserDevice).
3. B1 (global-error.tsx and per-portal error.tsx/not-found).
4. C3 + D1 (Dialog max-h/dvh) and D3 (inputs at 14px zoom on iOS).
5. C1 skip link, C4 command palette ARIA, C5 OTP paste/focus, C7 modal focus traps.
6. A3 (single source of truth for plan entitlement) and A4 (teacher delete cascade).
