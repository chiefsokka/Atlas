import sys, os, math, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write
from fractions import Fraction as F
SUB = "Standard Mathematics"
TOP = "Statistics and probability"
def fr(x):
    x = F(x).limit_denominator(100000)
    return f"{x.numerator}/{x.denominator}" if x.denominator != 1 else str(x.numerator)
def g(x, n=2):
    s = f"{x:.{n}f}"
    return s
def med(l):
    l = sorted(l); n = len(l)
    return l[n//2] if n % 2 else (l[n//2-1]+l[n//2])/2
def quart(l):
    l = sorted(l); n = len(l)
    lo = l[:n//2]; hi = l[(n+1)//2:]
    return med(lo), med(l), med(hi)
def tbl(rows):
    return " ; ".join(" | ".join(str(c) for c in r) for r in rows)
