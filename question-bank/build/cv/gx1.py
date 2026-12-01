from lib2 import *
S="Extended Mathematics"
def a1(r):
    n1,n2=pick(r,NAMES),pick(r,NAMES)
    a=r.randint(3,9); c=r.randint(2,8)
    while c==a: c=r.randint(2,8)
    x=r.choice([4,5,6,8,10,12]); y=r.choice([3,5,7,9])  # adult/child price
    p=r.choice(["museum","cinema","science fair","zoo","concert hall"])
    t1=a*x+c*y; b=r.randint(2,9); d=r.randint(2,9)
    while b*c==a*d or b==a: b=r.randint(2,9); d=r.randint(2,9)
    t2=b*x+d*y
    det=a*d-b*c
    sol_x=Fraction(t1*d-t2*c,det); sol_y=Fraction(a*t2-b*t1,det)
    assert sol_x==x and sol_y==y
    return build(S,"Algebra","Simultaneous equations","MEDIUM",f"Simultaneous equations: {a} adult and {c} child tickets cost ${t1}, {b} adult and {d} child tickets cost ${t2}",
    f"At a {p}, {n1} buys {a} adult tickets and {c} child tickets for ${t1}. {n2} buys {b} adult tickets and {d} child tickets for ${t2}. Let an adult ticket cost $x and a child ticket cost $y.",
    [("Write down two equations in x and y.",2,f"{a}x + {c}y = {t1}; {b}x + {d}y = {t2}",[f"{a}x + {c}y = {t1}",f"{b}x + {d}y = {t2}"]),
     ("Solve the equations to find the price of an adult ticket and of a child ticket.",4,f"adult ${x}, child ${y}",[f"Multiply to match one coefficient (e.g. ×{b} and ×{a})","Subtract to eliminate one variable",f"x = {x}",f"y = {y}"]),
     (f"Find the cost of {a+b} adult tickets and {c+d} child tickets.",2,f"${(a+b)*x+(c+d)*y}",[f"{a+b}×{x} + {c+d}×{y}",f"${(a+b)*x+(c+d)*y}"])],
    terms=["Write down","Solve","Find"])
def co(c,v="x"):
    return ("+ " if c>=0 else "− ")+(v if abs(c)==1 else f"{abs(c)}{v}")
def a2(r):
    p,q=r.randint(1,6),r.randint(2,9)
    x=r.randint(q+3,q+10); A=(x+p)*(x-q); b=p-q
    eq=f"x² {co(b)} − {A+p*q} = 0" if b!=0 else f"x² − {A+p*q} = 0"
    return build(S,"Algebra","Quadratic equations","MEDIUM",f"Quadratics: a rectangular plot with sides (x + {p}) m and (x − {q}) m has area {A} m²",
    f"A rectangular plot has length (x + {p}) m and width (x − {q}) m. Its area is {A} m².",
    [(f"Show that the area equation can be written as {eq}.",2,"shown",[f"(x + {p})(x − {q}) = x² {co(b)} − {p*q}",f"Set equal to {A} and rearrange: {eq}"]),
     ("Solve the equation by factorising.",3,f"x = {x} or x = {-(x+b)}",["Find two numbers with the right sum and product","Factorise into two brackets",f"x = {x} or x = {-(x+b)}"]),
     ("State why only one solution is possible in this context and find the dimensions of the plot.",2,f"{x+p} m by {x-q} m",[f"x must be greater than {q} for the width to be positive",f"length {x+p} m, width {x-q} m"])],
    terms=["Show that","Solve","State"])
def a3(r):
    h=r.randint(2,9); k=r.randint(1,12); a=r.choice([1,1,2])
    b=-2*a*h; c=a*h*h+k
    expr=f"{'' if a==1 else a}x² {co(b)} {('+' if c>=0 else '−')} {abs(c)}"
    return build(S,"Functions and graphs","Completing the square","MEDIUM",f"Completing the square: f(x) = {expr}",
    f"The profit of a stall, in dollars, is modelled by f(x) = {expr}, where x is the number of hours open.",
    [(f"Write f(x) in the form {'' if a==1 else 'a'}(x − p)² + q.",3,f"f(x) = {'' if a==1 else str(a)}(x − {h})² + {k}",["Factor out the coefficient of x² (if not 1) and halve the x coefficient",f"(x − {h})² gives the squared term",f"constant term q = {k}"]),
     ("Write down the coordinates of the minimum point.",1,f"({h}, {k})",[f"({h}, {k})"]),
     (f"Find the value of f(x) when x = {h+2}.",2,f"{a*4+k}",[f"substitute x = {h+2}",f"{a*4+k}"])],
    terms=["Write","Find"])
def a4(r):
    u=r.randint(3,20); d=r.randint(2,9); n=r.randint(12,25); N=r.randint(40,70)
    nth=lambda k:u+(k-1)*d
    Sn=n*(2*u+(n-1)*d)//2
    T=nth(N)-r.randint(0,d-1)
    k=1
    while nth(k)<=T: k+=1
    cc=u-d
    return build(S,"Sequences and series","Arithmetic sequences","MEDIUM",f"Arithmetic sequence: {u}, {u+d}, {u+2*d}, ... find the nth term, the sum of {n} terms and the first term above {T}",
    f"An arithmetic sequence begins {u}, {u+d}, {u+2*d}, …",
    [("Find a formula for the nth term.",2,f"u_n = {d}n {'+' if cc>=0 else '−'} {abs(cc)}",[f"d = {d}",f"u_n = {u} + (n − 1){d} = {d}n {'+' if cc>=0 else '−'} {abs(cc)}"]),
     (f"Calculate the sum of the first {n} terms.",2,f"{Sn}",[f"S = {n}/2 × (2×{u} + {n-1}×{d})",f"{Sn}"]),
     (f"Find the first term of the sequence that is greater than {T}.",3,f"term {k}, value {nth(k)}",[f"{d}n {'+' if cc>=0 else '−'} {abs(cc)} > {T}",f"n > {(T-cc)/d:.2f}, so n = {k}",f"u_{k} = {nth(k)}"])],
    calc=True,terms=["Find","Calculate"])
def a5(r):
    u=r.choice([2,3,4,5,6,8,10]); q=Fraction(r.choice([2,3,4,Fraction(1,2),Fraction(1,3)])); n=r.randint(5,9)
    un=u*q**(n-1); Sn=u*(1-q**n)/(1-q)
    ctx=r.choice(["bacteria cultures","a rumour spreading","a bouncing ball's rebound heights","a loan balance multiplied each month"])
    inf=abs(q)<1
    return build(S,"Sequences and series","Geometric sequences","HARD",f"Geometric sequence: first term {u}, common ratio {fmt(q)}, find term {n} and the sum of {n} terms",
    f"A model for {ctx} is a geometric sequence with first term {u} and common ratio {fmt(q)}.",
    [(f"Find the {n}th term.",2,fmt(un),[f"u_n = {u} × {fmt(q)}^{n-1}",fmt(un)]),
     (f"Calculate the sum of the first {n} terms. Give your answer to 3 significant figures.",3,f"{float(Sn):.3g}",["S_n = u(1 − r^n)/(1 − r)",f"= {u}(1 − {fmt(q)}^{n})/(1 − {fmt(q)})",f"{float(Sn):.3g}"]),
     ("State whether the sum to infinity exists, giving a reason.",2,(f"Yes: |r| < 1, S∞ = {fmt(Fraction(u)/(1-q))}") if inf else "No: |r| ≥ 1 so the terms do not get smaller",["Compare |r| with 1",("S∞ = u/(1 − r) = "+fmt(Fraction(u)/(1-q))) if inf else "The terms do not get smaller, so the sum has no limit"])],
    calc=True,terms=["Find","Calculate","State"])
def a6(r):
    P=r.choice([1500,2000,2500,3000,4000,5000]); i=r.choice([2,3,4,5,6]); n=r.randint(4,10); tgt=int(r.choice([1.3,1.4,1.5,1.6,2])*P)
    A=P*(1+i/100)**n; t=math.log(tgt/P)/math.log(1+i/100)
    return build(S,"Number","Compound interest and logarithms","HARD",f"Compound interest: ${P} at {i}% per year, value after {n} years and time to reach ${tgt}",
    f"{pick(r,NAMES)} invests ${P} in an account paying {i}% compound interest per year.",
    [(f"Calculate the value of the investment after {n} years. Give your answer to the nearest cent.",2,f"${A:,.2f}",[f"{P} × {1+i/100:g}^{n}",f"${A:,.2f}"]),
     (f"Find how many years it takes for the investment to reach ${tgt}. Give your answer to 1 decimal place.",4,f"{t:.1f} years",[f"{P} × {1+i/100:g}^t = {tgt}",f"{1+i/100:g}^t = {tgt/P:g}",f"Take logarithms: t log {1+i/100:g} = log {tgt/P:g}",f"t = {t:.1f}"])],
    calc=True,terms=["Calculate","Find"])
def a7(r):
    m=r.choice([3.2,4.5,6.1,7.2,2.8,5.4]); e=r.randint(3,8); m2=r.choice([2,4,5,2.5,1.6]); e2=r.randint(2,5)
    prod=m*m2*10**(e+e2); ex=int(math.floor(math.log10(prod))); mant=prod/10**ex
    q=(m*10**e)/(m2*10**e2); qe=int(math.floor(math.log10(q))); qm=q/10**qe
    return build(S,"Number","Standard form","MEDIUM",f"Standard form: A = {m} × 10^{e} and B = {m2} × 10^{e2}, product and quotient",
    f"A = {m} × 10^{e} and B = {m2} × 10^{e2}.",
    [("Calculate A × B. Give your answer in standard form.",3,f"{mant:.3g} × 10^{ex}",[f"Multiply the numbers: {m} × {m2} = {m*m2:g}",f"Add the powers of 10: {e+e2}",f"Standard form: {mant:.3g} × 10^{ex}"]),
     ("Calculate A ÷ B. Give your answer in standard form to 3 significant figures.",3,f"{qm:.3g} × 10^{qe}",[f"Divide the numbers: {m} ÷ {m2} = {m/m2:.4g}",f"Subtract the powers: {e-e2}",f"{qm:.3g} × 10^{qe}"])],
    calc=True,terms=["Calculate"])
def a8(r):
    x1,y1=r.randint(-6,0),r.randint(-5,5); dx=r.choice([2,3,4,5]); dy=r.choice([2,4,6,-3,-6,3])
    m=Fraction(dy,dx); x2,y2=x1+dx,y1+dy; c=Fraction(y1)-m*x1; mp=Fraction(-dx,dy)
    L2=dx*dx+dy*dy; mid=(Fraction(x1+x2,2),Fraction(y1+y2,2)); sq=math.isqrt(L2)**2==L2
    lens=str(math.isqrt(L2)) if sq else f"√{L2}"
    return build(S,"Geometry and trigonometry","Coordinate geometry","MEDIUM",f"Coordinate geometry: points P({x1}, {y1}) and Q({x2}, {y2}), gradient, equation, midpoint, length",
    f"P has coordinates ({x1}, {y1}) and Q has coordinates ({x2}, {y2}).",
    [("Calculate the gradient of PQ.",2,fmt(m),[f"({y2} − ({y1})) ÷ ({x2} − ({x1}))",fmt(m)]),
     ("Find the equation of the line PQ in the form y = mx + c.",2,f"y = {fmt(m)}x + {fmt(c)}",["Use y − y₁ = m(x − x₁) with a point",f"y = {fmt(m)}x + {fmt(c)}"]),
     ("Write down the gradient of a line perpendicular to PQ.",1,fmt(mp),[fmt(mp)]),
     ("Find the midpoint of PQ.",2,f"({fmt(mid[0])}, {fmt(mid[1])})",["Average the x and y coordinates",f"({fmt(mid[0])}, {fmt(mid[1])})"]),
     ("Calculate the length of PQ. Give an exact answer.",2,lens,[f"PQ² = {dx}² + {dy}² = {L2}",f"PQ = {lens}"])],
    terms=["Calculate","Find","Write down"])
