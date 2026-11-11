from common import *
import math
from fractions import Fraction
S = "Extended Mathematics"

# ───────────── NUMBER: surds, indices, logarithms, standard form, bounds ─────────────
T = "Number"

# 1. simplify surd (easy)
for (a, b) in [(72, 2), (75, 3), (98, 2)]:
    k = int(math.isqrt(a // b)) if (a // b) ** 0.5 % 1 == 0 else None
    # a = k^2 * b  -> sqrt(a) = k sqrt(b)
    k = int(round((a / b) ** 0.5))
    add(S, T, "Surds", "EASY", 2,
        f"Write √{a} in the form k√{b}, where k is an integer.",
        [f"BP1 (1): identifies {k*k} × {b} or {k}² × {b}  [Accept √{k*k}√{b}]",
         f"BP2 (1): {k}√{b}  [Do not accept {k}√{b} without the first step only if the answer is wrong]"],
        f"{k}√{b}", qtype="SHORT", command=["Write"], criterion="A")

# 2. rationalise denominator
for (n, d) in [(6, 3), (10, 5)]:
    ans = f"{2*n//d}√{d}" if (2 * n) % d == 0 else f"{2*n}√{d}/{d}"
    add(S, T, "Surds", "MEDIUM", 3,
        f"Show that {n * 1}/√{d} can be written as {n//d if n % d == 0 else n}√{d}"
        + ("" if n % d == 0 else f"/{d}") + ".",
        ["BP1 (1): multiplies numerator and denominator by the surd (equivalent fraction seen)",
         f"BP2 (1): denominator correctly simplified to {d}",
         "BP3 (1): final form shown with every step visible  [AG: all bullet points must be seen]"],
        f"{n}/√{d} = {n}√{d}/{d}", command=["Show that"], criterion="A")

# 3. indices
for (b, e1, e2) in [(2, 5, 3), (3, 7, 4), (5, 6, 2)]:
    add(S, T, "Laws of indices", "EASY", 2,
        f"Simplify {b}^{e1} × {b}^{e2} ÷ {b}^{e1 + e2 - 2}. Give your answer as a single number.",
        [f"BP1 (1): exponent combined to {e1}+{e2}−({e1+e2-2}) = 2",
         f"BP2 (1): {b**2}"],
        b ** 2, qtype="SHORT", command=["Simplify"], criterion="A")

# 4. negative / fractional indices
for (x, p, q) in [(64, 2, 3), (81, 3, 4), (125, 2, 3)]:
    root = round(x ** (1 / q))
    val = root ** p
    add(S, T, "Laws of indices", "MEDIUM", 3,
        f"Evaluate {x}^({p}/{q}) without a calculator, then write the value of {x}^(−{p}/{q}) as a fraction.",
        [f"BP1 (1): cube/fourth root evaluated: {x}^(1/{q}) = {root}",
         f"BP2 (1): {x}^({p}/{q}) = {val}",
         f"BP3 (1): {x}^(−{p}/{q}) = 1/{val}"],
        f"{val}; 1/{val}", command=["Evaluate", "Write"], criterion="A")

# 5. standard form
for (a, e, b, f2) in [(3.2, 6, 4, 3), (5.4, 8, 2.7, 3), (7.5, 4, 2.5, 7)]:
    prod = a * 10 ** e * b * 10 ** f2
    m = prod
    ex = int(math.floor(math.log10(m)))
    mant = m / 10 ** ex
    add(S, T, "Standard form", "EASY", 2,
        f"Calculate ({fmt(a)} × 10^{e}) × ({fmt(b)} × 10^{f2}). Give your answer in standard form.",
        [f"BP1 (1): {fmt(a*b)} × 10^{e+f2} or equivalent",
         f"BP2 (1): {fmt(mant)} × 10^{ex}  [Accept to 2 s.f. or better]"],
        f"{fmt(mant)} × 10^{ex}", qtype="SHORT", calc=True, command=["Calculate"], criterion="A")

# 6. logarithms (easy → medium)
add(S, T, "Logarithms", "EASY", 1,
    "Write log₂ 32 as an integer.", ["BP1 (1): 5"], 5, qtype="SHORT", command=["Write"], criterion="A")
add(S, T, "Logarithms", "MEDIUM", 3,
    "Write log 4 + log 25 − log 2 as a single logarithm and hence evaluate it. (log = log₁₀)",
    ["BP1 (1): log(4×25) or log 100 seen", "BP2 (1): log(100/2) = log 50 as a single logarithm",
     "BP3 (1): 1.69897… ≈ 1.70 (3 s.f.)  [Accept log 50 and 1.7]"],
    "log 50 ≈ 1.70", calc=True, command=["Write", "Evaluate"], criterion="A")
add(S, T, "Logarithms", "MEDIUM", 3,
    "Solve 3^x = 40. Give your answer to 3 significant figures.",
    ["BP1 (1): takes logarithms: x log 3 = log 40", "BP2 (1): x = log 40 / log 3",
     f"BP3 (1): x = {fmt(math.log(40)/math.log(3), sf=3)}"],
    fmt(math.log(40) / math.log(3), sf=3), calc=True, command=["Solve"], criterion="A")
add(S, T, "Logarithms", "HARD", 4,
    "Given that log₂ x + log₂ (x − 2) = 3, find the value of x.",
    ["BP1 (1): log₂ [x(x − 2)] = 3", "BP2 (1): x(x − 2) = 8 → x² − 2x − 8 = 0",
     "BP3 (1): (x − 4)(x + 2) = 0", "BP4 (1): x = 4 only, x = −2 rejected because log₂(−2) is undefined  [Reason required for BP4]"],
    "x = 4", command=["Find"], criterion="A")

# 7. bounds
for (v, u) in [(8.3, 0.1), (14.6, 0.1)]:
    pass
add(S, T, "Bounds and estimation", "MEDIUM", 4,
    "A rectangular tile has length 24.5 cm and width 18.2 cm, each measured to the nearest 0.1 cm.\n"
    "Find the upper bound for the perimeter of the tile.",
    ["BP1 (1): upper bounds 24.55 and 18.25 identified",
     "BP2 (1): 2(24.55 + 18.25) or equivalent", "BP3 (1): 85.6 (cm)",
     "BP4 (1): units given  [Do not accept 85.60 without the identification of the bounds]"],
    "85.6 cm", calc=True, command=["Find"], criterion="A")
add(S, T, "Bounds and estimation", "HARD", 5,
    "A car travels 150 km, measured to the nearest km, in 2.0 hours, measured to the nearest 0.1 hour.\n"
    "(a) Find the greatest possible average speed. [3]\n"
    "(b) Find the least possible average speed and hence explain why the speed cannot be quoted to 2 significant figures. [3]",
    ["(a) BP1 (1): greatest distance 150.5 AND smallest time 1.95",
     "BP2 (1): 150.5 ÷ 1.95", f"BP3 (1): {fmt(150.5/1.95, dp=1)} km/h",
     "(b) BP1 (1): 149.5 ÷ 2.05 = 72.9… km/h",
     "BP2 (1): to 2 s.f. the bounds are 73 and 77, which are different",
     "BP3 (1): so no single 2 s.f. value is certain  [Accept: the speed cannot be stated to 2 s.f. because the bounds round differently]"],
    f"(a) {fmt(150.5/1.95, dp=1)} km/h  (b) bounds {fmt(149.5/2.05, dp=1)} and {fmt(150.5/1.95, dp=1)}", calc=True,
    command=["Find", "Explain"], criterion="C")

# 8. percentages & ratio
for (p0, r, n) in [(12000, 3.5, 4), (8500, 2.8, 5)]:
    val = p0 * (1 + r / 100) ** n
    add(S, T, "Percentages and finance", "MEDIUM", 3,
        f"${p0:,} is invested at {fmt(r)}% per year compound interest. Calculate the value of the investment after {n} years, to the nearest dollar.",
        [f"BP1 (1): {p0} × (1 + {fmt(r)}/100)^{n} or 1.{int(r*10):03d}^{n}",
         f"BP2 (1): {fmt(val, dp=2)}", f"BP3 (1): ${round(val):,}"],
        f"${round(val):,}", qtype="SHORT", calc=True, command=["Calculate"], criterion="A")
add(S, T, "Percentages and finance", "HARD", 5,
    "The price of a phone is reduced by 15% in a sale. After the reduction it costs $476.\n"
    "(a) Find the original price. [2]\n"
    "(b) The shop's cost price was $410. Calculate the shop's percentage profit on its cost price. [3]",
    ["(a) BP1 (1): 476 ÷ 0.85", "BP2 (1): $560",
     "(b) BP1 (1): profit 476 − 410 = 66", "BP2 (1): 66 ÷ 410 × 100",
     f"BP3 (1): {fmt(66/410*100, dp=1)}%"],
    f"(a) $560  (b) {fmt(66/410*100, dp=1)}%", calc=True, command=["Find", "Calculate"], criterion="D")
add(S, T, "Ratio and proportion", "MEDIUM", 4,
    "Aisha and Ben share $720 in the ratio 5 : 7. Ben then gives one quarter of his share to Aisha.\n"
    "Find the new ratio of Aisha's money to Ben's money, in its simplest form.",
    ["BP1 (1): shares 300 and 420", "BP2 (1): Ben gives 105", "BP3 (1): new amounts 405 and 315",
     "BP4 (1): 9 : 7  [Accept 405 : 315 simplified]"],
    "9 : 7", command=["Find"], criterion="A")

# ───────────── ALGEBRA ─────────────
T = "Algebra"
# expand/factorise
for (a, b, c, d) in [(2, 3, 1, -4), (3, -2, 2, 5), (4, 1, 1, -3)]:
    # (a x + b)(c x + d)
    A, B, C = a * c, a * d + b * c, b * d
    add(S, T, "Expanding and factorising", "EASY", 2,
        f"Expand and simplify ({a if a!=1 else ''}x {'+' if b>0 else '−'} {abs(b)})({c if c!=1 else ''}x {'+' if d>0 else '−'} {abs(d)}).",
        ["BP1 (1): four correct terms (any order)",
         f"BP2 (1): {A}x² {'+' if B>=0 else '−'} {abs(B)}x {'+' if C>=0 else '−'} {abs(C)}"],
        f"{A}x² {'+' if B>=0 else '−'} {abs(B)}x {'+' if C>=0 else '−'} {abs(C)}", qtype="SHORT", command=["Expand", "simplify"], criterion="A")

for (a, p, q) in [(6, 5, -4), (10, 3, -7), (12, 4, -5)]:
    # a x^2 + p x + q  factorise : choose real factors
    pass
# factorise quadratics with a>1
facs = [((2, 3), (1, -5)), ((3, 1), (1, -4)), ((2, -1), (3, 2))]
for ((a1, b1), (a2, b2)) in facs:
    A, B, C = a1 * a2, a1 * b2 + a2 * b1, b1 * b2
    s = f"{A}x² {'+' if B>=0 else '−'} {abs(B)}x {'+' if C>=0 else '−'} {abs(C)}"
    f = f"({a1}x {'+' if b1>=0 else '−'} {abs(b1)})({a2 if a2!=1 else ''}x {'+' if b2>=0 else '−'} {abs(b2)})"
    add(S, T, "Expanding and factorising", "MEDIUM", 3,
        f"Factorise fully {s}.",
        [f"BP1 (1): identifies factor pair giving {A}·{C} = {A*C} and sum {B} (or equivalent method)",
         "BP2 (1): splits middle term or one correct bracket", f"BP3 (1): {f}  [Accept factors in either order]"],
        f, qtype="SHORT", command=["Factorise"], criterion="A")

# solve quadratics
for (r1, r2) in [(3, -7), (-2, 9), (4, 5)]:
    B = -(r1 + r2); C = r1 * r2
    add(S, T, "Quadratic equations", "EASY", 3,
        f"Solve x² {'+' if B>=0 else '−'} {abs(B)}x {'+' if C>=0 else '−'} {abs(C)} = 0.",
        ["BP1 (1): correct factorisation OR correct substitution into quadratic formula",
         f"BP2 (1): x = {r1}", f"BP3 (1): x = {r2}"],
        f"x = {r1} or x = {r2}", qtype="SHORT", command=["Solve"], criterion="A")

for (a, b, c) in [(3, 5, -4), (2, -7, 1), (5, 2, -6)]:
    D = b * b - 4 * a * c
    x1 = (-b + math.sqrt(D)) / (2 * a); x2 = (-b - math.sqrt(D)) / (2 * a)
    add(S, T, "Quadratic equations", "MEDIUM", 3,
        f"Solve {a}x² {'+' if b>=0 else '−'} {abs(b)}x {'+' if c>=0 else '−'} {abs(c)} = 0. Give your answers correct to 3 significant figures.",
        [f"BP1 (1): correct substitution into the quadratic formula (discriminant {D})",
         f"BP2 (1): x = {fmt(x1, sf=3)}", f"BP3 (1): x = {fmt(x2, sf=3)}"],
        f"x = {fmt(x1, sf=3)} or x = {fmt(x2, sf=3)}", calc=True, command=["Solve"], criterion="A")

# complete the square / vertex
for (b, c) in [(6, 2), (8, -3), (-4, 9)]:
    h = b // 2 if b % 2 == 0 else b / 2
    k = c - h * h
    add(S, T, "Quadratic equations", "MEDIUM", 3,
        f"Write x² {'+' if b>=0 else '−'} {abs(b)}x {'+' if c>=0 else '−'} {abs(c)} in the form (x + p)² + q. Hence write down the coordinates of the minimum point of y = x² {'+' if b>=0 else '−'} {abs(b)}x {'+' if c>=0 else '−'} {abs(c)}.",
        [f"BP1 (1): p = {fmt(h)}", f"BP2 (1): q = {fmt(k)}  [(x {'+' if h>=0 else '−'} {abs(h)})² {'+' if k>=0 else '−'} {abs(k)}]",
         f"BP3 (1): minimum point ({fmt(-h)}, {fmt(k)})"],
        f"(x {'+' if h>=0 else '−'} {abs(h)})² {'+' if k>=0 else '−'} {abs(k)}; ({fmt(-h)}, {fmt(k)})", command=["Write"], criterion="A")

# discriminant reasoning (hard)
add(S, T, "Quadratic equations", "HARD", 5,
    "The equation 2x² + kx + 8 = 0 has exactly one solution.\n"
    "(a) Show that k² = 64. [2]\n"
    "(b) Find the possible values of k and, for each, solve the equation. [3]",
    ["(a) BP1 (1): discriminant k² − 4(2)(8) = 0", "BP2 (1): k² = 64  [AG]",
     "(b) BP1 (1): k = 8 and k = −8", "BP2 (1): k = 8: x = −2", "BP3 (1): k = −8: x = 2"],
    "k = ±8; x = −2 (k = 8), x = 2 (k = −8)", command=["Show that", "Find", "solve"], criterion="A")

# simultaneous
for ((a, b, c), (d, e, f)) in [((1, 1, 7), (1, -1, 1)), ((2, 1, 8), (1, -1, 1)), ((3, 2, 12), (1, -1, 1))]:
    # a x + b y = c ; d x + e y = f  -> solve
    det = a * e - b * d
    x = Fraction(c * e - b * f, det); y = Fraction(a * f - c * d, det)
    add(S, T, "Simultaneous equations", "MEDIUM", 3,
        f"Solve the simultaneous equations\n{a if a!=1 else ''}x + {b if b!=1 else ''}y = {c}\n{d if d!=1 else ''}x − {abs(e) if abs(e)!=1 else ''}y = {f}",
        ["BP1 (1): eliminates one variable correctly (or substitutes)", f"BP2 (1): x = {fmt(x)}", f"BP3 (1): y = {fmt(y)}  [Check by substitution]"],
        f"x = {fmt(x)}, y = {fmt(y)}", command=["Solve"], criterion="A")

add(S, T, "Simultaneous equations", "HARD", 6,
    "The line y = x + 1 intersects the curve y = x² − 3x − 4 at two points, A and B.\n"
    "(a) Find the coordinates of A and B. [4]\n"
    "(b) Find the length AB, in the form k√2. [2]",
    ["(a) BP1 (1): x + 1 = x² − 3x − 4", "BP2 (1): x² − 4x − 5 = 0 → (x − 5)(x + 1) = 0",
     "BP3 (1): x = 5 and x = −1", "BP4 (1): A(−1, 0) and B(5, 6)",
     "(b) BP1 (1): √(6² + 6²)", "BP2 (1): 6√2"],
    "A(−1, 0), B(5, 6); AB = 6√2", command=["Find"], criterion="A")

# inequalities
for (a, b, c) in [(3, 5, 20), (2, -7, 9)]:
    # a x + b > c
    bound = Fraction(c - b, a)
    add(S, T, "Inequalities", "EASY", 2,
        f"Solve {a}x {'+' if b>=0 else '−'} {abs(b)} > {c}.",
        ["BP1 (1): isolates the term in x correctly", f"BP2 (1): x > {fmt(bound)}  [Accept decimal equivalent]"],
        f"x > {fmt(bound)}", qtype="SHORT", command=["Solve"], criterion="A")
add(S, T, "Inequalities", "MEDIUM", 4,
    "Solve x² − 2x − 15 < 0. Give your answer as an inequality, and write down all the integer values of x that satisfy it.",
    ["BP1 (1): critical values −3 and 5", "BP2 (1): −3 < x < 5", "BP3 (1): integers −2, −1, 0, 1, 2, 3, 4", "BP4 (1): all seven integers and none extra"],
    "−3 < x < 5; integers −2 to 4", command=["Solve", "write down"], criterion="A")

# rearranging
add(S, T, "Rearranging formulae", "MEDIUM", 3,
    "Make r the subject of the formula V = (1/3)πr²h.",
    ["BP1 (1): 3V = πr²h", "BP2 (1): r² = 3V/(πh)", "BP3 (1): r = √(3V/(πh))  [Accept positive root only]"],
    "r = √(3V/(πh))", command=["Make … the subject"], criterion="A")
add(S, T, "Rearranging formulae", "HARD", 4,
    "Make x the subject of y = (2x + 3)/(x − 4).",
    ["BP1 (1): y(x − 4) = 2x + 3", "BP2 (1): xy − 4y = 2x + 3", "BP3 (1): xy − 2x = 3 + 4y → x(y − 2) = 4y + 3",
     "BP4 (1): x = (4y + 3)/(y − 2)"],
    "x = (4y + 3)/(y − 2)", command=["Make … the subject"], criterion="A")

# algebraic fractions
add(S, T, "Algebraic fractions", "MEDIUM", 3,
    "Simplify (x² − 9)/(x² + 5x + 6).",
    ["BP1 (1): (x − 3)(x + 3)", "BP2 (1): (x + 2)(x + 3)", "BP3 (1): (x − 3)/(x + 2)"],
    "(x − 3)/(x + 2)", command=["Simplify"], criterion="A")
add(S, T, "Algebraic fractions", "HARD", 4,
    "Write 3/(x + 1) − 2/(x − 2) as a single fraction in its simplest form.",
    ["BP1 (1): common denominator (x + 1)(x − 2)", "BP2 (1): 3(x − 2) − 2(x + 1)", "BP3 (1): x − 8", "BP4 (1): (x − 8)/((x + 1)(x − 2))"],
    "(x − 8)/((x + 1)(x − 2))", command=["Write"], criterion="A")
