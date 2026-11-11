import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write
S = "Standard Mathematics"; T = "D-REALLIFE"; GC = "orientation in space and time"
def Q(topic, diff, ctx, parts):
    PP(S, T, topic, diff, ctx, parts, calc=True, global_context=GC)
def P(cmd, text, marks, ms, ans, crit="D"):
    return part(cmd, text, marks, ms, crit, ans)
def C(cmd, text, marks, ms, ans):
    return part(cmd, text, marks, ms, "C", ans)
def sf(x, n=3):
    if x == 0: return "0"
    d = n - 1 - math.floor(math.log10(abs(x)))
    v = round(x, d)
    return f"{v:.{max(d,0)}f}"
def hm(h):
    m = round(h * 60); return f"{m//60} h {m%60:02d} min"
def clock(m):
    m %= 1440; return f"{m//60:02d}:{m%60:02d}"
