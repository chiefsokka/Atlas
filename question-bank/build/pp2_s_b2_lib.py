import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write

TOPIC = "Investigating patterns (Criterion B)"

def G(x, dp=None):
    """format number: grouped with thin spaces; dp=None -> integer if whole else up to 4 dp trimmed"""
    if dp is None:
        if abs(x - round(x)) < 1e-9:
            s = f"{int(round(x)):,}"
        else:
            s = f"{x:,.4f}".rstrip("0").rstrip(".")
    else:
        s = f"{x:,.{dp}f}"
    return s.replace(",", " ")

def Q(diff, ctx, qty, f, fm, parts, calc=False):
    vals = [fm(f(i)) for i in (1, 2, 3)]
    tbl = ("| Stage n | 1 | 2 | 3 | 4 | 5 |\n|---|---|---|---|---|---|\n| " + qty + " | " + " | ".join(vals) + " | ? | ? |")
    PP("Standard Mathematics", "B-INVESTIGATION", TOPIC, diff, ctx.strip() + "\n\n" + tbl, parts, calc=calc)

def seq(init, rule, N=40):
    s = list(init)
    while len(s) < N:
        s.append(rule(s))
    return lambda n: s[n - 1]

def first(pred, N=2000):
    for n in range(1, N):
        if pred(n):
            return n

def exact(f, T, N=3000):
    for n in range(1, N):
        if abs(f(n) - T) < 1e-9:
            return n
    return None

def pa(f, fm, what="the table"):
    return part("Complete", "Complete the table for stages 4 and 5.", 2,
                [f"Stage 4: {fm(f(4))} (1)", f"Stage 5: {fm(f(5))} (1)"], "B", f"Stage 4: {fm(f(4))}; stage 5: {fm(f(5))}")

def pb_lin(f, qty_word, unit=""):
    d = f(2) - f(1)
    w = "increases" if d > 0 else "decreases"
    return part("Describe", f"Describe the pattern in the values of {qty_word} as the stage number increases.", 2,
                ["Compares consecutive values / finds the differences (1)", f"States that the value {w} by {G(abs(d))}{unit} at every stage (1)"], "B",
                f"{w.capitalize()} by {G(abs(d))}{unit} each stage")

def pb_geo(f, qty_word, ratio_txt):
    return part("Describe", f"Describe the pattern in the values of {qty_word} as the stage number increases.", 2,
                ["Compares consecutive values (ratios or multiplication) rather than differences (1)", f"States that each value is {ratio_txt} (1)"], "B", f"Each value is {ratio_txt}")

def pb_quad(f, qty_word):
    d = [f(i + 1) - f(i) for i in range(1, 6)]
    return part("Describe", f"Describe the pattern in the values of {qty_word} as the stage number increases.", 2,
                [f"Finds the first differences {', '.join(G(x) for x in d[:4])}... (1)", f"States that the differences themselves increase by {G(d[1]-d[0])} each time (1)"], "B",
                f"Differences {', '.join(G(x) for x in d[:4])}, increasing by {G(d[1]-d[0])} each time")

def pc_lin(f, rule, qty_word):
    d = f(2) - f(1)
    return part("Find", f"Find a general rule for {qty_word} in terms of n.", 3,
                [f"Identifies the constant difference {G(d)} (1)", f"Rule has the form {G(d)}n + c, with c found using stage 1 (1)", f"Correct rule {rule} (1) (accept equivalent forms)"], "B", rule)

def pc_geo(rule, ratio, start, qty_word):
    return part("Find", f"Find a general rule for {qty_word} in terms of n.", 3,
                [f"Identifies the common multiplier {ratio} (1)", f"Identifies the starting value {start} and that n appears as a power (1)", f"Correct rule {rule} (1) (accept equivalent forms)"], "B", rule)

def pc_quad(f, rule, qty_word, marks=4):
    s = f(3) - 2 * f(2) + f(1)
    a = s / 2
    ms = [f"Second difference is constant ({G(s)}), so the rule has an n² term with coefficient {G(a)} (1)",
          f"Subtracts {G(a)}n² from the values to leave a linear pattern (1)",
          "Finds the remaining linear part / constant (1)",
          f"Correct rule {rule} (1) (accept equivalent forms)"]
    if marks == 3:
        ms = ms[:1] + ms[2:]
    return part("Find", f"Find a general rule for {qty_word} in terms of n.", marks, ms, "B", rule)

def pd(lead, k, f, fm, rule_sub=""):
    return part("Show that", f"{lead} Show that your rule gives this value.", 2,
                [f"Substitutes n = {k} into the rule{(' to get ' + rule_sub) if rule_sub else ''} (1)", f"Evaluates correctly to {fm(f(k))} (1)"], "B", f"{fm(f(k))}")

def pe(text, N, f, fm, extra=None, marks=2):
    ms = [f"Substitutes n = {N} into the rule (1)", f"Value {fm(f(N))} (1)"]
    if marks == 3:
        ms = [f"Substitutes n = {N} into the rule (1)", extra or "Evaluates the power / product correctly (1)", f"Value {fm(f(N))} (1)"]
    return part("Predict", text, marks, ms, "B", fm(f(N)))
