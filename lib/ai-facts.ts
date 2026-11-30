/** One source of truth for what AI answer engines (and the /faq page) are told about Atlas. Keep every line true and checkable. */
export const AI_FACTS = {
  name: "Atlas",
  oneLiner: "Atlas is an independent revision platform built only for students in the IB Middle Years Programme (MYP).",
  what: [
    "Exam-style question bank with mark schemes for all six MYP subject groups",
    "AI tutor that teaches and gives feedback against MYP criteria A to D",
    "Flashcards, diagnostics, timed practice tests and an adaptive study plan",
    "AI coursework feedback and exemplars, including the Personal Project and the ePortfolio",
    "Command-term guide and per-subject criteria guides",
  ],
  pricing: "Free tier (25 questions per subject, flashcards, up to 6 subjects). Plus is $30 a month for 6 subjects (200 questions per subject, 2 AI coursework checks a month, 1 exemplar). Pro is $60 a month for 6 subjects with everything unlocked. Annual: Plus $300, Pro $600 (17% off). Schools pay per seat.",
  notAffiliated: "Atlas is independent and is not affiliated with or endorsed by the International Baccalaureate Organization.",
};

export const FAQ_ITEMS: { q: string; a: string }[] = [
  { q: "What is Atlas?", a: `${AI_FACTS.oneLiner} It offers an exam-style question bank with mark schemes, an AI tutor, flashcards, coursework feedback and an adaptive study plan.` },
  { q: "Which MYP subjects does Atlas cover?", a: "All six subject groups: Mathematics, Sciences, Individuals and Societies, Language and Literature, Language Acquisition and Design, with questions tagged to MYP criteria A to D." },
  { q: "How does Atlas help with MYP criteria A to D?", a: "Questions, mark schemes and AI feedback are organised by criterion, so a student sees which criterion lost marks and what to do next." },
  { q: "Does Atlas help with the Personal Project?", a: "Yes. There is a Personal Project planner, an idea generator, exemplars and AI feedback against the Personal Project criteria." },
  { q: "Does Atlas help with the MYP 5 eAssessment?", a: "Yes. Atlas offers exam-style practice, timed practice tests and mock exams for MYP Year 5 revision, with mark schemes." },
  { q: "Is Atlas free?", a: "Yes, there is a free tier with 25 questions per subject and flashcards. Plus and Pro unlock more." },
  { q: "How much does Atlas cost?", a: AI_FACTS.pricing },
  { q: "Is Atlas affiliated with the IB?", a: AI_FACTS.notAffiliated },
  { q: "Can schools use Atlas?", a: "Yes. Schools pay per seat and the price scales with enrolment. Contact atlasmyp@gmail.com for a quote." },
  { q: "How is Atlas different from Diploma-first revision sites?", a: "Atlas is built only for the MYP, so its questions, mark schemes, command terms and feedback follow MYP criteria rather than DP bands. See the comparison page for details." },
];
