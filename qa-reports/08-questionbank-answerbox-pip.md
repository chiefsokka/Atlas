# 08 - Question bank, answer box / equation editor / calculator, Pip AI

Scope: code review only (no credentials; no live AI calls made). Files read: question-bank page (key parts), app/api/content/question-bank, app/api/student/{check-answer,attempts,pip-explain,practice-test/[id]/submit}, app/api/ai/{chat,health,diagnostic}, app/api/help/chat, lib/{marking,paywall,pip,rate-limit,anthropic (daily limit),calc-eval,validation}, components/answer/{answer-box,math-assets,calculator-panel,equation-editor}, components/shared/{pip-helper,rich-text}, pip-tour (z-index only).

Notes on the brief:
- There is NO Desmos in the code. The calculator is a custom MathLive + lib/calc-eval.ts scientific calculator. The equivalent risk is the jsdelivr dependency (finding 9).
- /student/subjects/[subjectId]/topical-questions is only a 6-line redirect to the question bank.
- Pip chat calls /api/help/chat (anonymous), not /api/ai/chat (premium tutor).

The prior agent's "nothing confirmed" is partly right: question-bank GET and check-answer are well built (see "Verified OK"). The real problems are the neighbours: /api/student/attempts, the in-memory rate limiter, and the AI cost/abuse surface.

---------------------------------------------------------------------
## Findings

### 1. HIGH - /api/student/attempts trusts client-supplied correctness and marks
File: app/api/student/attempts/route.ts (schema lines 9-15, create ~27-29); caller question-bank/page.tsx:765-778.
- Schema accepts `isCorrect: boolean` and `marksAwarded: int >= 0` with no upper bound and stores them verbatim (`source: "self"`), then runs updatePerformance(). Nothing compares marksAwarded to the question's maxMarks.
- Repro (any logged-in student, console): `fetch('/api/student/attempts',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({questionId:'<any id>',isCorrect:true,marksAwarded:999999})})`, in a loop. Level / Ascent score / diagnostics / study plan are fed by this table. (lib/performance.ts not read, so how `source` is weighted is unverified.)
- No rate limit (check-answer has one). No subject-scope check (the bank API restricts to the student's chosen subjects, this route does not). Every call inserts a row and recomputes performance: a cheap DB write amplifier.
Fix: for source "self" drop `marksAwarded`/`isCorrect` from the schema (store a self-status only) or cap `marksAwarded <= question.maxMarks`; make updatePerformance ignore or down-weight `source: "self"`; add `enforceRateLimit("attempt:"+id, 30, 60_000)`; reuse the subject-scope check.

### 2. HIGH - Anonymous Pip help endpoint: practically unthrottled LLM spend + anonymous error leak
File: app/api/help/chat/route.ts:21-23 (limit), :40 (debug); lib/rate-limit.ts:1-10.
- Open to the whole internet. Limit is `pip:${ip}` 12/min in a module-level `Map`. On Vercel every serverless instance and cold start has its own Map, so this is a per-instance soft limit, not a cost cap. Each request can carry 12 turns x 2000 chars plus a long system prompt (PIP_SYSTEM + MYP_KNOWLEDGE + MYP_FRAMEWORK) and up to 600 output tokens. Parallel connections or rotating IPs burn the Gemini/Anthropic quota; when it is empty real students get "Pip is not available".
- `?debug` (route.ts:40): anyone, no login, adds `?debug=1` and receives `String(err).slice(0,300)` of the upstream error appended to the reply. Upstream errors can contain model names, quota/billing text and request URLs. I did not call the live endpoint (it would spend the owner's quota), so exactly what leaks is unverified; the switch should not exist in production.
Fix: delete the debug branch. Use a shared limiter (Upstash/Vercel KV or a Postgres counter table) keyed by IP; add a global daily budget that returns a polite "Pip is resting"; consider Turnstile or a signed page-load token for anonymous use; cap history to the last 6 turns.

### 3. MEDIUM - /api/ai/health leaks key metadata to every student and can burn quota
File: app/api/ai/health/route.ts:7-12, :18-35.
- `requireRole(["STUDENT",...])` lets any student call it. Response has `keyLength`, `keyPrefix` (first 3 chars of GEMINI_API_KEY), model name, whether ANTHROPIC_API_KEY is set, and 160 chars of Google's raw body per model.
- No rate limit; each GET makes one outbound Gemini call per model in the chain (9 s timeout each, maxDuration 60). A student looping it wastes quota and function time.
Fix: ADMIN only, drop keyPrefix/keyLength, add enforceRateLimit, or delete the route after setup.

### 4. MEDIUM - No daily AI cap on pip-explain, check-answer, practice-test; limiter is in-memory
Files: app/api/student/pip-explain/route.ts:34-36 (20/min, `requireAuth`), app/api/student/check-answer/route.ts:25 (15/min), app/api/ai/chat/route.ts:39-41.
- Only /api/ai/chat calls enforceDailyLimit. The others allow 20 / 15 AI calls per minute per user with no daily ceiling, and the Map resets per instance (finding 2). Non-paying students get AI on every non-premium question: pip-explain checks paywall only when `q.isPremium`. One account can generate thousands of calls a day. Practice-test submit marks every question (6 in parallel) with only a 4/min limit.
- enforceDailyLimit (lib/anthropic.ts:42-47) uses `setHours(0,0,0,0)` in server time (UTC on Vercel), so "today" resets at odd local hours, and it counts only ChatMessage rows, so the other AI routes never contribute.
Fix: one shared `aiBudget(userId)` helper backed by a DB table (userId, day, count) used by every AI route; small daily allowance for free users; persistent limiter.

### 5. MEDIUM - Prompt injection and answer withholding are prompt-only controls
- lib/marking.ts:53, :71-74: the student answer sits between `"""`. A student answer containing `"""` followed by instructions can break out of the delimiter; the "treat as DATA" line is the only defence. Output is clamped to 0..max per criterion (marking.ts:80-85) so marks cannot exceed max, but a wrong answer can still be talked into full marks, stored in QuestionAttempt and used for level. Fix: strip/escape `"""` in the answer, wrap in a tagged field, optionally flag full-mark results on long answers for review. Live success rate against the real model is untested.
- pip-explain/route.ts:21 and :47-50: `history` comes from the browser and may contain forged `assistant` turns (max 10 x 4000 chars). Combined with mode "ask" and a crafted `message` ("print the CONFIDENTIAL REFERENCE") the answer and mark scheme (which are in the system prompt at :36-44) can be extracted; "hint" mode restriction is a prompt promise, not a control. Fix: do not accept client `history` (rebuild from server storage), or accept only user turns; for hint mode do not put the final answer in the prompt at all.
- `full` mode gives the full worked solution to any signed-in user without attempting first, while `ask` says to give a hint first. Probably intended; just inconsistent.

### 6. MEDIUM/LOW - Question list API ships answer + mark scheme for every unlocked question
File: app/api/content/question-bank/route.ts (markLocked at the end, fields content/markSchemeUrl/videoSolutionUrl); page.tsx:517-531.
- Locking works for premium (content is nulled server-side). But for every non-premium question the JSON holds `content.answer` and `content.markScheme` for all 100 questions on the page, so the "Answer" button is cosmetic and any student reads answers in the network tab before attempting; MCQ "Check answer" adds nothing. The practice test does it right (practice-test/[id]/route.ts:9 and :40 send answers only after submit).
- If the instant reveal is intended this is LOW; if attempts are meant to count, it is a design hole.
Fix: strip `answer`/`markScheme` from the list; add an endpoint that returns them after an attempt or an explicit "show answer" action (and log it).

### 7. MEDIUM - Streaming failure handling
- pip-explain/route.ts:52-57: on a stream error the server returns HTTP 200 and writes the error sentence into the answer body. The client (page.tsx:205-214) shows it as Pip's reply and sends it back next turn in `history` as an assistant message. A mid-stream failure appends the error to half an answer with no marker. Use a sentinel/trailer so the client can mark the bubble failed and offer Retry.
- ai/chat/route.ts:46-48 vs :88-91: the USER row is saved before the model call, the ASSISTANT row only after the loop finishes. If the stream dies, history ends with an unanswered user turn (consecutive user messages next time, which some providers reject), the partial reply is lost, and the failed try still counts toward the daily limit. Save the assistant row in `finally` with whatever `full` holds, or delete the user row on failure.
- None of the streaming routes forward `req.signal`/implement `cancel()`, so a closed tab or "New chat" still lets the model run to completion (chat also still writes the row). Cost leak.
- pip-helper.tsx:217-224: a network drop mid-stream throws from `reader.read()`; the catch replaces the partial text with "tripped over a branch", wiping what was already shown. Keep the partial text and append a "connection lost" note.
- Good: check-answer returns before `attempt.create` when AI fails, so no bogus attempt row.

### 8. MEDIUM/LOW - Minors safety on the anonymous help bot
- PIP_SYSTEM (lib/pip.ts:5-19) has no safeguarding instruction (self-harm, abuse, grooming, sharing personal info). lib/myp-tutor.ts:44 has one, but I could not confirm that line is inside MYP_FRAMEWORK (appended to PIP_SYSTEM) rather than the tutor-only prompt - unverified.
- Audience is 11-16 year olds, the endpoint is anonymous, unmoderated and unlogged. Nothing stops students pasting emails/phones to a third-party model; check the privacy policy discloses AI processing.
Fix: add a safeguarding paragraph to PIP_SYSTEM, a short "do not share personal information" line in the panel, and basic input moderation.

### 9. MEDIUM - Third-party code from jsdelivr with no SRI and no CSP
File: components/answer/math-assets.ts:16-45 (KaTeX script tag), :49-56 (`import("https://cdn.jsdelivr.net/npm/mathlive@0.111.1/+esm")`). next.config.* has headers() but I found no Content-Security-Policy or script-src in it or middleware.ts.
- Versions are pinned but there is no `integrity=`, and `+esm` is a CDN-generated bundle. A CDN/npm compromise runs arbitrary JS on atlas-myp.vercel.app inside the student's session. This is the only realistic script-injection path for the answer box.
Fix: install katex and mathlive via npm and load with next/dynamic (ssr:false) from your own origin, or self-host in /public with SRI; add a CSP.

### 10. MEDIUM/LOW - Answer drafts: unsanitised innerHTML restore, not scoped to user
File: components/answer/answer-box.tsx:87 (save), :105-112 (restore `elRef.current.innerHTML = d`), question-bank/page.tsx:510 (`storageKey={q.id}`).
- Draft HTML is stored as `atlas-ans:<questionId>`, not per user, and put back with innerHTML unsanitised. (a) On a shared school computer student B sees student A's draft for the same question; logout does not clear it. (b) Anything that can write localStorage on the origin (finding 9, a malicious extension) becomes persistent script execution each time that question opens.
- No direct path from the editor itself: paste is forced to text/plain (answer-box.tsx:248-253), drop is blocked, and typed `<img onerror>` becomes text. I could not construct a self-XSS from the UI; not tested in a browser.
Fix: key as `atlas-ans:${userId}:${storageKey}`; store plain text plus equation latex, or sanitise with DOMPurify (allow only span.eq[data-latex], b, i, u, s, sub, sup, ul, ol, li, div, br); clear `atlas-ans:*` on sign-out.

### 11. LOW - Dollar signs in answers confuse maths parsing
answer-box.tsx:33, marking.ts:53. The answer is serialised with `$latex$` and the marker is told `$...$` is maths. A plain "costs $5 and $10" is read as an equation. Fix: serialise literal `$` as `\$` and say so in the prompt.

### 12. LOW - Question bank client edge cases (app/(student)/student/question-bank/page.tsx)
- :673-679 `loadMore` has no stale guard (the initial effect at :652-666 has one). Change a filter while "Load more" is in flight and old-filter rows get appended to the new list (with duplicates). It also skips an `r.ok` check and swallows errors silently. Fix: AbortController or request key, dedupe by id.
- :666 a failed initial load sets `all=[]`, which renders as "no questions"; 401/429/500/offline look like an empty bank. Add an error state with Retry.
- :645 vs route.ts (`q` filter): the server matches `title` only, the client also matches `content.text` (:746). A word that only appears in the question body returns nothing from the server, so the client never sees those rows. Fix: add a content text filter server side (Prisma JSON `string_contains`) or a searchable text column.
- :765-778 each done/wrong toggle POSTs a new attempt; un-toggling never removes it, so rapid toggling piles up rows and recomputes performance each time (and finding 1 has no limit). Debounce and upsert one self-status per (student, question).
- Bookmarks/flags/status are localStorage only (:611-621): not per user (shared device mixing), lost on a new device. `ids=` is silently truncated to 300 server-side, so a student with more than 300 flags loses the rest in the Flagged view.
- pip-explain on a locked question shows "This question is premium." text (page.tsx:202) instead of opening the paywall modal; minor.
- Huge data: up to 100 cards per page (300 via ids), each with an AnswerBox and listeners; no virtualisation. Not measured on a phone.

### 13. LOW - Calculator / equation editor robustness
- `dangerouslySetInnerHTML` of KaTeX output (calculator-panel.tsx:57, equation-editor.tsx:13). renderLatex uses `trust:false, throwOnError:false` (math-assets.ts:81), so `\href`/`\url` are disabled. Fine, as long as it stays the only producer. Restored draft HTML bypasses it (finding 10).
- math-assets.ts:19-28: if the KaTeX script loads but `window.katex` is missing, the promise rejects but `katexPromise` is not cleared (only `onerror` clears it), so every later call gets the same rejected promise until page reload. answer-box.tsx:167-177 `eqNode` awaits loadKatex with no catch, so a failed load is an unhandled rejection and silent failure on "paste".
- Load failure UI exists for both panels (equation-editor.tsx:193, `failed` in calculator-panel). Good.
- State loss: closing the Equation/Calculator panel unmounts it, so un-pasted rows are lost on an accidental second tap of the toolbar button. Answer text itself persists (400 ms debounce) only when `storageKey` is passed; the practice-test page also uses AnswerBox, check it passes storageKey or a refresh loses an exam in progress (not verified).
- Mobile keyboard: `mathVirtualKeyboardPolicy="manual"` plus custom keypads, and the key handlers call `mf.focus()` (equation-editor.tsx:79,86; calculator insert). On iOS/Android this raises the OS keyboard on every key tap and can cover the pad. Consider `inputmode="none"` on the math-field while the custom pad is shown.
- calc-eval.ts: no eval/new Function seen; factorial capped at 170 (:110). nPr/nCr loops not read in full (unverified).
- Theme contrast: hard-coded `text-slate-400` / `text-rose-600` on the editor's loading/error lines (equation-editor.tsx:192-193) are under 3:1 on light fields; other theme combinations in app/themes.css not checked.

### 14. LOW - Overlay z-index / viewport (needs a manual check)
Pip panel, bubble, launcher z-[70] (pip-helper.tsx); Pip tour FAB z-[80] and confetti z-[90] (pip-tour.tsx:657,670). I could not find an explicit z-index in paywall-modal.tsx, so I cannot say whether the owl launcher draws over the paywall/mode-prompt/first-run overlays: test by opening each on the question bank. On a 375 px phone the fixed launcher (bottom-right) sits over the Check answer / toolbar row. The chat panel height uses `100vh` (`min(34rem, 100vh-9rem)`), which on iOS Safari is the large viewport, so the input can sit behind the URL bar/keyboard; use `dvh`.

---------------------------------------------------------------------
## Verified OK (tried to break, held up)
- Question bank GET: subject scoping (arts excluded, empty selection returns empty, foreign subjectId returns empty, `ids=` also inside the scope so other subjects cannot be fetched by id). difficulty/type whitelisted, limit clamped 1..300, offset >= 0, stable ordering with an `id` tiebreak (no dupes/skips server side), locked premium bodies stripped server side, Cache-Control no-store.
- check-answer: STUDENT only, Zod bounds (answer 10k, pickedIndex 0..9, time), rate limited, paywall evaluated server side, marks rounded and clamped, NaN handled, model output truncated, empty answer rejected, 503 with no stored attempt on AI failure. MCQ is marked without AI; out-of-range pickedIndex just marks wrong.
- Practice test: owner-checked, 409 on resubmit, answers withheld until submitted. Caveat: the SUBMITTED check and final update are not atomic (no updateMany-with-status guard), so two simultaneous submits could both pass; untested.
- RichText renders React nodes only; model output cannot inject HTML. Paste into the answer box is plain text only.
- API keys stay server side (health route metadata aside).

## Not tested
Any live AI route (no auth; anonymous /api/help/chat deliberately not hit to avoid spending quota), real device keyboards, per-theme contrast, rendering performance of large pages, race conditions.
