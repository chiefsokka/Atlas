import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part
S = "Standard Mathematics"; FG = "Functions and graphs"; AL = "Algebra"

def run():
    # E1 bike hire Ghent
    PP(S, "A-SET", FG, "EASY",
       "A bike-hire stand near the Graslei quay in Ghent charges a fixed fee plus an hourly rate. The cost C in euros for hiring a bike for h hours is C = 4 + 2.5h.",
       [part("State", "State the fixed fee.", 1, ["€4 (1)"], "A", "€4"),
        part("Complete", "Complete the table.  h: 2, 5, 8   C: ?, ?, ?", 2, ["C = 9 when h = 2 and 16.5 when h = 5 (1)", "C = 24 when h = 8 (1)"], "A", "9, 16.5, 24"),
        part("Select", "Select the description of the graph of C against h.  A: straight line through (0, 4) with gradient 2.5   B: straight line through (0, 2.5) with gradient 4   C: curve through (0, 4)   D: straight line through (4, 0).  Justify your choice.", 2,
             ["Selects A (1)", "Fixed fee 4 gives the intercept (0, 4); constant hourly rate 2.5 gives the gradient (1)"], "C", "A"),
        part("Calculate", "A tourist pays €29. Calculate the number of hours the bike was hired.", 2, ["2.5h = 25 (1)", "h = 10 (1)"], "A", "10 hours")])
    # E2 Windhoek tank
    PP(S, "A-SET", FG, "EASY",
       "A rainwater tank at a lodge outside Windhoek is being filled at a constant rate. When the timer starts (t = 0 minutes) it holds 40 litres. After 8 minutes it holds 200 litres. V is the volume in litres.",
       [part("Calculate", "Calculate the gradient of the line through (0, 40) and (8, 200).", 2, ["(200 − 40)/(8 − 0) (1)", "20 (1)"], "A", "20"),
        part("State", "State what the gradient and the y-intercept represent in this situation.", 2, ["Gradient: filling rate 20 litres per minute (1)", "y-intercept: 40 litres already in the tank at the start (1)"], "A", "20 L/min; 40 L"),
        part("Write", "Write down the equation of the line in the form V = mt + c.", 1, ["V = 20t + 40 (1)"], "A", "V = 20t + 40"),
        part("Determine", "Determine the time at which the tank holds 500 litres.", 2, ["20t = 460 (1)", "t = 23 minutes (1)"], "A", "23 minutes")])
    # E3 Epidaurus
    PP(S, "A-SET", AL, "EASY",
       "A model of the ancient theatre at Epidaurus has seating arranged in rows. Row 1 has 22 seats and each row has 3 more seats than the row before it.",
       [part("State", "Write down the common difference of the sequence.", 1, ["3 (1)"], "A", "3"),
        part("Select", "Select the formula for the number of seats u_n in row n.  A: u_n = 3n + 22   B: u_n = 3n + 19   C: u_n = 22n + 3   D: u_n = 19n + 3.  Justify your choice.", 3,
             ["Selects B (1)", "u_1 = 3 + 19 = 22 matches (1)", "u_2 = 25 = 22 + 3 matches common difference 3 (1)"], "C", "B"),
        part("Calculate", "Find the number of seats in row 15.", 1, ["3 × 15 + 19 = 64 (1)"], "A", "64"),
        part("Calculate", "Find the total number of seats in the first 10 rows.", 2, ["u_10 = 49 (1)", "S = 10/2 × (22 + 49) = 355 (1)"], "A", "355")])
    # E4 puffins
    P = lambda n: 400 * 1.05 ** n
    PP(S, "A-SET", FG, "EASY",
       "Conservation staff on Skomer Island record 400 breeding puffins in the first survey year. They expect the colony to grow by 5% each year, so the population after n years is P = 400 × 1.05ⁿ.",
       [part("State", "Write down the common ratio of the model.", 1, ["1.05 (1)"], "A", "1.05"),
        part("Calculate", "Calculate the population after 3 years, to the nearest whole puffin.", 2, ["400 × 1.05³ (1)", f"{P(3):.2f} so {round(P(3))} (1)"], "A", str(round(P(3)))),
        part("Calculate", "Calculate the population after 10 years, to the nearest whole puffin.", 2, ["400 × 1.05¹⁰ (1)", f"{round(P(10))} (1)"], "A", str(round(P(10)))),
        part("Select", "Select the correct statement.  A: the population rises by 20 puffins every year   B: the yearly increase gets larger each year because 5% is taken of a growing total   C: the population rises by 5% of 400 every year   D: the population rises by 1.05 puffins every year.  Justify your choice.", 2,
             ["Selects B (1)", "Growth is a percentage of the current population, so the amount added increases (1)"], "C", "B"),
        part("Determine", "Find the first year in which the population exceeds 500.", 2, [f"n = 4 gives {P(4):.1f} < 500 (1)", f"n = 5 gives {P(5):.1f} > 500, so year 5 (1)"], "A", "Year 5")])
    # E5 greenhouse
    PP(S, "A-SET", AL, "EASY",
       "A geothermal greenhouse in Hveragerði has a rectangular growing bed. The width of the bed is x metres and its length is 3 metres more than its width. The area of the bed is 40 m².",
       [part("Show", "Show that x² + 3x − 40 = 0.", 2, ["Area = x(x + 3) (1)", "x² + 3x = 40, so x² + 3x − 40 = 0 (1)"], "A", "x(x+3) = 40"),
        part("Factorise", "Factorise x² + 3x − 40.", 1, ["(x + 8)(x − 5) (1)"], "A", "(x+8)(x−5)"),
        part("Solve", "Solve x² + 3x − 40 = 0.", 1, ["x = −8 or x = 5 (1)"], "A", "x = 5 or −8"),
        part("Justify", "State the width and length of the bed. Justify why one solution is rejected.", 2, ["Width 5 m, length 8 m (1)", "x = −8 rejected because a length cannot be negative (1)"], "C", "5 m by 8 m")])
    # E6 Porto arch
    PP(S, "A-SET", FG, "EASY",
       "A pedestrian arch over a riverside walkway in Porto has the shape h = −0.5(x − 4)² + 8, where h is the height in metres above the walkway and x is the horizontal distance in metres from the left foot of the arch.",
       [part("State", "Write down the maximum height of the arch.", 1, ["8 m (1)"], "A", "8 m"),
        part("State", "Write down the equation of the axis of symmetry.", 1, ["x = 4 (1)"], "A", "x = 4"),
        part("Calculate", "Calculate the height of the arch when x = 2.", 2, ["−0.5(2 − 4)² + 8 (1)", "6 m (1)"], "A", "6 m"),
        part("Show", "Show that the arch meets the walkway at x = 0 and x = 8.", 3, ["Set h = 0: (x − 4)² = 16 (1)", "x − 4 = ±4 (1)", "x = 0 or x = 8 (1)"], "A", "x = 0, 8")])
    # E7 Manila plans
    PP(S, "A-SET", FG, "EASY",
       "A mobile phone shop in Manila offers two monthly data plans. Plan P costs ₱200 plus ₱50 for every gigabyte (GB) used. Plan Q costs ₱350 plus ₱20 for every GB used.",
       [part("Complete", "Complete the table of monthly costs (₱).  GB used: 2, 5, 8   Plan P: ?, ?, ?   Plan Q: ?, ?, ?", 3, ["Plan P: 300, 450, 600 (1)", "Plan Q: 390, 450, 510 (1)", "All six values correct (1)"], "A", "P: 300, 450, 600; Q: 390, 450, 510"),
        part("State", "State the number of GB for which both plans cost the same.", 1, ["5 GB (1)"], "A", "5 GB"),
        part("Select", "Rosa uses 8 GB a month. Select the best advice.  A: Plan P because it has the lower fixed fee   B: Plan Q because it is cheaper by ₱90   C: Plan P because it is cheaper by ₱90   D: either plan, they cost the same.  Justify your choice.", 2,
             ["Selects B (1)", "Plan Q costs ₱510 and Plan P ₱600, difference ₱90 (1)"], "C", "B")])
    # E8 Brasilia
    PP(S, "A-SET", FG, "EASY",
       "On a planning grid of a district in Brasília, Avenue R is the straight line y = 2x + 1. Planners want to draw new streets relative to Avenue R.",
       [part("Select", "Select the street that is parallel to Avenue R.  A: y = −2x + 1   B: y = 2x − 5   C: y = 0.5x + 1   D: y = −0.5x + 3.  Justify your choice.", 2,
             ["Selects B (1)", "Parallel lines have equal gradients; B has gradient 2 (1)"], "C", "B"),
        part("State", "Write down the gradient of a street perpendicular to Avenue R.", 1, ["−1/2 (1)"], "A", "−1/2"),
        part("Find", "Find the equation of the street through (3, 10) that is parallel to Avenue R.", 2, ["Gradient 2 and y − 10 = 2(x − 3) (1)", "y = 2x + 4 (1)"], "A", "y = 2x + 4"),
        part("Determine", "Find the coordinates where Avenue R crosses the y-axis and the x-axis.", 2, ["(0, 1) (1)", "(−0.5, 0) (1)"], "A", "(0, 1) and (−0.5, 0)")])
    # E9 Marrakech
    PP(S, "A-SET", AL, "EASY",
       "A tile designer in Marrakech builds square mosaic panels in stages. Stage 1 uses 5 tiles, stage 2 uses 9 tiles, stage 3 uses 13 tiles, and the pattern continues.",
       [part("State", "Write down the common difference.", 1, ["4 (1)"], "A", "4"),
        part("Find", "Find a formula for the number of tiles u_n in stage n.", 2, ["u_n = 5 + 4(n − 1) (1)", "u_n = 4n + 1 (1)"], "A", "4n + 1"),
        part("Calculate", "Find the number of tiles in stage 30.", 1, ["121 (1)"], "A", "121"),
        part("Determine", "A panel uses 97 tiles. Find its stage.", 2, ["4n + 1 = 97 (1)", "n = 24 (1)"], "A", "Stage 24"),
        part("Justify", "Determine whether a panel with 150 tiles is in the sequence. Justify your answer.", 2, ["4n + 1 = 150 gives n = 37.25 (1)", "n is not a whole number, so 150 is not a term (1)"], "C", "No")])
    # E10 Gdansk tracer
    PP(S, "A-SET", FG, "EASY",
       "A hospital in Gdańsk receives a medical tracer with an activity of 80 MBq. The activity halves every 6 hours. Let A be the activity in MBq after n periods of 6 hours.",
       [part("Complete", "Complete the table.  Time (h): 6, 12, 18   Activity (MBq): ?, ?, ?", 2, ["40 and 20 (1)", "10 (1)"], "A", "40, 20, 10"),
        part("Calculate", "Calculate the activity after 42 hours.", 2, ["42 h = 7 periods, 80 × 0.5⁷ (1)", "0.625 MBq (1)"], "A", "0.625 MBq"),
        part("Select", "Select the correct description.  A: it falls by 40 MBq every 6 hours   B: it falls by half of its current value every 6 hours   C: it falls to zero after 12 hours   D: it falls by 10 MBq each hour.  Justify your choice.", 2,
             ["Selects B (1)", "Values 80, 40, 20, 10 show the activity is multiplied by 0.5 each period, not reduced by a fixed amount (1)"], "C", "B")])
    # E11 Patagonia valley
    PP(S, "A-SET", FG, "EASY",
       "A survey of a glacial valley in Patagonia models the height y of the ground, in hundreds of metres above a reference level, at a horizontal distance x km along a line across the valley: y = x² − 4x − 5.",
       [part("Complete", "Complete the table.  x: −1, 0, 2, 4, 5   y: ?, ?, ?, ?, ?", 2, ["0, −5 (1)", "−9, −5, 0 (1)"], "A", "0, −5, −9, −5, 0"),
        part("State", "Write down the y-intercept.", 1, ["−5 (1)"], "A", "−5"),
        part("Solve", "Solve x² − 4x − 5 = 0 by factorising.", 2, ["(x − 5)(x + 1) = 0 (1)", "x = 5 or x = −1 (1)"], "A", "x = 5, −1"),
        part("State", "Write down the coordinates of the lowest point of the valley and its depth below the reference level in metres.", 2, ["(2, −9) (1)", "900 m below (1)"], "A", "(2, −9); 900 m")])
    # E12 Accra
    PP(S, "A-SET", AL, "EASY",
       "In a reading challenge at a community library in Accra, Kofi reads 5 pages on day 1 and then 2 more pages each day than the day before, so he reads 7 pages on day 2, 9 pages on day 3, and so on.",
       [part("State", "Write down the number of pages Kofi reads on day 4.", 1, ["11 (1)"], "A", "11"),
        part("Find", "Find a formula for the number of pages u_n read on day n.", 2, ["5 + 2(n − 1) (1)", "u_n = 2n + 3 (1)"], "A", "u_n = 2n + 3"),
        part("Determine", "On which day does Kofi read 41 pages?", 2, ["2n + 3 = 41 (1)", "n = 19 (1)"], "A", "Day 19"),
        part("Calculate", "Calculate the total number of pages read in the first 12 days.", 3, ["u_12 = 27 (1)", "S = 12/2 × (5 + 27) (1)", "192 (1)"], "A", "192")])
    # E13 Anchorage
    PP(S, "A-SET", FG, "EASY",
       "A weather station in Anchorage displays temperatures in both scales. The conversion from degrees Celsius (C) to degrees Fahrenheit (F) is F = 1.8C + 32.",
       [part("Calculate", "Calculate F when C = −10.", 1, ["14 (1)"], "A", "14 °F"),
        part("Calculate", "Calculate C when F = 50.", 2, ["1.8C = 18 (1)", "C = 10 (1)"], "A", "10 °C"),
        part("State", "State what the gradient 1.8 represents.", 1, ["An increase of 1 °C corresponds to an increase of 1.8 °F (1)"], "A", "1.8 °F per °C"),
        part("Show", "Show that the two scales give the same number at −40.", 3, ["C = 1.8C + 32 (1)", "−0.8C = 32 (1)", "C = −40 (1)"], "A", "−40")])
    # E14 Padel
    PP(S, "A-SET", AL, "EASY",
       "A knockout padel tournament in Valencia begins with 64 teams. After each round, half of the teams are eliminated. Let u_n be the number of teams at the start of round n, so u_1 = 64.",
       [part("Complete", "Write down u_2, u_3 and u_4.", 2, ["32 and 16 (1)", "8 (1)"], "A", "32, 16, 8"),
        part("State", "State the common ratio.", 1, ["0.5 (1)"], "A", "0.5"),
        part("Calculate", "Find the number of teams at the start of round 6.", 2, ["64 × 0.5⁵ (1)", "2 (1)"], "A", "2"),
        part("Justify", "Determine the total number of rounds in the tournament. Justify your answer.", 2, ["Round 6 starts with 2 teams (the final) (1)", "After the final there is 1 winner, so 6 rounds (1)"], "C", "6")])
    # E15 Osaka
    PP(S, "A-SET", FG, "EASY",
       "A laundry service in Osaka charges ¥300 plus ¥120 for each kilogram of washing. The cost in yen for x kilograms is f(x) = 120x + 300.",
       [part("Calculate", "Calculate f(5).", 1, ["900 (1)"], "A", "¥900"),
        part("Solve", "Solve f(x) = 1500.", 2, ["120x = 1200 (1)", "x = 10 (1)"], "A", "10 kg"),
        part("Find", "Find the inverse function f⁻¹(y).", 2, ["y = 120x + 300, so x = (y − 300)/120 (1)", "f⁻¹(y) = (y − 300)/120 (1)"], "A", "(y − 300)/120"),
        part("Explain", "Explain what f(0) = 300 means for a customer.", 1, ["There is a ¥300 charge even when no washing is brought / fixed fee (1)"], "C", "Fixed fee")])
