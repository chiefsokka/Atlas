# 48 - Atlas benchmark vs best-in-class sites

Scope and evidence. Atlas facts come from code: app/(student)/student/*, components/marketing/lx/landing-html.ts, components/layout/portal-shell.tsx, app/layout.tsx, app/(public)/*. Third-party facts come from public fetches made this session: Seneca home page (read in full), RevisionDojo home page (read via text search, not every line), Quizlet /upgrade (read), Khan Academy home (fetch returned only a JS shell, no content), Save My Exams (fetch saved but pricing page returned empty; my search of the saved home page found no pricing text). Apple, Duolingo (meta tags only), Notion/Linear were not fetched in detail. Where I describe those from general knowledge I mark it "(general knowledge, not verified today)". I did not log in anywhere and did not test Atlas live beyond code reading.

## 1. Where Atlas already leads (be honest, keep these)

1. Niche fit. Atlas is MYP-specific: eight subject groups, MYP criteria A-D scoring (landing shows "A Knowing 7/8" etc.), coursework check against MYP criteria, personal project planner (personal-project/page.tsx, 591 lines), arts exemplars. RevisionDojo lists MYP only as thin subject pages (e.g. "MYP Integrated Sciences" link) and Seneca/Save My Exams barely cover MYP. This is the real moat.
2. Single "Today" dashboard (dashboard/page.tsx). One column, ordered as a to-do: greeting, streak, level badge, advice line from Pip, today's route from the study plan, due assignments. That is more opinionated and calmer than Seneca, Quizlet or Khan dashboards, and close to Apple's restraint.
3. Closed loop of diagnostic -> study plan -> targeted practice test -> level ("Ascent score"). Seneca has smart learning but no equivalent explicit "weak area -> targeted 100-mark test" chain in the public pages.
4. Pricing clarity on the landing: Free / Premium $19 / Ultimate $29, 7-day trial, "Cancel anytime", school per-seat $5/$4, plus an "Is Atlas part of the IB? No" disclaimer. Honest and short. Many competitors hide pricing behind signup.
5. Teacher/classroom/institution layers exist (classroom, gradebook, institution portal), a B2B surface Quizlet and Save My Exams do not match at this price.
6. Accessibility basics in portal-shell.tsx: skip link ("Skip to content"), aria-current, aria-labels on rail items, Ctrl+K site search. 23 prefers-reduced-motion references across CSS/marketing. Good baseline.
7. Spaced repetition cards with "Again / Good / Easy" grading shown on the landing (matches Anki/Seneca idea) and a copy line "spaced repetition at work" in flashcards/[deckId].
8. Visual identity: themes, tilt/glass cards, mascot (Pip). Distinct, not generic.

## 2. Benchmark observations (what the best do)

- Seneca (fetched): headline "Learn 2x faster for free", "Join 15 million students", subject/level selector right in the hero (Level + Subject dropdowns, "Start learning"), 12+ rotating named student testimonials with grade jumps ("5-5 to 7-6"), app-store badges with "2000+ / 1500+ ratings", evidence link to Chartered College research, FAQ with "How much does Seneca cost?" answered as free, gamification ("Level up, earn rewards, compete with friends"), AI marking "immediate feedback", "8,000+ exam questions", AI tutor upload-your-homework, teacher/parent/school audience tabs, per-course SEO pages (/revision-notes/ib-diploma/biology).
- RevisionDojo (fetched): "Join 650K+ students", "raise predicted grades by close to a point per subject", named expert authors ("Perfect IB 45 scorer"), Trustpilot link and a Trust Center (trust.revisiondojo.com), "Try X for free" CTA on every feature (AI chat, grading, coursework grader), many public SEO subject/topic pages incl. MYP, student quotes.
- Quizlet (fetched): upgrade page = one price ("$19.99 per year", auto-renew, cancel anytime), one testimonial, six feature tiles each with plain benefit sentence. Extremely low friction; annual price anchors value.
- Khan Academy (fetch empty): general knowledge, not verified today: mastery levels per skill, course mastery %, unit tests, free forever, strong accessibility, light motion.
- Save My Exams (not verified today): general knowledge: topic-by-topic revision notes, topic questions with mark schemes, public free sample pages for every topic (large SEO footprint), per-subject pricing, "Trustpilot rated" strip.
- Duolingo (meta only verified: "100% free, fun and science-based", apple-mobile-web-app tags, app-id): general knowledge, not verified today: streak with freezes and repair, XP, leagues, daily goal, push reminders, celebratory end-of-lesson screen, friends streak.
- Apple (general knowledge): one idea per screen, large type, motion reveals tied to scroll but short and disable-able, fast LCP, minimal nav (7 items), sticky sub-nav per product.
- Notion/Linear (general knowledge): command palette, keyboard shortcuts everywhere, instant optimistic UI, empty states that teach, skeleton loaders, changelog page, status page.

## 3. Feature and UX gap matrix

Legend: Lead = Atlas ahead, Par = comparable, Gap = behind, n/v = not verified. "Best" is whichever benchmark does it best.

| Area | Atlas now (evidence) | Best in class | Verdict |
|---|---|---|---|
| Onboarding | /onboarding exists; first-login map (first-run.tsx), theme prompt, Pip tour (pip-tour.tsx); signup 208 lines with OTP | Seneca: pick level+subject on the landing page, then sign up; RevisionDojo: "Try X free" deep links | Par on in-app, Gap on pre-signup "try before account" |
| Landing hero and proof | Strong visual; headline "The MYP, charted."; 6,117 questions stat; no student quotes, no user count, no ratings, no named teachers (landing-html.ts has none) | Seneca 15M + 12 quotes + app ratings; Dojo 650K + Trustpilot + named experts | Gap (largest) |
| Trust signals | IB-not-affiliated disclaimer, privacy and terms pages. No Trustpilot, no reviews, no author credits, no security/trust page, no refund wording beyond "Cancel anytime" | Dojo Trust Center, Seneca evidence link | Gap |
| Pricing page | Landing has 3 tiers + school seats, 7-day trial. app/(public)/pricing/page.tsx is only 18 lines (a wrapper). No annual option, no comparison table, no currency/local pricing (UAE audience likely), no "what happens after trial" beyond FAQ | Quizlet single annual anchor; Seneca "free forever + premium" | Par on clarity, Gap on annual plan/discount and comparison |
| Navigation | Left rail + Ctrl+K search + sticky header (portal-shell.tsx). 18 student routes (dashboard, subjects, question-bank, flashcards, videos, classroom, mock-exams, practice-test, diagnostic, study-plan, coursework-checker, personal-project, exemplars, consultancy, ai-assistant, profile, subscription) | Linear/Notion palette; Apple 7-item nav | Par; rail may be too long for phones (n/v, code only) |
| Dashboard | "Today" single column, streak number, level badge, advice, route | Duolingo daily goal + weekly chart; Khan mastery; Seneca assignment cards | Lead on focus, Gap on goal-setting and weekly visual |
| Practice flow | question-bank (1,097 lines): MCQ/short/structured, rich-text + equation editor + Desmos calculator, "Check with Pip" marks per criterion, saved attempts, flagged questions | Seneca AI marking instant; Dojo grader; Khan hints and mastery | Lead on tooling depth. Gap on: hints ladder, "retry similar question", session summary screen (n/v in code) |
| Mastery model | Ascent level + score and diagnostic weak areas | Khan skill mastery levels per topic | Par (level is global; per-topic mastery bars not seen on dashboard) |
| Gamification | Streak (dashboard, GL streak beam lib/streak-gl.ts), level badge, mascot. No XP, badges, freeze/repair, leagues, friends, daily goal (no matches in lib/app grep beyond streak/level) | Duolingo (all of these) | Gap, deliberately so for a calm brand; add small pieces only |
| Spaced repetition | Flashcards with Again/Good/Easy | Quizlet/Anki | Par. Gap: no flashcard import/create by students seen in the flashcards page (79 lines) - n/v |
| AI | Pip tutor, coursework checker, exemplars, Pip advice line | Seneca upload homework photo, Dojo Jojo | Par/Lead. Gap: "try one AI answer free without signup" |
| Content breadth | 8 subject groups, 6,117 questions, videos | Seneca 8,000 exam questions, 1500 courses | Par for niche |
| Mobile | Viewport set; iPad rotation fix; mobile-native class work (orientation-fix.tsx). No PWA manifest (no app/manifest.*, no public/manifest*), no service worker, no native app | Seneca iOS+Android with 2000+ ratings; Duolingo apple-mobile-web-app tags | Gap |
| Accessibility | Skip link, aria labels, reduced-motion in CSS, performance mode prompt (mode-prompt.tsx) | Khan, Apple | Par; unverified: color contrast across 10+ themes, focus rings, keyboard flow in the equation editor |
| Speed | One loading.tsx and one error.tsx only at app root (find shows 1 each), so most portal routes show a single spinner (LoadingSpinner) while client-fetching /api/student/dashboard in useEffect; WebGL beam + glass effects have a perf-mode fallback | Linear skeletons, Apple fast LCP | Gap on perceived speed (client waterfall, no skeletons); Lead on having a performance mode |
| SEO / discoverability | No app/sitemap.* and no app/robots.* found; no public per-topic pages; only default metadata in app/layout.tsx; no OG image defined | Seneca per-course pages, Save My Exams free topic pages, Dojo MYP pages | Gap (large) |
| Teacher side | Classroom, gradebook, attendance, assignments, institution | Seneca teacher homework setting | Par/Lead |
| Support / help | Consultancy page; no visible help centre or changelog (n/v live) | Seneca help.senecalearning.com, Dojo Trust Center | Gap |

## 4. Prioritised recommendations

Effort: S = under 1 day, M = 1-4 days, L = 1+ week. Ordered by impact on conversion and retention first, polish after.

### P1 - Do first (conversion and discoverability)

1. Add real social proof to the landing (landing-html.ts). Between "toolkit" and "map" sections add 3-6 named student/teacher quotes with grade or criterion improvement, a student count if honest, and a "Built by MYP teachers" line with credentials. Why: Seneca and Dojo both lean on this; Atlas has none and asks for card-less trial only. Do not invent quotes; collect from pilot users or leave out until real. Effort S (content-dependent).
2. Create app/sitemap.ts, app/robots.ts and an OG/Twitter image plus per-page metadata. Why: none exist, so Atlas is invisible next to Save My Exams and Seneca per-topic pages. Effort S.
3. Public free sample pages: expose 1 free worked question per subject and per MYP criterion at /try/[subject] and /questions/[topic] without login (read-only, with sign-up CTA). Why: this is the single biggest funnel for Save My Exams, Seneca and Dojo (SEO plus "try before you sign up"). It also lets visitors judge the 6,117-question claim. Effort M-L (needs a content-safety review so premium content is not leaked).
4. "Pick your subject first" widget in the hero (Seneca pattern): Year (MYP 1-5) and subject group dropdown -> /signup?subject=... and prefill onboarding. Why: reduces steps to value; Atlas already has subject-picker.tsx. Effort S-M.
5. Add annual plan and a plain comparison table on /pricing (currently 18 lines). Quizlet's single annual anchor shows annual discounts drive commitment. Add "what happens when the trial ends" and "refund policy" sentences, and currency shown for the target region. Effort M (Stripe/billing change if billing exists; otherwise copy only, S).
6. Trust page: privacy of student data (school-age users), where AI answers come from, data deletion (account page already has delete), device-limit explanation (3-device rule is a surprise; explain it at signup, not only in error). Link from footer. Effort S-M. Dojo has a Trust Center.

### P2 - Retention and daily habit

7. Daily goal and weekly activity strip on the dashboard: a 7-dot "this week" row under the streak plus an editable goal (e.g. 10 minutes or 5 questions). Why: Duolingo's core loop; Atlas shows only a bare streak number. Effort S-M (data exists via lib/activity.ts).
8. Streak protection: one free "freeze" per week and a gentle "your streak ends tonight" email/push. Why: streak without freeze punishes illness and exams. Effort M. (Email infra exists via OTP.)
9. End-of-session summary screen after question-bank runs and practice tests: marks per criterion, delta vs last attempt, one next action ("Practice Criterion B again", "Review 4 flashcards"). Why: Khan and Duolingo both close each session with feedback and a single next step; Atlas has the data (per-criterion marks, attempts). Effort M.
10. Per-topic mastery bars on subject pages (Khan-style: Attempted / Familiar / Proficient / Mastered), derived from attempts. Why: global Ascent score does not tell a student which unit to open next. Effort M.
11. Hint ladder in Check with Pip: hint -> method -> full mark scheme, and "Try a similar question". Why: matches "AI tutor that teaches rather than tells" claim in the landing copy; currently the flow is check-after-answer. Effort M.
12. Keep gamification small: optional badges for milestones (first 100 questions, 7-day streak), no leagues. Why: brand is calm and school-facing; a public league may be inappropriate for minors. Effort S-M, optional.

### P3 - Performance, mobile, app polish

13. Replace client-side fetch + spinner on portal pages with server components or Suspense + skeleton `loading.tsx` per route group (only one root loading.tsx and one error.tsx found). dashboard/page.tsx is "use client" with useEffect fetch. Why: Linear/Notion feel instant; skeletons reduce perceived wait by a lot. Effort M.
14. Add a web app manifest and icons (app/manifest.ts), theme-color, installable PWA, and offline flashcards. Why: Seneca and Duolingo win on mobile; students revise on phones. Effort S (manifest) to L (offline).
15. Command palette upgrade: add actions ("Start 10-minute practice", "Review due cards", "Ask Pip"), not only navigation search. Why: Linear pattern; Ctrl+K already exists in portal-shell.tsx. Effort S-M.
16. Shorten phone navigation: the rail has ~17 destinations. Group under 5 bottom-tab items (Today, Practice, Cards, Pip, More) on screens under 640px. Why: Apple/Duolingo-style thumb reach; verify on device since I judged from code only. Effort M.
17. Motion restraint audit (Apple standard): confirm each of the WebGL beam, tilt cards and glass effects is auto-disabled by prefers-reduced-motion AND by performance mode, and never runs on question pages where focus matters. Effort S. Do not add more motion; the landing already carries heavy motion.
18. Accessibility audit across all themes: contrast (WCAG AA 4.5:1) on every palette in themes.css, visible focus ring, labels on the equation editor and rich text toolbar, screen-reader announcement of marks after "Check". Why: schools need VPAT-like claims; Khan is the standard. Effort M.

### P4 - Content and credibility extras

19. Public changelog and status page ("What's new") plus help centre (10 core articles). Effort S-M.
20. Named teacher/expert credits on videos and mark schemes ("Marked by ... , MYP Sciences teacher"). Why: Dojo foregrounds expert authors; also answers the quality worry. Effort S.
21. Parent view: weekly email summary of study time and levels. Seneca has a Parents tab. Effort M.
22. Student-created flashcards and import (Quizlet core feature). Flashcards page is only 79 lines; verify first whether decks are admin-only. Effort M.

## 5. Suggested sequencing

Week 1: items 2, 1, 6, 15, 17. Week 2-3: 4, 5, 7, 13, 14. Month 2: 3, 9, 10, 11, 8. Later: 16, 18-22.

## 6. Caveats

- Seneca and RevisionDojo claims (user counts, quotes) are self-reported marketing copy as of today's fetch.
- Khan Academy, Save My Exams pricing and Duolingo behaviours are general knowledge unless noted, because fetches returned JS shells or empty pages.
- Atlas behind-login screens were judged only from code; real mobile and contrast issues need a device pass.
- No Atlas live pages were requested by me beyond what was already fetched earlier in the session; no credentials used.
