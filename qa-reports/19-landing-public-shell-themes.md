# QA 19: Landing, public pages, portal shell, themes, streak WebGL, first-run and mode prompt

Method: code review of the files named in the brief, plus a script that parsed app/themes.css and computed WCAG contrast. Live pages: the web_fetch tool only returned "already fetched" notices for /, /pricing, /trial, /login, /signup, /forgot-password and /about (no body), the 404 URL returned an empty body, and the sandbox has no outbound network (curl failed). So nothing on the live HTML could be verified; every public-page statement below comes from source. Nothing was edited except this file.

Counts: 0 CRITICAL, 1 HIGH, 6 MEDIUM, 14 LOW (some LOW items are marked unverified).

---

## 1. Landing page (components/marketing/lx/*, app/(public)/page.tsx)

Checked and fine: markup is server-rendered and readable without JS; all internal hrefs in the landing HTML are /about, /login, /pricing, /privacy, /terms, /signup (no dead routes); the click interceptor in landing-behavior.tsx only handles `a[href^='/']`, so hash links are untouched; cleanup in start.ts removes every listener, observer, rAF and the probe node; the orb loop pauses when off-screen or the tab is hidden; reduced motion is honoured for the counter, footer word, orb spin and reveals.

### L1 (LOW) Tilt cards ignore performance mode
- components/marketing/lx/start.ts (last block) calls `attachTilt(root, ".stage, .stat, .sub, .out, .tier")`. lib/tilt.ts only checks hover/pointer and reduced-motion, never `data-perf`. The perf rule meant to kill tilt, app/atlas-fx.css:276, targets `[data-tilt]`, but tilt.ts marks active elements with `data-tilting` and writes an inline `transform`. `[data-tilt]` does not match `data-tilting`, so the rule does nothing for these cards. Together with atlas-fx.css:273 (`transition: none !important`) the tilt in perf mode is also un-eased and snaps.
- Reproduce: choose Performance mode, open / on desktop, hover a pricing tier; it still tilts.
- Fix: in attachTilt return a no-op when `document.documentElement.dataset.perf === "on"`, and change the CSS selector to `[data-tilting]` (or both).

### L2 (LOW) Orb quiz dialog does not return focus
- start.ts `openQ`/`closeQ`: the quiz is `role="dialog"` and moves focus to the first option, but closing (Escape, outside click, auto-close after 2.4 s) never returns focus to `#orb`, so keyboard users lose their place.
- Fix: call `cv.focus({preventScroll:true})` in `closeQ` when focus was inside `qEl`.

### L3 (LOW, not browser-verified) Tool tabs are an incomplete tabs pattern
- In landing-html.ts the `#tabs` buttons have `role="tab"` but no `aria-controls`, and I found no `role="tabpanel"` on the panes. start.ts handles only ArrowUp/ArrowDown (no Left/Right, Home, End) although the tablist is horizontal on narrow screens.
- Fix: add `aria-controls`, `role=tabpanel`, `aria-labelledby`; handle Home/End and Left/Right.

### L4 (LOW) Orb canvas does not follow its container size
- start.ts: `size()` runs once and on `window.resize` only. If fonts or layout shift the `.orbwrap` size after load (fonts come from a Google Fonts `<link>`), the backing store keeps the old size until a window resize. Use a ResizeObserver on `cv`.

Pip cinematic intro: see F6 and F7 in section 6.

---

## 2. Public pages (about, pricing, trial, terms, privacy, login, signup, forgot-password)

### P1 (LOW) Login, signup and forgot-password have no page metadata
- app/(public)/login/page.tsx, signup/page.tsx and forgot-password/page.tsx contain no `metadata` export (grep). They are client components, so they cannot export one. They inherit the default title "Atlas - MYP Revision Platform" and are indexable. about/pricing/trial/terms/privacy do have titles ("About", "Pricing", "Free Trial", "Terms of Service", "Privacy Policy").
- Fix: add a small server `layout.tsx` in each of the three folders exporting `metadata` (title "Log in", "Sign up", "Reset password") and `robots: { index: false }` for login and forgot-password.

### P2 (LOW) No social or canonical metadata
- app/layout.tsx:23-27 sets only title and description. No `metadataBase`, `openGraph`, `twitter` or `alternates.canonical`, so shared links get no preview card. I did not check for app/sitemap.ts or robots.ts.

### P3 (LOW, unverified) Footer and /trial discoverability
- grep for `href=` in components/marketing/site-footer.tsx returned nothing, and site-header.tsx exposes only About and Pricing (LINKS) plus Login and Sign up. I could not confirm where /trial is linked from. If the footer really has no links, Terms and Privacy are reachable only from the landing HTML. Please check in a browser.

### P4 (informational) 404 page
- app/not-found.tsx is fine (force-light, Back home and Log in buttons, 404 text). I could not confirm the HTTP status because the fetch returned an empty body.

### P5 (LOW) Theme colour meta ignores light palettes
- app/layout.tsx:35-38 sets `themeColor` to #0E1713 for both colour schemes, so on phones the browser chrome stays dark green on the light palettes (haze, rose, rosegold, sapphire, bordeaux). Fix: have the theme picker update `<meta name="theme-color">` to the palette background when it changes.

---

## 3. Portal shell (components/layout/portal-shell.tsx and the four layouts)

The four layouts (student, teacher, admin, institution) are thin: they pass `GROUPS` and a title. `home = groups[0].items[0].href` is valid for all four. The rail's open state living in a ref plus a data attribute is sound; the touch first-tap-opens logic is coherent; the account menu click-catcher works because the glass is a separate layer.

### S1 (MEDIUM) Search shortcuts still work underneath modal overlays
- portal-shell.tsx:117-125: the global keydown handler opens the search dialog on Ctrl/Cmd+K and on "/" whenever the target is not an input. During the mode prompt (z-index 2147483000, atlas-fx.css:258) or the first-run chooser/map (z-index 400, atlas-fx.css:47), pressing "/" or Ctrl+K opens the Radix search dialog behind the scrim and steals focus, so keystrokes go into an invisible input. The "/" shortcut also fires with Ctrl/Alt/Meta held and while any other dialog is open.
- Reproduce: log in as a student, wait for the mode prompt, press "/" and type.
- Fix: return early when another `[aria-modal="true"]` element exists, and when `e.ctrlKey||e.altKey||e.metaKey` for "/".

### S2 (LOW) Account menu is not an accessible menu
- portal-shell.tsx account button (about lines 320-360): no `aria-haspopup`, no `role="menu"`/`menuitem`, focus is not moved into the menu on open nor returned to the button on Escape or close, and Tab can walk behind the full-screen click-catcher. "Account & security" is a plain `<a href="/account">` (line 348), a full page load instead of `next/link`.
- Fix: use Radix DropdownMenu or add roles and focus management; use `<Link>`.

### S3 (LOW) Search results list is not a valid listbox
- portal-shell.tsx:400: `role="listbox"` > `li role="option"` > `button`. Options must not contain interactive children, and the input has no `role="combobox"`, `aria-controls`, `aria-expanded` or `aria-activedescendant`, so screen readers never announce the highlighted result. With an empty `rows`, ArrowDown sets `sel` to -1 (line 386; harmless).
- Fix: standard combobox pattern or `cmdk`.

### S4 (LOW) Search hints exist only for the student portal
- The teacher, admin and institution layouts define no `hint` words, so search there matches only labels and group names (for example "grades" will not find "Mock results").

### S5 (LOW) Dark/light toggle is hidden for everyone by default
- app/themes.css:1120 hides every `[data-mode-toggle]` whenever any `data-palette` is set, and app/layout.tsx's inline script assigns `forest-night` to every visitor with no saved palette who has not chosen Classic. The "Dark mode" item in the account menu (portal-shell.tsx, about line 337) is therefore dead for almost all users, and the OS light/dark preference is ignored on first visit. Fine if intended; otherwise remove the menu item or make Classic discoverable as the way back.

NotificationsBell, PaywallModal and any mobile behaviour beyond the rail were not reviewed in depth (budget).

---

## 4. Theme system (app/themes.css, theme picker, FOUC)

### T1 (verified OK) Variable completeness
Scripted check: all 15 palettes define the identical 24 variables in the first block (colour tokens, glass tokens, ambient colours) and the identical 16 `--lx-*` variables. No palette is missing a variable. "classic" intentionally has no block and falls back to globals.css.

### T2 (verified OK) FOUC
The inline script in app/layout.tsx `<head>` sets `data-palette`, the `dark` class, `color-scheme` and `localStorage.theme` before first paint, inside try/catch, using `PALETTE_MODES`. Palette users get no flash. Classic users depend on next-themes with `suppressHydrationWarning`.

### T3 (MEDIUM) Contrast failures (WCAG AA 4.5:1 for text)
Computed from the real values in themes.css. All `text-primary`, `text-body` and `text-muted` pairs on bg, surface and surface-alt pass in all 15 palettes. Failures:

- crimson: landing button text `--lx-on` on `--lx-a` = 3.65.
- electric-purple: `--lx-on` on `--lx-a` = 4.30; portal accent on surface = 4.44.
- electric-blue: `--lx-on` on `--lx-a` = 4.50 (borderline); portal accent on surface = 4.12.
- bordeaux: warning on bg = 3.38.
- haze: warning 3.59, premium 3.80, accent on bg 4.23, landing `--lx-a` on `--lx-bg` 4.17.
- rose: warning 3.61, premium 3.83, accent on bg 4.33 (landing 4.33).
- rosegold: warning 3.67, premium 4.37, accent on bg 4.46 (landing 4.46).
- sapphire: warning 3.66, premium 3.85.
- Light palettes (haze, rose, rosegold, sapphire, bordeaux): `--lx-a2` on `--lx-bg` is 2.02 to 3.31.

Impact: the crimson landing CTA is the most visible failure. Warning and premium colours are used for badges and text, so they fail on the light palettes. `--lx-a2` is mostly strokes and glows (decorative); if any landing text uses it, it fails.
Fix: darken `--lx-a` for crimson and electric-purple or set `--lx-on` to near-black where the ratio is below 4.5; darken warning and premium by about 15% on the five light palettes. These values are generated by scripts/gen-themes.py from landing-redesign/index.html, so change the table there and regenerate.

---

## 5. Streak WebGL (lib/streak-gl.ts, components/shared/streak-bg.tsx)

Good: static geometry is built once, the GPU only scrolls and ripples it; DPR is capped at 1.25 (1 on phones); frame rate capped at about 30 fps (25 on phones); `document.hidden` early-return; destroy clears rAF, timers, listeners and calls `WEBGL_lose_context`; a null context hides the canvas; reduced motion draws still frames.

### G1 (MEDIUM) No WebGL context-loss handling
- streak-gl.ts:80 creates the context but never registers `webglcontextlost` / `webglcontextrestored`. On mobile browsers, GPU resets, backgrounded tabs and memory pressure lose the context; afterwards every `drawElements` is a silent no-op and the beam stays blank until reload.
- Shaders are compiled without checking `getShaderParameter` or `getProgramParameter` (streak-gl.ts:46), so a driver that rejects a shader fails silently.
- `destroy()` (line 245) deliberately calls `loseContext()`. If the same `<canvas>` element is reused (React Strict Mode double-invoking effects in `next dev`, which is on by default), the second `getContext("webgl")` returns the already-lost context and the beam is blank in dev. Production mounts a fresh canvas per route, so it is not affected.
- Fix: add `webglcontextlost` (call `preventDefault()`, stop the loop) and `webglcontextrestored` (recompile programs, rebuild buffers, restart). Check compile and link status and hide the canvas on failure.

### G2 (MEDIUM) Performance mode does not stop the beam on the landing page
- streak-bg.tsx:37-39: `StreakLayer` renders `StreakCanvas toggleable={false}`, which forces `setEnabled(true)` and ignores the `atlas:streak` event. perf-mode.ts `setPerf(true)` only calls `setStreak(false)`, and atlas-fx.css:274 merely sets `display:none` on `.streak-base`. The WebGL loop keeps running at 30 fps into a hidden canvas, on exactly the low-end devices where someone chose Performance mode. `StreakLayer` is used only on /.
- Reproduce: set `localStorage["atlas-perf"]="on"`, open /, and observe continued rAF and GPU activity (not measured here).
- Fix: in `StreakCanvas` also read `perfOn()` and listen to `atlas:perf`; when on, call `handle.setEnabled(false)` regardless of `toggleable`.

### G3 (MEDIUM) Full geometry rebuild on every resize event
- streak-gl.ts:227 and :235: every `resize` event (debounced 160 ms) runs `build()`, which regenerates 100 strands x M samples x 2 vertices x 11 floats on the CPU (hundreds of thousands of floats plus an index array) and re-uploads it. On phones the resize event fires when the URL bar collapses or expands, which changes only height. `build()` also sets `canvas.width`, which clears the canvas until `draw` runs.
- The 1.2 s poll (line 229) reads `document.documentElement.scrollHeight` every tick, forcing layout on every page for the life of the beam.
- Fix: in `rebuild` skip when `innerWidth === W` and the height change is under about 120 px; replace the poll with a ResizeObserver on `document.body`.

### G4 (LOW) Disabled beam still redraws; early return leaves canvas unsized
- streak-gl.ts:227: `rebuild()` calls `draw()` without checking `on`, so with the toggle off the beam is still repainted (invisible because of `opacity:0`) each time page height changes. Guard with `if (on)`.
- streak-gl.ts:163: when more than 65000 vertices are needed and `OES_element_index_uint` is missing, `build` returns before sizing the canvas (the sizing lines come after), leaving the default 300x150 backing store stretched to the viewport. Hide the canvas instead, or cap strand count under 65k vertices.

### G5 (LOW) `setPerf(false)` overwrites the streak preference
- perf-mode.ts `setPerf(on)` calls `setStreak(!on)`. Choosing Full experience turns the beam back on even if the user had switched it off with the header toggle. Remember the previous streak state, or only change it when entering perf mode.

---

## 6. First-run map and mode prompt (first-run.tsx, mode-prompt.tsx, perf-mode.ts)

### F1 (HIGH against the stated requirement) Mode pop-up never appears for teachers, admins or school admins
- mode-prompt.tsx:28: `if (PORTALS.some(p => path.startsWith(p))) { localStorage.removeItem(ASK_KEY); return; }` with `PORTALS = ["/teacher","/admin","/institution"]`. Login (`proceed()` at login/page.tsx:41) and signup (signup/page.tsx:90) call `askModeNextTime()` for every role, but the prompt opens only on `/student*` paths (line 29). For the other three roles the flag is deleted the moment their portal loads, so "asked every time someone logs in or signs up" is true for students only. They can still change mode from /account.
- Reproduce: log in as a teacher; no prompt appears and `atlas-ask-mode` is removed from localStorage.
- Fix: if it should apply to all roles, remove the PORTALS early-return and replace the `/student` check with "not /onboarding, not /change-password, not a public path". If students-only is intended, say so in the header comment and brief.

### F2 (MEDIUM) No focus trap, scroll lock or inert background on the three full-screen overlays
- mode-prompt.tsx:48 (`role="dialog" aria-modal="true"`), first-run.tsx:61 (theme chooser) and :435 (map): none implements a focus trap or makes the page inert. The mode prompt focuses its first button once (line 38), but Tab then leaves the dialog into the page behind it. The mode prompt takes no `lockScroll()`, so the page behind can scroll. The first-run chooser never moves focus into the dialog. Escape does nothing on the mode prompt (fine by design only if focus is trapped). Combined with S1, keyboard users can open search under the scrim.
- Fix: render the mode prompt with Radix `Dialog` (modal, trapped, scroll-locked), and set `inert` on the app root for the first-run overlays, or add a Tab-wrap handler.

### F3 (MEDIUM) Overlay ordering is polling-based, and Pip runs underneath
- mode-prompt.tsx:30 polls every 500 ms for `localStorage["atlas-first-run"]==="1"` or a `.fr-title`/`[data-first-run]` node. Nothing in first-run.tsx renders `data-first-run`, and `.fr-title` exists only in the map stage, not the theme chooser (`.fr-theme`). It works only because the flag stays "1" until the map finishes (`clearFlag` in `onDone`). If localStorage throws, `busy` is false and the prompt can appear on top of the first-run chooser.
- PipTour reacts to `/student` with its "finale" step and confetti (pip-tour.tsx:407-410) at the same moment FirstRun starts, so Pip timers advance beneath the overlays.
- pip-tour.tsx:387 calls `resetScrollLock(true)` on every pathname change, zeroing the lock count FirstRun holds; a redirect during the map would unlock scroll under the overlay. Not reproduced; it follows from the code.
- Fix: use one shared "blocking overlay" signal (for example a `data-blocking` attribute on `<html>` or a tiny store) instead of localStorage polling, and make PipTour wait on it.

### F4 (LOW) Stale flags on shared computers
- `atlas-first-run` and `atlas-ask-mode` are plain localStorage values never cleared on sign-out and not tied to a user. If a new student closes the tab during the map, the next person to log in on that browser (any account) gets the new-account chooser and map. Store the user id in the value and ignore on mismatch, and clear both keys in `signOut`.

### F5 (LOW) Prompt wording versus persistence
- mode-prompt.tsx:51 says "Pick a mode for this session", but `setPerf` stores `atlas-perf` permanently. Change the wording to "for now".

### F6 (LOW) Pip intro hides a focusable button from assistive tech
- components/shared/pip-tour.tsx:260-293: the wrapper has `role="presentation" aria-hidden` yet contains the "Skip intro" `<button>`. A focusable element inside `aria-hidden` is an ARIA violation. Escape works (line 246), so keyboard users still have an exit. Fix: hide only the artwork and give the wrapper `role="dialog" aria-label="Intro"`.

### F7 (LOW) First-visit cover fail-safe leaves scroll locked
- app/globals.css:291-296: `html.pip-cine { overflow:hidden }` plus a `::before` cover that fades after 9 s if scripts never load. The fade works, but `overflow:hidden` on `html` stays, so if JS fails the content becomes visible but cannot scroll. Remove the `overflow:hidden` (the cover is fixed anyway) or apply it only after hydration.

### F8 (informational) Does the pop-up appear at every student login and sign-up?
Yes for students on password login and on OTP signup: `askModeNextTime()` runs before `router.push`, `/onboarding` is skipped by the `/student` check, and the prompt opens after `/student/*` loads once the first-run flag clears. Caveats: signup fallbacks that redirect to `/login?verified=1` or `/login?error=device_limit` skip it at signup (login then sets it); a student whose first stop is `/change-password` or `/account` sees it only on the first `/student` visit; other roles never see it (F1). Google login does not exist yet, so it was not assessed.

---

## Top three
1. F1: the mode pop-up only ever shows for students.
2. G1 and G2: no WebGL context-loss recovery, and Performance mode does not stop the landing-page beam.
3. F2 and S1: overlays lack a focus trap and scroll lock, and "/" or Ctrl+K opens search beneath them.
