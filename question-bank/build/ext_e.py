import math
from fractions import Fraction as F
from common import *
S = "Extended Mathematics"

add(S, "Number", "Logarithms and exponential equations", "HARD", 5,
    "(a) Solve 3ˣ = 40, giving x to 3 significant figures. [2]\n(b) Solve log₂(x + 3) = 5. [2]\n(c) Write log 6 + log 5 − log 3 as a single logarithm. [1]",
    ["(a) BP1 (1): x = ln 40 / ln 3", f"BP2 (1): {fmt(math.log(40)/math.log(3), sf=3)}", "(b) BP1 (1): x + 3 = 2⁵ = 32", "BP2 (1): x = 29", "(c) BP1 (1): log 10 (= 1)"],
    f"(a) {fmt(math.log(40)/math.log(3), sf=3)}  (b) 29  (c) log 10", calc=True, command=["Solve", "Write"], criterion="A")
add(S, "Number", "Direct and inverse proportion", "MEDIUM", 4,
    "y is inversely proportional to the square of x. When x = 4, y = 6.\n(a) Find the equation connecting y and x. [2]\n(b) Find y when x = 3. [1]\n(c) Find x when y = 24. [1]",
    ["(a) BP1 (1): y = k/x²; 6 = k/16 → k = 96", "BP2 (1): y = 96/x²", f"(b) BP1 (1): 96/9 = {fmt(96/9, dp=2)}", "(c) BP1 (1): x² = 4 → x = 2 (x > 0)"],
    f"(a) y = 96/x²  (b) {fmt(96/9, dp=2)}  (c) 2", command=["Find"], criterion="A")
add(S, "Algebra", "Inverse and composite functions", "HARD", 6,
    "f(x) = (2x + 3)/5 and g(x) = x² − 1.\n(a) Find f⁻¹(x). [3]\n(b) Find gf(1). [2]\n(c) Solve f(x) = f⁻¹(x). [1]",
    ["(a) BP1 (1): y = (2x + 3)/5 → 5y = 2x + 3", "BP2 (1): x = (5y − 3)/2", "BP3 (1): f⁻¹(x) = (5x − 3)/2", "(b) BP1 (1): f(1) = 1", "BP2 (1): g(1) = 0", "(c) BP1 (1): (2x+3)/5 = (5x−3)/2 → 4x + 6 = 25x − 15 → x = 1"],
    "(a) (5x−3)/2  (b) 0  (c) x = 1", command=["Find", "Solve"], criterion="A")
add(S, "Algebra", "Quadratic functions and graphs", "MEDIUM", 5,
    "The graph of y = x² − 6x + 5 is drawn.\n(a) Find the coordinates of the points where the graph crosses the x-axis. [2]\n(b) Write the equation of the line of symmetry. [1]\n(c) Find the coordinates of the minimum point. [2]",
    ["(a) BP1 (1): (x − 1)(x − 5) = 0", "BP2 (1): (1, 0) and (5, 0)", "(b) BP1 (1): x = 3", "(c) BP1 (1): y = 9 − 18 + 5 = −4", "BP2 (1): (3, −4)"],
    "(a) (1,0),(5,0)  (b) x = 3  (c) (3,−4)", command=["Find", "Write"], criterion="A")
add(S, "Algebra", "Sequences: quadratic nth term", "HARD", 4,
    "The sequence 3, 8, 15, 24, … has a quadratic nth term.\n(a) Find the second differences. [1]\n(b) Find an expression for the nth term. [3]",
    ["(a) BP1 (1): first differences 5, 7, 9; second difference 2", "(b) BP1 (1): n² (since second difference is 2)", "BP2 (1): remainder 2, 3... → 2n", "BP3 (1): n² + 2n"],
    "n² + 2n", command=["Find"], criterion="C")
add(S, "Sequences and series", "Geometric series", "HARD", 5,
    "A geometric sequence has first term 5 and common ratio 3.\n(a) Find the 6th term. [2]\n(b) Find the sum of the first 6 terms. [3]",
    ["(a) BP1 (1): 5 × 3⁵", f"BP2 (1): {5*3**5}", "(b) BP1 (1): S = 5(3⁶ − 1)/(3 − 1)", f"BP2 (1): 5 × 728/2", f"BP3 (1): {5*728//2}"],
    f"(a) {5*3**5}  (b) {5*728//2}", command=["Find"], criterion="A")
add(S, "Geometry and trigonometry", "Trigonometric identities", "HARD", 4,
    "Angle θ is acute and sin θ = 3/5.\n(a) Find cos θ without a calculator. [2]\n(b) Find tan θ. [1]\n(c) Show that sin²θ + cos²θ = 1 for this angle. [1]",
    ["(a) BP1 (1): cos²θ = 1 − 9/25 = 16/25", "BP2 (1): cos θ = 4/5", "(b) BP1 (1): tan θ = 3/4", "(c) BP1 (1): 9/25 + 16/25 = 1"], "(a) 4/5  (b) 3/4", command=["Find", "Show that"], criterion="A")
add(S, "Geometry and trigonometry", "Vectors", "HARD", 5,
    "a = (3, −1) and b = (2, 4) are vectors.\n(a) Find 2a − b. [2]\n(b) Find |2a − b|, to 3 significant figures. [2]\n(c) Write down the vector that is parallel to a and three times its length. [1]",
    ["(a) BP1 (1): (6, −2) − (2, 4)", "BP2 (1): (4, −6)", "(b) BP1 (1): √(4² + 6²) = √52", f"BP2 (1): {fmt(math.sqrt(52), sf=3)}", "(c) BP1 (1): (9, −3)"], f"(a) (4,−6)  (b) {fmt(math.sqrt(52), sf=3)}  (c) (9,−3)", calc=True, command=["Find", "Write down"], criterion="A")
add(S, "Geometry and trigonometry", "Loci and constructions", "MEDIUM", 4,
    "A, B and C form a triangle with AB = 7 cm, BC = 6 cm and AC = 5 cm. Describe how to construct the triangle using a ruler and compasses, then describe how to construct the locus of points equidistant from A and B.",
    ["BP1 (1): draw AB = 7 cm", "BP2 (1): arcs of radius 5 cm from A and 6 cm from B meet at C", "BP3 (1): perpendicular bisector of AB: arcs of equal radius from A and B", "BP4 (1): line through the two intersection points (all construction arcs shown)"], "construction", command=["Describe", "Construct"], criterion="B")
add(S, "Statistics and probability", "Histograms", "HARD", 5,
    "The table shows the ages of 60 members of a club.\n\n| Age (a years) | 10 < a ≤ 20 | 20 < a ≤ 30 | 30 < a ≤ 50 | 50 < a ≤ 80 |\n|---|---|---|---|---|\n| Frequency | 12 | 18 | 20 | 10 |\n\n(a) Calculate the frequency density of each class. [2]\n(b) State the height of the bar for the class 30 < a ≤ 50. [1]\n(c) Estimate how many members are older than 40. [2]",
    ["(a) BP1 (1): 1.2, 1.8, 1.0, 0.333…", "BP2 (1): class width used (10, 10, 20, 30)", "(b) BP1 (1): 1.0", "(c) BP1 (1): half of 20 = 10 in 40 < a ≤ 50", "BP2 (1): 10 + 10 = 20"], "(a) 1.2, 1.8, 1.0, 1/3  (b) 1.0  (c) 20", command=["Calculate", "State", "Estimate"], criterion="A")
add(S, "Statistics and probability", "Cumulative frequency", "MEDIUM", 5,
    "The cumulative frequencies of the masses of 50 parcels are: ≤ 2 kg: 5, ≤ 4 kg: 18, ≤ 6 kg: 36, ≤ 8 kg: 46, ≤ 10 kg: 50.\n(a) Write down the number of parcels with mass between 4 kg and 6 kg. [1]\n(b) Estimate the median mass from a cumulative frequency graph. [2]\n(c) Estimate the number of parcels heavier than 7 kg. [2]",
    ["(a) BP1 (1): 36 − 18 = 18", "(b) BP1 (1): 25th value", "BP2 (1): between 4 and 6 kg; ≈ 4 + (7/18)×2 ≈ 4.8 kg (accept 4.6-5.0)", "(c) BP1 (1): ≈ 41 parcels at 7 kg (interpolate 36→46)", "BP2 (1): 50 − 41 = 9 (accept 8-10)"], "(a) 18  (b) ≈ 4.8 kg  (c) ≈ 9", command=["Write down", "Estimate"], criterion="A")
