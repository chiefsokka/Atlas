from lib import *
import math
S="Extended Mathematics"
rows=[]
NL="\n"
def parts(*ps): return NL.join(ps)
# ---- Q1 rectangle
A=(-3,4);B=(7,8);D=(-1,-1);C=(B[0]+D[0]-A[0],B[1]+D[1]-A[1]);E=((A[0]+C[0])/2,(A[1]+C[1])/2)
assert C==(9,3) and E==(3,3.5)
rows.append(Q(S,"Geometry and trigonometry","Coordinate geometry","MEDIUM",11,
"Coordinate geometry: ABCD is a rectangle with A(-3, 4), B(7, 8), C(x, 3) and D(-1, -1)",
"ABCD is a rectangle with vertices A(-3, 4), B(7, 8), C(x, 3) and D(-1, -1).\n\n(a) Using gradients, show that AB is perpendicular to AD. [4]\n(b) Determine the x coordinate of point C. [2]\n(c) Calculate the length of AB. Give your answer in simplest surd form. [3]\n(d) The diagonals of the rectangle intersect at point E. Determine the coordinates of E. [2]",
"(a) shown (2/5 × −5/2 = −1)\n(b) x = 9\n(c) AB = 2√29\n(d) E = (3, 3.5)",
"(a) BP1 (1): gradient AB = (8 − 4)/(7 + 3)\nBP2 (1): = 2/5\nBP3 (1): gradient AD = (−1 − 4)/(−1 + 3) = −5/2\nBP4 (1): (2/5) × (−5/2) = −1, so AB ⟂ AD\n(b) BP1 (1): DC is a translation of AB, so x − (−1) = 7 − (−3)\nBP2 (1): x = 9\n(c) BP1 (1): AB² = 10² + 4²\nBP2 (1): = 116\nBP3 (1): AB = √116 = 2√29\n(d) BP1 (1): E is the midpoint of AC\nBP2 (1): E = ((−3 + 9)/2, (4 + 3)/2) = (3, 3.5)",
["Show that","Determine","Calculate"]))
# ---- Q2 simultaneous equations
x,y=1,3
assert 4*x+3*y==13 and 4*x+(2*y-1)+(2*x+y)==14
AB,BE,BD,DE=4*x,3*y,2*y-1,2*x+y
tot=AB+BD+DE+BE+AB
rows.append(Q(S,"Algebra","Simultaneous equations","MEDIUM",9,
"Simultaneous equations: cycle paths in a park, AB + BE = 13 km and AB + BD + DE = 14 km",
"The cycle paths in a woodland park join the visitor sites A (car park), B, D and E. The lengths of the paths, in km, are:\n\nAB = 4x,  BE = 3y,  BD = 2y − 1,  DE = 2x + y.\n\nThe route A → B → E is 13 km long. The route A → B → D → E is 14 km long.\n\n(a) By solving simultaneous equations, show that x = 1 and y = 3. [4]\n(b) Hence write down the length of each of the paths AB, BE, BD and DE. [2]\n(c) A ranger starts at A and cycles A → B → D → E, then returns E → B → A along the same paths. Calculate the total distance the ranger cycles. [3]",
f"(a) shown\n(b) AB = {AB} km, BE = {BE} km, BD = {BD} km, DE = {DE} km\n(c) {tot} km",
"(a) BP1 (1): 4x + 3y = 13\nBP2 (1): 4x + (2y − 1) + (2x + y) = 14, so 6x + 3y = 15\nBP3 (1): subtract: 2x = 2, so x = 1\nBP4 (1): y = 3\n(b) BP1 (1): AB = 4, BE = 9\nBP2 (1): BD = 5, DE = 5\n(c) BP1 (1): outward A→B→D→E = 4 + 5 + 5 = 14\nBP2 (1): return E→B→A = 9 + 4 = 13\nBP3 (1): total = 27 km",
["Show that","Write down","Calculate"]))
# ---- Q3 log sequence
assert 8+9-1==16 and 2**6-1==63
rows.append(Q(S,"Sequences and series","Geometric sequences and logarithms","HARD",6,
"Geometric sequence: log 3, log 9, log 81, log 6561 with common ratio 2",
"A geometric sequence has first term u₁ = log 3 and begins\n\nlog 3, log 9, log 81, log 6561, …\n\n(a) Using laws of logarithms, show that the common ratio r is 2. [1]\n(b) Given that log 19683 + log 6561 − log 3 = t, use laws of logarithms to show that t is the 5th term of the sequence. [3]\n(c) Determine the sum of the first 6 terms. Give your answer in terms of log 3. [2]",
"(a) shown\n(b) t = 16 log 3 = u₅\n(c) 63 log 3",
"(a) BP1 (1): log 9 = 2 log 3, so r = 2 (and log 81 = 4 log 3 = 2 × log 9)\n(b) BP1 (1): 19683 = 3⁹ and 6561 = 3⁸, so t = 9 log 3 + 8 log 3 − log 3\nBP2 (1): t = 16 log 3\nBP3 (1): u₅ = log 3 × 2⁴ = 16 log 3, so t = u₅\n(c) BP1 (1): S₆ = log 3 × (2⁶ − 1)/(2 − 1)\nBP2 (1): = 63 log 3",
["Show that","Determine"]))
# ---- Q4 ramps
a_,b_,ang=8,11,62
c2=a_**2+b_**2-2*a_*b_*math.cos(math.radians(ang)); c=math.sqrt(c2)
assert abs(c-10.1)<0.05, c
assert abs(0.4*9+1.5-5.1)<1e-9
rows.append(Q(S,"Geometry and trigonometry","Cosine rule and quadratic models","HARD",10,
"Cosine rule and quadratics: skiing ramps with a triangle cross-section and a parabola P(x) = a(x − 3)² + 1.5",
"An engineer designs two ramps for a skiing event.\n\nRamp 1. The cross-section is a triangle with two sides of 8 m and 11 m. The angle between these sides is 62°.\n\nRamp 2. The curved path of the cross-section is modelled by P(x) = a(x − 3)² + 1.5, where P(x) is the height of the ramp, in metres, and x is the horizontal distance, in metres, from the start of the ramp. The ramp starts at a height of 5.1 m (so P(0) = 5.1).\n\n(a) Calculate the length of the third side of the triangle for Ramp 1. Give your answer correct to three significant figures. [3]\n(b) Write down the minimum height of Ramp 2. [1]\n(c) Show that a = 0.4. [2]\n(d) The ramp ends at the same height at which it starts. Hence find the horizontal length of Ramp 2. [4]",
f"(a) {c:.3g} m\n(b) 1.5 m\n(c) shown\n(d) 6 m",
"(a) BP1 (1): c² = 8² + 11² − 2(8)(11)cos 62°\nBP2 (1): c² = 102.4…\nBP3 (1): c = 10.1 m\n(b) BP1 (1): minimum height = 1.5 m (vertex of the parabola)\n(c) BP1 (1): substitute (0, 5.1): 5.1 = a(0 − 3)² + 1.5\nBP2 (1): 9a = 3.6, so a = 0.4\n(d) BP1 (1): 0.4(x − 3)² + 1.5 = 5.1\nBP2 (1): (x − 3)² = 9\nBP3 (1): x = 0 or x = 6\nBP4 (1): horizontal length = 6 m",
["Calculate","Write down","Show that","Hence find"],calc=True))
# ---- Q5 probability
n=1200;pG=0.2;pCG=0.7;pCGc=0.15
pC=pG*pCG+(1-pG)*pCGc
assert abs(pC-0.26)<1e-12 and abs(n*pC-312)<1e-9
assert abs(pG*pCG/pC-7/13)<1e-12
nb=800;g=160;cb=216;gc=112
neither=nb-(g+cb-gc); assert neither==536
rows.append(Q(S,"Statistics and probability","Probability trees and Venn diagrams","HARD",12,
"Probability: inheriting two red hair genes G and having red hair C, a tree diagram for 1200 people and a Venn diagram for 800 people",
"In a community, a research group A studies the link between inheriting two red hair genes and having red hair. A random sample of 1200 people is taken.\n\nEvent G: the person has two red hair genes. Event C: the person has red hair.\nP(G) = 0.2.  P(C | G) = 0.7.  P(C | G′) = 0.15.\n\n(a) Write down the probability notation for \"a person who does not have two red hair genes and does not have red hair\", and describe P(G ∩ C′) in words. [2]\n(b) Calculate P(C). [2]\n(c) Estimate the number of people in the sample who have red hair. [1]\n(d) Given that a person has red hair, find the probability that they have two red hair genes. [2]\n\nResearch group B studies another sample of 800 people. 160 people have two red hair genes, 216 have red hair and 112 have both.\n\n(e) Write down the number of people who have neither two red hair genes nor red hair. [1]\n(f) Group B concludes: \"Approximately 1 in N people from this community have red hair.\" Given that N is a whole number, find N. [3]\n(g) Find the difference between the values of P(C) found by the two groups, as a percentage. [1]",
"(a) P(G′ ∩ C′); the probability of selecting a person who has two red hair genes and does not have red hair\n(b) 0.26\n(c) 312\n(d) 7/13\n(e) 536\n(f) N = 4\n(g) 1 percentage point (0.27 − 0.26)",
"(a) BP1 (1): P(G′ ∩ C′)\nBP2 (1): the person has two red hair genes and does not have red hair\n(b) BP1 (1): P(C) = 0.2 × 0.7 + 0.8 × 0.15\nBP2 (1): = 0.14 + 0.12 = 0.26\n(c) BP1 (1): 1200 × 0.26 = 312\n(d) BP1 (1): P(G | C) = 0.14 ÷ 0.26\nBP2 (1): = 7/13 (0.538)\n(e) BP1 (1): 800 − (160 + 216 − 112) = 536\n(f) BP1 (1): P(C) = 216/800 = 0.27\nBP2 (1): 1/N = 0.27, so N = 3.7…\nBP3 (1): N = 4\n(g) BP1 (1): 0.27 − 0.26 = 0.01 = 1%",
["Write down","Calculate","Estimate","Find"],calc=True,fmt="A-SET"))
# ---- Q6 statistics + budget
mids=[5,15,30,50,70];fr=[48,75,112,64,32];assert sum(fr)==331
mean=sum(m*f for m,f in zip(mids,fr))/331
budget=44*90*12*0.08
kids=48+45; area=kids/6*15; mcost=area*2
fit_users=(331-kids)*0.4
tot_year=mcost*12+200*12
assert abs(mean-30.71)<0.01 and abs(budget-3801.6)<1e-6 and abs(mcost-465)<1e-9 and abs(tot_year-7980)<1e-6
rows.append(Q(S,"Statistics and probability","Grouped data and modelling","HARD",19,
"Statistics and modelling: ages of 331 residents, a maintenance budget and whether it is suitable for the recreational area",
"An apartment building has 90 apartments with 331 residents. The table shows the age groups of the residents.\n\nAge A (years) | Residents\n0 < A ≤ 10 | 48\n10 < A ≤ 20 | 75\n20 < A ≤ 40 | k\n40 < A ≤ 60 | 64\n60 < A ≤ 80 | 32\n\n(a) Find k. [1]\n(b) Calculate an estimate for the mean age of the residents. [4]\n\nThe recreational area has a children's playground for residents aged 14 and under and a fitness centre. The residents aged 10 < A ≤ 20 are in the ratio (10 < A ≤ 14) : (14 < A ≤ 20) = 3 : 2.\n\n(c) Show that 45 of these residents are allowed in the playground. [2]\n\nEach apartment pays an annual maintenance fee of $44 per month (that is, $44 × 12 per year). 8% of the total fees is the annual maintenance budget for the recreational area.\n\n(d) Determine the annual maintenance budget for the recreational area. [2]\n\nThe monthly maintenance cost of the recreational area uses this information.\nPlayground: 15 m² of space for every 6 children aged 14 and under, at $2 per m² per month.\nFitness centre: aged over 14 residents use it; assume 40% of them do. Monthly cost depends on the number of users: 1–100 users $200, 101–200 users $350, 201–300 users $500.\n\n(e) To what extent is the maintenance budget suitable for the recreational area? In your answer you should:\n• identify three relevant factors\n• calculate the monthly and annual cost of the playground\n• calculate the total annual maintenance cost of the recreational area\n• show suitable rounding in your working and results\n• justify whether the budget is suitable. [10]",
f"(a) k = 112\n(b) {mean:.1f} years\n(c) shown\n(d) ${budget:,.2f}\n(e) Playground ${mcost:.0f}/month ($5580/year); fitness centre (95 users) $200/month ($2400/year); total $7980/year against a budget of ${budget:,.2f}: not suitable, shortfall about $4178 (budget covers about 48% of the cost)",
"(a) BP1 (1): k = 331 − (48 + 75 + 64 + 32) = 112\n(b) BP1 (1): midpoints 5, 15, 30, 50, 70\nBP2 (1): Σfx = 240 + 1125 + 3360 + 3200 + 2240\nBP3 (1): = 10165\nBP4 (1): mean ≈ 10165 ÷ 331 = 30.7 years\n(c) BP1 (1): 75 × 3/5\nBP2 (1): = 45\n(d) BP1 (1): 44 × 90 × 12 = 47520 per year in fees\nBP2 (1): 8% of 47520 = $3801.60\n(e) BP1 (1): factors: children aged 14 and under, playground area per child, fitness centre users and their cost band\nBP2 (1): children aged 14 and under = 48 + 45 = 93\nBP3 (1): playground area = 93 ÷ 6 × 15 = 232.5 m²\nBP4 (1): monthly cost = 232.5 × 2 = $465\nBP5 (1): annual cost = $5580\nBP6 (1): residents over 14 = 331 − 93 = 238; users = 0.4 × 238 = 95.2 ≈ 95\nBP7 (1): 95 users is in the 1–100 band: $200 per month = $2400 per year\nBP8 (1): total annual cost = 5580 + 2400 = $7980\nBP9 (1): compares with budget $3801.60: shortfall ≈ $4178\nBP10 (1): conclusion: the budget is not suitable (covers only about 48% of the cost)",
["Find","Calculate","Show that","Determine","To what extent"],crit="D",calc=True,fmt="D-REALLIFE"))
# ---- Q7 patterns
Qs=[2*n-1 for n in range(1,7)]; assert Qs==[1,3,5,7,9,11]
Bs=[q*(2*q+1) for q in (1,3,5,7)]; assert Bs==[3,21,55,105]
assert 3+4*6==27 and 19*39==741 and 21*43==903 and 23*47==1081
rows.append(Q(S,"Investigating patterns (Criterion B)","Arithmetic sequences and general rules","HARD",18,
"Investigating patterns: squares in a staircase pattern and bricks placed on the squares",
"In this task you investigate a pattern of squares. The number of squares Q at each stage n is shown.\n\nStage n | 1 | 2 | 3 | 4 | 5 | 6\nSquares Q | 1 | 3 | 5 | 7 | ? | ?\n\n(a) Write down the missing values of Q for stages 5 and 6. [1]\n(b) Describe, in words, two patterns in the values of Q. [2]\n(c) Write down, in simplest form, a general rule for Q in terms of n. [2]\n(d) Verify your general rule for Q by testing it on two stages. [3]\n\nBricks are then placed on the squares. The k-th square holds 4k − 1 bricks. The total number of bricks B at stages 1, 2, 3 and 4 is 3, 21, 55 and 105.\n\n(e) The numbers of bricks on the squares follow an arithmetic sequence with first term u₁ and common difference d. Write down u₁ and d. [1]\n(f) Hence show that the number of bricks on the 7th square is 27. [1]\n(g) Show that the total number of bricks when there are Q squares is B = Q(2Q + 1). [3]\n(h) Find the total number of bricks at stage 10. [2]\n(i) Find the first stage at which the total number of bricks is more than 1000. [3]",
"(a) 9 and 11\n(b) Q increases by 2 each stage; Q is always odd\n(c) Q = 2n − 1\n(d) e.g. n = 4 gives 7; n = 6 gives 11\n(e) u₁ = 3, d = 4\n(f) shown (27)\n(g) shown\n(h) 741\n(i) stage 12",
"(a) BP1 (1): 9 and 11\n(b) BP1 (1): Q goes up by 2 each stage (constant difference)\nBP2 (1): Q is always an odd number\n(c) BP1 (1): Q = 2n + c with Q(1) = 1\nBP2 (1): Q = 2n − 1\n(d) BP1 (1): n = 4: 2(4) − 1 = 7\nBP2 (1): n = 6: 2(6) − 1 = 11\nBP3 (1): both agree with the table, so the rule holds\n(e) BP1 (1): u₁ = 3 and d = 4\n(f) BP1 (1): u₇ = 3 + 6 × 4 = 27\n(g) BP1 (1): B = Sum of the first Q terms = (Q/2)[2(3) + (Q − 1)(4)]\nBP2 (1): = (Q/2)(4Q + 2)\nBP3 (1): = Q(2Q + 1)\n(h) BP1 (1): stage 10: Q = 2(10) − 1 = 19\nBP2 (1): B = 19 × 39 = 741\n(i) BP1 (1): need Q(2Q + 1) > 1000 with Q = 2n − 1\nBP2 (1): Q = 21 gives 903, Q = 23 gives 1081\nBP3 (1): Q = 23 means n = 12, so stage 12",
["Write down","Describe","Verify","Show that","Find"],crit="B",fmt="B-INVESTIGATION"))
print(len(rows), sum(r["maxMarks"] for r in rows))
print(save("extended-mathematics-cv.json",rows,"EXT-CV",1))
