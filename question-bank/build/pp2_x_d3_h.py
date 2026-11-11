import re, math
from pp_common import PP, part
GC = "scientific and technical innovation"
def P(cmd, text, ms, crit, ans):
    m = sum(int(re.search(r"\((\d+)\)\s*$", l).group(1)) if re.search(r"\((\d+)\)\s*$", l) else 1 for l in ms)
    return part(cmd, text, m, ms, crit, ans)
def Q(topic, diff, ctx, parts, calc=True):
    return PP("Extended Mathematics", "D-REALLIFE", topic, diff, ctx, parts, calc=calc, global_context=GC)
def s3(x): return f"{x:.3g}"
