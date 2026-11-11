"""Shared helpers for building the Atlas MYP topical question bank.

Every question is ORIGINAL. The official papers were studied only for structure and style
(see STYLE_NOTES.md): question shape, mark splits, command terms, difficulty progression.
Numerical answers are computed in code so they cannot drift from the mark scheme.
"""
import json, math, re
from fractions import Fraction

BANK = []          # all questions for the subject being built
_counter = {}


def fmt(x, dp=None, sf=None):
    """Format a number cleanly: integers without .0, optional dp / sf rounding."""
    if isinstance(x, Fraction):
        return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"
    if sf is not None and x != 0:
        d = sf - int(math.floor(math.log10(abs(x)))) - 1
        x = round(x, d)
        return f"{x:.{max(d,0)}f}"
    if dp is not None:
        return f"{x:.{dp}f}"
    if abs(x - round(x)) < 1e-9:
        return str(int(round(x)))
    return f"{x:g}"


def short(s, n=40):
    """Shorten at a word boundary (never mid-word) and add an ellipsis when cut."""
    s = " ".join(str(s).split())
    if len(s) <= n:
        return s
    cut = s[:n].rsplit(" ", 1)[0].rstrip(",;:.-")
    return cut + "…"


def add(subject, topic, sub, diff, marks, text, ms, answer, qtype="STRUCTURED", title=None,
        options=None, explanation=None, command=None, criterion=None, calc=False, tags=None,
        stimulus=None, task=None):
    """Register one question. `ms` is a list of mark-scheme lines (strings)."""
    code = {"Extended Mathematics": "EXT", "Standard Mathematics": "STD", "Physics": "PHY", "Chemistry": "CHE", "Biology": "BIO", "Integrated Sciences": "ISC", "Economics": "ECO", "Business Management": "BUS", "Geography": "GEO", "History": "HIS", "Language and Literature: English": "ENG", "Language and Literature: Bengali": "BEN", "Integrated Humanities": "INH"}[subject]
    _counter[code] = _counter.get(code, 0) + 1
    qid = f"{code}-{_counter[code]:03d}"
    assert diff in ("EASY", "MEDIUM", "HARD")
    assert qtype in ("MCQ", "SHORT", "STRUCTURED")
    q = {
        "id": qid,
        "subject": subject,
        "topic": topic,
        "subtopic": sub,
        "difficulty": diff,
        "qType": qtype,
        "maxMarks": marks,
        "title": title or f"{sub}: {text.strip().splitlines()[0][:70]}",
        "text": text.strip(),
        "options": options,
        "answer": str(answer),
        "markScheme": "\n".join(ms),
        "explanation": explanation,
        "commandTerms": command or [],
        "criterion": criterion,
        "calculator": calc,
        "tags": tags or [],
    }
    BANK.append({k: v for k, v in q.items() if v not in (None, [], "")})
    return qid


OVERRIDES = {
    "EXT-020": {"maxMarks": 6},
    "PHY-014": {"markScheme": "BP1 (1): temperature change = 50 − 15 = 35°C\nBP2 (1): Q = mcΔθ = 2.0 × 4200 × 35\nBP3 (1): 294 000 J"},
}


def _part_marks(ms):
    """Marks per part label from the mark scheme (BP lines inherit the last seen (x) prefix)."""
    parts, cur = {}, None
    for line in ms.split("\n"):
        m = re.match(r"^\(([a-z])\)\s*BP\d+\s*\((\d+)\)", line)
        if m:
            cur = m.group(1)
            parts[cur] = parts.get(cur, 0) + int(m.group(2))
            continue
        m = re.match(r"^BP\d+\s*\((\d+)\)", line)
        if m and cur:
            parts[cur] += int(m.group(1))
    return parts


def show_marks(q):
    """Make sure every question and every part displays its marks in exam style, e.g. 'Find x. [2]'."""
    if q["qType"] == "MCQ":
        return
    text, ms = q["text"], q["markScheme"]
    if re.search(r"BP\d+\s*\(\d+\)", ms) is None:
        return
    pm = _part_marks(ms)
    marker = re.compile(r"(?<![\w])\(([a-z])\)(?=\s)")
    found = []
    want = ord("a")
    for m in marker.finditer(text):
        if ord(m.group(1)) == want:
            found.append(m)
            want += 1
    labels = [m.group(1) for m in found]
    if len(found) >= 2 and all(l in pm for l in labels):
        out, last = [], 0
        for i, m in enumerate(found):
            end = found[i + 1].start() if i + 1 < len(found) else len(text)
            seg = text[m.start():end]
            out.append(text[last:m.start()])
            if re.search(r"\[\d+\]", seg):
                out.append(seg)
            else:
                core = seg.rstrip()
                out.append(core + f" [{pm[m.group(1)]}]" + seg[len(core):])
            last = end
        q["text"] = "".join(out) + text[last:]
    elif not re.search(r"\[\d+\]", text):
        q["text"] = text.rstrip() + f" [{q['maxMarks']}]"


LL_CRIT = {"A": "Analysing", "B": "Organizing", "C": "Producing text", "D": "Using language"}
IS_SUBJECTS = {"Economics", "Business Management", "Geography", "History"}
MATHS_CRIT = {"A": "Knowing and understanding", "B": "Investigating patterns", "C": "Communicating", "D": "Applying mathematics in real-life contexts"}
SCI_CRIT = {"A": "Knowing and understanding", "B": "Inquiring and designing", "C": "Processing and evaluating", "D": "Reflecting on the impacts of science"}


def _segments(text):
    marker = re.compile(r"(?<![\w])\(([a-z])\)(?=\s)")
    found, want = [], ord("a")
    for m in marker.finditer(text):
        if ord(m.group(1)) == want:
            found.append(m)
            want += 1
    segs = {}
    for i, m in enumerate(found):
        end = found[i + 1].start() if i + 1 < len(found) else len(text)
        segs[m.group(1)] = text[m.start():end]
    return segs


def _classify(q, seg, bp, ismaths):
    t = (seg + " " + bp).lower()
    sl = seg.lower()
    hint = q.get("criterion") or "A"
    if ismaths:
        if q["topic"].startswith("Investigating patterns"):
            if re.search(r"limitation|assumption|real-life|real life|in practice|cost|\$|designer|builder|shelf|has 100 matches|tournament|claims", t):
                return "D"
            return "B"
        if hint == "B":
            hint = "D"
        if re.search(r"\bshow that\b|\bprove\b|\bexplain\b|\bjustify\b|\bdescribe\b|\bsketch\b|\bdraw\b|\bcomment\b|\bcompare\b|\bconstruct\b|\bstate why\b|\bdetermine whether\b|\bdecide\b", sl):
            return "C"
        return hint if hint in ("D",) else "A"
    if q["subject"] in IS_SUBJECTS:
        if "criterion-B" in q.get("tags", []) and re.search(r"improve|suggest", sl): return "B"
        if re.search(r"\bexplain\b|\bsuggest\b|\bcomment\b|\bwhat (this|the result) suggests|\bstate what\b|\bone problem\b|\bone cost\b", sl): return "D"
        if re.search(r"evaluate|assess|to what extent|justify|compare|discuss|recommend|which is|argue|judge|should", sl):
            return "D"
        if re.search(r"research|investigat|source|plan|question|hypothes|data collection|sample", sl):
            return "B"
        if re.search(r"present|draw|plot|construct|table|label|graph|chart|organi[sz]e|annotate|report", sl):
            return "C"
        return "A"
    # sciences
    if "criterion-C" in q.get("tags", []):
        return "D" if re.search(r"ethic|societ|implication|impact|health risks?", sl) else "C"
    if re.search(r"\bevaluate\b|advantage|disadvantage|benefit|ethic|concern|implication|societ|social|economic|sustainab|\bimpacts?\b (of|on)|should not|\bjudge\b", sl):
        return "D"
    if re.search(r"improve|reliab|limitation|\bconclusion\b|\btrend\b|\banalys|\banomal|from the (graph|data|table|results)|\bplot\b|\bgradient|percentage change|how accurate|suggest .*(reason|difference)|\bmean\b.*(results|data)|reliability|accuracy|sketch .*graph|graph.*(shows|levels|rises|falls)|results? (show|suggest)|data (show|suggest)", sl):
        return "C"
    if re.search(r"independent variable|dependent variable|control variable|\biv\b|\bdv\b|\bcv\b|\bdesign\b|hypothes|apparatus|describe (how to|how you would|how a student|a method|an experiment|an investigation|a test)|investigation|investigate|plan an|safety|precaution|how (could|can|would) (the )?(rate|frequency|\w+ )?.{0,30}(be )?(measure|test|found|determin|estimat)|describe (and explain )?an experiment|\btest for\b|food test|state the test|suggest .*improv", sl):
        return "B"
    return "A"


def assign_criteria(q):
    for t in q.get("tags", []):
        if t.startswith("crit:"):
            crit = {m.group(1): int(m.group(2)) for m in re.finditer(r"([A-D])(\d+)", t[5:])}
            assert sum(crit.values()) == q["maxMarks"], (q["id"], crit)
            q["criteria"] = dict(sorted(crit.items()))
            q["criterion"] = max(sorted(crit), key=lambda k: crit[k])
            return
    ismaths = "Mathematics" in q["subject"]
    if q["qType"] == "MCQ":
        crit = {"A": q["maxMarks"]}
    else:
        segs = _segments(q["text"])
        crit, cur, bps = {}, None, []
        for line in q["markScheme"].split("\n"):
            m = re.match(r"^(?:\(([a-z])\)\s*)?BP\d+\s*\((\d+)\):\s*(.*)$", line)
            if not m:
                continue
            if m.group(1):
                cur = m.group(1)
            bps.append((cur, int(m.group(2)), m.group(3)))
        for part, mk, bp in bps:
            seg = segs.get(part, q["text"]) if part else q["text"]
            c = _classify(q, seg, bp, ismaths)
            crit[c] = crit.get(c, 0) + mk
        if sum(crit.values()) != q["maxMarks"]:
            crit = {_classify(q, q["text"], "", ismaths): q["maxMarks"]}
    crit = {k: crit[k] for k in sorted(crit)}
    q["criteria"] = crit
    q["criterion"] = max(sorted(crit), key=lambda k: crit[k])


def write(subject_slug):
    for q in BANK:
        if q["id"] in OVERRIDES:
            q.update(OVERRIDES[q["id"]])
        show_marks(q)
        assign_criteria(q)
    out = f"../{subject_slug}.json"
    with open(out, "w", encoding="utf-8") as f:
        json.dump(BANK, f, indent=1, ensure_ascii=False)
    from collections import Counter
    c = Counter(q["difficulty"] for q in BANK)
    t = Counter(q["topic"] for q in BANK)
    print(f"{subject_slug}: {len(BANK)} questions", dict(c))
    tot = Counter()
    for q in BANK:
        for k, v in q["criteria"].items():
            tot[k] += v
    print("   marks by criterion", dict(sorted(tot.items())), "total", sum(tot.values()), "=", sum(q["maxMarks"] for q in BANK))
    for k, v in sorted(t.items()):
        print(f"   {k}: {v}")
