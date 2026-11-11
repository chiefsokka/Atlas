import sys, common, gen_bio
w = sys.argv[1]; n = int(sys.argv[2])
if w == "bio":
    import bio_build, bio_more, sci_data
    sci_data.build("Biology"); S, slug = "Biology", "biology"
    T = dict(cells="Cells and microscopy", transport="Transport in cells", genetics="Genetics and inheritance", ecology="Ecology and the environment", resp="Circulatory system", enzymes="Enzymes and nutrition")
else:
    import isc_build, isc_more, sci_data
    sci_data.build("Integrated Sciences"); S, slug = "Integrated Sciences", "integrated-sciences"
    T = dict(cells="Living systems", transport="Living systems", genetics="Living systems", ecology="Ecosystems and the environment", resp="Living systems", enzymes="Scientific inquiry and measurement")
base = len(common.BANK)
gen_bio.bio(S, n, T)
if w != "bio":
    import gen_sci
    # physics/chemistry-style calculation items mapped to ISC topics
    start = len(common.BANK)
    gen_sci.build_physics(max(20, n // 2)); gen_sci.build_chem(max(20, n // 2))
    tm = {"Forces and motion": "Forces and motion", "Energy and work": "Energy", "Electricity and magnetism": "Waves, light and electricity", "Waves, light and sound": "Waves, light and electricity",
          "Thermal physics": "Energy", "Chemical calculations": "Chemical change"}
    for q in common.BANK[start:]:
        q["subject"] = S; q["topic"] = tm.get(q["topic"], "Matter and the particle model"); common._counter["ISC"] = common._counter.get("ISC", 0) + 1; q["id"] = "ISC-%03d" % common._counter["ISC"]
seen = {q["text"] for q in common.BANK[:base]}; keep = common.BANK[:base]
for q in common.BANK[base:]:
    if q["text"] in seen: continue
    seen.add(q["text"]); keep.append(q)
common.BANK[:] = keep
common.write(slug)
