# 49 - Legal text vs code: Terms, Privacy, consent, deletion (read-only review)

Scope: app/(public)/terms/page.tsx, privacy/page.tsx, components/marketing/legal-page.tsx, signup page + /api/auth/signup, lib/email.ts, lib/welcome.ts, /api/account/delete + unsubscribe, prisma schema, lib/storage.ts, AI routes, cookies/localStorage. Live site not fetched (code review only).

I am not a lawyer. This is an engineering comparison of what the text says against what the code does. Everything marked "LEGAL REVIEW" needs a qualified person (ideally with UK/EU and COPPA experience) before launch to minors.

Counts: CRITICAL 1, HIGH 7, MEDIUM 8, LOW 4.

---

## CRITICAL

### C1. Account deletion does not erase uploads; the Terms promise it does (StoredFile has no owner)
- Terms s9 (terms/page.tsx:68): deletion "permanently removes your profile, progress and uploads". Privacy s7 (privacy/page.tsx:59): "we remove or anonymise your personal data".
- Code: app/api/account/delete/route.ts:30 does only `prisma.user.delete(...)`. Cascades in schema.prisma remove rows (CourseWorkSubmission, etc.), but `fileUrl` is a plain string (schema.prisma:553, 605, 688, 722) with no FK. The actual bytes live in `StoredFile` (schema.prisma:788: key, mime, size, data, createdAt; no userId). lib/storage.ts:66-74 stores them under keys like `coursework/<uuid>.pdf`. Nothing deletes them on account deletion. They are orphaned in Neon forever. Student coursework (children's schoolwork, possibly with names, faces in basketball/hoop video, teacher comments) therefore survives deletion. On local-disk mode the same happens to ./uploads.
- Not reachable by URL after deletion unless someone holds the key (the file route requires any logged-in user and has no owner check, see C1b), but the data is retained, so the statement is false.
- C1b (related, HIGH on its own): app/api/files/[...key]/route.ts:13-21 only calls `requireAuth()` and then serves any key. Keys are random UUIDs so this is unguessable but not access-controlled; any logged-in user who obtains a key (shared link, leaked in a classmate message, browser history) can read another student's coursework. Privacy s8 says "access to production data is restricted". Add an owner check.
- Fix (code): (1) add `ownerId String?` + `@@index` to StoredFile, set it in saveFile (pass userId); (2) in delete route, before `user.delete`, collect all fileUrl values (CourseWorkSubmission, AssignmentSubmission, ConsultancyRequest, PracticeTest/Exemplar uploaded by user) and `deleteMany({ where: { key: { in: keys } } })` or `where: { ownerId }`, inside a `$transaction`; for the local driver also `unlink`. (3) one-off script to find existing orphans: StoredFile keys not referenced by any fileUrl.
- Fix (text) until code ships: change s9 to "removes your profile and progress; uploaded files are deleted within 30 days".

---

## HIGH

### H1. Delete also cancels the Stripe subscription but never deletes/anonymises the Stripe customer; and deleting a teacher destroys other users' data
- delete/route.ts:25-28 cancels the subscription but leaves the Stripe customer (name, email, payment methods) in Stripe. Stripe must keep some records (tax/legal), which the policy only vaguely covers.
- Privacy s7 should say: "We keep payment records at Stripe as required by law."
- Teacher/institution deletion: Classroom.teacher is `onDelete: Cascade` (schema.prisma:247), so deleting a teacher cascades Classroom -> ClassEnrollment, Assignment -> AssignmentSubmission, Attendance, Announcement. Students silently lose their submissions and grades. Terms s9 says nothing. Either block deletion while a teacher owns classrooms, or transfer/orphan the classroom (`onDelete: SetNull` plus nullable teacherId) and warn in the confirmation UI.
- Also not deleted: `OtpCode` rows (keyed by plain email, schema.prisma:819-830, no cleanup job found; codeHash only, but email retained indefinitely), Stripe customer, server logs (Vercel), emails already sent (Gmail Sent folder).
- Fix: in the delete transaction also `otpCode.deleteMany({ where: { email } })`; add a scheduled cleanup of OtpCode older than 24h; call `stripe.customers.del` only if no legal-hold need, else document it.

### H2. Age gate is a self-declared checkbox that conflates two different things; real consent for under-13s is not collected
- signup/page.tsx:179: "I am 13 or older, or I have a parent or guardian's permission". Any 11-year-old can tick it. There is no parent email, no verification, no DOB, no country. Server just stores `ageConfirmedAt` (signup/route.ts:44, 76). Terms s2 and s7 and Privacy s5 say under-13 needs parent/guardian/school approval, but the code has no flow for it, so the text promises a control that does not exist.
- Privacy s5 says "designed for students aged roughly 11 to 16". Targeting 11-12 year olds means COPPA (US, under 13: verifiable parental consent before collecting personal info), UK GDPR (age of consent 13), EU GDPR Art 8 (13 to 16 depending on member state: e.g. Germany 16, Ireland 16, France 15, Spain 14, Italy 14, Netherlands 16, Belgium 13), India DPDP (under 18, verifiable parental consent, no tracking/targeting), plus the ICO Children's Code (UK, up to 18).
- The "or school" route is the only defensible low-effort path (COPPA allows school-authorised consent for educational use; UK/EU still need the school as controller). But the signup form is open to individuals, not school-only.
- Fix options (pick one, LEGAL REVIEW): (a) Simplest: set minimum age to 13 in text and checkbox ("I am at least 13") and drop the "or guardian permission" for independent signup; under-13 only via school-created accounts. (b) Add a DOB or "year of birth" field and, if under 16 (or country threshold), require a parent email, send a consent link, and lock the account (`ageConfirmedAt` null, `parentConsentAt` set) until clicked. Store `parentEmail`, `consentAt`, `consentVersion`.
- Suggested checkbox wording: "I am at least 13 years old. (If you are under 13, ask your school to set up your Atlas account.)" Plus a second line if you keep the guardian route: "I am under 16 and my parent or guardian has agreed to the Terms and Privacy Policy on my behalf."

### H3. Google sign-in bypasses terms, age and OTP consent capture entirely
- lib/auth.ts:55-60 enables GoogleProvider (when env set) with PrismaAdapter. Users created through the adapter get `termsAcceptedAt = null`, `ageConfirmedAt = null`, `termsVersion = null`. The signup checkboxes are only on /signup. Result: accounts with no recorded acceptance of terms/age, with a student trial possibly never applied (no role-specific create), and role defaults to STUDENT.
- Task list shows "Google login + terms/age" (#38) still pending, consistent with this.
- Fix: in `events.createUser` or a post-login gate, redirect users with `termsAcceptedAt == null` to a consent page that records both checkboxes before any data page loads (enforce in middleware). Keep Google disabled in production until done. Also disclose Google as a sign-in provider in Privacy s6 and s3.

### H4. Privacy policy does not name the AI providers, and the code uses two (Gemini and Anthropic) plus an unauthenticated AI endpoint
- Privacy s3 says "our AI provider" and s6 "AI model providers". Code: lib/gemini.ts (Google Gemini REST, key via env) and lib/anthropic.ts (Anthropic SDK), chosen at runtime in lib/pip.ts:37,54. Calls go to generativelanguage.googleapis.com. Student text, PDFs (base64 coursework, coursework-check/route.ts:61-63) and profile details are sent.
- "We ask providers not to use this data to train their models where their terms allow": cannot be verified from code. The Gemini API free tier terms allow Google to use prompts for product improvement and human review; the paid tier does not. If GEMINI_API_KEY is a free-tier key, the sentence is misleading for children's data. Verify the key's billing tier in Google AI Studio. (Not verifiable here.)
- /api/help/chat/route.ts:18-22 is open to unauthenticated users, rate-limited only by IP; those anonymous messages also go to the AI provider. Privacy s3 only talks about "use the AI tutor" by account holders.
- AI processing for minors also needs: a statement that output is machine-generated, human review is not guaranteed, no solely-automated decisions with legal effect (UK/EU GDPR Art 22). Estimated grades are shown to students; Terms s11 covers this partly.
- Fix text (Privacy s3): "Messages and files you send to Pip or the coursework checker are processed by Google (Gemini) and Anthropic (Claude), our AI providers, who act on our instructions. We use paid-tier/API terms under which your content is not used to train their models. Messages typed into the public help chat are also sent to these providers. We store your tutor chat history in your account until you delete it."

### H5. Email: no unsubscribe link, no lawful basis, and legal wording for "unsubscribe" is misleading
- lib/email.ts: welcomeEmail (line 154-174) and otpEmail (176+) have no unsubscribe link, no sender postal address, no privacy link. Welcome email is transactional-ish, but the Terms (s9) and account page promise "marketing email", and the schema has `marketingOptOut`. No marketing emails exist in code yet (grep found only welcome.ts using marketingOptOut), so there is no CAN-SPAM/PECR exposure today, but the first marketing send will need: a one-click unsubscribe link (RFC 8058 List-Unsubscribe header, required by Gmail/Yahoo bulk sender rules), physical address (CAN-SPAM), prior opt-in (PECR/GDPR: consent needed for marketing to individuals, opt-out only allowed via soft opt-in for existing customers' similar products, and not for under-16s without care).
- Bug-level: welcome.ts:24 skips the welcome email if `marketingOptOut` is true. A welcome email is service mail, not marketing; but more importantly the opt-out defaults to false (opt-out model), so every user, including children, is marketing-eligible by default with no consent recorded. Under UK PECR/EU ePrivacy this is only OK for a soft opt-in to customers, never for children's marketing.
- Terms s9 conflates "unsubscribe" with "cancel your paid plan". account/page.tsx:116 and unsubscribe/route.ts:8-14 implement exactly that: one click on "Unsubscribe" silently sets Stripe `cancel_at_period_end`. Users clicking to stop emails lose their plan. That is a consumer-protection and UX defect (unexpected cancellation).
- Fix: split into two buttons ("Stop marketing emails" -> only `marketingOptOut=true`; "Cancel subscription" -> Stripe). Change marketingOptOut default to true for under-18/unknown age, or add a separate `marketingConsentAt` checkbox at signup (unticked). Add to every non-OTP email footer: "You are receiving this because you have an Atlas account. Manage email preferences: {base}/account. Atlas, [registered address]." Add List-Unsubscribe headers once marketing starts.
- Lawful basis statement missing in Privacy: add the table below (see Section "Missing sections").

### H6. No cookie/local-storage disclosure matches reality; no consent banner; `atlas-did` is a persistent device identifier set without notice
- Privacy s6 (privacy/page.tsx:53): "a secure session cookie ... and a small amount of browser storage for preferences such as theme and ticked study-plan tasks. We do not use advertising or cross-site tracking cookies."
- Actual: components/shared/device-id.tsx sets `atlas-did` (random 128-bit id, 400-day max-age, SameSite=Lax) on every first visit for every visitor, logged out included, to enforce the 3-device limit. Not mentioned, not "strictly necessary" for a visitor who has not logged in. Under UK PECR/EU ePrivacy a persistent identifier needs consent unless strictly necessary for a service the user asked for; for logged-out visitors it is not. Also cookie is not HttpOnly (set via document.cookie) and stored device IP/label in UserDevice (schema.prisma:832-845; lib/auth.ts:80 stores IP) - IP and device label retention is not disclosed. Also the 400-day max is the Chrome cap, not necessarily proportionate.
- localStorage keys found: atlas-perf, atlas-palette, atlas-first-run, atlas-intro-v2, atlas-classic, theme, atlas-greet, atlas-fact, atlas-plan-checked, atlas-qb-panel, pip-pos, pip-hidden, pip-greeted, atlas-ans:* (answer drafts, can contain student work!). "Streak" state is DB-side (ActivityEvent), not local. All are first-party functional; arguably exempt if user-requested, but atlas-ans:* holds draft answers on shared school computers and is never cleared on logout (not verified; clear on signOut).
- Third-party request at page load: app/layout.tsx:45-49 loads fonts from fonts.googleapis.com / fonts.gstatic.com for every visitor. Sends visitor IP to Google. Germany (LG Munich 2022, EUR 100 damages) held this unlawful without consent. Also desmos and YouTube/Vimeo embeds (lib/video-embed.ts, math-assets.ts) are loaded for students: these set third-party cookies. Privacy s6 claims no cross-site cookies; YouTube embeds can set them unless youtube-nocookie.com is used (not verified which domain video-embed.ts emits; check).
- Fix: (1) self-host fonts via next/font/local or copy files to /public; (2) use youtube-nocookie.com and click-to-load for video; (3) set `atlas-did` only after login/signup (move DeviceId into the authed layout) so it is plainly "strictly necessary"; (4) rewrite Privacy s6.
- Suggested wording: "Cookies and similar technologies. We use only what Atlas needs to work: (a) a session cookie that keeps you signed in; (b) a device cookie (`atlas-did`, up to 13 months) that holds a random code so we can enforce the three-device limit on your account; we also store the approximate device name and IP address with it; (c) browser storage for your theme, palette, performance mode, tutor window position and unsent answer drafts. We do not use advertising, analytics or tracking cookies. Embedded videos and the calculator load from YouTube/Vimeo/Desmos only when you open them and may set their own cookies." Then no banner is needed if true. If any analytics is added later, add a consent banner first.

### H7. Children's code compliance gaps (UK Children's Code, GDPR-K) that contradict "we keep data collection to what the service needs"
- Evidence of collection beyond need: IP + device label per login (UserDevice), IP for rate limiting, full AI chat history (ChatMessage, stored indefinitely, no retention cap besides one deleteMany at ai/chat/route.ts:26 which clears on conversation reset), activity events, student classroom attendance. No retention limits (see M3).
- No DPIA/age-appropriate design evidence, no default-high-privacy settings statement, no children-friendly plain-language summary, AI chat for minors lacks a stated safeguarding route beyond "tell a trusted adult". Terms s5 says "Classroom and community features may be monitored by teachers and administrators", but nothing tells students/parents what teachers can see in AI chat (privacy s4 says classroom activity, grades, progress only). Confirm teachers cannot read ChatMessage; if they can, disclose.
- Terms s5 asks users not to share personal details with Pip but Pip stores everything.
- Fix: LEGAL REVIEW for DPIA + Children's Code self-assessment. Add a short "For students" box at top of Privacy: "We collect your name, email and school work to run Atlas. We never sell it or show ads. Your teacher sees your classroom work, not your private tutor chats. You or your parent can ask us to delete everything any time."

---

## MEDIUM

### M1. Governing law is a placeholder
- terms/page.tsx:108: "The governing law and courts will be those of the country in which the Atlas operator is established" - no operator, country or address named. Unenforceable and unclear; also no named legal entity anywhere (footer: "(c) 2026 Atlas", footer-html.ts). GDPR Art 13 requires controller identity and contact; privacy page has only a gmail address (legal-page.tsx:3 `atlasmyp@gmail.com`).
- Fix: Add "Operator: [Legal name], [registered address], [country], company/registration no." in both pages and in the email footer. Wording: "These terms are governed by the laws of [England and Wales]. The courts of [England and Wales] have non-exclusive jurisdiction. If you live elsewhere you keep any mandatory consumer rights and may bring proceedings in your local courts." LEGAL REVIEW (choose jurisdiction; consider whether an EU/UK representative is needed under Art 27).

### M2. Terms and Privacy pages contradict code/each other
1. Date mismatch: legal-page.tsx:4 `LEGAL_UPDATED = "27 October 2026"` but lib/terms.ts `TERMS_VERSION = "2026-11-01"`, shown at the foot of Terms (terms/page.tsx:113). Both Terms and Privacy show the same "Last updated" even though only Terms has a version. Fix: single source; add PRIVACY_VERSION.
2. No re-acceptance flow: Terms s14 says continued use = acceptance, and TERMS_VERSION is stored, but nothing compares `user.termsVersion` to the current version (grep: only signup writes it). For material changes to children's terms, continued use is weak consent.
3. Terms s3 "No card is needed" - consistent with code (trialEndsAt, no checkout). But checkout/route.ts:40 `trial_period_days` also exists for Stripe plans: a second trial may start at checkout. Clarify "one trial per account".
4. Terms s8 says "Do not ... create accounts with fake or disposable email addresses"; code enforces a "real domain" check (checkRealEmailDomain), fine. s8 says a verification code is emailed; matches. "Every login if you turn on 2-step" matches.
5. Terms s7 "Deleting your account ... permanently removes ... uploads" - see C1.
6. Privacy s1 omits data actually stored: IP/device label/device id (UserDevice), 2FA flag, terms version and timestamps, notifications, achievement/streak data, personal-project plans, OTP hashes. Privacy s1 "basic logs such as IP" - fine, but add devices.
7. Privacy s9 says "We will respond within a reasonable time" - GDPR requires one month. Fix: "within one month (45 days for California residents)".
8. Privacy mentions "consultancy requests" and attendance; Terms never explains consultancy (human review of student work by a consultant, `assignedConsults`). If real people read student work, the policy must say who.

### M3. Retention is "while your account is active" - not a retention schedule, and backups claim unverified
- Privacy s7: "Backups are overwritten on a regular cycle." Neon retains point-in-time history per plan (default 6h free to 7 days or more paid); not verifiable from code. Set a concrete statement or remove.
- No jobs exist (no cron, no vercel.json, no deleteMany of old records) for: inactive accounts, expired OtpCode, revoked UserDevice rows, old ChatMessage, unverified abandoned signups (signup/route.ts:25-29 lets a new person take over an unverified account but never deletes it), activity events.
- Fix: add a Vercel Cron: delete unverified users older than 7 days; OtpCode older than 1 day; ChatMessage older than 12 months; UserDevice revoked older than 90 days; consider deleting accounts inactive 24 months with an email warning. Then state them in Privacy s7: "Unverified sign-ups: 7 days. Tutor chats: 12 months. Inactive accounts: 24 months. Payment records: as legally required (typically 6-7 years)."

### M4. International transfers and processors list incomplete
- Privacy s6/s9 lists "Vercel, Neon, Stripe" and "email delivery and AI model providers" generically. Real list from code: Vercel (hosting, US), Neon (Postgres, region unknown - check project region), Stripe, Google Gemini API (US), Anthropic API (US), email provider: lib/email.ts supports Resend (US) or SMTP (Gmail per brief; Gmail SMTP for transactional mail to students is also a Google Workspace/consumer ToS risk: consumer Gmail has ~500/day limit and is not a DPA-covered processor unless Workspace), Google Fonts (visitor IPs), Google OAuth (if enabled), Desmos/YouTube/Vimeo embeds.
- International transfer paragraph is boilerplate and does not name the mechanism. Fix: "Your data is stored in [region, e.g. EU (Frankfurt)/US East] and processed by our providers in the United States. Where UK/EEA data is transferred we rely on the EU-US Data Privacy Framework / UK Extension (where the provider is certified) or Standard Contractual Clauses plus the UK IDTA/Addendum." Verify each provider's DPF certification and DPA signing (Vercel, Neon, Stripe, Google, Anthropic all offer DPAs; you must accept them). LEGAL REVIEW.
- Add a processor table (name, purpose, location) in Privacy.

### M5. Refund / consumer-law wording is thin and partly unlawful in EU/UK
- Terms s3 (terms/page.tsx:34): "Unless the law gives you a right to a refund, payments already made are not refundable." Acceptable as a baseline, but missing: 14-day cooling-off for distance contracts (UK Consumer Contracts Regs, EU CRD) and the requirement to obtain the user's express request/acknowledgement that digital content supply starts immediately and the right to cancel is lost once started. Checkout is hosted by Stripe (checkout/route.ts) with no such consent line. Also auto-renewal rules (UK DMCC Act 2024 subscription regime from 2026, US ROSCA/state auto-renewal laws, e.g. California): need clear pre-contract info, reminder before renewal after free trial, easy cancel. Stripe `trial_period_days` at checkout converts to paid without reminder email (code has none).
- Customers who are minors: contracts with under-18s may be voidable; payments realistically by parents. Terms should say "If you are under 18, you must have a parent or guardian's permission to buy a subscription."
- Fix wording (s3): "You can cancel within 14 days of first subscribing for a full refund unless you have used paid features, in which case we refund pro rata [or: you agree we start immediately and lose the right to cancel once the digital content has begun]. After that, payments are non-refundable except where the law requires. We will email you before a free trial or annual plan renews." Add checkout consent_collection / custom text in Stripe: `consent_collection: { terms_of_service: 'required' }` and `custom_text.submit.message`. LEGAL REVIEW.

### M6. Copyright of past papers and third-party content is asserted without a basis
- Terms s9 (terms/page.tsx:74): "Past papers and other third-party materials remain the property of their owners and are provided for educational use." The site hosts PastPaper rows (schema 401) and uploaded files, Exemplars (student coursework from others, schema 546) and Books. IB past papers/eAssessment materials are copyright IBO; "educational use" is not a licence. If these are actual IBO papers (not school-authored or MYP sample material written by you) this is infringement risk, and the disclaimer does not cure it. Exemplars of other students' coursework also need that student's/parent's consent and a de-identification step; privacy policy does not cover them.
- No notice-and-takedown / DMCA / copyright contact. Fix: add a section "Copyright complaints: email [address] with the work, URL and your contact details; we will remove it promptly" and a repeat-infringer line. Confirm each past paper's licence source; record `source` and `licence` fields in PastPaper; add admin warning in upload UI. LEGAL REVIEW.

### M7. IB trademark disclaimer: good start, three small gaps
- Present in Terms s1, footer, and emails (lib/email.ts:62; footer-html.ts). Missing on the pricing/landing hero where "MYP" is used commercially (not verified), and the disclaimer says IB names "are used only to describe the programme" - fine (nominative fair use) but do not use the IB logo or "Official" language. Add "Not an IB-approved resource" phrase and avoid "IB-approved" claims anywhere in marketing copy (grep marketing for "official", "approved": no hits found, good). Wording: "International Baccalaureate, IB and MYP are registered trademarks of the International Baccalaureate Organization, which has not reviewed or endorsed Atlas." LOW.

### M8. AI output claims and safety text for minors
- Terms s11 says estimated grades are study aids, but the UI shows predicted grades per criterion (coursework check). Add the sentence beside each result in-app, not only in Terms. Add an "AI can be wrong" line under Pip chat input (not verified whether present). Also for personal project/coursework, Terms s4 discourages AI-written work, but the product helps with drafts: ok, keep. MEDIUM-LOW.

---

## LOW

- L1. Privacy has no "Data controller" identity or DPO/representative contact; no right to withdraw consent, no right to complain to named authority (ICO, EU DPA), no mention of automated profiling (PerformanceProfile, DiagnosticReport is profiling of children; GDPR Art 13(2)(f) requires meaningful info on logic). Add one sentence.
- L2. Privacy/Terms are each just 12-15 plain sections rendered by LegalPage with no anchors for sub-points and no print/PDF or version archive; keep dated archive of previous versions as proof of what each user agreed (store `termsVersion` is done; keep old texts in git/CMS).
- L3. Signup checkboxes: terms and age are separate (good; unticked by default - verified no `defaultChecked`), server-enforced with `z.literal(true)` (validation.ts:16-17, good). But the 2-step login checkbox is bundled in the same group; fine. The "or school" route is not selectable (no school code field for students).
- L4. contact: single personal-looking Gmail address as the only legal/privacy/safeguarding/DMCA contact; no response-time promise. Use a role mailbox on your own domain (privacy@, safety@) and state a response time. Also SMTP from a consumer Gmail account makes "no-reply" mails look unprofessional and risks SPF/DKIM alignment failures for deliverability.

---

## Missing sections / things to add (checklist)

1. Controller identity and address; EU/UK representative if applicable. (GDPR Art 13)
2. Lawful bases table. Suggested content:
   - Account, learning profile, classroom, billing: contract (Art 6(1)(b)).
   - Security logs, device limit, fraud/abuse, rate limiting: legitimate interests (6(1)(f)).
   - AI tutor processing: contract; for under-16 where consent applies, parental consent.
   - Marketing email: consent (opt-in) for children.
   - Tax records: legal obligation.
3. Retention table (see M3).
4. Processor/sub-processor table with locations and transfer mechanism (see M4).
5. Children's section rewritten per H2/H7, with parent contact route and parental review/deletion rights.
6. Data subject rights with one-month timeline, how to exercise (in-app export does not exist: no "download my data" feature found; /api/account has only profile GET/PATCH; build one or state "email us"). Also CCPA/CPRA "we do not sell or share" statement (Privacy already says do not sell; add "share" for cross-context advertising and a California notice if US users).
7. Complaint authority; withdraw-consent statement; automated-decision statement.
8. Copyright/takedown procedure (M6).
9. User content licence (Terms s9 does cover storing/processing; add that Atlas does not use student work for marketing or model training).
10. Teacher/school responsibilities: when a school enrols students, who is the controller? Currently contradictory ("Schools ... responsible for obtaining consents", Privacy s5). Add a Data Processing Addendum offer for schools (UK/EU schools will ask for DPA). LEGAL REVIEW.
11. Safeguarding/reporting statement and law-enforcement disclosure policy.
12. Termination for under-age accounts and what happens to data (delete within 30 days).
13. Email footers and in-app footer with operator address.

## Things that are fine (verified)
- Signup consent checkboxes are unticked by default and enforced server-side; terms version and timestamps are stored (signup/route.ts:44-46, 76-78).
- Account deletion requires emailed OTP + typed DELETE; cascades remove most DB rows; Stripe subscription cancelled.
- No advertising or analytics scripts found in app/layout.tsx.
- IB non-affiliation statement appears in Terms, footer and emails.
- Passwords hashed with bcrypt cost 12; OTPs stored hashed.

## Needs real legal review (list)
Operator/entity and governing law; age of consent and COPPA/GDPR-K design (H2); AI provider terms and training use for minors (H4); cookie/PECR position for atlas-did and Google Fonts (H6); lawful bases and marketing consent for children (H5); international transfer mechanisms and DPAs with each provider (M4); refund/cooling-off/auto-renewal wording and minors' contracts (M5); copyright licensing of past papers and student exemplars (M6); school-as-controller structure and DPA (checklist 10); DPIA and Children's Code self-assessment (H7).

## Priority order of work
1. C1 (delete orphan files + owner check on files route) and fix Terms s9 text meanwhile.
2. H3 (Google signup consent) and H2 (age gate decision).
3. H5 split Unsubscribe from Cancel plan (a real UX defect today).
4. H6 self-host fonts, move atlas-did after login, rewrite cookie section.
5. H4/M4 name the providers, check Gemini tier, sign DPAs.
6. M1 operator + governing law; M3 retention jobs; M5 refund wording.
