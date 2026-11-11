import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part
S = "Extended Mathematics"
FG = "Functions and graphs"; SS = "Sequences and series"; CA = "Calculus"

def run():
    # M1 vertex form skatepark
    PP(S, "A-SET", FG, "MEDIUM",
       "The profile of a skatepark bowl in Malmö is modelled by h = x² − 8x + 19, where h is the height in metres of the surface above the ground and x is the horizontal distance in metres from the left edge.",
       [part("Select", "Select the vertex form of h.  A: (x − 8)² + 19   B: (x − 4)² + 3   C: (x + 4)² + 3   D: (x − 4)² + 35.  Justify your choice.", 3,
             ["Selects B (1)", "x² − 8x = (x − 4)² − 16 (1)", "−16 + 19 = 3 so h = (x − 4)² + 3 (1)"], "C", "B"),
        part("State", "Write down the coordinates of the lowest point of the bowl.", 1, ["(4, 3) (1)"], "A", "(4, 3)"),
        part("Solve", "Find the values of x at which the surface is 12 m above the ground.", 3, ["(x − 4)² = 9 (1)", "x − 4 = ±3 (1)", "x = 1 or x = 7 (1)"], "A", "x = 1, 7"),
        part("Explain", "Explain why the surface is never lower than 3 m.", 1, ["(x − 4)² ≥ 0 so h ≥ 3 (1)"], "C", "(x − 4)² ≥ 0")])
    # M2 profit quadratic posters
    PP(S, "A-SET", FG, "MEDIUM",
       "A print shop in Porto sells n = 50 − 2p posters per week when the price is $p. Each poster costs $3 to print. The weekly profit is P = (p − 3)(50 − 2p) dollars.",
       [part("Show", "Show that P = −2p² + 56p − 150.", 2, ["Expands p × 50 − 2p² − 150 + 6p (1)", "−2p² + 56p − 150 (1)"], "A", "P = −2p² + 56p − 150"),
        part("Determine", "Find the price that gives the maximum weekly profit.", 2, ["Roots at p = 3 and p = 25, axis through midpoint, or p = −b/2a = −56/(−4) (1)", "p = $14 (1)"], "A", "$14"),
        part("Calculate", "Find the maximum weekly profit.", 2, ["−2(196) + 56(14) − 150 (1)", "$242 (1)"], "A", "$242"),
        part("Explain", "Explain why the shop makes a loss if it sets the price at $2.", 2, ["P = (2 − 3)(46) (1)", "= −46, a loss, because the price is less than the $3 printing cost (1)"], "C", "P = −46")])
    # M3 transformations cubic
    PP(S, "A-SET", FG, "MEDIUM",
       "In a theme-park design tool a hill is drawn as y = f(x) = x³. The point A(1, 1) is on the curve. The designer creates g(x) = f(x − 2) + 1, h(x) = 2f(x) and k(x) = −f(x).",
       [part("Describe", "Describe the single transformation that maps y = f(x) onto y = h(x).", 2, ["Vertical stretch (1)", "Scale factor 2 (1)"], "A", "Vertical stretch, factor 2"),
        part("Determine", "Write down the coordinates of the image of A on y = g(x).", 2, ["Moves 2 right (1)", "Moves 1 up: (3, 2) (1)"], "A", "(3, 2)"),
        part("Determine", "Write g(x) in terms of x and show that g(3) = 2.", 2, ["g(x) = (x − 2)³ + 1 (1)", "g(3) = 1 + 1 = 2 (1)"], "A", "g(x) = (x − 2)³ + 1"),
        part("Select", "Select the image of A on y = k(x).  A: (−1, 1)   B: (1, −1)   C: (−1, −1)   D: (1, 1).  Justify your choice.", 2,
             ["Selects B (1)", "Reflection in the x-axis changes the sign of y only (1)"], "C", "B")])
    # M4 composite
    PP(S, "A-SET", FG, "MEDIUM",
       "In a pixel-art editor, a brightness filter is f(x) = 2x + 1 and a contrast filter is g(x) = x² − 3, where x is a pixel value. Filters can be applied in either order.",
       [part("Show", "Show that gf(x) = 4x² + 4x − 2.", 2, ["gf(x) = (2x + 1)² − 3 (1)", "4x² + 4x + 1 − 3 = 4x² + 4x − 2 (1)"], "A", "4x² + 4x − 2"),
        part("Determine", "Find fg(x).", 2, ["2(x² − 3) + 1 (1)", "2x² − 5 (1)"], "A", "2x² − 5"),
        part("Solve", "Solve fg(x) = 45.", 2, ["2x² = 50 (1)", "x = 5 or x = −5 (1)"], "A", "x = ±5"),
        part("Select", "Select the correct statement.  A: gf(x) = fg(x) for all x   B: gf(x) and fg(x) are different functions   C: gf(x) is always larger than fg(x).  Justify your choice with a value.", 2,
             ["Selects B (1)", "e.g. gf(1) = 6 but fg(1) = −3 (1)"], "C", "B")])
    # M5 inverse reciprocal
    PP(S, "A-SET", FG, "MEDIUM",
       "The signal strength S at distance d metres (d > 1) from a transmitter in a concert hall is modelled by S = 2 + 3/(d − 1).",
       [part("State", "Write down the equations of the vertical and horizontal asymptotes of the graph of S against d.", 2, ["d = 1 (1)", "S = 2 (1)"], "A", "d = 1, S = 2"),
        part("Calculate", "Find the signal strength at d = 4.", 1, ["2 + 3/3 = 3 (1)"], "A", "3"),
        part("Determine", "Find d in terms of S.", 3, ["S − 2 = 3/(d − 1) (1)", "d − 1 = 3/(S − 2) (1)", "d = 1 + 3/(S − 2) (1)"], "A", "d = 1 + 3/(S − 2)"),
        part("Calculate", "Find the distance at which the signal strength is 2.5.", 1, ["d = 1 + 3/0.5 = 7 m (1)"], "A", "7 m")])
    # M6 exponential growth subscribers
    N6 = 1200 * 1.15 ** 6
    n = next(t for t in range(1, 40) if 1200 * 1.15 ** t > 4000)
    PP(S, "A-SET", FG, "MEDIUM",
       "A drone-delivery service in Lagos has 1200 subscribers at launch. The number of subscribers grows by 15% each month and is modelled by N = 1200 × 1.15^t, where t is the number of months since launch.",
       [part("Explain", "Explain why the base of the exponential is 1.15.", 1, ["A 15% increase multiplies the number by 1 + 0.15 = 1.15 each month (1)"], "C", "100% + 15%"),
        part("Calculate", "Find the number of subscribers after 6 months, to the nearest whole number.", 2, ["1200 × 1.15^6 (1)", f"{round(N6)} (1)"], "A", f"{round(N6)}"),
        part("Determine", "Find the smallest whole number of months after which there are more than 4000 subscribers.", 3, [f"t = {n - 1}: {1200 * 1.15 ** (n - 1):.0f} ≤ 4000 (1)", f"t = {n}: {1200 * 1.15 ** n:.0f} > 4000 (1)", f"{n} months (1)"], "A", f"{n} months")])
    # M7 half-life caffeine
    PP(S, "A-SET", FG, "MEDIUM",
       "The amount of caffeine C mg in a student's blood t hours after drinking an energy shot containing 200 mg halves every 5 hours. It is modelled by C = 200 × (1/2)^(t/5).",
       [part("Complete", "Complete the table.  t: 0, 5, 10, 15   C: ?, ?, ?, ?", 2, ["200 and 100 (1)", "50 and 25 (1)"], "A", "200, 100, 50, 25"),
        part("Calculate", f"Find C when t = 7, correct to 3 significant figures.", 2, ["200 × 0.5^1.4 (1)", f"{200 * 0.5 ** 1.4:.3g} mg (1)"], "A", f"{200 * 0.5 ** 1.4:.3g} mg"),
        part("Determine", "Find the time at which 12.5 mg remains.", 2, ["12.5 = 200/16 so (1/2)^4 (1)", "t = 20 hours (1)"], "A", "20 hours"),
        part("Select", "Select the true statement about the graph.  A: C reaches 0 after 40 hours   B: C approaches 0 but never reaches it   C: C is increasing   D: the graph is a straight line.  Justify your choice.", 2,
             ["Selects B (1)", "Halving repeatedly never gives zero; the graph has the t-axis as an asymptote (1)"], "C", "B")])
    # M8 reciprocal minibus
    PP(S, "A-SET", FG, "MEDIUM",
       "A group hires a ferry for a day trip around the Croatian islands. The hire costs $360 shared equally between n friends, plus a $4 snack pack each. The cost per person is c = 360/n + 4.",
       [part("Calculate", "Find the cost per person when 12 friends go.", 2, ["360/12 + 4 (1)", "$34 (1)"], "A", "$34"),
        part("Solve", "Each friend can pay at most $19. Find the smallest number of friends needed.", 3, ["360/n + 4 ≤ 19 (1)", "360/n ≤ 15 so n ≥ 24 (1)", "24 friends (1)"], "A", "24"),
        part("State", "Write down the equation of the horizontal asymptote of c against n.", 1, ["c = 4 (1)"], "A", "c = 4"),
        part("Explain", "Explain what the asymptote means for the group.", 2, ["However many friends join, the cost per person stays above $4 (1)", "The $4 snack pack is a fixed cost per person that is not shared (1)"], "C", "Snack pack cost remains")])
    # M9 AP ladder
    u1, dd = 17, 2
    S30 = 30 * (2 * u1 + 29 * dd) // 2
    PP(S, "A-SET", SS, "MEDIUM",
       "The rungs of a tapering step-ladder in a lighthouse increase in width in an arithmetic sequence. Rung 4 is 23 cm wide and rung 9 is 33 cm wide.",
       [part("Determine", "Find the common difference and the width of rung 1.", 3, ["5d = 10 (1)", "d = 2 (1)", "u_1 = 17 cm (1)"], "A", "d = 2, u1 = 17"),
        part("Determine", "Find the formula for the width of rung n.", 1, ["u_n = 2n + 15 (1)"], "A", "2n + 15"),
        part("Calculate", "The ladder has 30 rungs. Find the total width of all 30 rungs.", 3, ["u_30 = 75 (1)", "S_30 = 30/2 (17 + 75) (1)", f"{S30} cm (1)"], "A", f"{S30} cm")])
    # M10 GP given terms
    PP(S, "A-SET", SS, "MEDIUM",
       "The number of weekly sign-ups to a city bike-share scheme in Medellín forms a geometric sequence. In week 2 there are 12 sign-ups and in week 5 there are 96 sign-ups.",
       [part("Show", "Show that the common ratio is 2.", 2, ["r³ = 96/12 = 8 (1)", "r = 2 (1)"], "A", "r = 2"),
        part("Determine", "Find the number of sign-ups in week 1.", 1, ["12/2 = 6 (1)"], "A", "6"),
        part("Calculate", "Find the number of sign-ups in week 8.", 2, ["6 × 2^7 (1)", "768 (1)"], "A", "768"),
        part("Calculate", "Find the total number of sign-ups in the first 8 weeks.", 2, ["S_8 = 6(2^8 − 1)/(2 − 1) (1)", "1530 (1)"], "A", "1530")])
    # M11 depreciation
    V5 = 48000 * 0.88 ** 5
    yrs = next(n for n in range(1, 50) if 48000 * 0.88 ** n < 24000)
    PP(S, "A-SET", FG, "MEDIUM",
       "A farm in Alberta buys a tractor for $48 000. Its value falls by 12% of its previous value each year. The value after n years is V = 48 000 × 0.88^n dollars.",
       [part("Explain", "Explain why the factor in the model is 0.88.", 1, ["Losing 12% leaves 88% = 0.88 of the value each year (1)"], "C", "100% − 12%"),
        part("Calculate", "Find the value after 5 years, to the nearest dollar.", 2, ["48 000 × 0.88^5 (1)", f"${round(V5)} (1)"], "A", f"${round(V5)}"),
        part("Determine", "Find the number of whole years until the value first falls below half of its original value.", 3, [f"n = {yrs - 1}: {48000 * 0.88 ** (yrs - 1):.0f} ≥ 24 000 (1)", f"n = {yrs}: {48000 * 0.88 ** yrs:.0f} < 24 000 (1)", f"{yrs} years (1)"], "A", f"{yrs} years")])
    # M12 calculus reservoir
    PP(S, "A-SET", CA, "MEDIUM",
       "The volume of water V (thousand cubic metres) held in a reservoir in the Atlas Mountains during a dry spell is modelled by V = t³ − 6t² + 9t, where t is the time in months, 0 ≤ t ≤ 4.",
       [part("Differentiate", "Find dV/dt.", 2, ["3t² (1)", "−12t + 9 (1)"], "A", "3t² − 12t + 9"),
        part("Determine", "Find the values of t at which the volume is neither increasing nor decreasing.", 3, ["3t² − 12t + 9 = 0 (1)", "3(t − 1)(t − 3) = 0 (1)", "t = 1 and t = 3 (1)"], "A", "t = 1, 3"),
        part("Calculate", "Find the volume at each of these times.", 2, ["V(1) = 4 thousand m³ (1)", "V(3) = 0 (1)"], "A", "4 and 0"),
        part("Comment", "Comment on what happens to the reservoir at t = 3.", 1, ["It is empty at t = 3 (volume 0), after which it starts to refill (1)"], "C", "Empty at t = 3")])
    # M13 discriminant zip-line
    PP(S, "A-SET", FG, "MEDIUM",
       "A zip-line in a Costa Rican forest is modelled by the straight line y = 2x + c. It must just touch (be a tangent to) a ridge modelled by the curve y = x² − 4x + 7, where distances are in tens of metres.",
       [part("Show", "Show that the x-coordinates of intersection satisfy x² − 6x + 7 − c = 0.", 2, ["x² − 4x + 7 = 2x + c (1)", "x² − 6x + 7 − c = 0 (1)"], "A", "x² − 6x + 7 − c = 0"),
        part("Explain", "Explain why the discriminant of this equation must equal zero for the line to touch the curve.", 2, ["A tangent meets the curve at exactly one point (1)", "One repeated root means b² − 4ac = 0 (1)"], "C", "One repeated root"),
        part("Determine", "Find the value of c.", 3, ["(−6)² − 4(1)(7 − c) = 0 (1)", "36 − 28 + 4c = 0 (1)", "c = −2 (1)"], "A", "c = −2"),
        part("Calculate", "Find the x-coordinate of the point of contact.", 1, ["x = 3 (1)"], "A", "x = 3")])
    # M14 salary AP vs GP
    ap10 = 32000 + 9 * 1500; gp10 = 32000 * 1.04 ** 9
    apS = 10 * (2 * 32000 + 9 * 1500) / 2; gpS = 32000 * (1.04 ** 10 - 1) / 0.04
    PP(S, "A-SET", SS, "MEDIUM",
       "A company in Accra offers a new employee two 10-year salary plans. Plan A starts at $32 000 and rises by $1500 each year. Plan B starts at $32 000 and rises by 4% each year.",
       [part("Calculate", "Find the salary in year 10 under each plan, to the nearest dollar.", 3, ["Plan A: 32 000 + 9 × 1500 (1)", f"${ap10} (1)", f"Plan B: 32 000 × 1.04^9 = ${round(gp10)} (1)"], "A", f"A ${ap10}; B ${round(gp10)}"),
        part("Calculate", "Find the total earned over 10 years under each plan, to the nearest dollar.", 3, [f"Plan A: S_10 = 5(64 000 + 13 500) = ${round(apS)} (1)", "Plan B: S_10 = 32 000(1.04^10 − 1)/0.04 (1)", f"${round(gpS)} (1)"], "A", f"A ${round(apS)}; B ${round(gpS)}"),
        part("Justify", "Select the plan that earns more over 10 years and justify your choice using your answers.  A: Plan A   B: Plan B.", 2, ["Selects Plan A (1)", f"Total ${round(apS)} is greater than ${round(gpS)}, although Plan B pays slightly more in year 10 (1)"], "C", "Plan A")])
    # M15 reciprocal transformations
    PP(S, "A-SET", FG, "MEDIUM",
       "A graphic designer builds a logo from the curve y = g(x) = 1/(x − 2) + 3, obtained by transforming the graph of y = 1/x.",
       [part("Describe", "Describe the transformation that maps y = 1/x onto y = g(x).", 2, ["Translation 2 units right (1)", "Translation 3 units up, vector (2, 3) (1)"], "A", "Translation (2, 3)"),
        part("State", "Write down the equations of the asymptotes of y = g(x).", 2, ["x = 2 (1)", "y = 3 (1)"], "A", "x = 2, y = 3"),
        part("Calculate", "Find the coordinates of the y-intercept.", 2, ["g(0) = −1/2 + 3 (1)", "(0, 2.5) (1)"], "A", "(0, 2.5)"),
        part("Calculate", "Find the x-intercept.", 2, ["1/(x − 2) = −3 (1)", "x = 5/3 (1)"], "A", "5/3")])
