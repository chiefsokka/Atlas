# Brief: write past-paper-style MYP questions for Atlas

You write ORIGINAL exam questions that imitate the structure of the IB MYP on-screen eAssessment papers. Read first:
1. `question-bank/PAPER-PATTERNS.md` (the structures observed in 67 real past papers) - the section for your subject is your spec.
2. `question-bank/build/pp_common.py` (the builder API - docstring has an example).
Validate with `python3 -I question-bank/build/validate_pp.py question-bank/<yourfile>.json` until it prints OK with no problems.
Paths: work in the Atlas folder (bash: /sessions/*/mnt/Atlas). Write ONE python generator `question-bank/build/pp_<yourkey>.py` (it imports pp_common with `sys.path` set to its own folder, builds via `PP(...)`, ends with `write("pp-<yourkey>.json")`). Run it from `question-bank/build/`. Never edit other subjects' files, pp_common.py or the site code.

## Non-negotiable quality rules
- ORIGINAL. Never copy or closely paraphrase past-paper text, texts or data. Invent new contexts, numbers, sources.
- EVERY question has a real-world CONTEXT STEM (>= 25 words: who/what/where, data, a described diagram) shared by its lettered parts, exactly as in the papers. Put any table or diagram description in the stem as plain text (use "|" separated rows for tables; describe diagrams in words, e.g. "Diagram: right-angled triangle ABC with AB = 8 cm ..."). Do NOT rely on images.
- NO number-swapped repeats and NO templated families. Each question must differ in context, structure and the skill it tests from every other question in your set. 40 questions = 40 different contexts/settings. Spread topics across the whole MYP 4-5 syllabus of the subject (list the existing topics with a quick script over the existing bank json for your subject, and use those exact topic strings so questions land in existing units; new topic strings only if the syllabus needs them).
- Parts: 2-6 lettered parts, 1-4 marks each (a longer extended part only where the pattern says so). Mix response types inside a question as the papers do: select-and-justify (write "Select ..." with 3-4 lettered options inside the part text), complete the table/missing value, state, calculate, show that, hence, explain, justify, suggest, comment, evaluate, formulate, annotate-in-words.
- Mark schemes: one line per mark(s) in `ms`, accurate, with acceptable alternative answers ("accept ..."), error-carried-forward note where relevant ("ECF"), and units/significant figures. Every number in an answer must be CORRECT: compute with Python in your generator (use f-strings and `round`) rather than by hand; re-derive each answer once more mentally. Wrong answers are the worst possible defect - double-check science facts, formula use, units and sig figs.
- Command terms must be IB MYP terms and used correctly (state = brief fact; outline = brief account; describe = detailed account; explain = reasons/causes; justify = reasons for a choice or conclusion; suggest = apply to unfamiliar situation; evaluate = weigh strengths/limitations).
- Difficulty: spread EASY/MEDIUM/HARD roughly equally across your set (use the `diff` argument; it reflects MYP 4-5 level, not mark total).
- Criteria tag per part (A knowing & understanding, B investigating patterns/inquiring & designing/investigating, C communicating/processing & evaluating, D applying/reflecting/thinking critically) as the pattern file says for that task.
- Keep each stem + parts concise enough for a phone screen (stem <= 120 words unless the task is a long source/investigation).
- Do not include markdown in the text fields. Use plain unicode (x², π, ×, °, ≥). Currency/units written clearly.
- Tasks have required mark totals (see TASKS in pp_common.py); the builder asserts them.
- When finished, reply with: file name, count per task and difficulty, topics covered, and any known weaknesses. Do not paste the questions in your reply.
