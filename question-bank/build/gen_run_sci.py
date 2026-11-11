import sys, common
w = sys.argv[1]
if w == "phy":
    import phy_build, phy_more, phy_more2, sci_data
    sci_data.build("Physics"); slug = "physics"
else:
    import che_build, che_more, che_more2, sci_data
    sci_data.build("Chemistry"); slug = "chemistry"
base = len(common.BANK)
import gen_sci
(gen_sci.build_physics if w == "phy" else gen_sci.build_chem)(int(sys.argv[2]))
seen = {q["text"] for q in common.BANK[:base]}; keep = common.BANK[:base]
for q in common.BANK[base:]:
    if q["text"] in seen: continue
    seen.add(q["text"]); keep.append(q)
common.BANK[:] = keep
common.write(slug)
