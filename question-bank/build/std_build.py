import math
from fractions import Fraction as F
from common import *
S = "Standard Mathematics"
r2d = math.degrees; d2r = math.radians

# ---------- NUMBER ----------
N = "Number"
for (a, b, c) in [(3, 4, 5), (2, 5, 7), (5, 6, 11)]:
    pass
add(S, N, "Fractions", "EASY", 3, "Calculate, giving each answer as a fraction in its simplest form.\n(a) 2/3 + 3/4  (b) 5/6 − 1/4  (c) 3/5 × 10/9",
    ["(a) BP1 (1): 17/12", "(b) BP1 (1): 7/12", "(c) BP1 (1): 2/3"], "(a) 17/12  (b) 7/12  (c) 2/3", command=["Calculate"], criterion="A")
add(S, N, "Percentages", "EASY", 3, "A laptop costs $840. In a sale the price is reduced by 15%.\n(a) Find the sale price. [2]\n(b) A shop buys the laptop for $700 and sells it at the sale price. Find the percentage profit. [1]",
    ["(a) BP1 (1): 840 × 0.85", "BP2 (1): $714", f"(b) BP1 (1): (714−700)/700 × 100 = {fmt(14/700*100)}%"], f"(a) $714  (b) {fmt(14/700*100)}%", command=["Find"], criterion="D")
add(S, N, "Percentages", "MEDIUM", 4, "A bike's value falls by 12% each year. It is worth $650 when new.\n(a) Find its value after 3 years, to the nearest dollar. [3]\n(b) Find the total percentage fall in value over 3 years. [1]",
    ["(a) BP1 (1): 650 × 0.88³", "BP2 (1): 442.9…", "BP3 (1): $443", f"(b) BP1 (1): (1 − 0.88³) × 100 = {fmt((1-0.88**3)*100, dp=1)}%"], f"(a) $443  (b) {fmt((1-0.88**3)*100, dp=1)}%", calc=True, command=["Find"], criterion="D")
add(S, N, "Ratio and proportion", "EASY", 3, "Sand, cement and gravel are mixed in the ratio 2 : 1 : 5.\n(a) Find the mass of cement in 400 kg of mixture. [2]\n(b) How much sand is needed to mix with 35 kg of gravel? [1]",
    ["(a) BP1 (1): 400 ÷ 8 = 50", "BP2 (1): 50 kg", "(b) BP1 (1): 35 ÷ 5 × 2 = 14 kg"], "(a) 50 kg  (b) 14 kg", command=["Find"], criterion="A")
add(S, N, "Ratio and proportion", "MEDIUM", 4, "Eight workers take 15 days to paint a building. How long would 6 workers take, working at the same rate?",
    ["BP1 (1): total work 8 × 15 = 120 worker-days", "BP2 (1): 120 ÷ 6", "BP3 (1): 20 days", "BP4 (1): units stated / inverse proportion identified"], "20 days", command=["Calculate"], criterion="D")
add(S, N, "Standard form", "EASY", 3, "(a) Write 0.000 072 in standard form. [1]\n(b) Calculate (3 × 10⁵) × (2.5 × 10⁻²), giving the answer in standard form. [2]",
    ["(a) BP1 (1): 7.2 × 10⁻⁵", "(b) BP1 (1): 7.5 × 10³ (7500 gets 1)", "BP2 (1): standard form"], "(a) 7.2 × 10⁻⁵  (b) 7.5 × 10³", command=["Write", "Calculate"], criterion="A")
add(S, N, "Standard form", "MEDIUM", 4, "Light travels 3.0 × 10⁸ m/s. The Sun is 1.5 × 10¹¹ m from Earth. Find the time in minutes for sunlight to reach Earth.",
    ["BP1 (1): 1.5×10¹¹ ÷ 3.0×10⁸", "BP2 (1): 500 s", "BP3 (1): ÷ 60", f"BP4 (1): {fmt(500/60, dp=1)} min"], f"{fmt(500/60, dp=1)} minutes", calc=True, command=["Find"], criterion="D")
add(S, N, "Rounding and estimation", "EASY", 3, "(a) Round 4.0763 to 3 significant figures. (b) Round 0.003 592 to 2 significant figures. (c) Estimate 48.7 × 9.9 by rounding to 1 s.f.",
    ["(a) BP1 (1): 4.08", "(b) BP1 (1): 0.0036", "(c) BP1 (1): 50 × 10 = 500"], "(a) 4.08  (b) 0.0036  (c) 500", command=["Round", "Estimate"], criterion="A")
add(S, N, "Bounds", "MEDIUM", 4, "A rectangle has length 12 cm and width 7 cm, each measured to the nearest cm. Find the lower and upper bounds of its area.",
    ["BP1 (1): bounds 11.5 ≤ L < 12.5 and 6.5 ≤ W < 7.5", f"BP2 (1): lower = 11.5×6.5 = {11.5*6.5}", f"BP3 (1): upper = 12.5×7.5 = {12.5*7.5}", "BP4 (1): both stated with units"], f"{11.5*6.5} cm² ≤ A < {12.5*7.5} cm²", command=["Find"], criterion="A")
add(S, N, "Indices", "EASY", 3, "Simplify (a) x⁵ × x³  (b) (2y²)³  (c) 12a⁶ ÷ 4a²",
    ["(a) BP1 (1): x⁸", "(b) BP1 (1): 8y⁶", "(c) BP1 (1): 3a⁴"], "(a) x⁸  (b) 8y⁶  (c) 3a⁴", command=["Simplify"], criterion="A")
add(S, N, "Indices", "MEDIUM", 3, "Evaluate (a) 9^(1/2)  (b) 2⁻³  (c) 27^(2/3)",
    ["(a) BP1 (1): 3", "(b) BP1 (1): 1/8", "(c) BP1 (1): 9"], "(a) 3  (b) 1/8  (c) 9", command=["Evaluate"], criterion="A")
add(S, N, "Exchange rates", "EASY", 3, "The exchange rate is 1 USD = 0.92 EUR. (a) Convert $250 to euros. (b) Convert €460 to dollars.",
    ["(a) BP1 (1): 250 × 0.92 = 230 EUR", "(b) BP1 (1): 460 ÷ 0.92", "BP2 (1): $500"], "(a) €230  (b) $500", command=["Convert"], criterion="D")
P = 4000; rate = 3.5
add(S, N, "Compound interest", "MEDIUM", 4, f"${P} is invested at 3.5% compound interest per year. Find the value after 6 years and the interest earned, to the nearest dollar.",
    [f"BP1 (1): {P}×1.035⁶", f"BP2 (1): {fmt(P*1.035**6, dp=2)}", f"BP3 (1): ${fmt(P*1.035**6, dp=0)}", f"BP4 (1): interest ${fmt(P*1.035**6-P, dp=0)}"], f"${fmt(P*1.035**6, dp=0)}; interest ${fmt(P*1.035**6-P, dp=0)}", calc=True, command=["Find"], criterion="D")
add(S, N, "Simple interest", "EASY", 2, "Find the simple interest on $1,200 invested at 4% per year for 5 years.",
    ["BP1 (1): 1200 × 0.04 × 5", "BP2 (1): $240"], "$240", command=["Find"], criterion="A")

# ---------- ALGEBRA ----------
A = "Algebra"
for qs in range(0):
    pass
add(S, A, "Expressions", "EASY", 3, "(a) Expand 3(2x − 5). (b) Factorise 12x + 18. (c) Simplify 4a + 3b − a + 2b.",
    ["(a) BP1 (1): 6x − 15", "(b) BP1 (1): 6(2x + 3)", "(c) BP1 (1): 3a + 5b"], "(a) 6x − 15  (b) 6(2x+3)  (c) 3a + 5b", command=["Expand", "Factorise", "Simplify"], criterion="A")
add(S, A, "Expressions", "MEDIUM", 3, "(a) Expand and simplify (x + 4)(x − 3). (b) Factorise x² − 49.",
    ["(a) BP1 (1): x² − 3x + 4x − 12", "BP2 (1): x² + x − 12", "(b) BP1 (1): (x − 7)(x + 7)"], "(a) x² + x − 12  (b) (x−7)(x+7)", command=["Expand", "Factorise"], criterion="A")
add(S, A, "Linear equations", "EASY", 3, "Solve (a) 5x − 7 = 18  (b) 3(x + 2) = 2x + 11",
    ["(a) BP1 (1): 5x = 25", "BP2 (1): x = 5", "(b) BP1 (1): x = 5"], "(a) x = 5  (b) x = 5", command=["Solve"], criterion="A")
add(S, A, "Linear equations", "MEDIUM", 4, "A taxi charges a fixed fee of $3.50 plus $1.20 per km.\n(a) Write an expression for the cost of a journey of d km. [1]\n(b) The cost of a journey is $21.50. Find the distance. [3]",
    ["(a) BP1 (1): 3.5 + 1.2d", "(b) BP1 (1): 3.5 + 1.2d = 21.5", "BP2 (1): 1.2d = 18", "BP3 (1): d = 15 km"], "(a) C = 3.5 + 1.2d  (b) 15 km", command=["Write", "Find"], criterion="B")
add(S, A, "Simultaneous equations", "MEDIUM", 4, "Solve the simultaneous equations\n2x + y = 11\nx − y = 1",
    ["BP1 (1): add: 3x = 12", "BP2 (1): x = 4", "BP3 (1): y = 3", "BP4 (1): check in both equations"], "x = 4, y = 3", command=["Solve"], criterion="A")
add(S, A, "Simultaneous equations", "HARD", 5, "At a cafe, 3 coffees and 2 muffins cost $14.10. 2 coffees and 5 muffins cost $17.65.\nFind the cost of one coffee and one muffin.",
    ["BP1 (1): 3c + 2m = 14.10 and 2c + 5m = 17.65", "BP2 (1): eliminate: 15c + 10m = 70.5 and 4c + 10m = 35.3", "BP3 (1): 11c = 35.2, c = 3.20", "BP4 (1): m = 2.25", "BP5 (1): check"], "coffee $3.20, muffin $2.25", command=["Find"], criterion="B")
add(S, A, "Quadratics", "MEDIUM", 3, "Solve x² − 5x − 14 = 0.",
    ["BP1 (1): (x − 7)(x + 2) = 0", "BP2 (1): x = 7", "BP3 (1): x = −2"], "x = 7 or x = −2", command=["Solve"], criterion="A")
x1 = (-3 + math.sqrt(9 + 40)) / 4
add(S, A, "Quadratics", "HARD", 4, "Solve 2x² + 3x − 5 = 0.",
    ["BP1 (1): (2x + 5)(x − 1) = 0", "BP2 (1): x = 1", "BP3 (1): x = −5/2", "BP4 (1): both roots or formula with correct substitution"], "x = 1 or x = −2.5", command=["Solve"], criterion="A")
add(S, A, "Quadratics", "HARD", 5, "A rectangle has width x cm and length (x + 7) cm. Its area is 120 cm².\n(a) Show that x² + 7x − 120 = 0. [1]\n(b) Solve the equation. [3]\n(c) State the perimeter of the rectangle. [1]",
    ["(a) BP1 (1): x(x + 7) = 120 → x² + 7x − 120 = 0 [AG]", "(b) BP1 (1): (x + 15)(x − 8) = 0", "BP2 (1): x = 8", "BP3 (1): reject x = −15 (length)", "(c) BP1 (1): 2(8 + 15) = 46 cm"], "x = 8; perimeter 46 cm", command=["Show that", "Solve", "State"], criterion="B")
add(S, A, "Inequalities", "MEDIUM", 3, "Solve 3x − 4 > 11 and represent the solution on a number line.",
    ["BP1 (1): 3x > 15", "BP2 (1): x > 5", "BP3 (1): open circle at 5 with arrow to the right"], "x > 5", command=["Solve"], criterion="A")
add(S, A, "Rearranging formulae", "MEDIUM", 3, "Make r the subject of V = (1/3)πr²h.",
    ["BP1 (1): 3V = πr²h", "BP2 (1): r² = 3V/(πh)", "BP3 (1): r = √(3V/(πh))"], "r = √(3V/(πh))", command=["Make"], criterion="A")
add(S, A, "Sequences", "EASY", 3, "The sequence 7, 11, 15, 19, … is arithmetic. (a) Write down the next term. (b) Find the nth term. (c) Find the 30th term.",
    ["(a) BP1 (1): 23", "(b) BP1 (1): 4n + 3", "(c) BP1 (1): 123"], "(a) 23  (b) 4n + 3  (c) 123", command=["Write down", "Find"], criterion="A")
add(S, A, "Sequences", "HARD", 4, "A sequence has nth term 5n − 2. Determine whether 98 is a term of the sequence.",
    ["BP1 (1): 5n − 2 = 98", "BP2 (1): n = 20", "BP3 (1): n is a positive integer", "BP4 (1): yes, 98 is the 20th term"], "Yes, it is the 20th term", command=["Determine"], criterion="D")
add(S, A, "Sequences", "MEDIUM", 3, "The first term of a geometric sequence is 3 and the common ratio is 2. Find the 8th term.",
    ["BP1 (1): 3 × 2⁷", "BP2 (1): 384", "BP3 (1): method clear"], "384", command=["Find"], criterion="A")
add(S, A, "Graphs", "EASY", 3, "A straight line passes through (0, 2) and (3, 11). (a) Find the gradient. (b) Write the equation of the line.",
    ["(a) BP1 (1): (11−2)/3 = 3", "(b) BP1 (1): y = 3x + 2", "BP2 (1): form correct"], "(a) 3  (b) y = 3x + 2", command=["Find", "Write"], criterion="A")
add(S, A, "Graphs", "MEDIUM", 4, "Line L has equation y = 2x − 5. Line M is parallel to L and passes through (3, 4).\n(a) State the gradient of M. [1]\n(b) Find the equation of M. [3]",
    ["(a) BP1 (1): 2", "(b) BP1 (1): y − 4 = 2(x − 3)", "BP2 (1): y = 2x − 2", "BP3 (1): or c found from 4 = 6 + c"], "y = 2x − 2", command=["State", "Find"], criterion="A")
add(S, A, "Functions", "MEDIUM", 4, "f(x) = 3x − 2 and g(x) = x². Find (a) f(4)  (b) g(−3)  (c) f(g(2))  (d) the value of x for which f(x) = 19.",
    ["(a) BP1 (1): 10", "(b) BP1 (1): 9", "(c) BP1 (1): f(4) = 10", "(d) BP1 (1): x = 7"], "(a) 10  (b) 9  (c) 10  (d) 7", command=["Find"], criterion="A")
add(S, A, "Modelling", "HARD", 6, "A plumber charges a call-out fee of $45 and then $28 per hour.\n(a) Write the cost C as a function of hours h. [1]\n(b) Find the cost of a 3.5 hour job. [1]\n(c) A customer has $200. Find the longest time the plumber can work, to the nearest minute. [3]\n(d) State one limitation of this model. [1]",
    ["(a) BP1 (1): C = 45 + 28h", "(b) BP1 (1): $143", "(c) BP1 (1): 45 + 28h ≤ 200", f"BP2 (1): h ≤ {fmt(155/28, dp=3)}", f"BP3 (1): {int(155/28*60)} minutes", "(d) BP1 (1): the plumber may charge differently for part hours / travel / materials"],
    f"(a) C = 45 + 28h  (b) $143  (c) {int(155/28*60)} min", command=["Write", "Find", "State"], criterion="B")

# ---------- GEOMETRY ----------
G = "Geometry and trigonometry"
add(S, G, "Pythagoras", "EASY", 2, "A ladder 5 m long leans against a wall with its base 1.4 m from the wall. How high up the wall does it reach? Give your answer to 2 decimal places.",
    ["BP1 (1): √(5² − 1.4²)", f"BP2 (1): {fmt(math.sqrt(25-1.96), dp=2)} m"], f"{fmt(math.sqrt(25-1.96), dp=2)} m", calc=True, command=["Find"], criterion="D")
add(S, G, "Right-angled trigonometry", "EASY", 3, "In a right-angled triangle, the hypotenuse is 15 cm and one angle is 32°. Find the length of the side opposite the 32° angle.",
    ["BP1 (1): sin 32° = x/15", f"BP2 (1): 15 sin 32°", f"BP3 (1): {fmt(15*math.sin(d2r(32)), dp=2)} cm"], f"{fmt(15*math.sin(d2r(32)), dp=2)} cm", calc=True, command=["Find"], criterion="A")
add(S, G, "Right-angled trigonometry", "MEDIUM", 4, "A kite string is 60 m long and makes an angle of 40° with the horizontal ground. Assuming the string is straight, find the height of the kite above the ground.",
    ["BP1 (1): sin 40° = h/60", f"BP2 (1): h = 60 sin 40°", f"BP3 (1): {fmt(60*math.sin(d2r(40)), dp=1)} m", "BP4 (1): units"], f"{fmt(60*math.sin(d2r(40)), dp=1)} m", calc=True, command=["Find"], criterion="D")
add(S, G, "Sine and cosine rules", "HARD", 5, "In triangle ABC, AB = 8 cm, AC = 11 cm and angle A = 48°. Calculate BC and the area of the triangle.",
    ["BP1 (1): BC² = 8² + 11² − 2(8)(11)cos 48°", f"BP2 (1): BC = {fmt(math.sqrt(185-176*math.cos(d2r(48))), dp=1)} cm", "BP3 (1): area = ½ × 8 × 11 × sin 48°", f"BP4 (1): {fmt(44*math.sin(d2r(48)), dp=1)} cm²", "BP5 (1): units"], f"BC = {fmt(math.sqrt(185-176*math.cos(d2r(48))), dp=1)} cm; area = {fmt(44*math.sin(d2r(48)), dp=1)} cm²", calc=True, command=["Calculate"], criterion="A")
add(S, G, "Area and volume", "EASY", 3, "A cylinder has radius 4 cm and height 9 cm. Find its volume and its curved surface area, to 3 significant figures.",
    ["BP1 (1): V = π×4²×9", f"BP2 (1): {fmt(math.pi*16*9, sf=3)} cm³", f"BP3 (1): curved area = 2π×4×9 = {fmt(2*math.pi*4*9, sf=3)} cm²"], f"V = {fmt(math.pi*144, sf=3)} cm³; A = {fmt(72*math.pi, sf=3)} cm²", calc=True, command=["Find"], criterion="A")
add(S, G, "Area and volume", "MEDIUM", 5, "A cone has base radius 6 cm and slant height 10 cm.\n(a) Find its perpendicular height. [2]\n(b) Find its volume, to 3 significant figures. [3]",
    ["(a) BP1 (1): √(10² − 6²)", "BP2 (1): 8 cm", "(b) BP1 (1): (1/3)π×6²×8", f"BP2 (1): 96π", f"BP3 (1): {fmt(96*math.pi, sf=3)} cm³"], f"(a) 8 cm  (b) {fmt(96*math.pi, sf=3)} cm³", command=["Find"], criterion="A")
add(S, G, "Coordinate geometry", "MEDIUM", 4, "A(−2, 1) and B(6, 7) are two points. Find (a) the midpoint of AB (b) the length of AB (c) the gradient of AB.",
    ["(a) BP1 (1): (2, 4)", "(b) BP1 (1): √(8² + 6²) = 10", "(c) BP1 (1): 6/8 = 3/4", "BP2 (1): methods shown"], "(a) (2, 4)  (b) 10  (c) 3/4", command=["Find"], criterion="A")
add(S, G, "Transformations", "MEDIUM", 3, "Triangle T has vertices (1, 1), (4, 1), (4, 3). Write the coordinates after (a) a translation by (−2, 5) (b) a reflection in the y-axis.",
    ["(a) BP1 (1): (−1, 6), (2, 6), (2, 8)", "(b) BP1 (1): (−1, 1), (−4, 1), (−4, 3)", "BP2 (1): all vertices"], "(a) (−1,6),(2,6),(2,8)  (b) (−1,1),(−4,1),(−4,3)", command=["Write"], criterion="A")
add(S, G, "Similarity", "HARD", 4, "Two similar triangles have areas 18 cm² and 50 cm². The shortest side of the smaller is 3 cm. Find the shortest side of the larger.",
    ["BP1 (1): area ratio 50/18", "BP2 (1): linear ratio √(50/18) = 5/3", "BP3 (1): 3 × 5/3", "BP4 (1): 5 cm"], "5 cm", command=["Find"], criterion="A")
add(S, G, "Angles", "EASY", 3, "(a) Find the size of each interior angle of a regular hexagon. (b) Find the sum of the interior angles of a decagon.",
    ["(a) BP1 (1): 720 ÷ 6", "BP2 (1): 120°", "(b) BP1 (1): 8 × 180 = 1440°"], "(a) 120°  (b) 1440°", command=["Find"], criterion="A")

# ---------- STATISTICS ----------
T = "Statistics and probability"
add(S, T, "Averages", "EASY", 3, "Five numbers have mean 8. Four of the numbers are 5, 9, 11, 6. Find the fifth number.",
    ["BP1 (1): total 40", "BP2 (1): 5 + 9 + 11 + 6 = 31", "BP3 (1): 9"], "9", command=["Find"], criterion="A")
add(S, T, "Averages", "MEDIUM", 4, "A frequency table: score 1 → 3 students, 2 → 7, 3 → 9, 4 → 5, 5 → 1. Find (a) the mean (b) the median.",
    [f"(a) BP1 (1): total score = {3+14+27+20+5}", f"BP2 (1): ÷ 25 = {fmt((3+14+27+20+5)/25)}", "(b) BP1 (1): 13th value is in score 3", "BP2 (1): 3"], f"(a) {fmt((3+14+27+20+5)/25)}  (b) 3", command=["Find"], criterion="A")
add(S, T, "Box plots", "MEDIUM", 4, "The ordered data set 3, 5, 6, 8, 9, 11, 12, 15, 18 is given. Find the median, lower quartile, upper quartile and IQR.",
    ["BP1 (1): median 9", "BP2 (1): LQ (5+6)/2 = 5.5", "BP3 (1): UQ (12+15)/2 = 13.5", "BP4 (1): IQR 8"], "median 9; LQ 5.5; UQ 13.5; IQR 8", command=["Find"], criterion="A")
add(S, T, "Probability", "EASY", 2, "A fair six-sided dice is rolled once. Find P(an even number) and P(a number greater than 4).",
    ["BP1 (1): 1/2", "BP2 (1): 1/3"], "1/2; 1/3", command=["Find"], criterion="A")
add(S, T, "Probability", "MEDIUM", 4, "A coin is flipped twice and a dice rolled once. Find the probability of two heads and a six.",
    ["BP1 (1): 1/2 × 1/2 × 1/6", "BP2 (1): 1/24", "BP3 (1): independent events recognised", "BP4 (1): final answer as a fraction/decimal"], "1/24", command=["Find"], criterion="A")
add(S, T, "Probability", "HARD", 5, "On any day it rains with probability 0.3. If it rains, Sam takes the bus with probability 0.8; if it does not rain, Sam takes the bus with probability 0.1.\n(a) Draw a tree diagram. [2]\n(b) Find the probability that Sam takes the bus. [3]",
    ["(a) BP1 (1): first branch 0.3 / 0.7", "BP2 (1): second branches 0.8/0.2 and 0.1/0.9", "(b) BP1 (1): 0.3×0.8 + 0.7×0.1", "BP2 (1): 0.24 + 0.07", "BP3 (1): 0.31"], "0.31", command=["Draw", "Find"], criterion="A")
add(S, T, "Scatter graphs", "MEDIUM", 3, "Describe the correlation between (a) shoe size and height of adults (b) number of rainy days and sunshine hours in a month. Explain why a line of best fit may not predict reliably for a shoe size of 20.",
    ["(a) BP1 (1): positive", "(b) BP1 (1): negative", "BP2 (1): extrapolation outside the data range is unreliable"], "(a) positive (b) negative", command=["Describe", "Explain"], criterion="D")
add(S, T, "Sampling", "MEDIUM", 3, "A school wants to survey students' opinions on lunch. (a) Explain why asking only students in the canteen at 1 pm may be biased. (b) Suggest a better sampling method.",
    ["(a) BP1 (1): students who buy lunch there are more likely to hold a particular view", "(b) BP1 (1): random sample from the whole school register", "BP2 (1): stratified by year group so each group is represented"], "see mark scheme", command=["Explain", "Suggest"], criterion="D")
