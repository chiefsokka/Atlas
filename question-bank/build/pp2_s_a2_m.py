import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part
S = "Standard Mathematics"; FG = "Functions and graphs"; AL = "Algebra"

def run():
    # M1 Split ferry
    PP(S, "A-SET", FG, "MEDIUM",
       "A ferry company in Split sells day-trip tickets to Hvar. When the ticket price is €x, the number of passengers per sailing is 120 − 4x. The revenue per sailing in euros is R = x(120 − 4x).",
       [part("Show", "Show that R = 120x − 4x².", 1, ["Expand x(120 − 4x) = 120x − 4x² (1)"], "A", "Expand"),
        part("Find", "Find the two prices for which the revenue is zero.", 2, ["x(120 − 4x) = 0 (1)", "x = 0 and x = 30 (1)"], "A", "€0 and €30"),
        part("Determine", "Find the price that gives maximum revenue and the maximum revenue.", 3, ["Axis of symmetry halfway between 0 and 30 (1)", "x = 15 (1)", "R = 15 × 60 = €900 (1)"], "A", "€15, €900"),
        part("Solve", "The company needs a revenue of €800. Solve 120x − 4x² = 800.", 3, ["x² − 30x + 200 = 0 (1)", "(x − 10)(x − 20) = 0 (1)", "x = 10 or x = 20 (1)"], "A", "10 or 20"),
        part("Justify", "Select the price the company should choose to earn €800 and justify your choice.  A: €10   B: €20.", 2, ["Selects either price (1)", "Valid reason, e.g. €10 gives 80 passengers (more customers) or €20 gives 40 passengers (less fuel, fewer crew) (1)"], "C", "Either with reason")])
    # M2 water rocket
    t_g = (20 + math.sqrt(420)) / 10
    PP(S, "A-SET", FG, "MEDIUM",
       "At a science fair on a beach near Perth, a water rocket is launched from a platform. Its height h in metres after t seconds is modelled by h = −5t² + 20t + 1.",
       [part("State", "Write down the height of the platform.", 1, ["1 m (1)"], "A", "1 m"),
        part("Calculate", "Find the time at which the rocket reaches its greatest height.", 2, ["t = −20/(2 × −5) (1)", "t = 2 s (1)"], "A", "2 s"),
        part("Calculate", "Find the greatest height.", 1, ["−20 + 40 + 1 = 21 m (1)"], "A", "21 m"),
        part("Calculate", "Solve −5t² + 20t + 1 = 0 to find when the rocket lands. Give your answer to 3 significant figures.", 3, ["Formula with a = −5, b = 20, c = 1 (1)", f"t = (20 ± √420)/10 (1)", f"t = {t_g:.2f} s (1)"], "A", f"{t_g:.2f} s"),
        part("Explain", "Explain why the other solution of the equation is rejected.", 1, ["It is negative (t ≈ −0.05 s), which is before launch (1)"], "C", "Negative time")])
    # M3 Medellin stadium
    PP(S, "A-SET", AL, "MEDIUM",
       "The upper stand of a stadium in Medellín has rows whose seat numbers form an arithmetic sequence. Row 5 has 23 seats and row 9 has 39 seats.",
       [part("Calculate", "Find the common difference.", 2, ["4d = 39 − 23 (1)", "d = 4 (1)"], "A", "4"),
        part("Calculate", "Find the number of seats in row 1.", 1, ["23 − 4 × 4 = 7 (1)"], "A", "7"),
        part("Write", "Write down a formula for the number of seats u_n in row n.", 1, ["u_n = 4n + 3 (1)"], "A", "4n + 3"),
        part("Calculate", "Calculate the total number of seats in the first 20 rows.", 2, ["u_20 = 83 (1)", "S_20 = 20/2 × (7 + 83) = 900 (1)"], "A", "900"),
        part("Determine", "The first n rows must hold at least 1500 seats. Using S_n = n(2n + 5), find the smallest n. Justify with values.", 3, ["S_26 = 1482 < 1500 (1)", "S_27 = 1593 ≥ 1500 (1)", "n = 27 (1)"], "C", "27")])
    # M4 Tbilisi
    V = lambda n: 2500 * 1.032 ** n
    dbl = next(n for n in range(1, 60) if V(n) >= 5000)
    PP(S, "A-SET", FG, "MEDIUM",
       "A savings cooperative in Tbilisi pays 3.2% interest per year, added to the account at the end of each year. A member deposits 2500 lari. The value after n years is V = 2500 × 1.032ⁿ.",
       [part("Calculate", "Calculate the value after 1 year.", 1, ["2500 × 1.032 = 2580 lari (1)"], "A", "2580"),
        part("Calculate", "Calculate the value after 8 years, to the nearest lari.", 2, ["2500 × 1.032⁸ (1)", f"{round(V(8))} lari (1)"], "A", str(round(V(8)))),
        part("Determine", "Find the number of whole years needed for the money to at least double. Show values for two consecutive years.", 3, [f"After {dbl-1} years {V(dbl-1):.0f} < 5000 (1)", f"After {dbl} years {V(dbl):.0f} ≥ 5000 (1)", f"{dbl} years (1)"], "A", f"{dbl} years"),
        part("Comment", f"Simple interest would pay 3.2% of 2500 = 80 lari every year. Calculate the difference between the two methods after 8 years and comment.", 3, [f"Simple interest total 2500 + 8 × 80 = 3140 (1)", f"Difference {V(8)-3140:.0f} lari (1)", "Compound interest earns interest on previous interest, so it grows faster (1)"], "C", f"≈ {round(V(8)-3140)} lari more")])
    # M5 Svalbard
    PP(S, "A-SET", FG, "MEDIUM",
       "Researchers in Svalbard measure the length L, in km, of a glacier tongue. In 2005 (t = 0) it was 12.4 km long. In 2015 (t = 10) it was 11.2 km long. They model the retreat with a straight line.",
       [part("Calculate", "Calculate the gradient of the line.", 2, ["(11.2 − 12.4)/10 (1)", "−0.12 (1)"], "A", "−0.12 km per year"),
        part("Write", "Write the equation of the model in the form L = mt + c.", 2, ["c = 12.4 (1)", "L = −0.12t + 12.4 (1)"], "A", "L = 12.4 − 0.12t"),
        part("Predict", "Predict the length in 2040.", 2, ["t = 35 (1)", "L = 8.2 km (1)"], "A", "8.2 km"),
        part("Determine", "Find the year in which the model predicts the length is zero.", 2, ["0.12t = 12.4, t = 103.3 (1)", "Year 2108 (1)"], "A", "2108"),
        part("Comment", "Comment on the validity of using this model to predict the year in (d).", 2, ["The prediction is far outside the measured range (extrapolation) (1)", "Melting rates may change with climate, so a constant rate is unlikely (1)"], "C", "Unreliable extrapolation")])
    # M6 Cape Town cinema
    PP(S, "A-SET", AL, "MEDIUM",
       "At a cinema in Cape Town, one family buys 2 adult tickets and 3 child tickets for R370. Another family buys 3 adult tickets and 1 child ticket for R380. Let an adult ticket cost R a and a child ticket cost R c.",
       [part("Write", "Write two equations in a and c.", 2, ["2a + 3c = 370 (1)", "3a + c = 380 (1)"], "A", "2a + 3c = 370; 3a + c = 380"),
        part("Solve", "Solve the equations to find a and c.", 3, ["c = 380 − 3a substituted or equal-coefficient method (1)", "a = 110 (1)", "c = 50 (1)"], "A", "a = 110, c = 50"),
        part("Select", "A group buys 4 adult and 4 child tickets. Select the total cost.  A: R560   B: R600   C: R640   D: R680.  Justify your choice.", 2, ["Selects C (1)", "4 × 110 + 4 × 50 = 440 + 200 = 640 (1)"], "C", "C: R640")])
    # M7 Chengdu bridge
    PP(S, "A-SET", FG, "MEDIUM",
       "The main cable of a footbridge in Chengdu hangs between two towers 100 m apart. Its height y metres above the river at a horizontal distance x metres from the left tower is y = 0.01(x − 50)² + 5.",
       [part("State", "State the lowest height of the cable and where it occurs.", 2, ["5 m (1)", "x = 50 (1)"], "A", "5 m at x = 50"),
        part("Calculate", "Calculate the height of the cable at the left tower (x = 0).", 2, ["0.01 × 2500 + 5 (1)", "30 m (1)"], "A", "30 m"),
        part("Find", "Find the two values of x at which the cable is 14 m above the river.", 3, ["0.01(x − 50)² = 9 (1)", "x − 50 = ±30 (1)", "x = 20 and x = 80 (1)"], "A", "20 and 80"),
        part("Show", "Show that the equation can be written as y = 0.01x² − x + 30.", 2, ["0.01(x² − 100x + 2500) + 5 (1)", "0.01x² − x + 25 + 5 = 0.01x² − x + 30 (1)"], "A", "Expand")])
    # M8 Lake Atitlan
    A = lambda d: 4 * 1.25 ** d
    dd = next(d for d in range(1, 40) if A(d) > 50)
    PP(S, "A-SET", FG, "MEDIUM",
       "Biologists at Lake Atitlán monitor a patch of floating algae. The patch covers 4 m² on day 0, and its area in m² on day d is modelled by A = 4 × 1.25ᵈ.",
       [part("Calculate", "Calculate the area on day 6 to 3 significant figures.", 2, ["4 × 1.25⁶ (1)", f"{A(6):.1f} m² (1)"], "A", f"{A(6):.1f} m²"),
        part("Select", "Select the correct description of the growth.  A: area rises by 1.25 m² each day   B: area rises by 25% of the previous day's area each day   C: area rises by 25% of 4 m² each day   D: area doubles each day.  Justify your choice.", 2, ["Selects B (1)", "Multiplying by 1.25 each day is a 25% increase of the previous area (1)"], "C", "B"),
        part("Determine", "Find the first day on which the area exceeds 50 m². Show values for two days.", 3, [f"Day {dd-1}: {A(dd-1):.1f} m² < 50 (1)", f"Day {dd}: {A(dd):.1f} m² > 50 (1)", f"Day {dd} (1)"], "A", f"Day {dd}"),
        part("State", "State the equation of the horizontal asymptote of the graph of A against d.", 1, ["A = 0 (1)"], "A", "A = 0")])
    # M9 Tallinn drone
    PP(S, "A-SET", FG, "MEDIUM",
       "A delivery drone in Tallinn flies in a straight line from a depot at A(1, 2) to a customer at B(7, 10) on a map where each unit is 1 km. A charging station is planned at C(0, 9).",
       [part("Calculate", "Calculate the gradient of AB.", 1, ["8/6 = 4/3 (1)"], "A", "4/3"),
        part("Find", "Find the midpoint M of AB.", 1, ["(4, 6) (1)"], "A", "(4, 6)"),
        part("Find", "Find the equation of the perpendicular bisector of AB.", 3, ["Perpendicular gradient −3/4 (1)", "y − 6 = −3/4(x − 4) (1)", "y = −0.75x + 9 (1)"], "A", "y = −0.75x + 9"),
        part("Show", "Show that C is the same distance from A and from B.", 3, ["CA² = 1² + 7² = 50 (1)", "CB² = 7² + 1² = 50 (1)", "So CA = CB = √50 (1)"], "C", "CA = CB")])
    # M10 Paris pendulum
    U = lambda n: 60 * 0.92 ** (n - 1)
    nn = next(n for n in range(1, 60) if U(n) < 30)
    PP(S, "A-SET", AL, "MEDIUM",
       "A pendulum in a Paris science museum is released with a swing amplitude of 60 cm. Because of air resistance, each swing has an amplitude 8% smaller than the swing before it.",
       [part("State", "State the common ratio of the amplitudes.", 1, ["0.92 (1)"], "A", "0.92"),
        part("Write", "Write a formula for the amplitude u_n of swing n.", 1, ["u_n = 60 × 0.92ⁿ⁻¹ (1)"], "A", "60 × 0.92ⁿ⁻¹"),
        part("Calculate", "Calculate the amplitude of swing 5 to 3 significant figures.", 2, ["60 × 0.92⁴ (1)", f"{U(5):.1f} cm (1)"], "A", f"{U(5):.1f} cm"),
        part("Determine", "Find the first swing with an amplitude below 30 cm. Show values for two swings.", 3, [f"Swing {nn-1}: {U(nn-1):.1f} cm (1)", f"Swing {nn}: {U(nn):.1f} cm (1)", f"Swing {nn} (1)"], "A", f"Swing {nn}"),
        part("Select", "Select the correct statement.  A: the model reaches zero after about 100 swings   B: the amplitude gets closer to zero but never reaches it   C: the amplitude becomes negative.  Justify your choice.", 2, ["Selects B (1)", "Multiplying by 0.92 repeatedly gives smaller positive values, never zero (1)"], "C", "B")])
    # M11 Cusco
    PP(S, "A-SET", FG, "MEDIUM",
       "A farmer in Cusco has 60 m of fencing to make a rectangular alpaca pen against a straight stone wall, so only three sides need fencing. The two sides perpendicular to the wall are each x metres long.",
       [part("Show", "Show that the area is A = 60x − 2x².", 2, ["Side parallel to wall = 60 − 2x (1)", "A = x(60 − 2x) = 60x − 2x² (1)"], "A", "x(60 − 2x)"),
        part("Find", "Find the values of x for which A = 0.", 2, ["2x(30 − x) = 0 (1)", "x = 0 and x = 30 (1)"], "A", "0, 30"),
        part("Determine", "Find the value of x that gives the maximum area and the maximum area.", 3, ["x = 15 (1)", "A = 60 × 15 − 2 × 225 (1)", "450 m² (1)"], "A", "x = 15; 450 m²"),
        part("State", "State the dimensions of the pen of maximum area.", 1, ["15 m by 30 m (1)"], "A", "15 m × 30 m")])
    # M12 Nairobi tariff
    PP(S, "A-SET", FG, "MEDIUM",
       "An electricity company in Nairobi charges households KSh 500 for the first 100 units used in a month. Each unit above 100 costs KSh 12 extra.",
       [part("State", "Write down the cost of using 80 units.", 1, ["KSh 500 (1)"], "A", "500"),
        part("Calculate", "Calculate the cost of using 130 units.", 2, ["500 + 30 × 12 (1)", "KSh 860 (1)"], "A", "860"),
        part("Show", "Show that for n > 100 the cost is C = 12n − 700.", 2, ["C = 500 + 12(n − 100) (1)", "= 12n − 700 (1)"], "A", "12n − 700"),
        part("Determine", "A household pays KSh 2300. Find the number of units used.", 2, ["12n − 700 = 2300 (1)", "n = 250 (1)"], "A", "250"),
        part("Select", "Select the description of the graph of C against n.  A: one straight line through the origin   B: a horizontal line up to n = 100, then a straight line of gradient 12   C: a curve that becomes steeper   D: a straight line of gradient 12 from n = 0.  Justify your choice.", 2, ["Selects B (1)", "Cost is constant at 500 up to 100 units, then rises KSh 12 per unit (1)"], "C", "B")])
    # M13 Brussels yeast
    N = lambda t: 5 * 3 ** t
    PP(S, "A-SET", FG, "MEDIUM",
       "A brewery laboratory in Brussels grows a yeast culture. The number of cells in thousands after t hours is N = a × bᵗ. At t = 0 there are 5 thousand cells and at t = 2 there are 45 thousand cells.",
       [part("State", "Write down the value of a.", 1, ["5 (1)"], "A", "5"),
        part("Show", "Show that b = 3.", 2, ["5b² = 45 (1)", "b² = 9, b = 3 (b > 0) (1)"], "A", "b = 3"),
        part("Calculate", "Calculate N when t = 4.", 1, ["405 thousand (1)"], "A", "405 thousand"),
        part("Determine", "Find the first whole hour at which there are more than 1 000 000 cells. Show values for two hours.", 3, [f"t = 4: {N(4)} thousand < 1000 (1)", f"t = 5: {N(5)} thousand > 1000 (1)", "t = 5 hours (1)"], "A", "5 hours"),
        part("State", "State the equation of the horizontal asymptote of the graph of N against t.", 1, ["N = 0 (1)"], "A", "N = 0")])
    # M14 Bergen
    PP(S, "A-SET", AL, "MEDIUM",
       "A road-safety study in Bergen models the stopping distance d metres of a car travelling at v km/h by d = 0.01v² + 0.3v.",
       [part("Calculate", "Calculate the stopping distance at 60 km/h.", 2, ["0.01 × 3600 + 0.3 × 60 (1)", "54 m (1)"], "A", "54 m"),
        part("Show", "A school zone requires a stopping distance of 40 m. Show that this gives v² + 30v − 4000 = 0.", 2, ["0.01v² + 0.3v = 40 (1)", "Multiply by 100 (1)"], "A", "×100"),
        part("Solve", "Solve v² + 30v − 4000 = 0.", 2, ["(v + 80)(v − 50) = 0 (1)", "v = 50 or v = −80 (1)"], "A", "v = 50"),
        part("Explain", "Explain why v = −80 is not a valid speed.", 1, ["Speed cannot be negative (1)"], "C", "Negative speed"),
        part("Justify", "Select the highest speed limit that keeps the stopping distance within 40 m.  A: 45 km/h   B: 50 km/h   C: 55 km/h.  Justify your choice with calculation.", 2, ["Selects B (1)", "At 50 km/h d = 25 + 15 = 40 m; at 55 km/h d = 30.25 + 16.5 = 46.75 m > 40 (1)"], "C", "B: 50 km/h")])
    # M15 Glasgow ladder
    PP(S, "A-SET", AL, "MEDIUM",
       "A steel fire-escape ladder on a Glasgow tenement has 17 rungs whose lengths decrease by the same amount from the bottom rung to the top rung. The bottom rung is 54 cm long and the top rung is 30 cm long.",
       [part("Show", "Show that each rung is 1.5 cm shorter than the one below.", 2, ["16d = 30 − 54 (1)", "d = −1.5 (1)"], "A", "d = −1.5"),
        part("Write", "Write a formula for the length u_n of rung n, counted from the bottom.", 2, ["u_n = 54 − 1.5(n − 1) (1)", "u_n = 55.5 − 1.5n (1)"], "A", "55.5 − 1.5n"),
        part("Determine", "Find which rung is 40.5 cm long.", 2, ["55.5 − 1.5n = 40.5 (1)", "n = 10 (1)"], "A", "Rung 10"),
        part("Calculate", "Calculate the total length of steel used in all 17 rungs.", 2, ["17/2 × (54 + 30) (1)", "714 cm (1)"], "A", "714 cm")])
