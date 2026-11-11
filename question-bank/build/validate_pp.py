"""Validate *-pp*.json files: marks, criteria, duplicates, variety. Usage: python3 validate_pp.py file1.json file2.json"""
import json, re, sys, collections
bad = 0
for f in sys.argv[1:]:
    d = json.load(open(f, encoding="utf-8"))
    ids, ctx = set(), collections.Counter()
    fm = collections.Counter(); df = collections.Counter(); cr = collections.Counter()
    for q in d:
        s = sum(int(m) for m in re.findall(r"BP\d+ \((\d+)\)", q["markScheme"]))
        if s != q["maxMarks"]: print("MARKS", q["id"], s, q["maxMarks"]); bad += 1
        if sum(q["criteria"].values()) != q["maxMarks"]: print("CRIT", q["id"]); bad += 1
        if q["id"] in ids: print("DUPID", q["id"]); bad += 1
        ids.add(q["id"])
        stem = q["text"].split("\n\n")[0]
        if len(stem.split()) < 18: print("SHORT-CONTEXT", q["id"]); bad += 1
        key = re.sub(r"[-+]?\d+(\.\d+)?", "#", stem.lower())[:80]
        ctx[key] += 1
        fm[q["format"]] += 1; df[q["difficulty"]] += 1
        for k, v in q["criteria"].items(): cr[k] += v
    dups = sum(c - 1 for c in ctx.values() if c > 1)
    if dups: print("SIMILAR-OPENINGS", dups); bad += dups
    print(f, len(d), "formats", dict(fm), "diff", dict(df), "crit-marks", dict(cr), "OK" if not bad else f"PROBLEMS={bad}")
