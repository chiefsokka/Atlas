import re, math
from pp_common import PP, part
GC = "scientific and technical innovation"
def P(cmd, text, ms, crit, ans):
    m = sum(int(re.search(r"\((\d+)\)\s*$", l).group(1)) if re.search(r"\((\d+)\)\s*$", l) else 1 for l in ms)
    return part(cmd, text, m, ms, crit, ans)
def Q(topic, diff, ctx, parts):
    return PP("Standard Mathematics", "D-REALLIFE", topic, diff, ctx, parts, calc=True, global_context=GC)
def s3(x): return f"{x:.3g}"
