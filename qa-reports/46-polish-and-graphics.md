# 46 - Polish and heavy graphics vs user-friendliness

Scope: read-only code review of C:\Users\affan\Downloads\Atlas. Nothing was run against the live site. There is no production build in `.next` (only a 64 KB cache), so bundle numbers are inferred from code and package.json. All GPU/CPU cost figures are ESTIMATES from reading the code, not measurements. Where I could not verify something it is marked "unverified".

Counts: Part A 16 findings (2 MEDIUM-HIGH, 7 MEDIUM, 7 LOW). Part B 13 findings (3 HIGH, 7 MEDIUM, 3 LOW/summary).

---------------------------------------------------------------------------------
# PART A - Rough polishes

### A1. MEDIUM-HIGH - "/" shortcut hijacks typing inside the equation editor and calculator
components/layout/portal-shell.tsx:116-127. The `typing` test only checks `INPUT / TEXTAREA / SELECT / isContentEditable`. The answer box uses MathLive (`mf.value` in components/answer/calculator-panel.tsx:101, and equation-editor.tsx). A `<math-field>` is a custom element with shadow DOM, so `e.target.tagName` is `MATH-FIELD` and `isContentEditable` is false. Pressing "/" (the fraction key) calls `preventDefault()` and opens the jump palette instead of typing a fraction. Not verified in a browser.
Fix: use `e.composedPath()[0]` and also treat `el.closest('math-field, [role="textbox"], [contenteditable]')` as typing. Skip when `e.defaultPrevented`.

### A2. MEDIUM-HIGH - No toast or transient feedback system; no optimistic updates
`@radix-ui/react-toast` is in package.json but components/ui has only badge, button, card, dialog, input. grep for `toast(`/`useToast`/`Toaster` in app and components: 0 hits. grep for `router.refresh`/`useOptimistic`: 0 hits. Feedback is ad-hoc inline text, e.g. app/account/page.tsx:86 (`role="status"` note that never auto-dismisses), hoop-upload.tsx:307, personal-project/page.tsx:395. Saves, device removals, and flashcard reviews give little confirmation, and there is no rollback pattern on failure.
Fix: add one small toast component (Radix package already installed), mount once in components/shared/providers.tsx, call it from save/delete/copy handlers. For list actions (flashcard review, device remove, mark-read) update state first, revert and toast on failure.

### A3. MEDIUM - Route changes show a full-page Pip spinner; only one loading.tsx exists
`find app -name loading.tsx` finds only app/loading.tsx, which renders `LoadingSpinner` (components/shared/loading.tsx:12, mascot plus "Loading..."). `Skeleton` exists (loading.tsx:18) but no segment uses it as a route fallback. A slow server page blanks to a centred owl, then the real page pops in at a different height (CLS, and it feels slower than a skeleton).
Fix: add `loading.tsx` to app/(student)/student, (teacher), (admin) with 3-4 `Skeleton` blocks matching the page header and card grid.

### A4. MEDIUM - Focus and screen-reader context are lost after client navigation
portal-shell.tsx:368-369: `<main id="main">` has no `tabIndex={-1}` and nothing moves focus on route change. `PageTransition` (page-transition.tsx:23) re-mounts the subtree on every pathname change, so a keyboard user who activated a sidebar link stays on the sidebar and screen readers announce nothing. The skip link (portal-shell.tsx ~202) targets `#main`, which cannot receive focus.
Fix: `<main id="main" tabIndex={-1} className="... outline-none">`; an effect on `pathname` that calls `mainRef.current?.focus({ preventScroll: true })` (skip first mount); a visually hidden `aria-live="polite"` region announcing `document.title`.

### A5. MEDIUM - Almost every tab has the same title
Only 6 files export `metadata`/`generateMetadata`. The title template in app/layout.tsx:25 (`%s · Atlas`) is unused by about 30 pages (all admin, institution, login, signup, forgot-password, student ai-assistant and classroom pages, and more). Five open tabs all read "Atlas - MYP Revision Platform"; history and bookmarks are indistinguishable.
Fix: add a `layout.tsx` per route segment with `export const metadata = { title: "Question bank" }`, or a small `useDocumentTitle()` hook for client pages. Update the title when the OTP step changes on login and signup.

### A6. MEDIUM - Smooth scroll applied to route changes and programmatic scrolls
app/globals.css:89 `html { scroll-behavior: smooth }`. In Next 14.2 this is not disabled during navigation, so after a link click the new page likely scrolls up visibly, and `window.scrollTo({top:0})` in personal-project/page.tsx:287 and :297 animates. Browser back may also animate instead of restoring instantly (unverified in a browser). `overscroll-behavior-y: none` (globals.css:92) also removes pull-to-refresh and iOS bounce on every page.
Fix: remove the global smooth behaviour; use it only for in-page anchors. Pass `behavior:"instant"` in scrollTo. Limit `overscroll-behavior-y:none` to the shell scroller if the intent was to stop scroll chaining.

### A7. MEDIUM - Page entrance hides content for up to ~400 ms on every navigation and first paint
globals.css:553-558: every grandchild of `.page-enter` animates from `opacity:0` with delays up to 110 ms plus 280 ms. SSR HTML stays invisible until the animation runs, which pushes LCP back by roughly 0.1 to 0.4 s, and every navigation repeats it. The older 600 ms set at globals.css:476-481 and its media block at :484 are still in the file (same specificity; the later block wins for children 1-5), so it is dead or conflicting code.
Fix: delete lines 476-490; do not start at opacity 0 on first load (skip the animation until after the first client navigation); cap the stagger at 2 children.

### A8. MEDIUM - Global button transition rule overrides component-level transitions
globals.css:543-546 sets transition properties on `button:not(:disabled)` (specificity 0,1,1) which beats Tailwind utilities like `transition-all duration-300` (0,1,0), so those buttons silently get 160 ms. The press `scale(.97)` at :548 applies to every `<button>`, including big card-like buttons and icon buttons inside `.lg` glass (forcing the blurred layer to re-raster on press).
Fix: wrap in `:where(...)` to drop specificity to 0; opt large surfaces out with `.no-press` (exists at :549).

### A9. MEDIUM - Mode prompt: no focus trap, no Escape, default focus on the heavy option, asked on every login
components/shared/mode-prompt.tsx:48-66: `role="dialog" aria-modal="true"` but no focus trap, so Tab walks into the page behind; Escape does nothing; line 38 focuses "Full experience" first, so a low-end user pressing Enter gets the heaviest mode. It is asked on every login and sign-up (login/page.tsx:41, signup/page.tsx:90 call `askModeNextTime()`), which will annoy daily users. A 500 ms `setInterval` (line 29) polls until first-run finishes.
Fix: reuse components/ui/dialog.tsx (Radix) for trap and Escape; focus the recommended option (see B11); ask only when there is no stored choice; replace the poll with an event fired by first-run.tsx on finish.

### A10. LOW - Mode cards: sticky hover and no press feedback
atlas-fx.css:266 `.mode-opt:hover{transform:translateY(-2px)}` is not inside `@media (hover:hover) and (pointer:fine)` (every other hover in the file is), so on iPad and phones the card stays lifted after a tap. No `:active` feedback like `.fx-btn:active` (line 40).
Fix: wrap the hover in the media query; add `.mode-opt:active{transform:scale(.98)}`.

### A11. LOW - Dates and times: fixed 24 h format, possible server-timezone bug, no number formatting
About 25 `date-fns format(...)` calls with fixed patterns, e.g. student/classroom/[classroomId]/page.tsx:108 and :150 (due times), mock-exams/page.tsx:128, dashboard/page.tsx:55 and :65 (`format(new Date(), "EEEE d MMMM")`). If these render on the server (Vercel is UTC; not verified per file), a student in Dubai or Singapore sees due times and "today" in UTC, and the weekday can be wrong near midnight. No `Intl.NumberFormat`/`toLocaleString` anywhere, so marks, prices and counts are unformatted; `tabular-nums` is used in only 2 files.
Fix: a small client `<LocalTime iso=... />` using `Intl.DateTimeFormat(undefined, {dateStyle:"medium", timeStyle:"short"})` with `suppressHydrationWarning`; a `fmtNum()` helper; `tabular-nums` on score columns.

### A12. LOW - Toggle flicker; perf mode overwrites the beam preference
streak-bg.tsx:58-60 `useState(true)` then reads storage in an effect, so a user with the beam off sees `aria-pressed=true` for a frame. lib/perf-mode.ts:16 `setStreak(!on)` overwrites the user's own streak setting: leaving performance mode force-enables the beam even if they had turned it off; and while perf is on, clicking StreakToggle sets `atlas-streak=on` and restarts a GL loop under a `display:none` canvas.
Fix: initialise from `data-streak` set by the head script; store the previous value (`atlas-streak-before-perf`) and restore it; hide or disable StreakToggle when `data-perf=on`.

### A13. LOW - Plain `<img>` for exemplar thumbnails; 9 MB PDF in /public
student/exemplars/page.tsx:103 is the only `<img>` in the app (`loading="lazy"`, fixed height class but no width/height or next/image; `next/image` is used 0 times). public/exemplars/design-eportfolio-grade-7.pdf is 9.08 MB, served statically.
Fix: `next/image` with `sizes` (remotePatterns already set in next.config.mjs); move the PDF to object storage with a signed URL.

### A14. LOW - Pip idle timer re-renders the helper
components/shared/pip-helper.tsx:155-161: a 14 s `setInterval` sets `pose` state twice per cycle, re-rendering a 429-line component. Small, but it wakes the main thread on battery. Line 165 `scrollTo({behavior:"smooth"})` on every message/busy change restarts the smooth scroll and can look jittery while streaming.
Fix: toggle a `data-pose` attribute via ref; use `behavior:"auto"` while streaming.

### A15. LOW - Keyboard shortcuts are undiscoverable
portal-shell.tsx:120-127 (Ctrl/Cmd+K, "/") and flashcards/[deckId]/page.tsx:57-61 (Space, 1, 2) have no `?` help overlay (unverified whether the search button shows a kbd hint).
Fix: show `<kbd>/</kbd>` in the search button; add keycaps to the flashcard rating buttons.

### A16. Not verified
Icon alignment, correctness of truncation (42 truncate/line-clamp uses found, look plausible), skeleton sizing and hover states per palette need a logged-in browser pass. I had no credentials.

---------------------------------------------------------------------------------
# PART B - Heavy graphics vs user-friendliness

## B0. What runs at once in full mode (student page)
1. Full-viewport WebGL canvas (streak) redrawing about 30 fps (about 20 fps on phones).
2. Three drifting `.lg-ambient` blobs with `will-change:transform` (glass.css:105-124).
3. Many `backdrop-filter: blur(22px) saturate(1.8)` glass surfaces (`--lg-blur`, glass.css:24, 60-61) sitting ON TOP of the animating canvas.
4. Tilt on subject cards, GlassFx pointer glare, Pip bob and blink (globals.css:199-212), page-enter animation.
5. All of FirstRun (452 lines), PipHelper, PipTour, ThemePicker, ThemeFx, GlassFx, TiltFx and ModePrompt are statically imported in the root layout (app/layout.tsx:2-12, 68-80). `dynamic(` is used 0 times in app and components, so nothing is code-split.

## B1. HIGH - Backdrop-filter over an animating WebGL canvas (the main cost multiplier)
Every time the canvas changes (about 30 fps, always, because of the time-based wobble at streak-gl.ts:16), each backdrop-filter element overlapping it must have its blur and saturate recomputed, since its backdrop changed. That is 22 px blur kernels on several large rects at 30 fps. On Intel UHD school Chromebooks (shared memory, Celeron/Pentium class) and 2-3 year old iPads this is likely a bigger cost than the beam geometry itself. globals.css:97-98 already notes large-area blur is costly but only removes it from Radix poppers and `.backdrop-blur-sm`.
Estimate (unmeasured): Chromebook 15-25 fps scrolling with 3+ visible glass panels; older iPad smooth but warm after minutes; low-end Android (2-3 GB) 20-30 fps with scroll jank.
Fix, in order of effect:
- While the beam is on, set `--lg-blur: none` and use a more opaque tint on `.lg`; the `@supports not` fallback at glass.css:394-399 is already written and can be reused.
- Or freeze the canvas (draw on scroll end only) so the blurred backdrop is static and cacheable.
- Cap blur at 10-12 px and drop `saturate(1.8) brightness(1.03)` from the shared token (blur cost scales with radius).

## B2. HIGH - The landing page ignores performance mode
- app/(public)/page.tsx:15 renders `<StreakLayer>` which passes `toggleable={false}` (streak-bg.tsx:51). StreakCanvas (streak-bg.tsx:37-39) then forces `opacity:1 !important`, calls `handle.setEnabled(true)` regardless of storage, and ignores STREAK_EVENT (line 39). atlas-fx.css:222 also forces the landing canvas visible when `data-streak=off`. A user with `atlas-perf=on` still gets the WebGL beam on the first page they load.
- The landing also runs its own 2D canvas globe with a rAF loop (components/marketing/lx/start.ts:157, 200, paused only when offscreen or hidden, line 158) and an `attachTilt(root, ".stage, .stat, .sub, .out, .tier")` call at the end of start.ts. Neither checks perf mode.
- The landing is the first load for every visitor on a school network, so LCP, total blocking time and battery matter most here.
Fix: StreakCanvas should read `perfOn()` and listen to `atlas:perf`; `toggleable={false}` should mean "ignores the user's streak toggle", not "ignores performance mode". In start.ts check `document.documentElement.dataset.perf==="on"` and draw one frame instead of looping.

## B3. HIGH - Performance mode hides the beam but does not stop or avoid it
atlas-fx.css:274 sets `display:none` on `.streak-canvas`, `.lg-ambient`, `.streak-base`. That removes compositing but:
- The portal canvas does stop: `perf-mode.ts:16` calls `setStreak(!on)`, which dispatches STREAK_EVENT. Good.
- The landing StreakLayer never receives it (toggleable false), so the GL context keeps issuing 3 `drawElements` per frame into a `display:none` canvas (browsers generally still run rAF and GL for a hidden canvas; unverified per browser).
- `startStreak()` still runs at mount in perf mode: it allocates a GL context and builds the CPU geometry (B5) before the user can benefit from the setting.
- `startStreak` is statically imported (streak-bg.tsx:5, portal-shell.tsx:16), so the beam code ships to perf-mode users.
Fix: in StreakCanvas `if (perfOn()) return;` before `startStreak`, subscribe to `atlas:perf` to create or destroy the handle, and `import("@/lib/streak-gl")` dynamically only when needed.

## B4. Audit: what still animates, blurs or loads when performance mode is ON
Covered by atlas-fx.css:272-276: all CSS `animation` and `transition` on every element except `.animate-spin`, all `backdrop-filter` except `.mode-scrim`, `[data-tilt]` transform, streak canvas, ambient blobs.

Still active or loaded:
1. Landing StreakLayer GL loop and context (B2, B3). Landing globe canvas rAF (start.ts:157).
2. Streak code in the bundle and its CPU geometry build (B5).
3. Tilt, the `data-tilt` vs `data-tilting` mismatch:
   - `TiltFx` (tilt-fx.tsx:8) checks `data-perf` once at mount. Turning perf ON later leaves the listener attached; the CSS hides the visual result (atlas-fx.css:276 `[data-tilt]{transform:none!important}`), but every `pointermove` still does `getBoundingClientRect` and an rAF write (wasted layout reads, tilt.ts:29, 44-60). Turning perf OFF later does not attach tilt until a reload (the opposite bug).
   - `data-tilt` (subject-card.tsx:51) is the static marker; the live state set by tilt.ts:53 is `data-tilting`, styled in lx.css:227-228 (`will-change:transform`). The perf CSS only knows `data-tilt`, so `.tl-glare` spans stay injected and `[data-tilting]` styles still apply on the landing. The landing's own `attachTilt` call (start.ts) ignores perf completely.
   - Fix: make `attachTilt` check `dataset.perf` on every move, listen to `atlas:perf`, and add `html[data-perf=on] .tl-glare{display:none}` and `html[data-perf=on] [data-tilting]{will-change:auto}`.
4. GlassFx (glass-fx.tsx:16-30) pointer glare writes `--mx/--my` via rAF with no perf check.
5. The blanket rule `html[data-perf=on] *{animation:none!important;transition:none!important}` also removes hover, focus and state cues (OTP box, toggles, press feedback) and any logic that waits for `animationend`/`transitionend` (unverified which components). The universal selector is itself costly for style recalculation on large DOMs such as the question bank. Better: set a `--dur:0ms` token and keep decorative-class opt-outs, instead of `*`.
6. First-run map (first-run.tsx:198-426: full-screen canvas at dpr up to 1.5, additive blending, vignette radial gradient redrawn every frame) and the theme chooser (atlas-fx.css:51 `blur(14px)` over the full screen, :59 `blur(24px)`) run BEFORE the user can pick a mode, because ModePrompt waits until first-run finishes (mode-prompt.tsx:29-34) and `data-perf` defaults to off for new users (layout.tsx:58). New signups on weak devices see the heaviest screen first.
7. Timers: ModePrompt 500 ms poll, streak 1.2 s `scrollHeight` poll (forces layout each time, streak-gl.ts:229-232), Pip 14 s timer.
8. External Google Fonts CSS still loads (B8).
9. The mp4 files in public/streak/ (2.3, 2.7, 2.8 MB plus jpgs) are not referenced by any tsx (only the unused `.streak-video` CSS at atlas-fx.css:225-228), so no runtime cost, but they ship in the deploy.
10. `.mode-scrim` keeps `backdrop-filter: blur(6px)` over the full viewport and plays two entry animations (atlas-fx.css:258-259) while open, on the screen where a low-end user is choosing.

## B5. MEDIUM - CPU geometry build is large and repeated
streak-gl.ts:96-171. Desktop builds N=100 filaments x about 260 samples x 2 sides = about 52k vertices x 11 floats (about 570k numbers pushed into plain JS arrays) plus about 156k indices via `idx.push`, then copies to typed arrays. Estimate: 40-120 ms on a fast laptop, 300-800 ms on a Celeron Chromebook, on the main thread during hydration (TBT and INP hit), plus several MB of garbage.
It re-runs on every `resize` (debounced 160 ms) and whenever page height changes by more than 160 px (poll, lines 229-232), e.g. accordions or lists loading. On mobile browsers `resize` fires as the address bar hides (innerHeight changes), so scrolling can trigger a full rebuild and a canvas reallocation (lines 167-170; assigning `canvas.width` clears the canvas and can flicker). Unverified on device.
Fix: pre-size typed arrays; ignore resize when only `innerHeight` changed by less than about 120 px; rebuild only when width changes or `docH` grows by more than 25%; run in `requestIdleCallback`; use N=40-60 on low tier.

## B6. MEDIUM - Constant 30 fps redraw, stepped scroll, no context-loss handling
- streak-gl.ts:215-222: redraws every 33 ms (40 ms on phones, which on a 60 Hz screen quantises to about 50 ms, i.e. 20 fps) even when the user is idle, because `uTime` drives the wobble. It pauses only on `document.hidden` or toggle.
- `scrollY` is read inside the throttled tick (line 220), so the beam follows scrolling at 20-30 fps while the content scrolls at 60+ fps, which looks stepped against the text.
- No `webglcontextlost`/`webglcontextrestored` handlers. iPadOS and ChromeOS can reclaim contexts under memory pressure or after backgrounding; the canvas then stays blank until reload.
- `compile()` (lines 45-51) never checks `COMPILE_STATUS`/`LINK_STATUS`, so a driver that rejects the shader silently draws nothing. If `OES_element_index_uint` is missing (line 163) the function returns before sizing the canvas.
- `phone` and `reduce` are read once at mount (streak-bg.tsx:32-33); rotating an iPad or enabling reduced motion mid-session is ignored. iPads do not match `max-width:700px`, so they get N=100 and dpr 1.25.
Fix: draw at 30 fps only while pointer or scroll moved in the last 2 s, then about 8-10 fps or a single frame; move the canvas with CSS `transform: translateY(-scrollY)` or sample scroll at display rate; add context-lost handlers; check shader status and fall back to a static gradient.

## B7. MEDIUM - Fragment overdraw on the wide passes
streak-gl.ts:208-212 draws all filaments three times: a 16 px half-width soft pass, a 6 px pass and a 0.9 px core, with additive blending (`ONE, ONE` in dark mode). Overlapping translucent strips over a large part of the viewport mean fill cost scales with overlap x pixels x 2 wide passes. On integrated GPUs and iPads fill rate, not vertex count, is the limiter. dpr is capped at 1.25 desktop / 1 phone (line 167), which is sensible.
Estimate: perhaps 20-35% of the frame budget on an iGPU at 1080p; fine on recent phones; heavy on Chromebooks combined with B1.
Fix: render at 0.5-0.75 scale on low tier (it is a soft glow, so upscaling is invisible); drop the 16 px pass on low tier; merge the two soft passes into one.

## B8. MEDIUM - Fonts and render-blocking third-party CSS
app/layout.tsx:45-50 loads a Google Fonts stylesheet (Cormorant Garamond 500/600, Jost 300/400/500/600) as a render-blocking `<link rel=stylesheet>`. On school networks that filter or throttle Google domains this blocks first paint until timeout, then falls back to system fonts with a layout shift when the swap occurs (display=swap helps visibility, not shift). The comment says next/font was avoided because of build-time download failures on Vercel.
Fix: self-host woff2 files in /public/fonts with `@font-face`, `font-display:swap`, a preload for Jost 400 and Cormorant 500, and `size-adjust` fallback metrics. Drop unused weights. Removes a third-party dependency from every page.

## B9. MEDIUM - Bundle size (inferred; no build output to measure)
Client-relevant dependencies in package.json: framer-motion 11 (used in 9 files; check `LazyMotion`/`m`), MathLive and a Desmos calculator (components/answer/*; heavy and not lazy-loaded), canvas-confetti, react-hook-form, zustand, 12 Radix packages. lucide-react and date-fns are already handled by `optimizePackageImports` (next.config.mjs:6). The root layout statically hydrates FirstRun, PipHelper, PipTour, ThemePicker, ThemeFx, GlassFx, ModePrompt and TiltFx on every page including login (layout.tsx:2-12). `@neon/config` and `@neon/env` are in dependencies; confirm they are not imported client-side.
Estimate: first-load JS on a student route probably 200-350 KB gzip (unverified). Run `@next/bundle-analyzer` to confirm.
Fix: `dynamic(() => import(...), { ssr: false })` for FirstRun, PipTour, ThemePicker, ModePrompt, streak-gl, MathLive, Desmos and confetti; mount the non-critical ones after `requestIdleCallback`; load the Pip chat panel only when opened.

## B10. MEDIUM - Readability and focus
- The beam sits behind content text; the additive white mix (`pow(vB,4)*0.15*uDark`) and the bright pinch glow (intensity 0.9) make the contrast of small muted text vary with position and scroll. I did not measure WCAG contrast; it is not tested anywhere in the repo.
- Constant motion in the periphery hurts sustained reading and exam revision, and affects ADHD and motion-sensitive students. `prefers-reduced-motion` is honoured (single still frame) but few users have set it.
- Glass panels with 22 px blur and `saturate(1.8)` pull colour from the moving beam, so the background behind question text shifts. For question bank, practice test and coursework pages prefer solid surfaces.
- Tilt on link cards (subject-card.tsx:51) moves the click target by up to 4.5 degrees and 2 px lift and creates a new stacking context via `perspective(900px)`.
Fix: a `data-calm` flag on exam, reader and question routes: beam paused or at about 35% opacity, glass flattened, tilt off. Also pause the beam after 20 s without input.

## B11. Recommended adaptive defaults
Decide once in the inline head script (app/layout.tsx:58, so it applies before first paint and before ModePrompt) and store `atlas-tier`:
```
var n=navigator, c=n.connection||{};
var low = n.deviceMemory<=4 || n.hardwareConcurrency<=4 || c.saveData
  || /2g|3g/.test(c.effectiveType||'')
  || matchMedia('(prefers-reduced-motion: reduce)').matches
  || matchMedia('(prefers-reduced-transparency: reduce)').matches;
```
`deviceMemory` and `connection` do not exist in Safari/iPadOS or Firefox, so treat `undefined` as unknown and fall back on `hardwareConcurrency` (unreliable on iPads) plus a frame probe: run about 20 rAF frames of the real beam; if average frame time is above 24 ms, switch to lite and show a toast ("Switched to Performance mode, change it in Account").
Tiers:
- lite (flagged devices, no prompt needed): perf mode on, no WebGL, static CSS gradient poster, no backdrop-filter, no tilt, no GlassFx, no Pip bob.
- balanced: beam at 0.6 render scale, N=50, 15-20 fps, glass blur 10 px, tilt off, paused after 20 s idle and on calm routes.
- full (fast laptop/desktop, new iPad): current behaviour plus the fixes in B1-B7.
Budgets to enforce (Lighthouse CI with 4x CPU throttle, Moto G Power profile): first-load JS per route under 170 KB gzip; no main-thread task over 200 ms at hydration; LCP under 2.5 s; CLS under 0.1; beam GPU cost under 4 ms/frame on target iGPU; zero always-running timers when idle.
Other behaviours: pause the loop when an opaque overlay covers the viewport (first-run map, modal scrim, fullscreen video); stop on `visibilitychange`; react live to `matchMedia` changes; use `(prefers-reduced-data)` and `(update: slow)` as extra signals. Change the mode prompt to show a recommendation ("We recommend Performance mode on this device") instead of asking blind on every login.

## B12. LOW - Page transitions, Pip, gradients
- `PageTransition` remounts the page on each pathname change (page-transition.tsx:23), discarding component state and re-running observers; cost is small. The real problems are A7 (LCP) and A4 (focus).
- Pip: the SVG mascot has `fill`/`stroke` transitions on every path (atlas-fx.css:13) and several infinite animations (blink, bob, dots). `translateZ(0)` and `will-change` on `.pip-dock/.pip-owl` (globals.css:100, 436-443) permanently promote layers on fixed elements. Acceptable on phones; stop the bob when the chat panel is open.
- Large gradients: `.fr-theme` stacks two big radial gradients plus a full-screen blur (atlas-fx.css:50-51). Costly on low-end phones but only once per session.

## B13. Core Web Vitals risk summary
- LCP: render-blocking Google Fonts (B8), `.page-enter` opacity start (A7), landing WebGL build plus globe canvas during load (B2, B5), unsplit root bundle (B9). Highest risk on the landing page.
- INP: 300-800 ms geometry rebuild on low-end CPU after resize or height change (B5), tilt and GlassFx `getBoundingClientRect` on pointermove (B4.3-4), universal `*` selector recalcs in perf mode (B4.5). Highest risk on the question bank and long lists.
- CLS: font swap (B8), spinner-to-page height jump (A3), canvas width/height reassign on resize (B5), exemplar `<img>` without dimensions (A13), StreakToggle flip (A12).
- Battery: continuous GL at 20-30 fps (B6) plus backdrop re-blur (B1) means the GPU never idles on any page; expect heat and drain on phones in full mode.
- Memory: GL buffers are small (about 2.5 MB vertex, 0.3 MB index); transient JS arrays during rebuild and the first-run canvas (dpr 1.5) are the larger spikes. Not a concern at 4 GB, borderline on 2 GB Android Go devices.

## Top actions by value for effort
1. Make StreakLayer and the landing script respect `atlas:perf` and skip `startStreak` entirely in perf mode (B2, B3, B4.3).
2. Remove backdrop-filter from `.lg` while the beam is on, or freeze the beam on idle (B1, B6); the biggest likely frame-rate win on Chromebooks.
3. Device-class default plus frame probe, dynamic imports, self-hosted fonts (B11, B9, B8).
4. Fix the "/" shortcut in math fields (A1), focus management and tab titles (A4, A5), toast and loading skeletons (A2, A3).
