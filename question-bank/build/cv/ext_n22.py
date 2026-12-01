from lib import *
import math
from math import comb
S="Extended Mathematics"
rows=[]
# ---- two-way table + hypergeometric
st={"car":28,"bus":32,"train":12,"walk":18}; te={"car":20,"bus":15,"train":7,"walk":8}
ns=sum(st.values()); nt=sum(te.values()); N=ns+nt
assert (ns,nt,N)==(90,50,140)
p_a=Fraction(ns-st["train"],N); p_b=Fraction(te["car"],nt); p_c=Fraction(nt+st["bus"],N)
p_d=Fraction(comb(te["bus"],2)*comb(nt-te["bus"],1),comb(nt,3))
assert p_a==Fraction(39,70) and p_b==Fraction(2,5) and p_c==Fraction(41,70) and p_d==Fraction(3,16)
rows.append(Q(S,"Statistics and probability","Two-way tables and probability without replacement","MEDIUM",9,
"Probability: a two-way table of how 140 students and teachers travel to school, and picking three teachers without replacement",
"A school community of 140 people is surveyed on how they travel to school.\n\nGroup | Car | Bus | Train | Walk\nStudents | 28 | 32 | 12 | 18\nTeachers | 20 | 15 | 7 | 8\n\nOne person is selected at random from the sample group.\n\n(a) Determine the probability that the person is a student who does not travel by train. [2]\n(b) Given that the person is a teacher, write down the probability that this teacher travels by car. [1]\n(c) Find the probability that the person is a teacher or travels by bus. [2]\n(d) Three teachers are selected at random from the 50 teachers in the sample, without replacement. Find the probability that exactly two of them travel by bus. [4]",
"(a) 39/70\n(b) 2/5\n(c) 41/70\n(d) 3/16 (0.1875)",
"(a) BP1 (1): students not by train = 28 + 32 + 18 = 78\nBP2 (1): 78/140 = 39/70\n(b) BP1 (1): 20/50 = 2/5\n(c) BP1 (1): 50 teachers + 32 students on the bus = 82\nBP2 (1): 82/140 = 41/70\n(d) BP1 (1): P(bus, bus, not bus) = 15/50 × 14/49 × 35/48\nBP2 (1): = 3/32... three orders possible\nBP3 (1): multiply by 3 for the three orders\nBP4 (1): = 3/16 (0.1875)",
["Determine","Write down","Find"],calc=True))
# fix ms for (d): 15/50*14/49*35/48 = 7350/117600 = 1/16 ; x3 = 3/16
assert Fraction(15,50)*Fraction(14,49)*Fraction(35,48)==Fraction(1,16)
rows[-1]["markScheme"]=rows[-1]["markScheme"].replace("BP2 (1): = 3/32... three orders possible","BP2 (1): = 1/16 for one order")
# ---- transformations
rows.append(Q(S,"Functions and graphs","Transformations and quadratic inequalities","MEDIUM",7,
"Functions: f(x) = x² is transformed to g(x) = (x + 2)² − 9, then solving g(x) = 0 and g(x) < 0",
"The function f(x) = x² is transformed to g(x) = (x + 2)² − 9.\n\n(a) Determine the transformation that maps f(x) onto g(x). [2]\n(b) Solve g(x) = 0. [3]\n(c) Hence write down the range of values of x that satisfies the inequality g(x) < 0. [2]",
"(a) translation by the vector (−2, −9)\n(b) x = 1 and x = −5\n(c) −5 < x < 1",
"(a) BP1 (1): translation 2 units to the left (horizontal shift −2)\nBP2 (1): translation 9 units down, i.e. vector (−2, −9)\n(b) BP1 (1): (x + 2)² = 9\nBP2 (1): x + 2 = ±3\nBP3 (1): x = 1 and x = −5\n(c) BP1 (1): parabola opens upward, so g(x) < 0 between the roots\nBP2 (1): −5 < x < 1",
["Determine","Solve","Write down"]))
# ---- storage unit
c,x1,h1=240,60,235
assert math.hypot(x1,h1)>c
hm=math.sqrt(c*c-x1*x1); assert abs(hm-232.4)<0.05
rows.append(Q(S,"Geometry and trigonometry","Pythagoras and volume","MEDIUM",8,
"Pythagoras: lifting a storage unit with a square base of side x cm into a room of ceiling height 240 cm",
"A storage unit is a prism with a square base of side x cm and height h cm. When it is delivered it is lifted into a vertical position in a room with a ceiling height of 240 cm. The unit can be lifted only if the diagonal of its side face, √(x² + h²), is not more than the ceiling height.\n\n(a) A storage unit has x = 60 cm and h = 235 cm. Show that it cannot be lifted to the vertical position in the room. [3]\n(b) Determine the maximum possible value of h in terms of x. [2]\n(c) Hence determine the maximum possible value of h when x = 60 cm. Give your answer to one decimal place. [1]\n(d) You choose a storage unit with x = 60 cm and h = 230 cm. Determine its volume in cm³. [2]",
f"(a) shown (√(60² + 235²) = 242.5 > 240)\n(b) h = √(57600 − x²)\n(c) {hm:.1f} cm\n(d) 828 000 cm³",
"(a) BP1 (1): diagonal = √(60² + 235²)\nBP2 (1): = √58 825 ≈ 242.5 cm\nBP3 (1): 242.5 > 240, so it cannot be lifted\n(b) BP1 (1): h² + x² ≤ 240²\nBP2 (1): h ≤ √(57 600 − x²)\n(c) BP1 (1): h ≤ √(57 600 − 3600) = √54 000 ≈ 232.4 cm\n(d) BP1 (1): V = 60 × 60 × 230\nBP2 (1): = 828 000 cm³",
["Show that","Determine"],calc=True))
assert math.hypot(60,235)**2==58825
print(save("extended-mathematics-cv.json",rows,"EXT-CV",8))
