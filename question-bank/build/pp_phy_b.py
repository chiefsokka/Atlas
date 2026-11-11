"""Physics B-INQUIRY + BCD-INVESTIGATION past-paper-style questions -> pp-physics-b.json"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write
import pp_phy_b_inq as INQ
import pp_phy_b_bcd as BCD

L = "ABCDEFG"
def cap(s): return s[0].upper() + s[1:]

def rebalance(items, key):
    rank = {"EASY": 0, "MEDIUM": 1, "HARD": 2}
    order = sorted(range(len(items)), key=lambda i: (rank[key(items[i])], i))
    out = {}
    for pos, i in enumerate(order):
        out[i] = "EASY" if pos < 11 else ("MEDIUM" if pos < 22 else "HARD")
    return out

_dI = rebalance(INQ.D, lambda q: q["diff"])
for n, q in enumerate(INQ.D):
    q["diff"] = _dI[n]
    rnd = random.Random(100 + n)
    rows = [(q["iv"], "independent"), (q["dv"], "dependent")] + [(c, "control") for c in q["ctl"]]
    shuf = rows[:]; rnd.shuffle(shuf)
    table = "\n".join(f"{v} | ..........." for v, _ in shuf)
    tbl_t = ["Variable | Type (independent / dependent / control)", table]
    variants_a = [
      "(i) State a suitable research question for this investigation. (ii) Classify each variable in the table as independent, dependent or control.",
      "(i) Write a research question that the student could investigate. (ii) For each variable in the table, write independent, dependent or control.",
    ]
    ta = variants_a[n % 2] + "\n" + "\n".join(tbl_t)
    a = part(["State", "Classify"], ta, 4,
        [f"Research question links the independent and the dependent variable, e.g. {q['rq']} (1)",
         f"Independent variable: {q['iv']} (1)",
         f"Dependent variable: {q['dv']} (1)",
         f"All three controls identified: {'; '.join(q['ctl'])} (1)"], "B",
        f"RQ: {q['rq']} IV: {q['iv']}. DV: {q['dv']}. Controls: {'; '.join(q['ctl'])}.")
    h = q["hyp"]
    b = part("Formulate", ["Formulate a hypothesis for this investigation in the form: If ..., then ..., because ... ",
                            "Write a testable hypothesis that links the variables, using the sentence structure If ..., then ..., because ... "][n % 2], 3,
        [f"'If' links a change in the independent variable: {h[0]} (1)", f"'then' predicts the effect on the dependent variable: {h[1]} (1)", f"'because' gives a correct scientific reason: {h[2]} (1)"], "B",
        f"If {h[0]}, then {h[1]}, because {h[2]}.")
    opts, ai, why = q["eq"]
    optt = "  ".join(f"{L[i]} {o};" for i, o in enumerate(opts))
    ctext = (f"(i) Select the most suitable equipment to measure the dependent variable: {optt[:-1]}.\n"
             f"(ii) Suggest a suitable range and interval for the independent variable and the number of repeats the student should take.")
    c = part(["Select", "Suggest"], ctext, 3,
        [f"Option {L[ai]}, {opts[ai]}: {why} (1)", f"Suitable range and interval, e.g. {q['rng'].split(';')[0]} (1)", "At least 3 repeats at each value (and the mean calculated) (1)"], "B",
        f"({L[ai]}) {opts[ai]}; {q['rng']}")
    cmd, ptxt, pm, pms, pans = q["pred"]
    d = part(cmd, ptxt, pm, pms, "B", pans)
    e = part(["Identify", "State"], "Identify one risk in this investigation and state one precaution that reduces it.", 2,
        [f"Risk: {q['risk']}", f"Precaution: {q['prec']}"], "B", f"Risk: {q['risk']} Precaution: {q['prec']}")
    ev, how, rs = q["ext"]
    f = part(["Suggest"], ["The student wants to extend the investigation. Suggest another variable that could be investigated, how it could be varied and measured, and how it might affect the result.",
                           "Suggest a further independent variable the student could investigate next, describing how it would be changed and the effect it is expected to have."][n % 2], 3,
        [f"A different, suitable independent variable: {ev} (1)", f"How it is changed or measured: {how} (1)", f"Expected effect with reason: {rs} (1)"], "B",
        f"{cap(ev)}: {how}; {rs}.")
    PP("Physics", "B-INQUIRY", q["topic"], q["diff"], q["ctx"], [a, b, c, d, e, f], calc=True)

_B = BCD.build(part)
_dB = rebalance(_B, lambda q: q["diff"])
for j, q in enumerate(_B):
    q["diff"] = _dB[j]
for q in _B:
    PP("Physics", "BCD-INVESTIGATION", q["topic"], q["diff"], q["ctx"], q["parts"], calc=True)

write("pp-physics-b.json")
