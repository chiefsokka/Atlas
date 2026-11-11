import sys, importlib
import common
which = sys.argv[1]
if which == "std":
    import std_build, std_more, std_more2, critb
    subj, slug = "Standard Mathematics", "standard-mathematics"
    critb.build(subj)
else:
    import ext_a, ext_b, ext_c, ext_d, ext_e, critb
    subj, slug = "Extended Mathematics", "extended-mathematics"
    critb.build(subj)
base = len(common.BANK)
import gen_maths
gen_maths.build(subj, int(sys.argv[2]))
seen = {q["text"] for q in common.BANK[:base]}
keep = common.BANK[:base]
for q in common.BANK[base:]:
    if q["text"] in seen: continue
    seen.add(q["text"]); keep.append(q)
common.BANK[:] = keep
common.write(slug)
