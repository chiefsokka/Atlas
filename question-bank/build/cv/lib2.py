import json, os, math, random
from fractions import Fraction
from lib import save, OUT
L="abcdefghij"
def fmt(x, dp=None):
    if isinstance(x, Fraction): return f"{x.numerator}/{x.denominator}" if x.denominator!=1 else str(x.numerator)
    if dp is not None: return f"{x:.{dp}f}"
    if isinstance(x,float) and x==int(x): return str(int(x))
    return f"{x:g}" if isinstance(x,float) else str(x)
def build(subject, topic, sub, diff, title, intro, parts, crit="A", calc=False, fmtk="A-SET", terms=None):
    """parts: list of (question text, marks, answer text, [bps])"""
    text = intro.strip() + "\n\n" if intro else ""
    ans=[];ms=[];tot=0
    single = len(parts)==1
    for i,(q,m,a,bps) in enumerate(parts):
        assert len(bps)==m, (title, i, m, bps)
        lab = "" if single else f"({L[i]}) "
        text += f"{lab}{q} [{m}]" + ("\n" if i<len(parts)-1 else "")
        ans.append(f"{lab}{a}")
        for j,b in enumerate(bps): ms.append(f"{lab}BP{j+1} (1): {b}")
        tot += m
    return dict(subject=subject, topic=topic, subtopic=sub, difficulty=diff, qType="STRUCTURED" if tot>3 else "SHORT",
        maxMarks=tot, title=title[:120], text=text, answer="\n".join(ans), markScheme="\n".join(ms),
        commandTerms=terms or [], criterion=crit, criteria={crit: tot}, calculator=calc, format=fmtk, tags=["pp", fmtk])
NAMES=["Amira","Tariq","Nadia","Rafi","Sofia","Imran","Leila","Karim","Maya","Zayn","Anika","Omar","Priya","Daniel","Lina","Hassan","Tara","Yusuf","Elena","Arman"]
def pick(r, xs): return xs[r.randrange(len(xs))]
def dedupe_save(fname, rows, prefix, start=1):
    seen=set(); out=[]
    for r in rows:
        if r["title"] in seen: continue
        seen.add(r["title"]); out.append(r)
    path=os.path.join(OUT,fname)
    for i,r in enumerate(out): r["id"]=f"{prefix}-{start+i:03d}"
    json.dump(out, open(path,"w"), indent=1, ensure_ascii=False)
    return len(out)
