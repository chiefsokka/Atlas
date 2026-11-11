import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write
S = "Extended Mathematics"; T = "D-REALLIFE"
GS = "globalization and sustainability"; FD = "fairness and development"
def Q(topic, diff, gc, ctx, parts):
    PP(S, T, topic, diff, ctx, parts, calc=True, global_context=gc)
def g(x, n=2):
    s = f"{x:.{n}f}"
    return s.rstrip("0").rstrip(".") if "." in s else s
def th(x):  # thousands with space
    return f"{x:,.0f}".replace(",", " ")
def P(cmd, text, marks, ms, crit, ans):
    return part(cmd, text, marks, ms, crit, ans)
