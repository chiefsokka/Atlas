"""Computed (verifiable) maths question families. Every answer is calculated in code, so the mark scheme cannot drift.
Deterministic (seeded). Called after the hand-written builders so existing IDs stay stable."""
import random, math
from fractions import Fraction
from common import add, fmt


def _sg(n):  # signed term
    return f"+ {n}" if n >= 0 else f"− {abs(n)}"


def _lin(a, b):  # ax + b
    s = "x" if a == 1 else ("−x" if a == -1 else f"{a}x")
    return s if b == 0 else f"{s} {_sg(b)}"


def build(subject, per_family):
    R = random.Random(7 if subject.startswith("Std") or subject == "Standard Mathematics" else 11)
    ext = subject == "Extended Mathematics"
    n = per_family
    dd = lambda i: ("EASY", "MEDIUM", "HARD")[min(2, i * 3 // max(n, 1))]

    # 1 Linear equations
    for i in range(n):
        a, x, b = R.randint(2, 9), R.randint(-9, 12), R.randint(-15, 15)
        c = a * x + b
        add(subject, "Algebra", "Solving linear equations", dd(i), 2,
            f"Solve {_lin(a,b)} = {c}.", [f"BP1 (1): {a}x = {c - b}", f"BP2 (1): x = {x}"], f"x = {x}", "SHORT", command=["Solve"])
    # 2 Equations with x both sides
    for i in range(n):
        a, b, x = R.randint(3, 9), R.randint(1, 2), R.randint(-6, 10)
        c = R.randint(-9, 9); d = (a - b) * x + c
        add(subject, "Algebra", "Equations with x on both sides", dd(i), 3,
            f"Solve {a}x {_sg(c)} = {b}x {_sg(d)}.",
            [f"BP1 (1): collect x terms: {a-b}x = {d-c}", f"BP2 (1): divide by {a-b}", f"BP3 (1): x = {x}"], f"x = {x}", "SHORT", command=["Solve"])
    # 3 Expand and simplify
    for i in range(n):
        p, q, r, s = R.randint(1, 5), R.randint(-7, 7), R.randint(1, 5), R.randint(-7, 7)
        A, B, C = p * r, p * s + q * r, q * s
        add(subject, "Algebra", "Expanding brackets", dd(i), 3,
            f"Expand and simplify ({_lin(p,q)})({_lin(r,s)}).",
            [f"BP1 (1): four-term expansion {p*r}x² {_sg(p*s)}x {_sg(q*r)}x {_sg(q*s)}", f"BP2 (1): collect like terms: {B}x", f"BP3 (1): {A}x² {_sg(B)}x {_sg(C)}"],
            f"{A}x² {_sg(B)}x {_sg(C)}", "SHORT", command=["Expand", "Simplify"])
    # 4 Factorise quadratics
    for i in range(n):
        r1, r2 = R.randint(-9, 9), R.randint(-9, 9)
        if r1 == 0 or r2 == 0: r1, r2 = 2, -3
        S, P = -(r1 + r2), r1 * r2
        t = f"x² {_sg(S)}x {_sg(P)}" if S else f"x² {_sg(P)}"
        add(subject, "Algebra", "Factorising quadratics", dd(i), 2,
            f"Factorise {t}.", [f"BP1 (1): numbers with sum {S} and product {P}: {-r1}, {-r2}", f"BP2 (1): (x {_sg(-r1)})(x {_sg(-r2)})"],
            f"(x {_sg(-r1)})(x {_sg(-r2)})", "SHORT", command=["Factorise"])
    # 5 Solve quadratics by formula (Extended) / factoring (Std)
    for i in range(n):
        r1, r2 = R.randint(-8, 8), R.randint(-8, 8)
        S, P = -(r1 + r2), r1 * r2
        t = f"x² {_sg(S)}x {_sg(P)} = 0" if S else f"x² {_sg(P)} = 0"
        lo, hi = min(r1, r2), max(r1, r2)
        ans = f"x = {lo} or x = {hi}" if lo != hi else f"x = {lo}"
        add(subject, "Algebra", "Solving quadratic equations", dd(i), 3,
            f"Solve {t}.", [f"BP1 (1): factorise (x {_sg(-r1)})(x {_sg(-r2)}) = 0", f"BP2 (1): x = {r1}", f"BP3 (1): x = {r2}"] if r1 != r2 else [f"BP1 (1): (x {_sg(-r1)})² = 0", "BP2 (1): x = " + str(r1), "BP3 (1): repeated root"], ans, "SHORT", command=["Solve"])
    # 6 Gradient and equation of line
    for i in range(n):
        x1, y1, x2, y2 = R.randint(-5, 5), R.randint(-5, 5), R.randint(-5, 5), R.randint(-5, 5)
        if x1 == x2: x2 += 3
        m = Fraction(y2 - y1, x2 - x1); c = y1 - m * x1
        add(subject, "Functions and graphs", "Gradient and equation of a line", dd(i), 4,
            f"A line passes through A({x1}, {y1}) and B({x2}, {y2}).\n(a) Find the gradient of AB. [2]\n(b) Find the equation of the line in the form y = mx + c. [2]",
            [f"(a) BP1 (1): ({y2} − {y1}) / ({x2} − {x1})", f"BP2 (1): m = {fmt(m)}", f"(b) BP1 (1): substitute a point: c = {y1} − ({fmt(m)})({x1}) = {fmt(c)}", f"BP2 (1): y = {fmt(m)}x {('+ ' + fmt(c)) if c >= 0 else ('− ' + fmt(-c))}"],
            f"(a) {fmt(m)} (b) y = {fmt(m)}x {('+ ' + fmt(c)) if c >= 0 else ('− ' + fmt(-c))}", command=["Find"])
    # 7 Pythagoras
    trip = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41)]
    for i in range(n):
        a, b, c = R.choice(trip); k = R.randint(1, 4)
        if i % 2:
            add(subject, "Geometry and trigonometry", "Pythagoras' theorem", dd(i), 2,
                f"A right-angled triangle has shorter sides {a*k} cm and {b*k} cm. Calculate the hypotenuse.",
                [f"BP1 (1): {a*k}² + {b*k}² = {(a*k)**2 + (b*k)**2}", f"BP2 (1): {c*k} cm"], f"{c*k} cm", "SHORT", command=["Calculate"])
        else:
            add(subject, "Geometry and trigonometry", "Pythagoras' theorem", dd(i), 2,
                f"A right-angled triangle has hypotenuse {c*k} cm and one shorter side {a*k} cm. Calculate the other shorter side.",
                [f"BP1 (1): {c*k}² − {a*k}² = {(c*k)**2 - (a*k)**2}", f"BP2 (1): {b*k} cm"], f"{b*k} cm", "SHORT", command=["Calculate"])
    # 8 Trig right triangles
    for i in range(n):
        ang, h = R.choice([25, 30, 35, 40, 50, 55, 60, 65]), R.randint(6, 30)
        fn, name = R.choice([("sin", "opposite"), ("cos", "adjacent")])
        val = h * (math.sin if fn == "sin" else math.cos)(math.radians(ang))
        add(subject, "Geometry and trigonometry", "Right-angled trigonometry", dd(i), 3,
            f"In a right-angled triangle the hypotenuse is {h} cm and an angle is {ang}°. Calculate the length of the side {name} to the {ang}° angle, correct to 3 significant figures.",
            [f"BP1 (1): {fn} {ang}° = {name}/{h}", f"BP2 (1): {h} × {fn} {ang}°", f"BP3 (1): {fmt(val, sf=3)} cm"], f"{fmt(val, sf=3)} cm", "SHORT", command=["Calculate"], calc=True)
    # 9 Percentages
    for i in range(n):
        p, price = R.choice([5, 10, 12, 15, 20, 25, 30, 35]), R.choice([40, 60, 80, 120, 150, 240, 360, 480])
        yrs = R.randint(2, 4)
        if i % 2:
            final = price * (1 + p / 100) ** yrs
            add(subject, "Number", "Compound percentage change", dd(i), 3,
                f"{price} is invested at {p}% compound interest per year. Find its value after {yrs} years, to 2 decimal places.",
                [f"BP1 (1): multiplier 1 + {p}/100 = {1 + p/100:g}", f"BP2 (1): {price} × {1 + p/100:g}^{yrs}", f"BP3 (1): {final:.2f}"], f"{final:.2f}", "SHORT", command=["Find"], calc=True)
        else:
            new = price * (100 - p) / 100
            add(subject, "Number", "Percentage change", dd(i), 2,
                f"A jacket costs ${price}. It is reduced by {p}% in a sale. Find the sale price.",
                [f"BP1 (1): {price} × {(100-p)/100:g} or {price} − {price*p/100:g}", f"BP2 (1): ${new:g}"], f"${new:g}", "SHORT", command=["Find"])
    # 10 Mean / median / range
    for i in range(n):
        data = sorted(R.randint(2, 40) for _ in range(R.choice([5, 7, 9])))
        mean = sum(data) / len(data); med = data[len(data) // 2]; rng = data[-1] - data[0]
        sh = data[:]; R.shuffle(sh)
        add(subject, "Statistics and probability", "Averages and range", dd(i), 4,
            f"Data: {', '.join(map(str, sh))}\n(a) Find the median. [1]\n(b) Find the range. [1]\n(c) Calculate the mean. [2]",
            ["(a) BP1 (1): order the data; median = " + str(med), f"(b) BP1 (1): {data[-1]} − {data[0]} = {rng}", f"(c) BP1 (1): sum = {sum(data)}", f"BP2 (1): {sum(data)} ÷ {len(data)} = {fmt(mean, dp=2) if mean != int(mean) else int(mean)}"],
            f"(a) {med} (b) {rng} (c) {fmt(mean, dp=2) if mean != int(mean) else int(mean)}", command=["Find", "Calculate"])
    # 11 Probability
    for i in range(n):
        r, b, g = R.randint(2, 8), R.randint(2, 8), R.randint(1, 6)
        T = r + b + g
        p = Fraction(r, T) * Fraction(r - 1, T - 1) if r > 1 else Fraction(0)
        add(subject, "Statistics and probability", "Probability without replacement", dd(i), 4,
            f"A bag holds {r} red, {b} blue and {g} green counters. Two counters are taken without replacement.\n(a) Find P(first is red). [1]\n(b) Find the probability both counters are red. [3]",
            [f"(a) BP1 (1): {r}/{T}", f"(b) BP1 (1): second red: {r-1}/{T-1}", f"BP2 (1): ({r}/{T}) × ({r-1}/{T-1})", f"BP3 (1): {fmt(p)}"],
            f"(a) {fmt(Fraction(r, T))} (b) {fmt(p)}", command=["Find"])
    # 12 Simultaneous equations
    for i in range(n):
        x, y = R.randint(-5, 8), R.randint(-5, 8)
        a, b, c, d = R.randint(1, 4), R.randint(1, 4), R.randint(1, 4), -R.randint(1, 4)
        if a * d - b * c == 0: d -= 1
        e, f = a * x + b * y, c * x + d * y
        add(subject, "Algebra", "Simultaneous equations", dd(i), 4,
            f"Solve the simultaneous equations\n{a}x + {b}y = {e}\n{c}x − {abs(d)}y = {f}",
            ["BP1 (1): eliminate one variable (equalise coefficients)", f"BP2 (1): x = {x}", "BP3 (1): substitute to find the other variable", f"BP4 (1): y = {y}"], f"x = {x}, y = {y}", command=["Solve"])
    # 13 Arithmetic sequences (nth term)
    for i in range(n):
        a1, d = R.randint(-5, 20), R.randint(2, 9)
        k = R.randint(15, 60)
        add(subject, "Algebra", "Arithmetic sequences", dd(i), 4,
            f"The first three terms of a sequence are {a1}, {a1+d}, {a1+2*d}.\n(a) Find an expression for the nth term. [2]\n(b) Find the {k}th term. [2]",
            [f"(a) BP1 (1): common difference {d}", f"BP2 (1): u_n = {d}n {_sg(a1-d)}", f"(b) BP1 (1): {d}({k}) {_sg(a1-d)}", f"BP2 (1): {a1 + (k-1)*d}"],
            f"(a) {d}n {_sg(a1-d)} (b) {a1 + (k-1)*d}", command=["Find"])
    # 14 Circles
    for i in range(n):
        r = R.randint(3, 20)
        if i % 2:
            add(subject, "Geometry and trigonometry", "Circle area and circumference", dd(i), 3,
                f"A circle has radius {r} cm. Calculate (a) its circumference [1] and (b) its area [2], each correct to 3 s.f.",
                [f"(a) BP1 (1): 2π({r}) = {fmt(2*math.pi*r, sf=3)} cm", f"(b) BP1 (1): π({r})²", f"BP2 (1): {fmt(math.pi*r*r, sf=3)} cm²"],
                f"(a) {fmt(2*math.pi*r, sf=3)} cm (b) {fmt(math.pi*r*r, sf=3)} cm²", command=["Calculate"], calc=True)
        else:
            th = R.choice([40, 60, 72, 90, 120, 150])
            add(subject, "Geometry and trigonometry", "Arc length and sector area", dd(i), 4,
                f"A sector of a circle has radius {r} cm and angle {th}°. Calculate (a) the arc length [2] and (b) the sector area [2], to 3 s.f.",
                [f"(a) BP1 (1): {th}/360 × 2π × {r}", f"BP2 (1): {fmt(th/360*2*math.pi*r, sf=3)} cm", f"(b) BP1 (1): {th}/360 × π × {r}²", f"BP2 (1): {fmt(th/360*math.pi*r*r, sf=3)} cm²"],
                f"(a) {fmt(th/360*2*math.pi*r, sf=3)} cm (b) {fmt(th/360*math.pi*r*r, sf=3)} cm²", command=["Calculate"], calc=True)
    # 15 Volume
    for i in range(n):
        r, h = R.randint(2, 12), R.randint(3, 25)
        if i % 3 == 0:
            v = math.pi * r * r * h; nm = "cylinder"
        elif i % 3 == 1:
            v = math.pi * r * r * h / 3; nm = "cone"
        else:
            v = 4 / 3 * math.pi * r ** 3; nm = "sphere"
        txt = f"A sphere has radius {r} cm. Calculate its volume to 3 s.f." if nm == "sphere" else f"A {nm} has base radius {r} cm and height {h} cm. Calculate its volume to 3 s.f."
        form = {"cylinder": f"π × {r}² × {h}", "cone": f"⅓ × π × {r}² × {h}", "sphere": f"4/3 × π × {r}³"}[nm]
        add(subject, "Geometry and trigonometry", "Volume of solids", dd(i), 3, txt,
            [f"BP1 (1): correct formula for {nm}", f"BP2 (1): {form}", f"BP3 (1): {fmt(v, sf=3)} cm³"], f"{fmt(v, sf=3)} cm³", "SHORT", command=["Calculate"], calc=True)
    if not ext:
        return
    # ---- Extended only ----
    # 16 Quadratic formula
    for i in range(n):
        a = R.randint(1, 4); b = R.randint(-9, 9); c = R.randint(-9, 5)
        D = b * b - 4 * a * c
        if D <= 0: c = -R.randint(1, 6); D = b * b - 4 * a * c
        x1 = (-b + math.sqrt(D)) / (2 * a); x2 = (-b - math.sqrt(D)) / (2 * a)
        t = f"{'' if a==1 else a}x² {_sg(b)}x {_sg(c)} = 0"
        add(subject, "Algebra", "Quadratic formula", dd(i), 4,
            f"Solve {t}, giving answers correct to 3 significant figures.",
            [f"BP1 (1): discriminant b² − 4ac = {D}", f"BP2 (1): x = (−({b}) ± √{D}) / {2*a}", f"BP3 (1): x = {fmt(x1, sf=3)}", f"BP4 (1): x = {fmt(x2, sf=3)}"],
            f"x = {fmt(x1, sf=3)} or x = {fmt(x2, sf=3)}", "SHORT", command=["Solve"], calc=True)
    # 17 Sine and cosine rule
    for i in range(n):
        a, b, C = R.randint(5, 20), R.randint(5, 20), R.choice([35, 48, 62, 75, 110, 125])
        c2 = a * a + b * b - 2 * a * b * math.cos(math.radians(C)); c = math.sqrt(c2)
        A = math.degrees(math.asin(a * math.sin(math.radians(C)) / c)) if C < 90 else math.degrees(math.asin(a * math.sin(math.radians(C)) / c))
        area = 0.5 * a * b * math.sin(math.radians(C))
        add(subject, "Geometry and trigonometry", "Sine and cosine rules", dd(i), 5,
            f"In triangle ABC, BC = {a} cm, AC = {b} cm and angle ACB = {C}°.\n(a) Calculate AB, to 3 s.f. [3]\n(b) Calculate the area of the triangle, to 3 s.f. [2]",
            [f"(a) BP1 (1): AB² = {a}² + {b}² − 2({a})({b})cos {C}°", f"BP2 (1): AB² = {c2:.2f}", f"BP3 (1): AB = {fmt(c, sf=3)} cm", f"(b) BP1 (1): ½ × {a} × {b} × sin {C}°", f"BP2 (1): {fmt(area, sf=3)} cm²"],
            f"(a) {fmt(c, sf=3)} cm (b) {fmt(area, sf=3)} cm²", command=["Calculate"], calc=True)
    # 18 Geometric sequences
    for i in range(n):
        a1, r = R.randint(1, 8), R.choice([2, 3, 4, Fraction(1, 2), Fraction(3, 2)])
        k = R.randint(5, 9)
        v = a1 * r ** (k - 1) if not isinstance(r, Fraction) else a1 * float(r) ** (k - 1)
        add(subject, "Algebra", "Geometric sequences", dd(i), 4,
            f"A geometric sequence has first term {a1} and common ratio {fmt(r)}.\n(a) Write down the 4th term. [1]\n(b) Find the {k}th term, to 3 s.f. [2]\n(c) State whether the sequence converges. [1]",
            [f"(a) BP1 (1): {a1} × {fmt(r)}³ = {fmt(a1*float(r)**3, sf=3)}", f"(b) BP1 (1): {a1} × {fmt(r)}^{k-1}", f"BP2 (1): {fmt(v, sf=3)}", f"(c) BP1 (1): {'Terms get smaller in size, so the sequence tends to 0' if abs(float(r))<1 else 'Ratio > 1, so it diverges'}"],
            f"(a) {fmt(a1*float(r)**3, sf=3)} (b) {fmt(v, sf=3)} (c) {'converges' if abs(float(r))<1 else 'diverges'}", command=["Find", "State"], calc=True)
    # 19 Exponential growth
    for i in range(n):
        P, rate, t = R.choice([200, 500, 1000, 2500, 8000]), R.choice([3, 4, 5, 6, 8]), R.randint(5, 12)
        val = P * (1 + rate / 100) ** t
        add(subject, "Algebra", "Exponential growth", dd(i), 4,
            f"A population of {P} grows by {rate}% each year.\n(a) Write a function P(t) for the population after t years. [2]\n(b) Find the population after {t} years, nearest whole number. [2]",
            [f"(a) BP1 (1): multiplier {1+rate/100:g}", f"BP2 (1): P(t) = {P} × {1+rate/100:g}^t", f"(b) BP1 (1): {P} × {1+rate/100:g}^{t}", f"BP2 (1): {round(val)}"],
            f"(a) P(t) = {P}×{1+rate/100:g}^t (b) {round(val)}", command=["Write down", "Find"], calc=True)
    # 20 Differentiation (Extended)
    for i in range(n):
        a, p, b = R.randint(2, 9), R.randint(2, 5), R.randint(-9, 9)
        x0 = R.randint(1, 4)
        d = a * p * x0 ** (p - 1) + b
        add(subject, "Calculus", "Differentiation of polynomials", dd(i), 3,
            f"Given f(x) = {a}x^{p} {_sg(b)}x, find (a) f′(x) [2] and (b) the gradient of the curve at x = {x0} [1].",
            [f"(a) BP1 (1): {a*p}x^{p-1}", f"BP2 (1): f′(x) = {a*p}x^{p-1} {_sg(b)}", f"(b) BP1 (1): {d}"], f"(a) {a*p}x^{p-1} {_sg(b)} (b) {d}", command=["Find"])
    # 21 Log / index laws
    for i in range(n):
        base = R.choice([2, 3, 5]); e = R.randint(2, 6)
        v = base ** e
        add(subject, "Algebra", "Indices and logarithms", dd(i), 2,
            f"Solve {base}^x = {v}.", [f"BP1 (1): write {v} as {base}^{e}", f"BP2 (1): x = {e}"], f"x = {e}", "SHORT", command=["Solve"])
    # 22 Standard deviation not used; Vectors
    for i in range(n):
        a, b, c, d = [R.randint(-6, 8) for _ in range(4)]
        mag = math.hypot(a + c, b + d)
        add(subject, "Geometry and trigonometry", "Vectors", dd(i), 4,
            f"Vectors p = ({a}, {b}) and q = ({c}, {d}).\n(a) Find p + q. [1]\n(b) Find 2p − q. [1]\n(c) Calculate |p + q|, to 3 s.f. [2]",
            [f"(a) BP1 (1): ({a+c}, {b+d})", f"(b) BP1 (1): ({2*a-c}, {2*b-d})", f"(c) BP1 (1): √({a+c}² + {b+d}²)", f"BP2 (1): {fmt(mag, sf=3)}"],
            f"(a) ({a+c}, {b+d}) (b) ({2*a-c}, {2*b-d}) (c) {fmt(mag, sf=3)}", command=["Find", "Calculate"], calc=True)
