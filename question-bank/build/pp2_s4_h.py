import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part as P, write
S = "Standard Mathematics"; D = "D-REALLIFE"
GS = "globalization and sustainability"; FD = "fairness and development"
def f(x, d=2): return f"{x:,.{d}f}".replace(",", "")
def t(rows): return "\n".join(" | ".join(str(c) for c in r) for r in rows)
