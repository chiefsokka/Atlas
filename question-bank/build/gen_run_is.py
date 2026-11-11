import sys, common, gen_is
w = sys.argv[1]; n = int(sys.argv[2])
S, slug = {"eco": ("Economics", "economics"), "bus": ("Business Management", "business-management"), "geo": ("Geography", "geography")}[w]
getattr(gen_is, w if w != "eco" else "econ")(n)
seen = set(); keep = []
for q in common.BANK:
    if q["text"] in seen: continue
    seen.add(q["text"]); keep.append(q)
common.BANK[:] = keep
common.write(slug)
