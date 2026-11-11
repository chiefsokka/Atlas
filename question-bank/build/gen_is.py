"""Individuals and Societies: computed quantitative-skills questions (Economics, Business Management, Geography),
each with reasoning/evaluation parts that map to MYP criteria (A knowing, B investigating, C communicating, D thinking critically)."""
import random
from fractions import Fraction
from common import add, fmt

GOODS = ["bottled water", "bus tickets", "cinema tickets", "pizza", "smartphones", "organic apples", "gym memberships", "coffee"]


def econ(n):
    S = "Economics"; R = random.Random(81)
    dd = lambda i: ("EASY", "MEDIUM", "HARD")[min(2, i * 3 // n)]
    for i in range(n):
        g = R.choice(GOODS); p0, p1 = R.choice([2, 4, 5, 8, 10, 20]), 0
        pc = R.choice([5, 10, 20, 25]); p1 = p0 * (100 + pc) / 100
        q0, dq = R.choice([200, 400, 500, 1000, 2000]), R.choice([-5, -10, -15, -20, -30, -40])
        q1 = q0 * (100 + dq) / 100
        ped = dq / pc
        kind = "elastic" if abs(ped) > 1 else ("inelastic" if abs(ped) < 1 else "unit elastic")
        add(S, "Markets and price elasticity", "Price elasticity of demand", dd(i), 5,
            f"The price of {g} rises from ${fmt(p0)} to ${fmt(p1)}. Quantity demanded falls from {q0} to {fmt(q1)} units per week.\n(a) Calculate the percentage change in price. [1]\n(b) Calculate the percentage change in quantity demanded. [1]\n(c) Calculate the price elasticity of demand (PED). [1]\n(d) State whether demand is elastic or inelastic and explain what this means for the seller's revenue after a price rise. [2]",
            [f"(a) BP1 (1): {pc}%", f"(b) BP1 (1): {dq}%", f"(c) BP1 (1): {dq} ÷ {pc} = {fmt(ped, dp=2)}", f"(d) BP1 (1): |PED| {'> 1' if abs(ped)>1 else '< 1' if abs(ped)<1 else '= 1'} so demand is {kind}",
             f"BP2 (1): {'revenue falls because quantity falls proportionally more than price rises' if abs(ped)>1 else 'revenue rises because quantity falls proportionally less than price rises' if abs(ped)<1 else 'revenue is unchanged'}"],
            f"PED = {fmt(ped, dp=2)} ({kind})", command=["Calculate", "State", "Explain"], calc=True)
        gdp0, gr = R.choice([150, 320, 480, 900, 1200]), R.choice([1.5, 2.0, 2.5, 3.0, 3.5, -1.0, -2.0, 4.0])
        gdp1 = gdp0 * (1 + gr / 100)
        add(S, "Macroeconomic indicators", "Economic growth", dd(i), 3,
            f"A country's GDP was ${gdp0} billion last year and ${fmt(gdp1, dp=2)} billion this year.\n(a) Calculate the rate of economic growth. [2]\n(b) State what this suggests about the economy. [1]",
            [f"(a) BP1 (1): ({fmt(gdp1, dp=2)} − {gdp0}) ÷ {gdp0} × 100", f"BP2 (1): {fmt(gr, dp=1)}%", f"(b) BP1 (1): {'the economy is growing (expansion)' if gr > 0 else 'the economy is contracting (a fall in output)'}"],
            f"(a) {fmt(gr, dp=1)}% (b) {'growth' if gr>0 else 'contraction'}", command=["Calculate", "State"], calc=True)
        cpi0, inf = R.choice([100, 105, 110, 120, 125]), R.choice([2, 3, 4, 5, 8, 10])
        cpi1 = cpi0 * (100 + inf) / 100
        add(S, "Macroeconomic indicators", "Inflation", dd(i), 3,
            f"A consumer price index rises from {cpi0} to {fmt(cpi1, dp=1)} over one year.\n(a) Calculate the inflation rate. [2]\n(b) Explain one way inflation reduces the purchasing power of a household. [1]",
            [f"(a) BP1 (1): ({fmt(cpi1, dp=1)} − {cpi0}) ÷ {cpi0} × 100", f"BP2 (1): {inf}%", "(b) BP1 (1): prices rise faster than income so the same money buys fewer goods"], f"(a) {inf}%", command=["Calculate", "Explain"], calc=True)
        pop, un = R.choice([20, 30, 45, 60, 80]), R.choice([1.2, 1.8, 2.4, 3.0, 4.5])
        add(S, "Macroeconomic indicators", "Unemployment rate", dd(i), 3,
            f"A country has a labour force of {pop} million. {fmt(pop*un/100, dp=2)} million are unemployed. Calculate the unemployment rate and explain one cost of high unemployment to society.",
            [f"BP1 (1): {fmt(pop*un/100, dp=2)} ÷ {pop} × 100", f"BP2 (1): {un}%", "BP3 (1): lost output / higher government welfare spending / lower tax revenue / social problems"], f"{un}%", command=["Calculate", "Explain"], calc=True)
        FC, VC, P = R.choice([2000, 4000, 6000, 10000]), R.choice([2, 3, 5, 8]), 0
        P = VC + R.choice([2, 4, 5, 7])
        be = FC / (P - VC)
        add(S, "Firms and production", "Costs, revenue and profit", dd(i), 4,
            f"A firm has fixed costs of ${FC}, variable cost of ${VC} per unit and sells each unit for ${P}. It sells {int(be) + 200} units.\n(a) Calculate total revenue. [1]\n(b) Calculate total cost. [1]\n(c) Calculate profit. [2]",
            [f"(a) BP1 (1): {P} × {int(be)+200} = ${P*(int(be)+200)}", f"(b) BP1 (1): {FC} + {VC} × {int(be)+200} = ${FC + VC*(int(be)+200)}", f"(c) BP1 (1): revenue − total cost", f"BP2 (1): ${P*(int(be)+200) - FC - VC*(int(be)+200)}"],
            f"(a) ${P*(int(be)+200)} (b) ${FC + VC*(int(be)+200)} (c) ${P*(int(be)+200) - FC - VC*(int(be)+200)}", command=["Calculate"])


def bus(n):
    S = "Business Management"; R = random.Random(91)
    dd = lambda i: ("EASY", "MEDIUM", "HARD")[min(2, i * 3 // n)]
    for i in range(n):
        FC, VC = R.choice([3000, 5000, 8000, 12000]), R.choice([4, 6, 8, 10])
        P = VC + R.choice([3, 4, 5, 6, 8])
        be = FC / (P - VC)
        add(S, "Finance and accounts", "Break-even analysis", dd(i), 4,
            f"A bakery has fixed costs of ${FC} per month. Each loaf costs ${VC} to make (variable cost) and sells for ${P}.\n(a) Calculate the contribution per loaf. [1]\n(b) Calculate the break-even output. [2]\n(c) State what happens to profit when sales exceed this output. [1]",
            [f"(a) BP1 (1): {P} − {VC} = ${P-VC}", f"(b) BP1 (1): fixed costs ÷ contribution = {FC} ÷ {P-VC}", f"BP2 (1): {fmt(be, sf=4)} loaves", "(c) BP1 (1): the business makes a profit"], f"(a) ${P-VC} (b) {fmt(be, sf=4)} loaves", command=["Calculate", "State"], calc=True)
        rev = R.choice([80, 120, 200, 450, 900]) * 1000; cogs = int(rev * R.choice([0.4, 0.5, 0.6, 0.65])); ex = int(rev * R.choice([0.1, 0.15, 0.2]))
        gp, np_ = rev - cogs, rev - cogs - ex
        add(S, "Finance and accounts", "Profit margins", dd(i), 4,
            f"A company's sales revenue is ${rev}, cost of sales ${cogs} and other expenses ${ex}.\n(a) Calculate gross profit. [1]\n(b) Calculate net profit. [1]\n(c) Calculate the net profit margin, to 1 decimal place. [2]",
            [f"(a) BP1 (1): {rev} − {cogs} = ${gp}", f"(b) BP1 (1): {gp} − {ex} = ${np_}", f"(c) BP1 (1): {np_} ÷ {rev} × 100", f"BP2 (1): {np_/rev*100:.1f}%"], f"(a) ${gp} (b) ${np_} (c) {np_/rev*100:.1f}%", command=["Calculate"], calc=True)
        ca, cl = R.choice([40, 60, 90, 120]) * 1000, R.choice([20, 30, 45, 80]) * 1000
        add(S, "Finance and accounts", "Liquidity: current ratio", dd(i), 3,
            f"A firm has current assets of ${ca} and current liabilities of ${cl}.\n(a) Calculate the current ratio to 2 decimal places. [2]\n(b) Comment on whether the firm can easily pay its short-term debts. [1]",
            [f"(a) BP1 (1): {ca} ÷ {cl}", f"BP2 (1): {ca/cl:.2f} : 1", f"(b) BP1 (1): {'ratio above about 1.5–2: it should be able to cover short-term debts' if ca/cl >= 1.5 else 'ratio is low: the firm may struggle to pay short-term debts'}"],
            f"(a) {ca/cl:.2f}", command=["Calculate", "Comment"], calc=True)
        emp, left = R.choice([50, 80, 120, 200, 400]), R.choice([2, 4, 6, 10, 16])
        add(S, "Human resources", "Labour turnover", dd(i), 3,
            f"A company with an average of {emp} employees sees {left} leave in a year. Calculate the labour turnover rate and suggest one reason a business may want it to be low.",
            [f"BP1 (1): {left} ÷ {emp} × 100", f"BP2 (1): {left/emp*100:.1f}%", "BP3 (1): lower recruitment and training costs / retains experience"], f"{left/emp*100:.1f}%", command=["Calculate", "Suggest"], calc=True)
        ms, tot = R.choice([20, 25, 30, 35]), R.choice([200, 400, 800])
        add(S, "Marketing", "Market share", dd(i), 3,
            f"The total sales in a market are ${tot} million. A firm's sales are ${tot*ms//100} million. Calculate its market share and explain one advantage of a high market share.",
            [f"BP1 (1): {tot*ms//100} ÷ {tot} × 100", f"BP2 (1): {ms}%", "BP3 (1): more bargaining power / economies of scale / brand recognition"], f"{ms}%", command=["Calculate", "Explain"])


def geo(n):
    S = "Geography"; R = random.Random(101)
    dd = lambda i: ("EASY", "MEDIUM", "HARD")[min(2, i * 3 // n)]
    for i in range(n):
        pop, area = R.choice([120000, 450000, 2300000, 8700000, 15000000]), R.choice([300, 800, 1500, 5000, 12000])
        add(S, "Population and settlement", "Population density", dd(i), 3,
            f"A region has a population of {pop:,} and an area of {area:,} km².\n(a) Calculate its population density (people per km²), to the nearest whole number. [2]\n(b) State one problem that could result from very high population density. [1]",
            [f"(a) BP1 (1): population ÷ area = {pop} ÷ {area}", f"BP2 (1): {round(pop/area)} people per km²", "(b) BP1 (1): pressure on housing / services / traffic congestion / pollution"], f"(a) {round(pop/area)} per km²", command=["Calculate", "State"], calc=True)
        births, deaths, p = R.choice([12, 18, 25, 32, 40]), R.choice([5, 8, 10, 12, 15]), 0
        nir = (births - deaths) / 10
        add(S, "Population and settlement", "Natural increase", dd(i), 3,
            f"A country has a birth rate of {births} per 1000 and a death rate of {deaths} per 1000.\n(a) Calculate the natural increase rate as a percentage. [2]\n(b) State what the result suggests about the population. [1]",
            [f"(a) BP1 (1): ({births} − {deaths}) per 1000 = {births-deaths} per 1000", f"BP2 (1): {nir:g}%", f"(b) BP1 (1): {'the population is growing naturally' if births > deaths else 'the population is declining or stable'}"], f"(a) {nir:g}%", command=["Calculate", "State"])
        h, d = R.choice([50, 120, 300, 640, 900]), R.choice([800, 1500, 2400, 4000, 6000])
        add(S, "Physical geography and hazards", "Gradient from a contour map", dd(i), 3,
            f"On a map, a path rises {h} m over a horizontal distance of {d} m.\n(a) Calculate the gradient as a ratio 1 : n, to the nearest whole number. [2]\n(b) Explain why a steep gradient affects the speed of river flow. [1]",
            [f"(a) BP1 (1): {d} ÷ {h}", f"BP2 (1): 1 : {round(d/h)}", "(b) BP1 (1): steeper slopes give more gravitational energy so water flows faster and erodes more"], f"1 : {round(d/h)}", command=["Calculate", "Explain"], calc=True)
        sc, cm = R.choice([25000, 50000, 100000]), R.choice([2, 3, 4, 5, 7.5, 10])
        km = cm * sc / 100000
        add(S, "Geographical skills", "Map scale", dd(i), 2,
            f"A map has a scale of 1 : {sc:,}. Two towns are {cm:g} cm apart on the map. Calculate the real distance in km.",
            [f"BP1 (1): {cm:g} × {sc} = {fmt(cm*sc)} cm", f"BP2 (1): {fmt(km)} km"], f"{fmt(km)} km", "SHORT", command=["Calculate"])
        t1, t2, t3 = [R.randint(8, 30) for _ in range(3)]
        rain = [R.randint(20, 200) for _ in range(5)]
        add(S, "Geographical skills", "Mean and range of climate data", dd(i), 3,
            f"Monthly rainfall (mm) at a station over five months: {', '.join(map(str, rain))}.\n(a) Calculate the mean monthly rainfall. [1]\n(b) Calculate the range. [1]\n(c) Suggest one way the station could improve reliability of its data. [1]",
            [f"(a) BP1 (1): {sum(rain)} ÷ 5 = {sum(rain)/5:g} mm", f"(b) BP1 (1): {max(rain)} − {min(rain)} = {max(rain)-min(rain)} mm", "(c) BP1 (1): record for a longer period / use several gauges / consistent siting"], f"(a) {sum(rain)/5:g} mm (b) {max(rain)-min(rain)} mm", command=["Calculate", "Suggest"], tags=["criterion-B"])
