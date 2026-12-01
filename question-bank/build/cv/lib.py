import json, os, math
from fractions import Fraction
OUT = os.path.join(os.path.dirname(__file__), "..", "..")
def save(fname, rows, prefix, start):
    path = os.path.join(OUT, fname)
    cur = json.load(open(path)) if os.path.exists(path) else []
    have = {r["title"] for r in cur}
    n = start
    for r in rows:
        if r["title"] in have: continue
        r["id"] = f"{prefix}-{n:03d}"; n += 1
        cur.append(r)
    json.dump(cur, open(path, "w"), indent=1, ensure_ascii=False)
    return len(cur)
def Q(subject, topic, subtopic, diff, marks, title, text, answer, ms, terms, crit="A", calc=False, fmt="A-SET", parts=None):
    return dict(subject=subject, topic=topic, subtopic=subtopic, difficulty=diff, qType="STRUCTURED" if marks>3 else "SHORT",
        maxMarks=marks, title=title, text=text, answer=answer, markScheme=ms, commandTerms=terms,
        criterion=crit, criteria={crit: marks}, calculator=calc, format=fmt, tags=["pp", fmt])
