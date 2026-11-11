# Brief (batch 2): more past-paper-style MYP questions for Atlas - NO REPETITION

Bash path of the Atlas folder: /sessions/dreamy-funny-mendel/mnt/Atlas (Windows: C:\Users\affan\Downloads\Atlas).
First read `question-bank/build/PP-AGENT-BRIEF.md` (quality rules - all still apply), `question-bank/PAPER-PATTERNS.md` (your subject section) and `question-bank/build/pp_common.py`.
Examples of the finished style: open `question-bank/build/pp-parts/` and read 2 questions of the same task type for your subject (python one-liner printing q['text'] and q['markScheme']).

## What is different in batch 2
- The bank already holds ~4000 questions. Yours must NOT repeat any context, scenario, data set, source, text or skill-combination already there or in another agent's batch. `pp_common.PP()` now rejects a stem that is too similar (4-gram overlap > 45%) to anything in the bank and to earlier questions in your run - if it raises, rewrite that question with a new scenario (do not just change numbers).
- Other agents work in parallel on other slices. To avoid colliding, stay INSIDE your assigned slice (topics/areas/themes given in your prompt) and pick contexts that are unusual and specific to your slice (named places, specific technologies, specific events). Do not reuse the same setting twice in your set.
- Write generator `question-bank/build/pp2_<key>.py` (sys.path.insert to its folder, `from pp_common import PP, part, write`), ending with `write("<outfile>.json")`; it writes to `question-bank/new/`. Run it from `question-bank/build/`. Validate: `python3 -I build/validate_pp.py new/<outfile>.json` from `question-bank/`. Must print OK. IDs are auto-assigned and renumbered at merge.
- Keep the final report under 80 words: file, count per task/difficulty, any weakness.
- Build in several chunks if long (write data in separate part files then a driver) but only ONE output json.

## Task specs (use the one named in your prompt)
- A-SET (Maths): one context stem, 3-5 parts, 6-12 marks total, criterion A with some C (select-and-justify with lettered options in the part text; complete missing values; show that then hence).
- D-REALLIFE (Maths): 15-20 marks, global_context=..., long data stem, 5-8 parts: summarise/estimate, model, solve, interpret, validity comment, compare-and-justify (C). Tag D (application) and C (justify/communicate).
- B-INVESTIGATION (Maths): 28-33 marks, pattern investigation with a stem table (stages 1-3, ? for 4-5), 9-11 parts: complete table, describe pattern, general rule in n, verify, predict, solve for n, justify/prove (C), extension with second rule, compare, limitation. Tables must match the rule. Use a pattern family not used before (check stems in pp-parts).
- A-CONTEXT (Sciences): one real-world context, 4-7 lettered parts of 1-3 marks, 8-14 marks, criterion A (select with options in text, state, calculate with formula and sig figs, explain, suggest, describe, complete table).
- B-INQUIRY (Sciences): 16-21 marks, a student investigation; parts: research question (1), classify variables (3), If/Then/Because hypothesis (3), equipment select (1), range/repeats (2), hazard+precaution (2), extension variable (3), plus one extra part (2-3). Criterion B.
- BCD-INVESTIGATION (Sciences): 17-20 marks; stem with a small consistent data table (compute in Python); parts: design a method (6-9, required inclusions list, B), process data (2-3), describe trend (C), validity/reliability (3, C), conclusion with data (3, C), evaluate and improve (3, D), societal/environmental implication (2-3, D).
- H-Q1 (Humanities): exactly 6 marks: (a) 2m identify/list two, (b) 4m explain. Criterion A.
- H-RESEARCH: 6-12 marks, statement of inquiry + scenario; formulate RQ (2, B), justify (4, B), plus varied extras (identify sources 2, explain how source helps 3-4, outline challenge 2, interviewees 2).
- H-SOURCES: 6-8 marks, ORIGINAL sources you write (~90-140 words; type/role/date attribution only; no invented quotes from real named people; label invented data), lead-in sentence of 18+ words before the source; parts: origin (1), purpose (1), value (2-3, D), limitation (2-3, D).
- H-EVALUATE-PLAN: 10-18 marks, a described investigation/action plan with RQ, 4 sub-questions (one flawed), sources and method; parts: identify weak sub-question (3, B), evaluate a source (3-4, D), improve plan (3, B/D), limitation of method (2-3, D), justify further source/interviewee (2-3, B).
- H-EXTENDED: 24 marks typically (20-28): 2-3 ORIGINAL sources with data + prompt (Evaluate to what extent / Discuss / Justify); parts (a) 4m interpret sources, (b) 8m C-tagged communicating part and (c) 12m D-tagged thinking-critically part (split the extended response across two parts so both criteria carry marks); mark scheme = indicative content points with marks + argument-quality lines. Stem length guideline does not apply.
- I-EXPLORE / I-SYNTHESISE / I-CREATE (Interdisciplinary): 10-14 marks, self-contained reference pack of 3-4 original references (60-100 words each), criteria A disciplinary grounding, B synthesising, C communicating, D reflecting - see PAPER-PATTERNS section 5.
