# 45 - Vibecode detector report

Scope: code and CSS in app, components, lib, public. Live site via web_fetch returned empty bodies for every URL I tried (/, /landing-redesign/index.html, /api/help/chat?debug=1), so nothing below is verified against live rendering. All findings come from source. Tool budget was small, so I sampled: landing (components/marketing/lx), marketing components, shared components, student dashboard, glass/atlas-fx/globals CSS, billing page, lib.

Overall verdict: Atlas is LESS vibe-coded than typical. There is a real point of view (the "map/compass/contour" metaphor, Pip the mascot, a restrained serif display face, specific copy). The credibility damage comes from (a) a few leftover dev/placeholder strings, (b) a layer of dead, generic marketing components that contradict the real landing, (c) a fake "system loading" screen, and (d) motion and glass volume that outruns purpose. Severity labels: HIGH = a visitor or school buyer would notice and distrust; MEDIUM = a designer would notice; LOW = hygiene.

## Ranked findings (by credibility damage)

### 1. HIGH - First-login "map loader" fakes system activity and hard-codes a number
- Location: components/shared/first-run.tsx:155-165 (MapLoader steps), ~760 lines of canvas in that file.
- Reads as vibecoded: "Authenticating / Question bank 6,117 exam-style questions indexed / Pip: Mark schemes and criteria loaded / Ready: All systems in place" is the classic hacker-boot theatre. Nothing is actually loading; the steps are a static array and the count is typed in (also typed in components/marketing/lx/start.ts:39 and landing-html.ts). "All systems in place" is sci-fi filler. When the bank grows or shrinks, the number lies in three places.
- Human version: keep the map and the lightning (it is distinctive), but make the checklist honest and short. Replace the 8 fake steps with 3 real ones tied to what the student chose ("Your 6 subjects", "First topic: Atomic structure", "Today's plan: 25 min"). Pull the question count from one server value (a `getBankCount()` used by the landing and loader), or drop the number from the loader. Cap the loader at about 3 seconds and make Skip visible from second 0 (verify the skip affordance; I only saw `skipped` ref).

### 2. HIGH - Developer TODO and internal wording in shipped UI
- app/(institution)/institution/billing/page.tsx:38: user-visible text reads "invoicing is handled directly (Stripe institutional checkout: TODO)." A school administrator sees "TODO" on the billing page. This is the single most embarrassing string found.
  Fix: "No plan assigned yet. Contact us at <address> and we will set up your school's licence." Remove the TODO from user copy; keep it in a code comment.
- lib/storage.ts:68 TODO(S3) is a code comment only (LOW), but confirm the local-disk `uploads/` path is not what production uses; I did not verify.

### 3. HIGH - Debug switch on a public AI endpoint
- app/api/help/chat/route.ts:38: `?debug` appends `String(err).slice(0,300)` to the response. Unauthenticated GET returned an empty body, so it did not leak in my one probe, but any caller who triggers an upstream error with `?debug=1` gets raw error text (can include provider names, URL fragments, request IDs). This is the textbook leftover-debug-flag pattern.
  Fix: delete the `debug` branch; log the error server-side (Vercel logs) with a request id and return only `aiErrorMessage(err)`. If you need it in dev, gate on `process.env.NODE_ENV !== "production"`.

### 4. HIGH - Dev OTP/email logging that prints codes and addresses
- lib/otp.ts:45 and lib/email.ts:63: console.log of the OTP code and recipient email. Guarded by NODE_ENV in otp.ts (good); email.ts:63 logs `To` and the full body (`opts.text ?? opts.html`), which includes OTP and reset links, and from the snippet it is a fallback path that runs when no SMTP is configured, not necessarily dev-only. If SMTP env vars are ever missing in production, codes land in Vercel logs. This also reads as "works on my machine" code.
  Fix: in email.ts, throw (or return ok:false) in production when SMTP is not configured; only log in development; never log bodies.

### 5. HIGH - Dead "generic SaaS" marketing kit sitting next to the real landing
- Files: components/marketing/ambient-glow.tsx, ai-showcase.tsx, subject-grid.tsx, subject-marquee.tsx, tilt-card.tsx, confetti-cta.tsx, confetti-burst.tsx, reveal.tsx, plus the whole of components/marketing/lp/* (old landing kept "for the restore point"). Grep shows AmbientGlow, AiShowcase, SubjectGrid, SubjectMarquee, TiltCard, ConfettiCta are imported by nothing; only PricingPreview is used (pricing page).
- Why it reads vibecoded: these are the stock pieces: three blurred coloured orbs (`blur-3xl`, `bg-accent/30`, `animate-glow-drift`), "AI Assistant" with a Sparkles icon, "A tutor that never sleeps." heading, scripted chat bubbles with `rounded-card rounded-br-sm`, marquee of subject names, a confetti burst on a CTA. They are not live, but they ship in the repo and bundle risk, and anyone reading the code (or a future contributor using them) will reintroduce them.
- Fix: delete them (git history is the restore point; you already have 6 RESTORE-*.bat files plus _backup* folders). Add one rule to the contributing note: no orbs, no marquees, no confetti on CTAs.

### 6. MEDIUM - Repo and public folder look like a scratchpad
- Project root holds ~70 files: `*.log`, `*.bat` (ship.bat, ship-all.bat, fix-and-restart.bat, go.bat, cmds.cmd), `cloudflared.exe`, `neon-live-err.txt`, `neon-live-out.txt`, `server.log`, `tunnel.log`, `add-exemplar.mjs`, `delete-test-users.mjs`, plus 5 `_backup-*` dirs and `design-concept`, `ui-concept`, `landing-redesign`. If any is ever committed or shared with a school/auditor, it signals "AI-assisted, never cleaned". Logs may hold secrets or emails (neon-live-*.txt, dbpush-auth.log: not opened, so unverified).
- public/landing-redesign/index.html (55 KB) is a static design mockup served from the production origin at /landing-redesign/index.html. It will be indexed, can drift from the real site, and is a second "landing" a visitor can land on. (I could not confirm it is live because web_fetch returned empty.)
  Fix: move mockups out of public/ (or delete); add a .gitignore for *.log, *.exe, neon-*.txt; group scripts under /scripts; keep restore points as git tags, not folders.

### 7. MEDIUM - Fake-looking stats and sample data in the landing, unlabelled
- components/marketing/lx/landing-html.ts: the hero card shows "Criterion B Investigating 5/8", "Flashcards 14 due today", a worked sodium example, a coursework excerpt, "A 7/8 B 5/8 C 6/8 D 4/8", and a count-up to "6,117". These are illustrative, but nothing says so. A parent sees "14 due today" and a score as if they were a real student's. The count-up animation on a hard-coded constant (start.ts:39) is the textbook fake stat, even if the number happens to be true.
- Human version: label the panels "Example" in small caps, or use real anonymised output from the product. Make 6,117 a build-time value from the DB/question JSON so it can never go stale, and stop animating it (a still number reads as a fact; a counting number reads as a banner).
- Good: there are no invented testimonials, no "trusted by 10,000 students", no logo wall. Protect that.

### 8. MEDIUM - Glass, blur and gradient volume
- Counts (grep): backdrop-filter/blur( 26 occurrences across app/*.css and lx.css; gradients 40; ~88 `rounded-(2xl|3xl|full)` uses; ~67 keyframes/animation hooks across tsx and css.
- Specific tells in app/glass.css (lines 1-130: three drifting ambient blobs `--amb1..3`, `lg-float-a/b`), components/marketing/lx/lx.css:15-19 (three 70vmax radial-gradient "sky" orbs animating 38-52 s), :113 (video tile is a flat `linear-gradient(135deg, b1, b2)` with a play circle: placeholder-looking), :117-118 (`.num` 11rem gradient-clipped text: the "big gradient number" hero-stat cliche), :52 (`.next i` 38px gradient rounded square as an icon stand-in), :125 (`.sub::before` radial glow in every subject tile).
- Why it reads vibecoded: every surface is translucent plus blurred plus rimmed with an inset 1px highlight; three blobs drift behind everything; every control is a pill. Nothing is allowed to be flat or opaque, so nothing reads as primary. It also costs GPU, which is why you needed a Performance Mode prompt (components/shared/mode-prompt.tsx), a patch on a design choice rather than a design.
- Human version: pick one glass element per screen (the sidebar rail or the header, not both plus cards). Cards, tables, question text, forms: opaque `surface` with a 1px border and no blur. Drop two of the three ambient orbs; replace the third with a static printed-paper grain or contour-line SVG (you already have components/shared/contour.tsx). Replace the video tile gradient with a real still from a teacher video. Make the stat number solid ink, 6rem max, with a unit label.

### 9. MEDIUM - Mode prompt: "How should Atlas feel today?" with Sparkles
- components/shared/mode-prompt.tsx:50-62. A blocking modal asking about aesthetics, with a Sparkles icon for "Full experience" and "Glowing beam, motion and depth." This is feature-as-marketing copy and a decision the product should make for the user.
- Fix: default by capability (navigator.hardwareConcurrency, deviceMemory, `prefers-reduced-motion`, a 1-second frame-time probe) and surface the toggle in Account only. If you keep a prompt, call it "Reduce motion and effects" with a plain description; no Sparkles.

### 10. MEDIUM - Sparkles as the universal "AI" glyph
- Used in 8 places: student/layout.tsx:57 (AI tutor nav), diagnostic/page.tsx:127, personal-project/page.tsx:147 and :159, subscription/page.tsx:119, ai-showcase.tsx:12, mode-prompt.tsx:54, paywall-modal.tsx:59 ("View plans" button with sparkles).
- Why: Sparkles on anything AI or premium is the single most recognisable AI-template marker. Four different meanings (AI tutor, premium plan, performance mode, "change my answers") dilute any signal.
- Fix: you already have a mascot. Use a small Pip head glyph for anything Pip does; use a plain arrow or lock for paywall CTAs; use text-only for plan highlight ("Current plan"). Remove Sparkles from the paywall button entirely.

### 11. MEDIUM - Default shadcn-shaped primitives
- components/ui/card.tsx is the stock shadcn Card verbatim (Card/Header/Title/Description/Content/Footer, `p-6`, `space-y-1.5`, `text-lg font-semibold leading-none tracking-tight`), same for badge/button/dialog/input. Used across institution/billing and admin pages as three-up `Card > CardHeader > CardTitle` grids (tailwind `rounded-card` 20px, `shadow-card: none`).
- Evidence of identical card grids: billing page has two equal `md:grid-cols-2` cards with `font-display text-2xl` plus mono number; `grid-cols-3/md:grid-cols-3` appears 19 times across app and components.
- Fix: give admin/teacher/institution tables and key figures a different shape than the student cards: a dense table with a sticky header, tabular numbers, and a summary strip (one row of 4 numbers with hairline dividers) instead of boxed cards. Reduce `rounded-card` from 20px to 8-10px for data surfaces; keep 20px only for hero/pip surfaces. Replace "Card with one number" with a labelled number inline.

### 12. MEDIUM - Over-rounded everything
- tailwind.config.ts:49-52: `card: 20px`, `btn: 12px`; lx.css uses 18-36px radii and 999px pills for chips, buttons, eyebrows, scores, rate buttons; `rounded-full` progress bars. When radius never varies, the interface has no hierarchy.
- Fix: three radii only: 6px (inputs, chips, table cells), 12px (cards), 999px (primary CTA and avatar only). Chips become 6px rectangles. This alone removes the "iOS template" feel.

### 13. MEDIUM - Unexplained and decorative animation
- app/globals.css has ~35 keyframes for Pip alone (pip-cine-fall, pip-cine-trail, pip-cine-splat, pip-cine-wobble, pip-cine-run, pip-cine-tug, pip-dust, pip-shake...). atlas-fx.css has hu-drift/swish/pop/card/fill/run (hoop), otp-shake/pulse/pop, fr-ping/in. lx.css has three always-running 38-52 s orbs. A 760-line pip-tour.tsx and a WebGL streak beam (lib/streak-gl.ts, public/streak/*.mp4 about 7.8 MB of looping video backdrops) run behind the landing and portals.
- Why: motion with no job (decorative drift, background videos) is the loudest "made with an AI that likes effects" tell, and it also tanks mobile battery.
- Fix: keep motion that carries information: OTP shake on wrong code, progress bar fill, flashcard flip, Pip reacting to an answer. Remove: ambient orb drift, the video streak backdrop on the landing (use a still jpg you already have: blue/green/warm.jpg), idle bobbing on Pip except when waiting for AI.

### 14. LOW - Copy: the few stock phrases
- ai-showcase.tsx:15 "A tutor that never sleeps." (dead file; delete).
- landing-html.ts: "The MYP, charted.", "Plot your course", "Plans that step up.", "Begin when you are ready.", "Questions, answered." The first two are on-brand (map metaphor) and good. "Plans that step up", "Questions, answered" and "Begin your free week" are fine but generic; "Good to know" is a filler eyebrow.
- Fix: replace "Questions, answered." with the real first question as the heading; "Plans that step up" with "Three plans, one price per month each".
- greeting.tsx and FunFact ("Pip's fun fact", fetched on every dashboard load from an LLM, app/api/student/fun-fact/route.ts): an LLM fact box per page load is a classic "AI feature because we can". It costs an API call on the first screen. Make it opt-in or cache one per day per subject.

### 15. LOW - Placeholder/dead controls
- diagnostic/page.tsx:136 `<LevelBadge href="#" .../>`: a link to "#" that scrolls to top. Fix: render as non-link when there is nothing to navigate to, or link to the real level page.
- admin/content-manager.tsx:189 `window.alert(body.error ?? "Could not delete.")`: native alert in an otherwise glass UI. Use the toast or inline error.
- institution/billing: no action buttons at all for a "Billing" page (no invoices, no contact link).

## What already feels genuinely crafted (protect these)
1. The map/compass/contour identity: components/shared/compass.tsx, contour.tsx, the "The MYP, charted." and "Plot your course" copy, and the eight-subject "map" section. This is a concept, not a template.
2. Pip the mascot with poses and an honest EmptyState (empty-state.tsx): "Calm empty state: Pip with a short message and one clear next step" is exactly right.
3. The student dashboard design intent: "one column that reads top to bottom as the order you should do things" (dashboard/page.tsx:41), streak shown as one large serif number with a small label, no card wall. Keep it this way.
4. Landing copy discipline: no fabricated testimonials, no logo wall, no "10k students" claims, clear non-affiliation statement with the IB repeated in FAQ, About and footer, and plain pricing with the school per-seat model stated.
5. Product-specific demo content: the sodium-23 worked mark scheme with [1] mark tags, the criterion A-D rubric excerpt and the beta-decay tutor exchange are real MYP content, not lorem. Keep them, just label as example.
6. Landing-v2 accessibility care: focus-visible rings (lx.css:11), reduced-motion handling in start.ts and glass.css, ARIA tabs with arrow-key support (start.ts:30).
7. Typography: serif display (`font-display`) plus sans plus mono for numbers. Mono for money and seat counts (billing) is a good detail.
8. Tailwind `shadow-card: none` and border-only cards: restrained; do not add drop shadows back.
9. The OTP experience (otp-shake/pulse/pop) is functional motion tied to state. Keep.

## Not verified
- Live rendering and live copy (web_fetch returned empty for all URLs tried; 4 requests used).
- Teacher/admin pages beyond billing (sampled only the institution billing page and shared components).
- Contents of root *.log and neon-*.txt files (not opened); possible secrets there should be checked by the security reviewer.
