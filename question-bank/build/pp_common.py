"""Past-paper-style (context stem + lettered parts) question builder for the Atlas bank.

Usage (see PAPER-PATTERNS.md for the structures to imitate):

    from pp_common import PP, part, write

    PP("Extended Mathematics", "A-SET", topic="Probability", diff="MEDIUM",
       context="A school offers ... (all the shared stem text, any data tables as plain text)",
       parts=[
         part("State", "Write down ... .", 1, ["Correct value 0.35 (1)"] , "A", "0.35"),
         part("Calculate", "Calculate ... .", 3, ["Method ... (1)", "Substitution (1)", "Answer 12.4 (1)"], "A", "12.4 cm"),
       ])
    ...
    write("extended-mathematics-pp.json")     # writes ../<file>

`part(cmd, text, marks, ms, crit, answer)`:
  cmd   command term (str or list) e.g. "Calculate"
  text  the part's wording, WITHOUT the (a) label and WITHOUT the [marks] (added automatically)
  marks integer, 1-20
  ms    list of mark-scheme lines, one per awarded mark/mark-chunk. Their sums must equal `marks`.
        Write "text (n)" at the end of each line to give n marks, or just plain text for 1 mark.
        e.g. ["Correct formula V = πr²h (1)", "Substitution 3.14 × 4² × 9 (1)", "452 cm³ (1)"]
  crit  MYP criterion letter A/B/C/D for this part
  answer short model answer (what Pip compares to)
"""
import json, os, re, hashlib

CODES = {"Extended Mathematics": "EXT", "Standard Mathematics": "STD", "Physics": "PHY", "Chemistry": "CHE",
         "Biology": "BIO", "Integrated Sciences": "ISC", "Geography": "GEO", "History": "HIS",
         "Integrated Humanities": "INH", "Interdisciplinary Learning": "IDU"}
TASKS = {  # task label -> (format tag, allowed marks range)
    "A-SET": (1, 16), "D-REALLIFE": (12, 24), "B-INVESTIGATION": (20, 36),
    "A-CONTEXT": (6, 17), "B-INQUIRY": (12, 23), "BCD-INVESTIGATION": (14, 24),
    "H-Q1": (6, 6), "H-RESEARCH": (6, 12), "H-SOURCES": (6, 8), "H-EVALUATE-PLAN": (10, 18), "H-EXTENDED": (20, 28),
    "I-EXPLORE": (8, 14), "I-SYNTHESISE": (8, 14), "I-CREATE": (8, 14),
}
BANK = []
_seen_ctx = set()
_CORPUS = None


def _shingles(t, n=4):
    w = re.findall(r"[a-z]+", t.lower())
    return {" ".join(w[i:i + n]) for i in range(max(1, len(w) - n + 1))}


def _corpus():
    """Shingle sets of the stems of every question already in the bank (all json files + pp-parts)."""
    global _CORPUS
    if _CORPUS is None:
        import glob
        here = os.path.dirname(os.path.abspath(__file__))
        _CORPUS = []
        for f in glob.glob(os.path.join(here, "..", "*.json")) + glob.glob(os.path.join(here, "pp-parts", "*.json")) + glob.glob(os.path.join(here, "..", "new", "*.json")):
            if "flashcards" in f or "delete-bankids" in f:
                continue
            try:
                for q in json.load(open(f, encoding="utf-8")):
                    _CORPUS.append(_shingles(q["text"].split("\n\n")[0]))
            except Exception:
                pass
    return _CORPUS


def _novel(stem):
    a = _shingles(stem)
    for b in _corpus():
        if a and b and len(a & b) / len(a | b) > 0.45:
            return False
    _CORPUS.append(a)
    return True


def part(cmd, text, marks, ms, crit, answer):
    if isinstance(cmd, str):
        cmd = [cmd]
    return dict(cmd=cmd, text=text.strip(), marks=marks, ms=ms, crit=crit, answer=str(answer))


def _ms_lines(ms):
    out = []
    for line in ms:
        m = re.search(r"\((\d+)\)\s*$", line)
        n = int(m.group(1)) if m else 1
        body = re.sub(r"\s*\(\d+\)\s*$", "", line).strip()
        out.append((n, body))
    return out


def PP(subject, task, topic, diff, context, parts, sub=None, calc=False, global_context=None, title=None):
    assert subject in CODES, subject
    assert task in TASKS, task
    assert diff in ("EASY", "MEDIUM", "HARD"), diff
    ctx = context.strip()
    key = hashlib.md5(re.sub(r"[-+]?\d+(\.\d+)?", "#", ctx.lower()).encode()).hexdigest()
    assert key not in _seen_ctx, "duplicate/number-swapped context: " + ctx[:60]
    _seen_ctx.add(key)
    assert _novel(ctx), "too similar to an existing question: " + ctx[:70]
    letters = "abcdefghijklmnopqrstuvwxyz"
    lines, ms_all, crit, answers, cmds = [], [], {}, [], []
    total = 0
    multi = len(parts) > 1
    for i, p in enumerate(parts):
        lab = letters[i]
        lines.append(f"({lab}) {p['text']} [{p['marks']}]" if multi else f"{p['text']} [{p['marks']}]")
        chunks = _ms_lines(p["ms"])
        assert sum(n for n, _ in chunks) == p["marks"], f"part {lab} marks {p['marks']} != ms {sum(n for n,_ in chunks)}: {p['text'][:50]}"
        j = 0
        for n, body in chunks:
            j += 1
            prefix = f"({lab}) " if (j == 1 and multi) else ""
            ms_all.append(f"{prefix}BP{j} ({n}): {body}")
        crit[p["crit"]] = crit.get(p["crit"], 0) + p["marks"]
        answers.append(f"({lab}) {p['answer']}" if multi else p["answer"])
        cmds += p["cmd"]
        total += p["marks"]
    lo, hi = TASKS[task]
    assert lo <= total <= hi, f"{task} total {total} outside {lo}-{hi}"
    text = ctx + "\n\n" + "\n".join(lines)
    code = CODES[subject]
    qid = f"{code}-PP-{len(BANK) + 1:03d}"
    main = max(crit, key=lambda k: crit[k])
    q = {"id": qid, "subject": subject, "topic": topic, "subtopic": sub or task, "difficulty": diff,
         "qType": "STRUCTURED", "maxMarks": total,
         "title": title or f"{topic}: {re.sub(chr(10), ' ', ctx)[:70]}",
         "text": text, "answer": "\n".join(answers), "markScheme": "\n".join(ms_all),
         "commandTerms": sorted(set(cmds)), "criterion": main, "criteria": crit, "calculator": calc,
         "format": task, "tags": ["pp", task] + ([f"gc:{global_context}"] if global_context else [])}
    BANK.append(q)
    return qid


def write(fname):
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(os.path.join(here, "..", "new"), exist_ok=True)
    path = os.path.join(here, "..", "new", fname)
    json.dump(BANK, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"wrote {len(BANK)} questions -> {fname}")
