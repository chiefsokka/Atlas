"""Computed physics and chemistry calculation families (answers calculated in code)."""
import random
from common import add, fmt

AR = {"H": 1, "C": 12, "N": 14, "O": 16, "Na": 23, "Mg": 24, "Al": 27, "S": 32, "Cl": 35.5, "K": 39, "Ca": 40, "Fe": 56, "Cu": 63.5, "Zn": 65}
COMPOUNDS = [("NaCl", {"Na": 1, "Cl": 1}), ("H₂O", {"H": 2, "O": 1}), ("CO₂", {"C": 1, "O": 2}), ("MgO", {"Mg": 1, "O": 1}), ("CaCO₃", {"Ca": 1, "C": 1, "O": 3}),
             ("H₂SO₄", {"H": 2, "S": 1, "O": 4}), ("NaOH", {"Na": 1, "O": 1, "H": 1}), ("Mg(OH)₂", {"Mg": 1, "O": 2, "H": 2}), ("Al₂O₃", {"Al": 2, "O": 3}),
             ("HCl", {"H": 1, "Cl": 1}), ("CuSO₄", {"Cu": 1, "S": 1, "O": 4}), ("ZnO", {"Zn": 1, "O": 1}), ("NH₃", {"N": 1, "H": 3}), ("CH₄", {"C": 1, "H": 4}),
             ("KOH", {"K": 1, "O": 1, "H": 1}), ("Fe₂O₃", {"Fe": 2, "O": 3}), ("CaO", {"Ca": 1, "O": 1}), ("Na₂CO₃", {"Na": 2, "C": 1, "O": 3})]


def mr(c): return sum(AR[e] * n for e, n in c.items())


def build_physics(n):
    S = "Physics"; R = random.Random(21)
    dd = lambda i: ("EASY", "MEDIUM", "HARD")[min(2, i * 3 // n)]
    for i in range(n):
        d, t = R.randint(40, 900), R.randint(4, 60)
        add(S, "Forces and motion", "Speed", dd(i), 2, f"A cyclist travels {d} m in {t} s. Calculate her average speed in m/s, to 3 s.f.",
            ["BP1 (1): speed = distance ÷ time = " + f"{d} ÷ {t}", f"BP2 (1): {fmt(d/t, sf=3)} m/s"], f"{fmt(d/t, sf=3)} m/s", "SHORT", command=["Calculate"], calc=True)
        m, a = R.randint(2, 90), R.randint(1, 9)
        add(S, "Forces and motion", "Newton's second law", dd(i), 2, f"A force acts on a {m} kg trolley and gives it an acceleration of {a} m/s². Calculate the resultant force.",
            ["BP1 (1): F = ma = " + f"{m} × {a}", f"BP2 (1): {m*a} N"], f"{m*a} N", "SHORT", command=["Calculate"])
        u, a2, t2 = R.randint(0, 12), R.randint(1, 6), R.randint(2, 10)
        add(S, "Forces and motion", "Acceleration", dd(i), 3, f"A car starts at {u} m/s and accelerates uniformly at {a2} m/s² for {t2} s.\n(a) Calculate its final speed. [2]\n(b) Calculate the distance it travels in this time. [1]",
            [f"(a) BP1 (1): v = u + at = {u} + {a2}×{t2}", f"BP2 (1): {u + a2*t2} m/s", f"(b) BP1 (1): s = ut + ½at² = {fmt(u*t2 + 0.5*a2*t2*t2)} m"], f"(a) {u+a2*t2} m/s (b) {fmt(u*t2+0.5*a2*t2*t2)} m", command=["Calculate"])
        mass, v = R.randint(2, 80), R.randint(2, 25)
        add(S, "Energy and work", "Kinetic energy", dd(i), 3, f"A {mass} kg object moves at {v} m/s. Calculate its kinetic energy.",
            ["BP1 (1): KE = ½mv²", f"BP2 (1): ½ × {mass} × {v}²", f"BP3 (1): {fmt(0.5*mass*v*v)} J"], f"{fmt(0.5*mass*v*v)} J", "SHORT", command=["Calculate"])
        h = R.randint(2, 60)
        add(S, "Energy and work", "Gravitational potential energy", dd(i), 3, f"Calculate the gain in gravitational potential energy when a {mass} kg mass is lifted {h} m. (g = 10 N/kg)",
            ["BP1 (1): GPE = mgh", f"BP2 (1): {mass} × 10 × {h}", f"BP3 (1): {mass*10*h} J"], f"{mass*10*h} J", "SHORT", command=["Calculate"])
        W, tt = R.randint(2, 80) * 100, R.randint(2, 50)
        add(S, "Energy and work", "Power", dd(i), 2, f"A motor transfers {W} J of energy in {tt} s. Calculate its power.",
            ["BP1 (1): P = E ÷ t", f"BP2 (1): {fmt(W/tt, sf=3)} W"], f"{fmt(W/tt, sf=3)} W", "SHORT", command=["Calculate"], calc=True)
        V, Rr = R.randint(3, 24), R.randint(2, 60)
        add(S, "Electricity and magnetism", "Ohm's law", dd(i), 3, f"A {V} V supply is connected across a {Rr} Ω resistor. Calculate (a) the current [2] and (b) the power dissipated [1], both to 3 s.f.",
            [f"(a) BP1 (1): I = V ÷ R = {V} ÷ {Rr}", f"BP2 (1): {fmt(V/Rr, sf=3)} A", f"(b) BP1 (1): P = VI = {fmt(V*V/Rr, sf=3)} W"], f"(a) {fmt(V/Rr, sf=3)} A (b) {fmt(V*V/Rr, sf=3)} W", command=["Calculate"], calc=True)
        f, lam = R.randint(2, 500), R.choice([0.5, 1.2, 2.5, 3.0, 0.8, 4.0])
        add(S, "Waves, light and sound", "Wave equation", dd(i), 2, f"A wave has frequency {f} Hz and wavelength {lam} m. Calculate its speed.",
            ["BP1 (1): v = fλ", f"BP2 (1): {fmt(f*lam)} m/s"], f"{fmt(f*lam)} m/s", "SHORT", command=["Calculate"])
        mass2, dT = R.randint(1, 6), R.randint(10, 80)
        add(S, "Thermal physics", "Specific heat capacity", dd(i), 3, f"How much energy is needed to raise the temperature of {mass2} kg of water by {dT}°C? (specific heat capacity of water = 4200 J/kg°C)",
            ["BP1 (1): Q = mcΔθ", f"BP2 (1): {mass2} × 4200 × {dT}", f"BP3 (1): {mass2*4200*dT} J"], f"{mass2*4200*dT} J", "SHORT", command=["Calculate"])
        mm, vol = R.randint(50, 900), R.choice([20, 25, 40, 50, 80, 100])
        add(S, "Forces and motion", "Density", dd(i), 2, f"A block has mass {mm} g and volume {vol} cm³. Calculate its density in g/cm³.",
            ["BP1 (1): density = mass ÷ volume", f"BP2 (1): {fmt(mm/vol, sf=3)} g/cm³"], f"{fmt(mm/vol, sf=3)} g/cm³", "SHORT", command=["Calculate"], calc=True)
        Fp, A = R.randint(20, 900), R.choice([0.2, 0.5, 0.04, 0.1, 0.25])
        add(S, "Forces and motion", "Pressure", dd(i), 2, f"A force of {Fp} N acts on an area of {A} m². Calculate the pressure.",
            ["BP1 (1): p = F ÷ A", f"BP2 (1): {fmt(Fp/A, sf=3)} Pa"], f"{fmt(Fp/A, sf=3)} Pa", "SHORT", command=["Calculate"], calc=True)
        useful, tot = R.randint(20, 90), 100
        e = R.randint(150, 900)
        add(S, "Energy and work", "Efficiency", dd(i), 3, f"A machine receives {e} J and transfers {e*useful//100} J usefully. Calculate its efficiency as a percentage and state the wasted energy.",
            ["BP1 (1): efficiency = useful ÷ total × 100", f"BP2 (1): {fmt(e*useful//100/e*100, sf=3)}%", f"BP3 (1): wasted = {e - e*useful//100} J"], f"{fmt(e*useful//100/e*100, sf=3)}%; {e - e*useful//100} J wasted", command=["Calculate", "State"], calc=True)


def build_chem(n):
    S = "Chemistry"; R = random.Random(33)
    dd = lambda i: ("EASY", "MEDIUM", "HARD")[min(2, i * 3 // n)]
    for i in range(n):
        f, comp = R.choice(COMPOUNDS)
        m = mr(comp)
        add(S, "Chemical calculations", "Relative formula mass", dd(i), 2, f"Calculate the relative formula mass (Mr) of {f}. (Ar: " + ", ".join(f"{e} = {AR[e]:g}" for e in comp) + ")",
            ["BP1 (1): sum of Ar × number of each atom", f"BP2 (1): Mr = {m:g}"], f"{m:g}", "SHORT", command=["Calculate"])
        g = R.randint(2, 80) * 5
        mol = g / m
        add(S, "Chemical calculations", "Moles from mass", dd(i), 3, f"Calculate the number of moles in {g} g of {f}. (Ar: " + ", ".join(f"{e} = {AR[e]:g}" for e in comp) + ")",
            [f"BP1 (1): Mr = {m:g}", "BP2 (1): moles = mass ÷ Mr", f"BP3 (1): {g} ÷ {m:g} = {fmt(mol, sf=3)} mol"], f"{fmt(mol, sf=3)} mol", "SHORT", command=["Calculate"], calc=True)
        c, v = R.choice([0.1, 0.2, 0.5, 1.0, 2.0]), R.choice([25, 50, 100, 250, 500])
        add(S, "Chemical calculations", "Concentration and moles", dd(i), 3, f"A solution has concentration {c} mol/dm³. Calculate the moles of solute in {v} cm³ of this solution.",
            ["BP1 (1): convert volume: " + f"{v}/1000 dm³", "BP2 (1): moles = concentration × volume", f"BP3 (1): {fmt(c*v/1000, sf=3)} mol"], f"{fmt(c*v/1000, sf=3)} mol", "SHORT", command=["Calculate"], calc=True)
        mm = R.randint(2, 40)
        # Mg + 2HCl / CaCO3 decomposition: mass of CaO from CaCO3
        mc = R.randint(2, 20) * 10
        ans = mc * 56 / 100
        add(S, "Chemical calculations", "Reacting masses", dd(i), 4, f"Calcium carbonate decomposes on heating: CaCO₃ → CaO + CO₂. (Ar: Ca = 40, C = 12, O = 16)\nCalculate the mass of calcium oxide formed when {mc} g of calcium carbonate decomposes completely.",
            ["BP1 (1): Mr CaCO₃ = 100, Mr CaO = 56", f"BP2 (1): moles CaCO₃ = {mc}/100 = {mc/100:g}", "BP3 (1): 1 : 1 ratio so moles CaO equal", f"BP4 (1): mass = {mc/100:g} × 56 = {fmt(ans)} g"], f"{fmt(ans)} g", command=["Calculate"])
        pct_el = R.choice(["C", "H", "O"]) if f in ("CH₄", "CO₂") else None
        Er = {k: v for k, v in comp.items()}
        el = list(Er)[0]
        pc = AR[el] * Er[el] / m * 100
        add(S, "Chemical calculations", "Percentage composition", dd(i), 3, f"Calculate the percentage by mass of {el} in {f}. (Ar: " + ", ".join(f"{e} = {AR[e]:g}" for e in comp) + ")",
            [f"BP1 (1): Mr = {m:g}", f"BP2 (1): {AR[el]:g} × {Er[el]} ÷ {m:g} × 100", f"BP3 (1): {fmt(pc, sf=3)}%"], f"{fmt(pc, sf=3)}%", "SHORT", command=["Calculate"], calc=True)
        vol = R.choice([24, 48, 72, 120, 240])
        add(S, "Chemical calculations", "Gas volumes", dd(i), 2, f"At room temperature and pressure 1 mol of gas occupies 24 dm³. Calculate the volume of {vol/24:g} mol of gas.",
            ["BP1 (1): volume = moles × 24", f"BP2 (1): {vol} dm³"], f"{vol} dm³", "SHORT", command=["Calculate"])
