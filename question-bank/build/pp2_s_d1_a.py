import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write
S = "Standard Mathematics"
IR = "identities and relationships"
PC = "personal and cultural expression"

def build():
    # A1
    PP(S, "D-REALLIFE", "Algebra", "EASY", global_context=IR, calc=False,
       context="The Okafor family of four enjoys a monthly family film night at a local cinema. Without a membership each person pays $9 per visit. With a family membership they pay $30 per month plus $5 per person per visit. Let n be the number of visits in a month.",
       parts=[
        part("Complete", "Complete the cost for the family without membership when n = 1, 2 and 3.", 2, ["$36 and $72 (1)", "$108 (1)"], "D", "36, 72, 108"),
        part("Write", "Write an expression, in terms of n, for the monthly cost in dollars with the membership.", 2, ["Cost per visit for 4 people = 4 × 5 = 20 (1)", "30 + 20n (1)"], "D", "30 + 20n"),
        part("Calculate", "Calculate the cost with membership for 3 visits.", 1, ["$90"], "D", "$90"),
        part("Solve", "Solve the inequality 30 + 20n < 36n to find the least number of visits for which the membership is cheaper.", 3, ["30 < 16n (1)", "n > 1.875 (1)", "2 visits (1)"], "D", "n = 2"),
        part("Calculate", "The family can spend at most $150 a month on cinema trips with the membership. Find the greatest number of visits.", 3, ["30 + 20n ≤ 150 (1)", "20n ≤ 120 (1)", "n = 6 (1)"], "D", "6 visits"),
        part("Rearrange", "Make n the subject of C = 30 + 20n.", 2, ["C − 30 = 20n (1)", "n = (C − 30) ÷ 20 (1)"], "D", "n = (C − 30)/20"),
        part("Suggest", "Suggest one reason why the formula 30 + 20n may not be correct for every month.", 2, ["Family size may change or grandparents join (1)", "Ticket price or snacks may change / special films cost more (1)"], "C", "Family size or prices change"),
       ])
    # A2
    PP(S, "D-REALLIFE", "Algebra", "EASY", global_context=PC, calc=False,
       context="A cultural centre runs a calligraphy workshop for people learning the art of Arabic and East Asian writing. The fee is T dollars, where T = 25 + 12n, for n sessions. A second centre charges T = 40 + 9n for n sessions.",
       parts=[
        part("Calculate", "Calculate the fee for 5 sessions at the first centre.", 1, ["25 + 60 = $85"], "D", "$85"),
        part("Identify", "State what the numbers 25 and 12 represent in the first formula.", 2, ["25 is a fixed (registration) fee (1)", "12 is the cost per session (1)"], "D", "Fixed fee; cost per session"),
        part("Solve", "A student pays $133 at the first centre. Find the number of sessions.", 2, ["25 + 12n = 133 so 12n = 108 (1)", "n = 9 (1)"], "D", "9"),
        part("Rearrange", "Make n the subject of T = 25 + 12n.", 2, ["T − 25 = 12n (1)", "n = (T − 25) ÷ 12 (1)"], "D", "n = (T − 25)/12"),
        part("Calculate", "A student has $100. Find the greatest number of sessions she can pay for at the first centre.", 2, ["25 + 12n ≤ 100 so n ≤ 6.25 (1)", "6 sessions (1)"], "D", "6"),
        part("Solve", "Find the number of sessions for which both centres charge the same fee.", 3, ["25 + 12n = 40 + 9n (1)", "3n = 15 (1)", "n = 5 (1)"], "D", "5"),
        part("Justify", "A student wants 8 sessions. Justify which centre she should choose.", 3, ["First centre: 25 + 96 = $121 (1)", "Second centre: 40 + 72 = $112 (1)", "Second centre is cheaper by $9 (1)"], "C", "Second centre"),
       ])
    # A3
    PP(S, "D-REALLIFE", "Algebra", "MEDIUM", global_context=IR, calc=False,
       context="Leila is x years old. Her brother Omar is 4 years older than Leila, and her sister Dina is half Leila's age. The sum of the three ages is 44 years. Their mother's age is three times Dina's age plus 14 years.",
       parts=[
        part("Write", "Write expressions, in terms of x, for the ages of Omar and Dina.", 2, ["Omar x + 4 (1)", "Dina x/2 (1)"], "D", "x + 4; x/2"),
        part("Solve", "Form and solve an equation to find Leila's age, and write down the ages of Omar and Dina.", 3, ["x + x + 4 + x/2 = 44, so 2.5x = 40 (1)", "x = 16 (1)", "Omar 20 and Dina 8 (1)"], "D", "16, 20, 8"),
        part("Show", "In k years' time the product of Omar's age and Dina's age will be 288. Show that k² + 28k − 128 = 0.", 3, ["(20 + k)(8 + k) = 288 (1)", "160 + 28k + k² = 288 (1)", "k² + 28k − 128 = 0 (1)"], "D", "shown"),
        part("Solve", "Solve k² + 28k − 128 = 0 and state the value of k that makes sense.", 3, ["(k + 32)(k − 4) = 0 (1)", "k = −32 or k = 4 (1)", "k = 4 since time cannot be negative (1)"], "D", "k = 4"),
        part("Justify", "Dina says: 'I will always be half of Leila's age.' Justify whether she is correct.", 3, ["Dina's age in k years 8 + k and half of Leila's age is 8 + k/2 (1)", "These are equal only when k = 0 (1)", "Dina is not correct (1)"], "C", "Not correct"),
        part("Calculate", "Find the number of years from now until their mother's age is twice Leila's age.", 2, ["Mother is 3 × 8 + 14 = 38; 38 + k = 2(16 + k) (1)", "k = 6 (1)"], "D", "6 years"),
        part("Comment", "Comment on one reason this age model could be unrealistic for the family in 20 years' time.", 2, ["The 'half' relationship is only true now (1)", "Link to the model, e.g. mother's rule 3 × Dina + 14 would not hold as ages change (1)"], "C", "Rules only hold now"),
       ])
    # A4
    PP(S, "D-REALLIFE", "Algebra", "MEDIUM", global_context=PC, calc=False,
       context="A cultural society makes a rectangular banner for a parade. The banner is x metres wide and (x + 4) metres long. Its area is 21 m². Fabric costs $12 per m² and hem tape costs $2.50 per metre of the perimeter.",
       parts=[
        part("Write", "Write an expression, in terms of x, for the area of the banner.", 1, ["x(x + 4) = x² + 4x"], "D", "x² + 4x"),
        part("Show", "Show that x² + 4x − 21 = 0.", 1, ["x² + 4x = 21 so x² + 4x − 21 = 0"], "D", "shown"),
        part("Solve", "Solve the equation by factorising, and state the width of the banner.", 3, ["(x + 7)(x − 3) = 0 (1)", "x = −7 or x = 3 (1)", "Width 3 m (1)"], "D", "x = 3"),
        part("State", "Write down the length of the banner.", 1, ["7 m"], "D", "7 m"),
        part("Calculate", "Calculate the total cost of the fabric and the hem tape.", 3, ["Fabric 21 × 12 = $252 (1)", "Perimeter 20 m so tape 20 × 2.50 = $50 (1)", "Total $302 (1)"], "D", "$302"),
        part("Calculate", "A border 0.5 m wide is added around the whole banner. Find the area of the border.", 3, ["New dimensions 4 m by 8 m (1)", "Area 32 m² (1)", "Border 32 − 21 = 11 m² (1)"], "D", "11 m²"),
        part("Justify", "The fabric comes on a roll 2.5 m wide. Justify whether the banner can be cut from the roll as one piece.", 3, ["Banner is 3 m by 7 m (1)", "Both sides are longer than 2.5 m (1)", "So it cannot be cut as one piece (1)"], "C", "No"),
        part("Solve", "A larger banner with width x and length (x + 4) has area 60 m². Find x.", 3, ["x² + 4x − 60 = 0 (1)", "(x + 10)(x − 6) = 0 (1)", "x = 6 (1)"], "D", "x = 6"),
       ])
    # A5
    PP(S, "D-REALLIFE", "Algebra", "MEDIUM", global_context=IR, calc=True,
       context="A peer-support club at a school sells friendship wristbands (f dollars each) and team wristbands (t dollars each). On Monday it sold 5 friendship and 4 team wristbands for $24. On Tuesday it sold 3 friendship and 6 team wristbands for $27. It costs the club $0.60 to make a friendship wristband and $1.10 to make a team wristband.",
       parts=[
        part("Write", "Write two equations for f and t.", 2, ["5f + 4t = 24 (1)", "3f + 6t = 27 (1)"], "D", "5f + 4t = 24; 3f + 6t = 27"),
        part("Solve", "Solve the equations to find the price of each type of wristband.", 4, ["A correct elimination or substitution step (1)", "Value found for one variable (1)", "Second variable found (1)", "f = 2 and t = 3.5 (1)"], "D", "f = $2; t = $3.50"),
        part("Calculate", "Calculate the profit on one friendship wristband and on one team wristband.", 2, ["$1.40 (1)", "$2.40 (1)"], "D", "$1.40; $2.40"),
        part("Calculate", "On Wednesday the club sold 40 wristbands for $95 in total. Find how many of each type it sold.", 4, ["x + y = 40 and 2x + 3.5y = 95 (1)", "Elimination or substitution with correct algebra (1)", "30 friendship (1)", "10 team (1)"], "D", "30 and 10"),
        part("Calculate", "Calculate the club's profit on Wednesday.", 3, ["30 × 1.40 = 42 (1)", "10 × 2.40 = 24 (1)", "$66 (1)"], "D", "$66"),
        part("Justify", "A member says: 'Compared with its price, a friendship wristband gives more profit than a team wristband.' Justify whether the member is correct.", 3, ["Friendship: 1.40 ÷ 2 = 70% (1)", "Team: 2.40 ÷ 3.50 = 68.6% (1)", "70% > 68.6% so the member is correct (1)"], "C", "Correct"),
       ])
    # A6
    PP(S, "D-REALLIFE", "Algebra", "HARD", global_context=PC, calc=True,
       context="A school art club designs a rangoli, a decorative floor pattern from South Asian festivals. The centre of the pattern is a square of side x cm. It is surrounded by a coloured border 3 cm wide, so the outer shape is a square of side (x + 6) cm. The border is filled with coloured powder using 0.4 g per cm².",
       parts=[
        part("Expand", "Expand (x + 6)².", 1, ["x² + 12x + 36"], "D", "x² + 12x + 36"),
        part("Show", "Show that the area of the border is 12x + 36 cm².", 2, ["(x + 6)² − x² (1)", "= 12x + 36 (1)"], "D", "shown"),
        part("Solve", "The border area is 180 cm². Find x.", 2, ["12x + 36 = 180 (1)", "x = 12 (1)"], "D", "12"),
        part("Calculate", "Calculate the mass of powder needed for this border.", 2, ["180 × 0.4 (1)", "72 g (1)"], "D", "72 g"),
        part("Solve", "A second design has a rectangular centre x cm by (x + 2) cm with area 120 cm². Form an equation, solve it, and state x.", 4, ["x² + 2x − 120 = 0 (1)", "(x + 12)(x − 10) = 0 (1)", "x = −12 or 10 (1)", "x = 10 (reject negative) (1)"], "D", "10"),
        part("Calculate", "A 3 cm border is added around the second rectangle. Calculate the area of the border.", 3, ["New dimensions 16 by 18 (1)", "Area 288 (1)", "Border 288 − 120 = 168 cm² (1)"], "D", "168 cm²"),
        part("Rearrange", "Make x the subject of the formula A = 12x + 36.", 2, ["A − 36 = 12x (1)", "x = (A − 36) ÷ 12 (1)"], "D", "x = (A − 36)/12"),
        part("Justify", "The club cuts the central square from whole-centimetre tiles. Justify whether a border area of exactly 100 cm² is possible.", 3, ["x = (100 − 36) ÷ 12 (1)", "x = 5.33... (1)", "Not a whole number so not possible with whole-centimetre tiles (1)"], "C", "Not possible"),
       ])
    # A7
    PP(S, "D-REALLIFE", "Algebra", "HARD", global_context=IR, calc=False,
       context="At a school cultural fair, Zain has at most $40 to spend. A game costs $2 and a snack costs $3. He wants to do g games and buy s snacks (g and s are whole numbers). He wants to have at least 8 items in total, and to do at least twice as many games as he buys snacks, so that he spends time with his friends.",
       parts=[
        part("Write", "Write three inequalities for g and s to describe Zain's conditions.", 3, ["2g + 3s ≤ 40 (1)", "g + s ≥ 8 (1)", "g ≥ 2s (1)"], "D", "2g + 3s ≤ 40; g + s ≥ 8; g ≥ 2s"),
        part("Verify", "Show that g = 10 and s = 3 satisfies all of Zain's conditions.", 2, ["Cost 20 + 9 = 29 ≤ 40 and 13 ≥ 8 (1)", "10 ≥ 6 (1)"], "D", "shown"),
        part("Calculate", "Zain buys 4 snacks. Find all the possible values of g.", 3, ["g ≥ 8 (1)", "2g + 12 ≤ 40 so g ≤ 14 (1)", "g = 8, 9, ..., 14 (7 values) (1)"], "D", "8 to 14"),
        part("Determine", "Find the greatest number of snacks that Zain can buy.", 3, ["Cost at least 4s + 3s = 7s ≤ 40 so s ≤ 5.7 (1)", "s = 6 needs g ≥ 12 and costs $42 (1)", "s = 5 works with g = 10, so greatest is 5 (1)"], "D", "5"),
        part("Determine", "Find the greatest total number of items Zain can buy and state g and s.", 2, ["g + s ≤ 20 − s/2 so maximum when s = 0 (1)", "20 items, g = 20 and s = 0 (1)"], "D", "20 items"),
        part("Determine", "Zain wants to spend exactly $40. Find all pairs (g, s) that satisfy this and all his conditions.", 4, ["2g + 3s = 40 so s must be even (1)", "(20, 0) and (17, 2) (1)", "(14, 4) (1)", "(11, 6) fails g ≥ 2s (1)"], "D", "(20,0), (17,2), (14,4)"),
        part("Determine", "A friend gives Zain a $4 voucher, so he can spend up to $44. Decide whether Zain can now buy 6 snacks, justifying your answer.", 3, ["New inequality 2g + 3s ≤ 44 (1)", "s = 6 needs g ≥ 12, cost 24 + 18 = 42 (1)", "42 ≤ 44 so yes (1)"], "C", "Yes"),
       ])
    # A8
    PP(S, "D-REALLIFE", "Algebra", "EASY", global_context=PC, calc=True,
       context="A drummer in a folk band plays in 4/4 time, with 4 beats in each bar. The time T seconds for one bar at a tempo of t beats per minute is given by T = 240 ÷ t.",
       parts=[
        part("Calculate", "Calculate T when t = 120.", 1, ["2 seconds"], "D", "2 s"),
        part("Calculate", "Calculate T when t = 80.", 1, ["3 seconds"], "D", "3 s"),
        part("Rearrange", "Make t the subject of the formula.", 2, ["tT = 240 (1)", "t = 240 ÷ T (1)"], "D", "t = 240/T"),
        part("Calculate", "A bar lasts 2.5 seconds. Find the tempo.", 2, ["240 ÷ 2.5 (1)", "96 beats per minute (1)"], "D", "96 bpm"),
        part("Calculate", "A 3-minute song is played at 90 beats per minute. Calculate the number of bars in the song.", 3, ["Beats 90 × 3 = 270 (1)", "270 ÷ 4 (1)", "67.5 bars (1)"], "D", "67.5"),
        part("Calculate", "The drummer speeds up a tempo of 90 beats per minute by 10%. Calculate the new time for one bar, to 2 decimal places.", 3, ["New tempo 99 (1)", "240 ÷ 99 (1)", "2.42 seconds (1)"], "D", "2.42 s"),
        part("Show", "Show that doubling the tempo halves the time for a bar.", 2, ["T = 240 ÷ (2t) (1)", "= (240 ÷ t) ÷ 2, which is half of T (1)"], "C", "shown"),
        part("State", "State whether T is directly or inversely proportional to t.", 1, ["Inversely proportional"], "A", "Inversely proportional"),
       ])
    # A9
    PP(S, "D-REALLIFE", "Algebra", "HARD", global_context=IR, calc=False,
       context="Ana and Ben live 12 km from a youth club and both cycle there. Ana cycles at x km/h. Ben cycles 3 km/h slower than Ana and takes 20 minutes longer than Ana.",
       parts=[
        part("Write", "Write an expression for the time, in hours, Ana takes.", 1, ["12/x"], "D", "12/x"),
        part("Write", "Write an expression for the time, in hours, Ben takes.", 1, ["12/(x − 3)"], "D", "12/(x − 3)"),
        part("Write", "Write 20 minutes as a fraction of an hour and form an equation for x.", 1, ["12/(x − 3) − 12/x = 1/3"], "D", "equation"),
        part("Show", "Show that the equation simplifies to x² − 3x − 108 = 0.", 4, ["Common denominator x(x − 3) (1)", "12x − 12(x − 3) = 36 over x(x − 3) (1)", "36 / (x(x − 3)) = 1/3 (1)", "x² − 3x = 108 so x² − 3x − 108 = 0 (1)"], "D", "shown"),
        part("Solve", "Solve the equation and state Ana's speed.", 3, ["(x − 12)(x + 9) = 0 (1)", "x = 12 or x = −9 (1)", "Ana 12 km/h (negative rejected) (1)"], "D", "12 km/h"),
        part("Calculate", "Find the journey time for each, in hours and minutes.", 2, ["Ana 1 hour (1)", "Ben 12 ÷ 9 = 1 hour 20 minutes (1)"], "D", "1 h; 1 h 20 min"),
        part("Justify", "The club starts at 16:00. Ben leaves home at 14:35. Justify whether he arrives on time.", 3, ["Arrival 14:35 + 1 h 20 min (1)", "= 15:55 (1)", "Before 16:00, so on time (1)"], "C", "Yes, 15:55"),
        part("Calculate", "Calculate the speed Ben needs to arrive in the same time as Ana, and the percentage increase from his usual speed, to 1 decimal place.", 3, ["12 km/h (1)", "3 ÷ 9 (1)", "33.3% (1)"], "D", "12 km/h; 33.3%"),
        part("Evaluate", "Ben says: 'I am only 3 km/h slower, so only 3 ÷ 12 = 25% slower, and my time is only 25% longer.' Evaluate his statement.", 2, ["His time is 80 minutes against 60 minutes (1)", "That is 33.3% longer so the statement is incorrect (1)"], "C", "Incorrect"),
       ])
