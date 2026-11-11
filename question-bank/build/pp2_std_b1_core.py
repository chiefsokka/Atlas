import sys, os, re
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write

def fm(x):
    x = round(float(x), 4)
    return str(int(x)) if x == int(x) else str(x)

def poly(A, B, C):
    out = ""
    for coef, v in ((A, "n²"), (B, "n"), (C, "")):
        if coef == 0: continue
        c = abs(coef)
        t = (fm(c) if (v == "" or c != 1) else "") + v
        if not out: out = ("−" if coef < 0 else "") + t
        else: out += (" − " if coef < 0 else " + ") + t
    return out

def check_rule(disp, f):
    e = disp.replace("−", "-").replace("²", "**2").replace("÷", "/")
    e = re.sub(r"(\d)(n|\()", r"\1*\2", e)
    e = re.sub(r"(n|\))(\()", r"\1*\2", e)
    e = re.sub(r"(\))(n)", r"\1*\2", e)
    for n in range(1, 9):
        assert abs(eval(e) - f(n)) < 1e-9, (disp, n)

def inv(d, ctx, expr, rule, qn, unit, bdesc, v, p, solve, g, h, i, j, scustom=None, title=None, gc=None):
    f = expr
    check_rule(rule, f)
    vals = [f(n) for n in range(1, 8)]
    u = (" " + unit) if unit else ""
    d1 = [vals[k + 1] - vals[k] for k in range(4)]
    sd = d1[1] - d1[0]
    quad = abs(sd) > 1e-9
    assert all(abs((d1[k + 1] - d1[k]) - sd) < 1e-9 for k in range(3)) or not quad
    nq = qn if qn.split()[0] in ("length","total","planted","area","volume","height","cost","mass") else "number of " + qn
    row = qn[0].upper() + qn[1:]
    table = "Stage n | 1 | 2 | 3 | 4 | 5\n" + f"{row} | {fm(vals[0])} | {fm(vals[1])} | {fm(vals[2])} | ? | ?"
    context = ctx.strip() + "\n" + table
    P = []
    P.append(part("Complete", f"Complete the table by writing the {nq} for stages 4 and 5.", 2,
                  [f"Stage 4: {fm(vals[3])}", f"Stage 5: {fm(vals[4])}"], "B", f"{fm(vals[3])}, {fm(vals[4])}"))
    if quad:
        P.append(part("Describe", f"Describe how the {nq} changes from one stage to the next, referring to the differences between consecutive stages.", 2,
                      [f"Differences found: {', '.join(fm(x) for x in d1)}", f"Differences themselves change by a constant {fm(sd)} each stage, so growth is not constant (quadratic pattern)"],
                      "B", f"Differences {', '.join(fm(x) for x in d1)}; second difference {fm(sd)}"))
        a = Fr(sd).limit_denominator(100) / 2
        b = Fr(d1[0]).limit_denominator(100) - 3 * a
        c0 = Fr(vals[0]).limit_denominator(100) - a - b
        P.append(part("Find", f"Find an expression, in terms of n, for the {nq} in stage n.", 4,
                      [f"First differences {', '.join(fm(x) for x in d1[:3])}", f"Constant second difference {fm(sd)}, so coefficient of n² is {fm(sd)}/2 = {fm(float(a))}",
                       f"Remaining terms found by substitution (b = {fm(float(b))}, constant = {fm(float(c0))})", f"Rule: {rule} (accept equivalent forms)"], "B", rule))
    else:
        dd = d1[0]
        P.append(part("Describe", f"Describe how the {nq} changes from one stage to the next.", 2,
                      [f"Common difference of {fm(dd)} found", f"States the constant (linear) change in context: {bdesc}"], "B", f"{'Increases' if dd > 0 else 'Decreases'} by {fm(abs(dd))} each stage"))
        b0 = vals[0] - dd
        P.append(part("Find", f"Find an expression, in terms of n, for the {nq} in stage n.", 3,
                      [f"Common difference {fm(dd)} identified", f"Rule contains the term {fm(dd)}n", f"Constant found by substitution; rule {rule}"], "B", rule))
    P.append(part("Show", f"A further stage, stage {v}, is checked and the {nq} there is found to be {fm(f(v))}{u}. Show that your rule in part (c) gives this value.", 2,
                  [f"Substitutes n = {v} into the rule", f"Obtains {fm(f(v))}, so the rule is consistent"], "B", fm(f(v))))
    P.append(part("Use", f"Use your rule to find the {nq} in stage {p}.", 2,
                  [f"Substitutes n = {p}", f"{fm(f(p))}{u} (accept ECF from an incorrect rule in (c))"], "B", f"{fm(f(p))}{u}"))
    stext, sn = solve
    T = f(sn)
    if scustom:
        P.append(part("Find", stext, 3, scustom[0], "B", scustom[1]))
    elif quad:
        a = Fr(sd).limit_denominator(100) / 2
        b = Fr(d1[0]).limit_denominator(100) - 3 * a
        c0 = Fr(vals[0]).limit_denominator(100) - a - b
        Cc = c0 - Fr(T).limit_denominator(100)
        den = 1
        for x in (a, b, Cc):
            den = den * x.denominator // __import__("math").gcd(den, x.denominator)
        A, B, C = a * den, b * den, Cc * den
        other = -B / A - sn
        P.append(part("Find", stext, 3,
                      [f"Forms the equation {rule} = {fm(T)}", f"Rearranges to {poly(float(A), float(B), float(C))} = 0 and solves", f"n = {sn} (the other root {fm(float(other))} is rejected as a stage number must be a positive whole number)"],
                      "B", f"n = {sn}"))
    else:
        P.append(part("Find", stext, 3, [f"Forms the equation {rule} = {fm(T)}", "Rearranges correctly", f"n = {sn}"], "B", f"n = {sn}"))
    P.append(part("Explain", g[0], 4, g[1], "C", g[2]))
    P.append(part(h[0], h[1], len(h[2]), h[2], "B", h[3]))
    P.append(part(i[0], i[1], 3, i[2], "C", i[3]))
    P.append(part(j[0], j[1], 2, j[2], "C", j[3]))
    PP("Standard Mathematics", "B-INVESTIGATION", "Investigating patterns (Criterion B)", d, context, P, title=title)
    return f
