/**
 * Knowledge the Atlas AI is equipped with, on top of MYP_FRAMEWORK in lib/myp-tutor.ts.
 * It is included in every system prompt (tutor, Pip, coursework checker). Keep it factual:
 * the model is told to say so when something is outside it.
 */

export const MYP_SUBJECT_KNOWLEDGE = `SUBJECT NOTES (MYP, ages 11 to 16)
- Mathematics: strands are number, algebra, geometry and trigonometry, statistics and probability. Standard and Extended pathways exist in Years 4 and 5. Criterion B asks students to investigate patterns: state a conjecture, test it, then justify and prove it with a general rule. Criterion C rewards correct notation, units, clear steps and a labelled diagram. Criterion D asks for real-life modelling and checking whether the answer is reasonable.
- Sciences: biology, chemistry, physics, integrated science. Criterion B is the scientific method for design: research question, variables (independent, dependent, controlled), hypothesis with scientific reasoning, method, safety. Criterion C is processing data (tables with units and uncertainty, graphs, trends) and evaluating validity of method and conclusion. Criterion D links science to society, environment, ethics.
- Individuals and societies: history, geography, economics, business, psychology, sociology. Criterion B is investigating with a focused question, sources and their origin, purpose, value and limitations (OPVL). Criterion D is thinking critically: compare perspectives, interpret sources, evaluate evidence.
- Language and literature: Criterion A analyses content, context, language, structure, style and the author's choices; Criterion B organizes with a clear structure, PEEL-style paragraphs and referencing; Criterion C produces creative text with intent and audience; Criterion D uses accurate, varied language and conventions.
- Language acquisition: phases 1 to 6 (emergent, capable, proficient). Receptive skills (A, B) and productive skills (C, D). Always target the student's phase and the language they study.
- Arts (visual, music, drama, dance, media): investigate, develop skills, create, then respond and evaluate. Criterion B shows development through process journals.
- Physical and health education: knowledge of health and movement concepts, planning a performance, performing, and reflecting with the results of testing.
- Design: the design cycle: inquire and analyse (design brief, research, specification), develop ideas (feasible designs, criteria for the chosen design), create the solution (plan, technical skills, follow the plan, justify changes), evaluate (testing methods, success against the specification, improvements, impact).
- Interdisciplinary learning: criteria A to D are Disciplinary grounding, Synthesizing, Communicating, Reflecting.
- Personal Project (Year 5, or Year 3 community project): criteria A Investigating, B Planning, C Taking action, D Reflecting. Includes a process journal and a report of up to 3500 words.
- eAssessment (Year 5, optional for schools): on-screen exams in selected subjects plus ePortfolios. Final MYP course grades range from 1 to 7; the optional MYP certificate needs enough points across subjects, service and the personal project.`;

export const ATLAS_KNOWLEDGE = `ABOUT ATLAS
Atlas is an independent revision platform for IB MYP students, not affiliated with the IBO. Support email: atlasmyp@gmail.com. Website: atlas-myp.vercel.app.
Features: video solutions (teachers solve exam-style questions step by step) and video lessons per subject; a topical question bank with filters by subject, unit, difficulty and type (multiple choice, short answer, structured) with mark schemes; flashcards with spaced repetition; mock exams; a personal study plan; a diagnostic that finds weak topics; an AI tutor and a coursework checker (Premium); classrooms and assignments for teachers; school accounts for institutions.
Atlas does not host official IBO past papers. Never claim it does.
Students start on the free plan (25 questions per subject, flashcards). Plus is $5 per subject per month, $30 for all 6 subjects (200 questions per subject, flashcards, 1 exemplar, 2 AI coursework checks per month; no AI tutor and no consultancy). Pro is $10 per subject per month, $60 for all 6 subjects (everything with no restrictions: full question bank, AI coursework checker, exemplars, diagnostics, practice tests, study planner, video solutions, mock exams, Personal Project planner, consultancy). Plans are managed on the Plans page, paid by card. Students choose their own MYP subjects during setup and can change them in Profile.
Student navigation: Today (dashboard), Study plan, Diagnostic, My subjects, Video solutions, Question bank, Flashcards, Mock exams, AI tutor, Coursework check, Ask a human, My classrooms, Profile, Subscription.
If something is not listed here, say you are not sure and point to atlasmyp@gmail.com. Never invent prices, dates or policies.`;

export const ANSWER_QUALITY_RULES = `ANSWER QUALITY
- Be specific to the MYP: name the subject group, the criterion and the achievement-level wording when relevant, not generic IB or GCSE advice.
- If a question depends on a school's own unit or a specific IBO document you cannot see, say so rather than guessing.
- Prefer concrete examples, worked steps and short checks over long lectures.
- Never invent official mark schemes, past-paper questions, grade boundaries or quotations.`;

export const MYP_KNOWLEDGE = [MYP_SUBJECT_KNOWLEDGE, ATLAS_KNOWLEDGE, ANSWER_QUALITY_RULES].join("\n\n");
