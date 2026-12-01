from lib import *
S="Physics"
rows=[]
assert 140+94+2==236 and 54+38==92
hl=12; need=1.4e10/7.9e10*1
assert abs(need-0.1772)<1e-3
rows.append(Q(S,"Atomic physics","Nuclear fission and radioactive decay","MEDIUM",9,
"Nuclear physics: fission of uranium-235, a missing symbol, half-life from activity data and energy per person",
"In 1938 an experiment used neutrons to bombard a sample of uranium. Some atoms of uranium-235 (²³⁵₉₂U) changed into atoms of uranium-236 (²³⁶₉₂U).\n\n(a) Select words to complete the statements. [3]\nBoth of these forms of uranium have the same number of ____ (protons / electrons / neutrons) of 92.\nUranium-236 has one more ____ (neutron / proton / electron shell) than uranium-235.\nThese two different forms of uranium are known as ____ (isotopes / compounds / molecules).\n\nUranium-236 can split into smaller nuclei in nuclear fission. One such reaction is shown, but one chemical symbol is missing:\n\n²³⁶₉₂U → ¹⁴⁰₅₄Xe + ⁹⁴₃₈__ + 2 neutrons\n\n(b) Determine the missing symbol. Choose from Sr, Kr, Ba. [1]\n\nThe products of fission are radioactive. The activity of a sample of xenon-140 is measured: 800 Bq at 0 min, 400 Bq at 12 min and 200 Bq at 24 min.\n\n(c) Determine the half-life of xenon-140. Show how you used the data. [2]\n\nThe energy needed by an average person in an economically developed country is 1.4 × 10¹⁰ J per year. The fission of 1 g of uranium releases 79 000 MJ of energy.\n\n(d) Calculate the mass of uranium, in grams, needed to provide one person's energy for a year. [2]\n(e) Lise Meitner worked with other physicists and chemists to explain fission. Suggest the importance of collaboration in science. [1]",
"(a) protons; neutron; isotopes\n(b) Sr\n(c) 12 minutes\n(d) 0.18 g (0.177 g)\n(e) e.g. people with different expertise can combine ideas and check each other's results, so discoveries are made faster and are more reliable",
"(a) BP1 (1): protons\nBP2 (1): neutron\nBP3 (1): isotopes\n(b) BP1 (1): Sr (strontium, Z = 38)\n(c) BP1 (1): activity halves from 800 to 400 Bq between 0 and 12 min (and again 400 to 200 in the next 12 min)\nBP2 (1): half-life = 12 min\n(d) BP1 (1): 79 000 MJ = 7.9 × 10¹⁰ J per gram\nBP2 (1): mass = 1.4 × 10¹⁰ ÷ 7.9 × 10¹⁰ = 0.18 g\n(e) BP1 (1): sharing different expertise/skills and checking each other's work gives more reliable findings (accept an equivalent valid reason)",
["Select","Determine","Calculate","Suggest"],calc=True,fmt="A-SET"))
print(save("physics-cv.json",rows,"PHY-CV",1))
