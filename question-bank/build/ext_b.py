from common import *
import math
from fractions import Fraction
S = "Extended Mathematics"

# ───────────── SEQUENCES ─────────────
T = "Sequences and series"
add(S, T, "Arithmetic sequences", "EASY", 3,
    "The first three terms of an arithmetic sequence are 7, 12, 17.\n(a) Write down the common difference. [1]\n(b) Find the 30th term. [2]",
    ["(a) BP1 (1): 5", "(b) BP1 (1): 7 + 29 × 5 or uₙ = 5n + 2", "BP2 (1): 152"], "(a) 5  (b) 152", command=["Write down", "Find"], criterion="A")
add(S, T, "Arithmetic sequences", "MEDIUM", 4,
    "The 4th term of an arithmetic sequence is 23 and the 11th term is 58.\nFind the first term and the common difference, and hence the 40th term.",
    ["BP1 (1): u₁ + 3d = 23 and u₁ + 10d = 58", "BP2 (1): d = 5", "BP3 (1): u₁ = 8", "BP4 (1): u₄₀ = 8 + 39 × 5 = 203"],
    "u₁ = 8, d = 5, u₄₀ = 203", command=["Find"], criterion="A")
add(S, T, "Arithmetic sequences", "HARD", 6,
    "An arithmetic sequence has first term 5 and common difference 4. The sum of the first n terms is 1,325.\n"
    "(a) Show that 2n² + 3n − 1325 = 0. [3]\n(b) Find n. [3]",
    ["(a) BP1 (1): Sₙ = n/2 [2(5) + (n − 1)4]", "BP2 (1): n/2 (4n + 6) = 2n² + 3n", "BP3 (1): 2n² + 3n = 1325 → 2n² + 3n − 1325 = 0  [AG]",
     "(b) BP1 (1): (n − 25)(2n + 53) = 0 or quadratic formula", "BP2 (1): n = 25", "BP3 (1): n = −26.5 rejected because n is a positive integer"],
    "n = 25", command=["Show that", "Find"], criterion="A")
add(S, T, "Geometric sequences", "MEDIUM", 4,
    "A geometric sequence has first term 6 and common ratio 1.5.\n(a) Find the 5th term. [2]\n(b) Find the sum of the first 6 terms. [2]",
    [f"(a) BP1 (1): 6 × 1.5⁴", f"BP2 (1): {fmt(6*1.5**4, dp=3)}",
     f"(b) BP1 (1): 6(1.5⁶ − 1)/(1.5 − 1)", f"BP2 (1): {fmt(6*(1.5**6-1)/0.5, dp=3)}"],
    f"(a) {fmt(6*1.5**4, dp=3)}  (b) {fmt(6*(1.5**6-1)/0.5, dp=3)}", calc=True, command=["Find"], criterion="A")
add(S, T, "Geometric sequences", "HARD", 5,
    "A ball is dropped from a height of 3.2 m. After each bounce it rises to 75% of its previous height.\n"
    "(a) Find the height reached after the 5th bounce. [2]\n(b) After how many bounces will the height first be below 0.5 m? [3]",
    [f"(a) BP1 (1): 3.2 × 0.75⁵", f"BP2 (1): {fmt(3.2*0.75**5, dp=2)} m",
     "(b) BP1 (1): 3.2 × 0.75ⁿ < 0.5 OR trial of values", f"BP2 (1): n = 7 gives {fmt(3.2*0.75**7, dp=3)} m, n = 6 gives {fmt(3.2*0.75**6, dp=3)} m",
     "BP3 (1): 7 bounces"],
    f"(a) {fmt(3.2*0.75**5, dp=2)} m  (b) 7", calc=True, command=["Find"], criterion="D")
add(S, T, "Exponential growth and decay", "MEDIUM", 4,
    "A population of bacteria is modelled by P = 500 × 1.12ᵗ, where t is the time in hours.\n"
    "(a) State the initial population. [1]\n(b) State the percentage increase each hour. [1]\n(c) Calculate the population after 6 hours. [2]",
    ["(a) BP1 (1): 500", "(b) BP1 (1): 12%", f"(c) BP1 (1): 500 × 1.12⁶", f"BP2 (1): {fmt(500*1.12**6, dp=0)}"],
    f"(a) 500  (b) 12%  (c) {fmt(500*1.12**6, dp=0)}", calc=True, command=["State", "Calculate"], criterion="D")
add(S, T, "Exponential growth and decay", "HARD", 6,
    "The value V of a machine, in dollars, is modelled by V = 24 000 × 0.85ᵗ, where t is the age in years.\n"
    "(a) Find the value after 3 years. [2]\n(b) Find, to the nearest tenth of a year, when the value first falls below $8 000. [3]\n"
    "(c) State one limitation of the model. [1]",
    [f"(a) BP1 (1): 24000 × 0.85³", f"BP2 (1): ${fmt(24000*0.85**3, dp=0)}",
     "(b) BP1 (1): 0.85ᵗ = 1/3 or 24000 × 0.85ᵗ = 8000", "BP2 (1): t = log(1/3) / log(0.85)  [or graphical/trial method]",
     f"BP3 (1): {fmt(math.log(1/3)/math.log(0.85), dp=1)} years",
     "(c) BP1 (1): e.g. real machines may not lose a constant percentage each year / model never reaches zero / ignores repairs  [any reasonable limitation]"],
    f"(a) ${fmt(24000*0.85**3, dp=0)}  (b) {fmt(math.log(1/3)/math.log(0.85), dp=1)} years", calc=True,
    command=["Find", "State"], criterion="D")

# ───────────── FUNCTIONS & GRAPHS ─────────────
T = "Functions and graphs"
add(S, T, "Linear functions", "EASY", 3,
    "A line passes through A(2, 5) and B(6, 17).\n(a) Find the gradient of AB. [1]\n(b) Find the equation of AB in the form y = mx + c. [2]",
    ["(a) BP1 (1): (17 − 5)/(6 − 2) = 3", "(b) BP1 (1): 5 = 3(2) + c", "BP2 (1): y = 3x − 1"], "(a) 3  (b) y = 3x − 1", command=["Find"], criterion="A")
add(S, T, "Linear functions", "MEDIUM", 4,
    "Line L₁ has equation 2y − 6x = 10. Line L₂ is perpendicular to L₁ and passes through the point (3, 4).\nFind the equation of L₂ in the form ax + by + c = 0, where a, b and c are integers.",
    ["BP1 (1): y = 3x + 5, so gradient of L₁ is 3", "BP2 (1): gradient of L₂ is −1/3", "BP3 (1): y − 4 = −1/3 (x − 3)", "BP4 (1): x + 3y − 15 = 0  [Accept integer multiples]"],
    "x + 3y − 15 = 0", command=["Find"], criterion="A")
add(S, T, "Quadratic functions", "MEDIUM", 5,
    "The function f(x) = x² − 6x + 5.\n(a) Find the coordinates of the points where the graph of y = f(x) crosses the x-axis. [2]\n"
    "(b) Find the coordinates of the vertex. [2]\n(c) Write down the equation of the axis of symmetry. [1]",
    ["(a) BP1 (1): (x − 1)(x − 5) = 0", "BP2 (1): (1, 0) and (5, 0)", "(b) BP1 (1): x = 3 (midpoint of roots or −b/2a)", "BP2 (1): (3, −4)", "(c) BP1 (1): x = 3"],
    "(a) (1, 0), (5, 0)  (b) (3, −4)  (c) x = 3", command=["Find", "Write down"], criterion="A")
add(S, T, "Quadratic functions", "HARD", 7,
    "A farmer uses 60 m of fencing to make a rectangular enclosure against a straight wall. The wall forms one side, so fencing is needed for the other three sides. "
    "The width of the enclosure (the sides perpendicular to the wall) is x m.\n"
    "(a) Show that the area A m² is A = x(60 − 2x). [2]\n(b) Find the value of x that gives the greatest area. [2]\n(c) Find the greatest area. [1]\n"
    "(d) State the possible values of x in this model. [2]",
    ["(a) BP1 (1): length = 60 − 2x", "BP2 (1): A = x(60 − 2x)  [AG]", "(b) BP1 (1): roots 0 and 30 or A = 60x − 2x², x = 60/4", "BP2 (1): x = 15",
     "(c) BP1 (1): 450 m²", "(d) BP1 (1): x > 0", "BP2 (1): x < 30  [Accept 0 < x < 30]"],
    "x = 15; A = 450 m²; 0 < x < 30", command=["Show that", "Find", "State"], criterion="D")
add(S, T, "Exponential functions", "MEDIUM", 4,
    "Consider f(x) = 3 × 2ˣ.\n(a) Find f(0) and f(4). [2]\n(b) Write down the equation of the horizontal asymptote of the graph of y = f(x). [1]\n(c) Find x when f(x) = 96. [1]",
    ["(a) BP1 (1): f(0) = 3", "BP2 (1): f(4) = 48", "(b) BP1 (1): y = 0", "(c) BP1 (1): 2ˣ = 32 so x = 5"], "(a) 3, 48  (b) y = 0  (c) 5", command=["Find", "Write down"], criterion="A")
add(S, T, "Reciprocal functions", "MEDIUM", 4,
    "The graph of y = 6/x passes through the point (a, 2) and the point (−3, b).\n(a) Find a and b. [2]\n(b) Write down the equations of the asymptotes of y = 6/x. [2]",
    ["(a) BP1 (1): a = 3", "BP2 (1): b = −2", "(b) BP1 (1): x = 0", "BP2 (1): y = 0"], "a = 3, b = −2; asymptotes x = 0 and y = 0", command=["Find", "Write down"], criterion="A")
add(S, T, "Function notation", "MEDIUM", 5,
    "f(x) = 2x + 3 and g(x) = x² − 1.\n(a) Find f(−2). [1]\n(b) Find gf(x), giving your answer in the form ax² + bx + c. [2]\n(c) Find f⁻¹(x). [2]",
    ["(a) BP1 (1): −1", "(b) BP1 (1): (2x + 3)² − 1", "BP2 (1): 4x² + 12x + 8", "(c) BP1 (1): x = 2y + 3 (swap and rearrange)", "BP2 (1): f⁻¹(x) = (x − 3)/2"],
    "(a) −1  (b) 4x² + 12x + 8  (c) (x − 3)/2", command=["Find"], criterion="A")
add(S, T, "Function notation", "HARD", 6,
    "f(x) = (x + 2)/(x − 1), for x ≠ 1.\n(a) Find f(5). [1]\n(b) Find the value of x for which f(x) = 3. [2]\n(c) Find f⁻¹(x). [3]",
    ["(a) BP1 (1): 7/4", "(b) BP1 (1): x + 2 = 3(x − 1)", "BP2 (1): x = 5/2", "(c) BP1 (1): y(x − 1) = x + 2 (swap)", "BP2 (1): yx − x = 2 + y → x(y − 1) = y + 2 (or equivalent)", "BP3 (1): f⁻¹(x) = (x + 2)/(x − 1)"],
    "(a) 7/4  (b) 5/2  (c) (x + 2)/(x − 1)", command=["Find"], criterion="A")
add(S, T, "Transformations of graphs", "MEDIUM", 4,
    "The graph of y = x² is transformed to the graph of y = (x − 3)² + 2.\n(a) Describe fully the transformation. [2]\n(b) Write down the coordinates of the vertex of the new graph. [1]\n(c) Write down the equation obtained by reflecting y = x² in the x-axis. [1]",
    ["(a) BP1 (1): translation", "BP2 (1): by the vector (3, 2) (3 right, 2 up)", "(b) BP1 (1): (3, 2)", "(c) BP1 (1): y = −x²"], "translation (3, 2); (3, 2); y = −x²", command=["Describe", "Write down"], criterion="A")
add(S, T, "Reading graphs and modelling", "HARD", 6,
    "The height h metres of a ball above the ground t seconds after being thrown is modelled by h = −5t² + 20t + 1.5.\n"
    "(a) State the height from which the ball is thrown. [1]\n(b) Find the maximum height of the ball. [3]\n(c) Find the time when the ball hits the ground, giving your answer to 2 decimal places. [2]",
    ["(a) BP1 (1): 1.5 m", "(b) BP1 (1): t = 2 (−b/2a)", "BP2 (1): h = −5(4) + 40 + 1.5", "BP3 (1): 21.5 m",
     f"(c) BP1 (1): solves −5t² + 20t + 1.5 = 0", f"BP2 (1): t = {fmt((20+math.sqrt(400+30))/10, dp=2)} s  [reject the negative root]"],
    f"(a) 1.5 m  (b) 21.5 m  (c) {fmt((20+math.sqrt(400+30))/10, dp=2)} s", calc=True, command=["State", "Find"], criterion="D")
