# 33 - Site-wide design consistency audit

Scope: landing (lx + lp), auth pages, student/teacher/admin/institution portals. Method: static code review (grep + reads) of app/, components/, tailwind.config.ts. No live testing was done and no screenshots were taken, so contrast values below are computed from the token hex values, not measured on screen. Counts are from grep over app + components (excluding backups).

Severity totals: HIGH 2, MEDIUM 9, LOW 7.

---

## 1. Typography and spacing

### 1.1 Three typographic systems, not one (MEDIUM)
- App/portals: Tailwind `font-sans` = Jost, `font-display` = Cormorant Garamond (app/globals.css:9-10, tailwind.config.ts:44). `h1,h2` forced to display serif weight 500 (globals.css:116-120). `h3/h4` stay sans.
- Landing lx: own font stack `.lx{font:400 1rem/1.6 var(--font-sans),Jost,...}` (components/marketing/lx/lx.css:5) and hard-codes the serif by name: `.lx em{font-family:"Cormorant Garamond",...}` (lx.css:12), bypassing `--font-display`.
- Landing lp: forces `font-family:var(--serif)!important` on h1-h4 and eight other classes (components/marketing/lp/lp.css:172) and its own fluid scale `--step-body/lead/head` (lp.css:15-17). lp.css is still imported in app/(public)/layout.tsx:4 even though the live home page uses lx (app/(public)/page.tsx:1). lp.css is only needed for the footer and some public pages; the rest is dead weight and a second type scale.
- Only Jost 300/400/500/600 and Cormorant 500/600 are loaded (app/layout.tsx:49). `font-light` (300) is used on landing/auth copy (auth-shell.tsx:34, onboarding/page.tsx:84), but `font-bold` / `font-extrabold` would silently synthesise. No `font-bold` hit seen; keep it that way.
Rule: one scale, defined once as CSS vars in globals.css (`--fs-display`, `--fs-h1`..`--fs-small`), consumed by Tailwind and by lx/lp via `var()`. Replace the hard-coded `"Cormorant Garamond"` in lx.css:12 with `var(--font-display)`. Remove lp.css from the global public layout and import it only where the footer needs it (or move the footer rules into lx.css).

### 1.2 Page H1 sizes diverge across portals (MEDIUM)
Grep of `<h1 className=...>` shows 12 different combinations: `text-xl`, `text-2xl`, `text-3xl font-display`, `text-3xl font-semibold` (sans, no display font, but globals.css:116 forces serif anyway), `text-4xl`, `text-5xl md:text-6xl`, `text-5xl md:text-7xl`. Examples: auth-shell.tsx:42 uses `text-4xl md:text-5xl`; not-found.tsx:12 `text-4xl`; error.tsx:12 `text-3xl`. There is a shared components/shared/page-header.tsx but not every portal page uses it (some pages inline `<h1 className="mb-6 text-2xl text-text-primary">`).
Rule: three H1 sizes only: Marketing hero (`text-5xl md:text-7xl`), Auth/standalone (`text-4xl md:text-5xl`), Portal page title (`text-3xl`, via PageHeader only). Ban inline `<h1>` in portal pages; add an ESLint `no-restricted-syntax` for `<h1` outside PageHeader/AuthShell/marketing.

### 1.3 Arbitrary font sizes (LOW)
`text-[15px]` x16, `text-[11px]` x11, `text-[13px]` x6, plus `[9px] [10px] [14px] [17px] [19px] [28px] [2.6rem]`. 9px and 10px are below the readable floor on phones. Rule: add `text-xs2: 11px`, `text-body: 15px` to the Tailwind fontSize theme, ban `text-[Npx]`, and floor at 11px.

### 1.4 Radius scale: 14+ distinct values (MEDIUM)
Counts: `rounded-card`(20px) x72, `rounded-full` x68, `rounded-lg` x53, `rounded` x45, `rounded-btn`(12px) x33, `rounded-xl` x16, `rounded-md` x16, plus `rounded-[6px]` x3, `[5px]`, `[22px]`, `[28px]` x2. Specific outliers: Dialog uses `rounded-[28px]` (components/ui/dialog.tsx:21) while Card is 20px (tailwind.config.ts:58); tab pills `rounded-[6px]` in app/(admin)/admin/content/questions/page.tsx:182, app/(admin)/admin/content/videos/page.tsx:35, app/(student)/student/videos/page.tsx:79, while all other buttons are 12px; lx uses `--lx-r:26px` (lx.css:3); glass menus use their own radii.
Rule (token set): `--r-sm 8px` (chips, inline controls), `--r-btn 12px` (buttons, inputs, tabs), `--r-card 20px` (cards, panels), `--r-sheet 28px` (dialogs, sheets), `rounded-full` (pills/avatars only). Map Tailwind `rounded-lg/md/xl/rounded` to those four via theme override so stray utilities stop producing off-scale values; set `--lx-r` to `--r-sheet`.

### 1.5 Container widths (LOW)
Three width systems: Tailwind container `padding:1.5rem`, `2xl:1280px` (tailwind.config.ts:16) and `max-w-content` 1280 (only 3 uses); lx `min(1180px,100% - 2.5rem)` (lx.css:3); auth `max-w-md`. Portal content pages mix `max-w-3xl` x8, `max-w-2xl`, `max-w-xl`, `max-w-lg`, `max-w-[24rem]`, `max-w-[16rem]`, `max-w-[15rem]`. Rule: marketing 1180 (`--lx-w`), portal shell content 1280 (`max-w-content`), reading/forms `max-w-3xl`, narrow forms `max-w-md`. Nothing else.

---

## 2. Colour

### 2.1 Tailwind default palette bypasses theme tokens - breaks themes (HIGH)
Hard-coded `emerald/amber/rose/sky` utilities appear in 8 files, 100+ times: question-bank/page.tsx (47), practice-test/[id]/page.tsx (15), components/answer/question-body.tsx (9), exemplars/page.tsx (9), diagnostic/page.tsx (9), personal-project/page.tsx (4), equation-editor.tsx (2), calculator-panel.tsx (1). Examples:
- diagnostic/page.tsx:51 `bg-emerald-500 / bg-amber-500 / bg-rose-500` bar tone; :208, :212 `text-emerald-700 dark:text-emerald-300`, `text-rose-700 dark:text-rose-300`.
- exemplars/page.tsx:15 grade chips emerald/sky/amber (sky has no token at all).
- question-bank/page.tsx:49-51 difficulty `text-emerald-500 / amber-500 / rose-500`.
- practice-test/[id]/page.tsx:196, :203, :241, :258, :369 timer and warning states in rose/amber.
These ignore `--color-success/warning/error`, which themes.css remaps per palette (14 palette blocks), and they use a `dark:` variant tied to the Tailwind dark class while themes.css switches by `data-theme` (grep: 0 occurrences of `data-theme` in themes.css selectors counted by that pattern; confirm how themes are applied), so on the dark/electric themes the light-mode shade (e.g. `text-rose-600`) can show on a dark surface when the theme is dark but the `dark` class is absent. Net: status colours do not follow the chosen palette and are inconsistent with `Badge` (components/ui/badge.tsx:9-12), which does use tokens.
Fix: add `ok / warn / bad / info` semantic classes (`text-success`, `bg-success/15` already exist) and replace all emerald/amber/rose with success/warning/error; add `--color-info` for the sky case. One helper `statusTone(kind)` exported from lib/utils.ts, used by diagnostic, exemplars, question-bank, practice-test.

### 2.2 Subject colours hard-coded in tailwind.config.ts (LOW)
tailwind.config.ts:34-41 `subject.*` hex values (8) do not change per palette (lib/subject-color.ts, lib/palette-colors.ts exist for this). Low risk if those helpers are the real source; confirm the `subject-*` classes are unused or move them to CSS vars.

### 2.3 Other hex in TSX (LOW)
- components/shared/brand-mark.tsx (10 hex): fixed brand mark, acceptable, but it will not adapt to light themes. Keep as the logo; document it.
- app/layout.tsx:36-37 theme-color is `#0E1713` for both light and dark media queries (pointless duplicate; also the browser UI stays dark on ivory themes).
- app/onboarding/page.tsx:76 and components/marketing/auth-shell.tsx:27 repeat the same long `color-mix(... #050807 ... #070b0a ...)` gradient inline. Move to one CSS class `.auth-sky` in themes.css.
- app/(admin)/admin/settings/page.tsx:139 and components/admin/content-manager.tsx:290 `accent-[#4C6F60]`; signup/page.tsx:174-182 correctly uses `accent-[rgb(var(--color-accent))]`. Use the signup form for all checkboxes.
- components/shared/hoop-upload.tsx:99 fallback `#e8913a` orange (not in any palette).
CSS file hex counts: globals.css 31, lp.css 31, atlas-fx.css 13, glass.css 4, lx.css 4. globals.css hex are mostly the documented token definitions; lp.css 31 literal hex is the legacy landing palette (`--ink/--paper`) not connected to themes.css `--lx-*`. Rule: new CSS may use only `var(--color-*)` / `var(--lx-*)`; hex only in token definition blocks.

### 2.4 Contrast (MEDIUM)
Computed from token values (not measured on a rendered page):
- Light theme `Badge` warning: text `--color-warning` #9C7A34 on a 15% tint over ivory #F4F0E8 is about 3.4:1 at `text-xs` (12px); fails WCAG AA 4.5:1 (components/ui/badge.tsx:10, globals.css:22). Success #3E6E58 and error #A04E42 on their tints are about 5:1 and pass. Fix: darken light-theme warning to about #7A5C1F, or use `text-text-primary` with a coloured dot.
- Premium #8C6E3A with white text (button premium, button.tsx:17) is about 4.4:1, borderline at 14px. Darken slightly (#7E6230).
- Disabled controls use only `opacity-50` (button.tsx:9, input.tsx:15) so label contrast drops under 3:1 in every theme; acceptable for disabled by WCAG but pair with `cursor-not-allowed` (buttons use `pointer-events-none`, so no cursor feedback).

---

## 3. Components

### 3.1 Two UI kits (HIGH)
components/ui has only Badge, Button, Card, Dialog, Input/Textarea/Label/Select. The codebase has 152 raw `<button` vs 81 `<Button`, and 21 raw `<input/select/textarea` outside components/ui. Raw buttons are mostly custom-styled (`text-accent hover:underline` in login/page.tsx:121 and account/page.tsx:125), so focus/disabled/loading/press behaviour differs per place. Landing uses a third kit (`.lx .btn`, `.lx-cta`, `.pal-cta`, `.btn-glass`) and lp has `.lp .btn`. Same action ("Sign up") renders as different pill vs 12px-radius shapes on landing vs auth.
Rule: public marketing may keep pill (`rounded-full`) CTAs but only via a `variant="pill"` on `Button` (add to buttonVariants) so loading/disabled/focus are shared. All in-app buttons must be `<Button>`; add `variant="inline"` (text link style) for the `text-accent hover:underline` raw buttons.

### 3.2 Focus states split across two mechanisms (MEDIUM)
Global `:focus-visible` ring (globals.css:122-124) and a different glow for inputs (glass.css:189 selector `input.rounded-btn.bg-surface:focus-visible`), a third in lx (`outline:2px solid var(--lx-a)`, lx.css:9). The glass.css selector is brittle: it only matches inputs that carry both `rounded-btn` and `bg-surface`; any input with a different class combination (e.g. 21 raw inputs, `rounded-lg` ones) gets the generic ring instead. Fix: put `focus-visible:` classes in the Input/Textarea component itself, and make the global rule the only fallback.

### 3.3 Input has no error / invalid state (MEDIUM)
components/ui/input.tsx:15 has no `aria-invalid` style. Login/signup show errors as a loose `<p className="text-sm text-error">` (login/page.tsx:178, signup/page.tsx:191) detached from the field. Fix: `aria-invalid:border-error aria-invalid:ring-error/30` in Input, plus `aria-describedby` linking to the error text.

### 3.4 Tabs are re-implemented per page (MEDIUM)
No shared Tabs component. Three different tab looks: `rounded-[6px] px-3 py-1.5 text-sm font-medium` (admin questions:182, admin videos:35, student videos:79), equation-editor tabs using `border-[var(--t-line)]...` (components/answer/equation-editor.tsx:131), signup role tab (signup/page.tsx `tab`), and the landing "folder tab" (glass.css:343-344, lp `.folder .tab`, translate lift on hover). Fix: one `<Tabs>` (Radix Tabs) in components/ui with `rounded-btn`, token colours; keep the landing folder tab as a landing-only decoration.

### 3.5 Native confirm/alert dialogs bypass Dialog (MEDIUM)
`window.confirm/alert` in admin/content/exemplars/page.tsx:75, admin/content/questions/page.tsx:143, admin/users/page.tsx:69, ai-assistant/page.tsx:91, personal-project/page.tsx:184, components/admin/content-manager.tsx:185,189. These ignore theme, dark mode and mobile styling. Fix: a `useConfirm()` helper built on components/ui/dialog.tsx.

### 3.6 No toast system (LOW)
No Toaster. Feedback is inline per page: `setMsg({ ok:false, text })` (admin questions:145), `setError` (many), `window.alert` (content-manager.tsx:189). Pattern varies (inline red text, inline banner, native alert). Rule: success/failure of a mutation that does not reload the form uses one toast (Sonner or a 30-line custom, themed with `--color-*`, `aria-live=polite`); field validation stays inline.

### 3.7 Card and table duplication (LOW)
`Card` exists (card.tsx:8) but `rounded-card border border-border ...` is hand-written on many pages (e.g. practice-test/[id]/page.tsx:203, practice-test/page.tsx:135 dashed card). Tables are raw `<table><th className="px-4 py-3">` in admin/users:126, institution/students:27, institution/teachers:30, institutions:43 with no shared `Table`. Add `components/ui/table.tsx` with header/row/empty styles.

### 3.8 Button loading and press states (LOW)
Good: Button `loading` prop shows a spinner and disables (button.tsx:48-49); but it keeps the text label, so width jumps slightly and screen readers get no `aria-busy`. Add `aria-busy={loading}`. Asymmetry: when `asChild` is used `loading` and `disabled` are ignored (button.tsx:33-39), so `<Button asChild loading>` silently does nothing.

---

## 4. Motion

### 4.1 No single motion token set (MEDIUM)
Durations in CSS (count of declarations): 0.2s x22, 0.4s x16, 0.3s x16, 0.6s x14, 0.7s x12, 0.5s x11, 0.9s x10, 0.45s x8, 280ms x7, 0.8s x7, 0.35s x6, 0.25s x6, 0.18s x5, 0.16s x5, 1.2s x4, plus 160/260/240/220ms, 0.38, 0.24, 0.15, 0.1s. About 25 distinct durations. Mixed units (s and ms). Tailwind classes add `duration-500` x5, `duration-300` x4, `duration-200`; tailwind.config.ts keyframe durations 0.4s/32s/14s/22s/6s.
Easings: 7 token definitions for the same few curves: `--ease-out cubic-bezier(.23,1,.32,1)` (globals.css:533), `--lx-out` (same curve, lx.css:3), `--lg-ease (.22,.9,.24,1)` (glass.css:22), `--lg-spring (.34,1.4,.5,1)` (glass.css:23), lp `--ease (.2,.7,.1,1)` (lp.css:19), `--ease-in-out (.77,0,.175,1)` = `--lx-io`, `--ease-sheet` = `--lx-sheet`. Plus raw `cubic-bezier(.34,1.56,.64,1)` x8, `(0.23,1,0.32,1)` x32 inline, and 8 other one-off curves; keyword `ease-out` x33, `ease-in-out` x19, `ease` x12, `linear` x6. JS timings are hard-coded similarly (first-run.tsx:181 620ms, hoop-upload.tsx:78 880ms, theme-picker.tsx:86 1000ms, portal-shell.tsx:167 140ms, pip-helper.tsx 1100-2200ms).
Proposed token set (put in globals.css `:root`, alias the existing names so nothing breaks, then migrate):
```
--dur-instant: 100ms;  /* press feedback, colour change */
--dur-fast:    160ms;  /* hover, small toggles, tooltips */
--dur-base:    240ms;  /* menus, popovers, dropdown, tab switch */
--dur-slow:    400ms;  /* dialogs, sheets, rail, page-in */
--dur-hero:    700ms;  /* landing reveals, theme change */
--ease-out:    cubic-bezier(.23,1,.32,1);   /* enter, default */
--ease-in-out: cubic-bezier(.77,0,.175,1);  /* on-screen movement */
--ease-sheet:  cubic-bezier(.32,.72,0,1);   /* sheets, rail */
--ease-spring: cubic-bezier(.34,1.4,.5,1);  /* playful pops only */
```
Rules: UI response under 300ms; nothing but landing and first-run above 400ms; `linear` only for loops/marquee; no raw `ease`. Alias `--lx-out`, `--lg-ease` (change to `--ease-out`), `--lp ease`; add `duration-fast/base/slow` and `ease-out-app` to Tailwind `transitionDuration`/`transitionTimingFunction`. Export the same numbers from lib/motion.ts for JS timers.

### 4.2 Layout properties animated (MEDIUM)
- glass.css:234 `transition: width 0.45s` on the rail glass layer (already mitigated for contents by clip-path at :243, good, but the width itself triggers layout and paint of the backdrop-filter layer every frame). Use `transform: scaleX` or animate only `clip-path`.
- glass.css:333 `transition: transform ... width 0.45s` on another element.
- components/marketing/lp/lp.css:144 `.card .ans{max-height:0;... transition:max-height .4s}` and lx.css:90 `.il .d{max-height 280ms}` accordions animate `max-height` (layout each frame). Use `grid-template-rows: 0fr -> 1fr` transition.
- Progress bars animate `width` via `transition-all` (diagnostic/page.tsx:60, personal-project:368 and :403, question-bank:1023 `transition-all duration-500`, practice-test/[id]:351). Use `transform: scaleX()` with `origin-left`, and `transition-transform`. `transition-all` is used 4 times; rule: never `transition-all`.
- lp.css:49-50 folder stack positions with `top: calc(...)` (layout-driven; static unless transitioned, confirm in lp.css which props transition).

### 4.3 prefers-reduced-motion coverage (LOW)
Good: global kill-switch (globals.css:517-526) sets durations to 0.001ms for everything, plus component-specific blocks (globals.css:278, 469, 569; lx.css:194, 221; lp.css:194; atlas-fx.css:44,103,176,219,255; glass.css:366,403,451) and JS checks in 14 files. Gaps:
- The global rule only shortens CSS; infinite loops declared in Tailwind (`animate-marquee 32s linear infinite`, `glow-drift`, `gradient-shift`, tailwind.config.ts:78-82) get `animation-iteration-count:1` (fine), but WebGL/canvas and JS loops depend on each file's own check. lib/streak-gl.ts and components/shared/streak-bg.tsx:32 check it; components/shared/glass-fx.tsx:19 checks it; lib/perf-mode.ts is a separate "performance mode" toggle that is not linked to the OS preference (a user with reduced motion and performance mode off still gets tilt via lib/tilt.ts:8 only because it checks itself). Rule: one `useReducedMotion()` hook / `lib/motion.ts: prefersReduced()` also true when perf mode is Lite; use it everywhere instead of 14 inline `matchMedia` calls.
- Tailwind-animate classes in Dialog (`animate-in fade-in-0 zoom-in-95`, dialog.tsx:17,21) are covered only by the global 0.001ms rule; fine.
- `scroll-behavior:smooth` in `.lx` (lx.css:5) and `.lp` (lp.css:21) is reset in the global rule with `auto !important`, good.
- components/shared/theme-picker.tsx:77 handles reduce; the View Transition fallback is covered by theme-picker.css:33.

---

## 5. Copy and microcopy

### 5.1 Auth verbs are inconsistent (MEDIUM)
- Login page: title "Welcome back", description "Log in to your Atlas account." (login/page.tsx:145-146), button "Log in" (:180), link "Sign up free" (:186). Error text mixes: "Invalid email or password." (:70) and "Couldn't sign you in (${err})" (:70, uses "sign in" and leaks the raw error code to the user).
- Device-limit text uses both: "...sign in on this device" (login:77), "Sign out of one first." (:91), "Sign out of one below to log in here" (:112), "Sign out" button (:121).
- Signup page: "Create account" button (signup:193), link "Log in" (:202), failure "Sign up failed." (signup:55). Noun mismatch: page says "Sign up", button says "Create account".
- Landing CTAs on the same page: "Begin free week", "Begin your free week", "Get started", "Sign up", "Save my plan", "Log in" (lx/landing-html.ts); header: "Begin free week" + "Log in" (site-header.tsx:92-99); pricing-preview.tsx:15 "Get started", :23,:31 "Begin free week"; confetti-cta.tsx:9 "Start free"; not-found "Log in" (:17); portal "Sign out" (portal-shell.tsx:358).
Rule: "Log in" / "Log out" everywhere (verb forms; "login" only as a noun/adjective: "login code"). "Sign out" must become "Log out" (portal-shell.tsx:358, login/page.tsx:91,112,121, users/page.tsx:69 "Sign this account out" -> "Log this account out"). Account creation: "Sign up" on nav and links, "Create account" on the final form submit, never both in the same view; remove "Sign up failed" -> "Couldn't create your account." One primary CTA phrase on the marketing site: "Start your free week"; replace "Begin free week", "Begin your free week", "Get started", "Start free".

### 5.2 Error message style (MEDIUM)
Three registers with no rule: "Could not delete." (admin questions:145, content-manager:189), "Could not join." (classroom:49), "Could not submit request." (consultancy:73), "Could not save." (profile:60), "Could not load your diagnostics." (diagnostic:91) vs "Couldn't send the code. Try again shortly." (forgot-password:31), "Couldn't resend..." (login:101,104; signup:79), "Couldn't load" / "Couldn't load institution" (institution pages), and "Something went wrong." x6 (exemplars:68, diagnostic:108, personal-project:106, practice-test:63 and [id]:121, question-bank:441) which gives no cause or next step. Rule: contractions ("Couldn't"), state what failed and what to do next: "Couldn't save your profile. Try again." Banned: bare "Something went wrong", "Could not". Fall back to a generic only when the server gave no message, and then use "Couldn't do that. Check your connection and try again." Never show raw error codes (login:70).

### 5.3 Empty-state style (LOW)
Mostly "No X yet" with a description (good) but inconsistent forms: "Nothing planned." (student/dashboard:117), "Nothing assigned yet." (classroom/[id]:96), "Nothing yet." (institution/reports:65), "No idea yet" (personal-project:363), "Nothing to diagnose yet" (diagnostic:182), "Nothing due right now" (flashcards:86); some use `EmptyState` (components/shared/empty-state.tsx), others a bare `<p className="text-sm text-text-muted">` (analytics:78, questions:269, institution/dashboard:55, reports:37). `EmptyState title="Couldn't load" description={error}` repeated 6 times in institution pages renders raw server error as description. Rule: EmptyState component for any list-level empty/error state; title "No <things> yet", one-line description telling the user how to get one; error variant "Couldn't load <thing>" + "Refresh the page" + retry button.

### 5.4 Tone and small issues (LOW)
- Tone shifts: playful ("This page is off the map", not-found:12) vs terse admin ("Remove this exemplar?"). Acceptable for brand, but admin/teacher portals should stay neutral. Rule: student and public = warm and short; admin/teacher/institution = neutral and literal.
- Signup microcopy: "(we email a code every time you log in)" (signup:175) and "login map" (signup:91 comment only) are fine, but signup:89 mixes "finish on the log..." unfinished-feel comments only. User-facing: "We'll email a 4-digit code..." vs "Turn on 2-step login" vs elsewhere "2FA"/"two-factor"? Standardise on "2-step login" everywhere user-facing (check account page labels and admin).
- "Delete account" (account/page.tsx:128-129) vs terms "close" / admin "Remove"; standardise on "Delete account".
- Mixed "Join classrooms"/"Join code" fine. No spelling typos found in a scan for common misspellings; I did not proof-read all copy.

---

## Priority fix order
1. Replace emerald/amber/rose/sky utilities with token-based status classes (2.1, HIGH).
2. Consolidate Button/Tabs/Table/confirm into components/ui and use them (3.1, 3.4, 3.5, HIGH/MEDIUM).
3. Add motion tokens and migrate; remove layout-property transitions (4.1, 4.2).
4. Radius and H1 scale (1.2, 1.4).
5. Copy sweep: Log in / Log out / Sign up / Create account, error template (5.1, 5.2).
6. Contrast fix for light-theme warning and premium (2.4).

## Not verified
Rendered visual differences between themes, actual contrast on screen, whether lp.css rules beyond the footer are still reachable on public pages, and how `dark` class relates to `data-theme` (see 2.1; confirm in app/layout.tsx / lib/themes.ts).
