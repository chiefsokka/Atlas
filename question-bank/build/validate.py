import json, re, sys
bad = 0
for f in sys.argv[1:]:
    d = json.load(open(f)); ids = set()
    for q in d:
        s = sum(int(m) for m in re.findall(r"BP\d+ \((\d+)\)", q["markScheme"]))
        if q["qType"] != "MCQ" and s != q["maxMarks"]: print("MARKS", q["id"], s, q["maxMarks"]); bad += 1
        if sum(q["criteria"].values()) != q["maxMarks"]: print("CRIT", q["id"]); bad += 1
        if q["id"] in ids: print("DUP", q["id"]); bad += 1
        ids.add(q["id"])
    print(f, len(d), "ok" if not bad else bad)
