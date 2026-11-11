"""Computed biology / integrated-science calculation families."""
import random
from fractions import Fraction
from common import add, fmt


def bio(S, n, topics):
    R = random.Random(55 if S == "Biology" else 66)
    dd = lambda i: ("EASY", "MEDIUM", "HARD")[min(2, i * 3 // n)]
    T = topics
    for i in range(n):
        img, mag = R.randint(8, 90), R.choice([40, 100, 400, 1000])
        real = img / mag
        add(S, T["cells"], "Magnification", dd(i), 2, f"A cell appears {img} mm long in a micrograph with magnification ×{mag}. Calculate its real length in mm, to 3 s.f.",
            ["BP1 (1): real size = image size ÷ magnification", f"BP2 (1): {img} ÷ {mag} = {fmt(real, sf=3)} mm"], f"{fmt(real, sf=3)} mm", "SHORT", command=["Calculate"], calc=True)
        m0, m1 = R.randint(10, 60), 0
        ch = R.choice([-12, -8, -5, 4, 6, 9, 15]); m1 = round(m0 * (1 + ch / 100), 2)
        add(S, T["transport"], "Osmosis: percentage change in mass", dd(i), 3, f"A potato cylinder has mass {m0} g before and {m1} g after 40 minutes in a sugar solution.\n(a) Calculate the percentage change in mass, to 3 s.f. [2]\n(b) State whether water entered or left the cells. [1]",
            [f"(a) BP1 (1): change ÷ original × 100 = ({m1} − {m0}) ÷ {m0} × 100", f"BP2 (1): {fmt((m1-m0)/m0*100, sf=3)}%", f"(b) BP1 (1): {'Water entered the cells by osmosis (mass increased)' if m1>m0 else 'Water left the cells by osmosis (mass decreased)'}"],
            f"(a) {fmt((m1-m0)/m0*100, sf=3)}% (b) {'entered' if m1>m0 else 'left'}", command=["Calculate", "State"], calc=True)
        a, b = R.randint(1, 4), R.randint(2, 6)
        k = R.randint(2, 6)
        sa = 6 * k * k; vol = k ** 3
        add(S, T["transport"], "Surface area to volume ratio", dd(i), 3, f"A cube-shaped cell has sides of {k} µm. Calculate its surface area : volume ratio, and explain why large cells exchange substances less efficiently.",
            [f"BP1 (1): SA = 6 × {k}² = {sa} µm²; V = {k}³ = {vol} µm³", f"BP2 (1): ratio = {fmt(Fraction(sa, vol))} : 1", "BP3 (1): as size increases volume grows faster than surface area, so the ratio falls and diffusion distance increases"], f"{fmt(Fraction(sa, vol))} : 1", command=["Calculate", "Explain"])
        tot = R.choice([4, 8, 12, 16, 20, 24])
        add(S, T["genetics"], "Monohybrid cross probability", dd(i), 3, f"Two heterozygous (Tt) parents have {tot} offspring. Tallness (T) is dominant.\n(a) State the probability an offspring is tall. [1]\n(b) Estimate how many offspring will be short (tt). [2]",
            ["(a) BP1 (1): 3/4 (75%)", f"(b) BP1 (1): probability of tt = 1/4", f"BP2 (1): {tot} × 1/4 = {tot//4}"], f"(a) 3/4 (b) {tot//4}", command=["State", "Estimate"])
        s1, s2, rr = R.randint(10, 50), R.randint(10, 50), R.randint(5, 25)
        N = s1 * s2 // rr if rr else 0
        add(S, T["ecology"], "Mark-recapture estimate", dd(i), 3, f"{s1} animals are caught, marked and released. In a second sample of {s2} animals, {rr} are marked. Estimate the population size using (first sample × second sample) ÷ marked in second sample.",
            [f"BP1 (1): {s1} × {s2} = {s1*s2}", f"BP2 (1): ÷ {rr}", f"BP3 (1): about {fmt(s1*s2/rr, sf=3)}"], f"≈ {fmt(s1*s2/rr, sf=3)}", command=["Estimate"], calc=True)
        e, t = R.choice([10000, 20000, 50000, 8000]), R.choice([5, 8, 10, 12])
        nxt = e * t / 100
        add(S, T["ecology"], "Energy transfer between trophic levels", dd(i), 3, f"A producer level holds {e} kJ of energy. {t}% is transferred to the primary consumers. Calculate the energy in the primary consumers and suggest two reasons the rest is not transferred.",
            [f"BP1 (1): {e} × {t}/100 = {fmt(nxt)} kJ", "BP2 (1): lost as heat in respiration", "BP3 (1): not eaten / egested as waste / used in movement"], f"{fmt(nxt)} kJ", command=["Calculate", "Suggest"])
        bpm, d1 = R.randint(60, 80), R.randint(20, 60)
        hr2 = bpm + d1
        add(S, T["resp"], "Heart rate and exercise", dd(i), 3, f"Resting heart rate is {bpm} beats/min and after exercise it is {hr2} beats/min.\n(a) Calculate the percentage increase, to 3 s.f. [2]\n(b) Explain why heart rate rises during exercise. [1]",
            [f"(a) BP1 (1): ({hr2} − {bpm}) ÷ {bpm} × 100", f"BP2 (1): {fmt(d1/bpm*100, sf=3)}%", "(b) BP1 (1): muscles respire faster and need more oxygen and glucose delivered / carbon dioxide removed"], f"(a) {fmt(d1/bpm*100, sf=3)}% (b) more O₂ and glucose needed", command=["Calculate", "Explain"], calc=True)
        c = [R.randint(2, 30) for _ in range(5)]
        add(S, T["enzymes"], "Rate of reaction from data", dd(i), 3, f"An enzyme releases {sum(c)} cm³ of gas in {R.choice([60,120,180])} s. Repeated volumes were {', '.join(map(str,c))} cm³ in separate trials.\nCalculate the mean volume, to 3 s.f., and state one way to improve reliability.",
            [f"BP1 (1): sum = {sum(c)}", f"BP2 (1): mean = {fmt(sum(c)/5, sf=3)} cm³", "BP3 (1): repeat more trials / control temperature and pH"], f"{fmt(sum(c)/5, sf=3)} cm³", command=["Calculate", "State"], calc=True, tags=["criterion-C"])
