import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write

def g(x, n=2):
    return f"{x:.{n}f}"
SUB = "Standard Mathematics"

# ---------- Q1 supermarket inequality (Algebra, EASY)
bound = 3*8-4
PP(SUB, "A-SET", "Algebra", "EASY",
   context="A supermarket prints a shelf-life rule on each delivery of fresh pasta. The pasta must be sold at least 3 days after delivery but less than 8 days after delivery. Let d be the number of days after delivery. The store manager also reorders stock using the rule 3s − 4 < 20, where s is the number of crates left on the shelf.",
   parts=[
     part("Select", "Select the inequality that describes the days d on which the pasta may be sold. A: 3 < d < 8   B: 3 ≤ d < 8   C: 3 ≤ d ≤ 8   D: 3 < d ≤ 8", 1, ["B selected (1)"], "A", "B"),
     part(["Select", "Justify"], "Select all the whole numbers of days that satisfy your inequality in part (a): A: 2   B: 3   C: 5   D: 8. Justify your choice.", 2,
          ["B and C selected (1)", "Justification: 3 is allowed because of ≤; 2 is below 3; 8 is not allowed because d must be less than 8 (1)"], "C", "B (3) and C (5)"),
     part("Write down", "Frozen peas have a shelf-life of more than 90 days but at most 120 days. Write down an inequality for the shelf-life d of frozen peas.", 2,
          ["90 < d (1)", "d ≤ 120, or 90 < d ≤ 120 (1)"], "A", "90 < d ≤ 120"),
     part("Solve", "Solve the inequality 3s − 4 < 20 to find when the manager reorders.", 2,
          ["3s < 24 (1)", "s < 8 (1)"], "A", "s < 8"),
   ])

# ---------- Q2 bakery indices (Number, MEDIUM)
PP(SUB, "A-SET", "Number", "MEDIUM",
   context="A bakery's production planner records quantities using indices. In one tray an oven batch holds 2⁵ rolls. The planner also records the mass of yeast per roll as 0.00036 kg, and the bakery sells 4.8 × 10³ rolls per week to each of 2.5 × 10² shops.",
   parts=[
     part("Write down", "Write 2⁵ × 2³ as a single power of 2.", 1, ["2⁸ (1)"], "A", "2⁸"),
     part(["Select", "Justify"], "Select the expression equal to (3x²)³. A: 3x⁵   B: 9x⁶   C: 27x⁶   D: 27x⁵. Justify your choice.", 2,
          ["C selected (1)", "3³ = 27 and (x²)³ = x⁶ because powers are multiplied (1)"], "A", "C: 27x⁶"),
     part("Evaluate", "Evaluate 2⁻³, giving your answer as a fraction.", 1, ["1/8 (1) accept 0.125"], "A", "1/8"),
     part("Write down", "Write 0.00036 in standard form.", 1, ["3.6 × 10⁻⁴ (1)"], "A", "3.6 × 10⁻⁴"),
     part("Calculate", "Calculate (4.8 × 10³) × (2.5 × 10²). Give your answer in standard form.", 2,
          ["4.8 × 2.5 = 12 and 10³ × 10² = 10⁵ (1)", "1.2 × 10⁶ (1)"], "A", "1.2 × 10⁶"),
   ])

# ---------- Q3 youth club compound interest (Number, HARD)
P = 2400
simple3 = P*0.04*3
a2 = P*1.035**2
a4 = P*1.035**4
simpleA4 = P + P*0.04*4
PP(SUB, "A-SET", "Number", "HARD",
   context="A youth club saves $2400 for a trip. Account A pays 4% simple interest per year. Account B pays 3.5% compound interest per year, added at the end of each year. The club will leave the money untouched.",
   parts=[
     part("Calculate", "Calculate the interest earned in Account A after 3 years.", 2,
          ["2400 × 0.04 × 3 (1)", f"${g(simple3,2)} (1)"], "A", f"${g(simple3,2)}"),
     part("Show that", "Show that the amount in Account B after 2 years is $2570.94, correct to the nearest cent.", 2,
          ["2400 × 1.035² (1)", f"{g(a2,4)} = $2570.94 (1)"], "C", "2570.94"),
     part(["Hence", "Calculate"], "Hence, or otherwise, calculate the total interest earned in Account B after 4 years.", 2,
          [f"2400 × 1.035⁴ = {g(a4,2)} (1)", f"Interest = ${g(a4-P,2)} (1) accept {g(a4-P,0)}"], "A", f"${g(a4-P,2)}"),
     part(["Select", "Justify"], "Select the account that has more money after 4 years. A: Account A   B: Account B   C: both the same. Justify your answer.", 2,
          ["A selected (1) (ECF from part (c))", f"Account A total = ${g(simpleA4,2)} which is more than Account B ${g(a4,2)} (1)"], "C", "Account A"),
   ])

# ---------- Q4 hiking club ratio and scale (Number, EASY)
PP(SUB, "A-SET", "Number", "EASY",
   context="A hiking club has 48 members. The ratio of adults to children is 5 : 3. The club plans a trail. On the trail map, which has a scale of 1 : 25 000, the route measures 8.4 cm. The group walks the route in 45 minutes.",
   parts=[
     part("Calculate", "Calculate the number of adults and the number of children in the club.", 2,
          ["48 ÷ 8 = 6 (1)", "Adults 30 and children 18 (1)"], "A", "30 adults, 18 children"),
     part("Calculate", "Calculate the real length of the route in kilometres.", 2,
          ["8.4 × 25 000 = 210 000 cm (1)", "2.1 km (1)"], "A", "2.1 km"),
     part("Calculate", "Calculate the average speed of the group in km/h.", 2,
          ["2.1 ÷ 0.75 (1)", "2.8 km/h (1)"], "A", "2.8 km/h"),
     part("Calculate", "At the same speed, how long will a 7 km route take? Give your answer in hours and minutes.", 2,
          ["7 ÷ 2.8 = 2.5 (1)", "2 hours 30 minutes (1)"], "A", "2 h 30 min"),
   ])

# ---------- Q5 sale percentages (Number, EASY)
PP(SUB, "A-SET", "Number", "EASY",
   context="An electronics shop is having a sale. A phone case normally costs $240 but its price rises by 12% in the new season. A pair of headphones is reduced by 15% in the sale to $63.75. A shopkeeper buys a charger for $40 and sells it for $52. A poster says: 'Take 20% off, then another 20% off at the till: 40% off in total!'",
   parts=[
     part("Calculate", "Calculate the new price of the phone case after the 12% increase.", 2, ["240 × 1.12 (1)", "$268.80 (1)"], "A", "$268.80"),
     part("Calculate", "Calculate the original price of the headphones before the 15% reduction.", 2, ["63.75 ÷ 0.85 (1)", "$75 (1)"], "A", "$75"),
     part("Calculate", "Calculate the shopkeeper's percentage profit on the charger.", 2, ["(52 − 40) ÷ 40 (1)", "30% (1)"], "A", "30%"),
     part(["Select", "Justify"], "Select whether the poster is correct. A: correct, the discount is 40%   B: not correct, the discount is less than 40%   C: not correct, the discount is more than 40%. Justify your answer.", 2,
          ["B selected (1)", "0.8 × 0.8 = 0.64 so the total discount is 36% (1)"], "C", "B, 36%"),
   ])

# ---------- Q6 festival estimation and bounds (Number, EASY)
PP(SUB, "A-SET", "Number", "EASY",
   context="A town council reports that 24 862 people attended its music festival. There were 18 food stalls, and each stall paid the council a fee of $215.60. The council wants quick estimates for a news release.",
   parts=[
     part("Write down", "Write 24 862 correct to 2 significant figures.", 1, ["25 000 (1)"], "A", "25 000"),
     part("State", "The attendance is rounded to 24 900 to the nearest hundred. Write down the lower and upper bounds of the actual attendance.", 2,
          ["Lower bound 24 850 (1)", "Upper bound 24 950 (1)"], "A", "24 850 ≤ n < 24 950"),
     part("Estimate", "Estimate the total fees from the stalls by rounding each number to 1 significant figure.", 2,
          ["20 × 200 (1)", "$4000 (1)"], "A", "$4000"),
     part("Calculate", "Calculate the exact total fees from the stalls.", 1, [f"${g(18*215.6,2)} (1)"], "A", f"${g(18*215.6,2)}"),
     part("Comment", "Comment on whether your estimate in part (c) is an overestimate or an underestimate, giving a reason.", 1,
          ["Overestimate because both 18 and 215.60 were rounded up (1)"], "C", "Overestimate"),
   ])

# ---------- Q7 lighthouses LCM (Number, EASY)
lcm = math.lcm(12, 18)
PP(SUB, "A-SET", "Number", "EASY",
   context="Two lighthouses guard a harbour. Lighthouse P flashes every 12 seconds and lighthouse Q flashes every 18 seconds. At 9:00 pm both flash at the same moment. The harbour authority adds a third lighthouse R that flashes every 8 seconds.",
   parts=[
     part("Write down", "Write 12 and 18 as products of prime factors.", 2, ["12 = 2² × 3 (1)", "18 = 2 × 3² (1)"], "A", "12 = 2² × 3; 18 = 2 × 3²"),
     part("Determine", "Determine the lowest common multiple of 12 and 18.", 2, ["Uses 2² × 3² (1)", "36 (1)"], "A", "36"),
     part("Calculate", "Calculate how many more times P and Q flash together in the next 10 minutes after 9:00 pm.", 2,
          ["600 ÷ 36 = 16.67 (1)", "16 times (1)"], "A", "16"),
     part("Determine", f"After how many seconds do all three lighthouses P, Q and R first flash together again?", 2,
          ["LCM of 12, 18 and 8 uses 2³ × 3² (1)", f"{math.lcm(12,18,8)} seconds (1)"], "A", f"{math.lcm(12,18,8)} seconds"),
   ])

# ---------- Q8 fruit simultaneous equations (Algebra, MEDIUM)
a_, o_ = 1.20, 2.75
t1 = 3*a_+2*o_; t2 = 2*a_+5*o_
assert abs(t1-9.10)<1e-9 and abs(t2-16.15)<1e-9
PP(SUB, "A-SET", "Algebra", "MEDIUM",
   context="At a market stall, Mia buys 3 kg of apples and 2 kg of oranges for $9.10. Noor buys 2 kg of apples and 5 kg of oranges for $16.15. Let a be the price of 1 kg of apples and o the price of 1 kg of oranges, in dollars.",
   parts=[
     part("Write down", "Write down two equations in a and o to represent the two purchases.", 2, ["3a + 2o = 9.10 (1)", "2a + 5o = 16.15 (1)"], "A", "3a + 2o = 9.10; 2a + 5o = 16.15"),
     part("Show that", "Show that 11o = 30.25.", 2,
          ["Multiply first by 2 and second by 3: 6a + 4o = 18.20 and 6a + 15o = 48.45 (1)", "Subtract: 11o = 30.25 (1)"], "C", "11o = 30.25"),
     part("Hence", "Hence find the price per kilogram of oranges and of apples.", 3,
          ["o = 2.75 (1)", "Substitute: 3a + 5.50 = 9.10 (1)", "a = 1.20 (1)"], "A", "oranges $2.75, apples $1.20"),
     part("Calculate", "Calculate the cost of 4 kg of apples and 3 kg of oranges.", 1, ["$13.05 (1)"], "A", "$13.05"),
   ])

# ---------- Q9 ride-share linear (Algebra, EASY)
PP(SUB, "A-SET", "Algebra", "EASY",
   context="A ride-share app in a city charges C dollars for a journey of d kilometres using the formula C = 3.5 + 1.2d. A rival app charges C = 2 + 1.5d.",
   parts=[
     part("Calculate", "Calculate the cost of an 8 km journey on the first app.", 1, ["$13.10 (1)"], "A", "$13.10"),
     part("Calculate", "A journey on the first app costs $25.70. Calculate the distance travelled.", 2, ["25.7 − 3.5 = 22.2 (1)", "22.2 ÷ 1.2 = 18.5 km (1)"], "A", "18.5 km"),
     part("Rearrange", "Rearrange C = 3.5 + 1.2d to make d the subject.", 2, ["C − 3.5 = 1.2d (1)", "d = (C − 3.5) ÷ 1.2 (1)"], "A", "d = (C − 3.5)/1.2"),
     part("Find", "Find the distance for which the two apps charge the same amount.", 2, ["3.5 + 1.2d = 2 + 1.5d, so 0.3d = 1.5 (1)", "d = 5 km (1)"], "A", "5 km"),
     part(["Select", "Justify"], "Select the app that is cheaper for a 12 km journey. A: first app   B: rival app   C: same price. Justify your choice.", 2,
          ["A selected (1)", "First app $17.90, rival app $20.00 (1)"], "C", "First app"),
   ])

# ---------- Q10 fireworks quadratic (Algebra, HARD)
h = lambda t: -5*t*t+20*t
ex = (2-math.sqrt(2), 2+math.sqrt(2))
PP(SUB, "A-SET", "Algebra", "HARD",
   context="At a fireworks show, a rocket is fired from the ground. Its height h metres after t seconds is modelled by h = −5t² + 20t. Table: t | 0 | 1 | 2 | 3 | 4 and h | 0 | __ | __ | __ | 0.",
   parts=[
     part("Write down", "Write down the missing values of h for t = 1, 2 and 3.", 2, [f"h(1) = {h(1)} and h(3) = {h(3)} (1)", f"h(2) = {h(2)} (1)"], "A", f"{h(1)}, {h(2)}, {h(3)}"),
     part("Factorise", "Factorise −5t² + 20t completely.", 2, ["Common factor 5t or −5t (1)", "−5t(t − 4) (1)"], "A", "−5t(t − 4)"),
     part("Hence", "Hence write down the times when the rocket is at ground level.", 1, ["t = 0 and t = 4 (1)"], "A", "t = 0, t = 4"),
     part("State", "State the maximum height of the rocket and the time it occurs, giving a reason using symmetry.", 2,
          ["Maximum at t = 2 halfway between 0 and 4 (1)", "20 m (1)"], "C", "20 m at t = 2 s"),
     part("Calculate", "Calculate how long the rocket is higher than 10 m. Give your answer to 2 decimal places.", 3,
          ["−5t² + 20t = 10 so t² − 4t + 2 = 0 (1)", f"t = 2 ± √2, so t = {g(ex[0],2)} and t = {g(ex[1],2)} (1)", f"Time = 2√2 = {g(ex[1]-ex[0],2)} s (1)"], "A", f"{g(ex[1]-ex[0],2)} s"),
   ])

# ---------- Q11 garden quadratic show/hence (Algebra, MEDIUM)
PP(SUB, "A-SET", "Algebra", "MEDIUM",
   context="A school is building a rectangular vegetable garden. The length is (x + 5) metres and the width is (x + 2) metres, where x is a positive number. The area of the garden is 88 m².",
   parts=[
     part("Expand", "Expand and simplify (x + 5)(x + 2).", 2, ["x² + 2x + 5x + 10 (1)", "x² + 7x + 10 (1)"], "A", "x² + 7x + 10"),
     part("Show that", "Show that x² + 7x − 78 = 0.", 2, ["x² + 7x + 10 = 88 (1)", "Subtract 88 to get x² + 7x − 78 = 0 (1)"], "C", "x² + 7x − 78 = 0"),
     part("Hence", "Hence find the value of x.", 3, ["(x + 13)(x − 6) = 0 (1)", "x = −13 or x = 6 (1)", "Reject −13 because lengths are positive, x = 6 (1)"], "A", "x = 6"),
     part("Calculate", "Fencing is placed around the garden. Calculate the length of fencing needed.", 2, ["Length 11 m and width 8 m (1)", "Perimeter = 38 m (1)"], "A", "38 m"),
   ])

# ---------- Q12 amphitheatre arithmetic sequence (Algebra, MEDIUM)
u = lambda n: 11+3*n
S20 = sum(u(n) for n in range(1, 21))
assert S20 == 850 and u(17) == 62
PP(SUB, "A-SET", "Algebra", "MEDIUM",
   context="An open-air amphitheatre has rows of seats. Row 1 has 14 seats and every row has 3 more seats than the row in front. Table: row number | 1 | 2 | 3 | 4 | 5 and seats | 14 | 17 | __ | __ | 26.",
   parts=[
     part("Write down", "Write down the missing numbers of seats in rows 3 and 4.", 2, ["20 (1)", "23 (1)"], "A", "20 and 23"),
     part("Find", "Find an expression for the number of seats in row n.", 2, ["Common difference 3 (1)", "3n + 11 (1)"], "A", "3n + 11"),
     part("Determine", "Determine which row has 62 seats.", 2, ["3n + 11 = 62 (1)", "n = 17 (1)"], "A", "Row 17"),
     part("Calculate", "Calculate the total number of seats in the first 20 rows.", 3, ["Row 20 has 71 seats (1)", "20/2 × (14 + 71) (1)", "850 (1)"], "A", "850"),
   ])

# ---------- Q13 delivery van geometric (Algebra, HARD)
V = lambda n: 25000*0.8**n
first = next(n for n in range(1, 30) if V(n) < 10000)
PP(SUB, "A-SET", "Algebra", "HARD",
   context="A delivery company buys a van for $25 000. The van loses 20% of its value each year, so its value after 1 year is 80% of its value at the start of that year.",
   parts=[
     part("Calculate", "Calculate the value of the van after 1 year and after 2 years.", 2, ["$20 000 (1)", "$16 000 (1)"], "A", "$20 000 and $16 000"),
     part("State", "State the common ratio of the sequence of values.", 1, ["0.8 (1)"], "A", "0.8"),
     part("Write down", "Write down a formula for the value V of the van after n years.", 2, ["V = 25 000 × 0.8ⁿ (1)", "Correct form with ratio and first term (1)"], "A", "V = 25 000 × 0.8ⁿ"),
     part("Calculate", "Calculate the value of the van after 5 years.", 2, ["25 000 × 0.8⁵ (1)", f"${g(V(5),0)} (1)"], "A", f"${g(V(5),0)}"),
     part(["Determine", "Justify"], "Determine the first year in which the value of the van falls below $10 000. Justify your answer with values.", 2,
          [f"After 4 years ${g(V(4),0)} is above 10 000 (1)", f"After {first} years ${g(V(first),0)} is below 10 000, so year {first} (1)"], "C", f"Year {first}"),
   ])

# ---------- Q14 greenhouse temperature formula (Algebra, MEDIUM)
PP(SUB, "A-SET", "Algebra", "MEDIUM",
   context="A greenhouse thermostat displays temperatures in degrees Fahrenheit (F) but the gardener thinks in degrees Celsius (C). The conversion formula is F = 9C/5 + 32. Tomato plants grow best when the temperature is between 18°C and 26°C inclusive.",
   parts=[
     part("Calculate", "Calculate the Fahrenheit reading when the temperature is 35°C.", 1, ["95°F (1)"], "A", "95°F"),
     part("Rearrange", "Rearrange the formula to make C the subject.", 2, ["F − 32 = 9C/5 (1)", "C = 5(F − 32)/9 (1)"], "A", "C = 5(F − 32)/9"),
     part("Show that", "Show that there is a temperature at which the Celsius and Fahrenheit readings are the same, and find it.", 3,
          ["Set C = 9C/5 + 32 (1)", "−4C/5 = 32 (1)", "C = −40 so both readings are −40 (1)"], "C", "−40"),
     part("Determine", "Determine the range of Fahrenheit readings that suits the tomato plants.", 2, [f"18°C = {g(18*1.8+32,1)}°F (1)", f"26°C = {g(26*1.8+32,1)}°F, so 64.4 ≤ F ≤ 78.8 (1)"], "A", "64.4°F to 78.8°F"),
   ])

# ---------- Q15 school fair expressions (Algebra, MEDIUM)
PP(SUB, "A-SET", "Algebra", "MEDIUM",
   context="A school fair committee models the cost, in dollars, of one prize bag as 3(2x − 4) − 2(x − 5), where x is the number of items in the bag. A student also writes two other expressions in her planning notes: 6x² + 9x and (x² − 9) ÷ (x + 3).",
   parts=[
     part(["Select", "Justify"], "Select the expression equivalent to 3(2x − 4) − 2(x − 5). A: 4x − 2   B: 4x − 22   C: 8x − 2   D: 4x + 2. Justify your choice.", 2,
          ["A selected (1)", "6x − 12 − 2x + 10 = 4x − 2 (1)"], "A", "A: 4x − 2"),
     part("Factorise", "Factorise 6x² + 9x completely.", 2, ["Common factor 3x (1)", "3x(2x + 3) (1)"], "A", "3x(2x + 3)"),
     part("Simplify", "Simplify (x² − 9) ÷ (x + 3).", 2, ["(x − 3)(x + 3) (1)", "x − 3 (1)"], "A", "x − 3"),
     part("Solve", "The committee wants the prize cost to be at most $30. Solve 4x − 2 ≤ 30 to find the largest possible whole number x.", 2, ["4x ≤ 32 so x ≤ 8 (1)", "x = 8 (1)"], "A", "x = 8"),
   ])

# ---------- Q16 hiking map coordinates (Functions and graphs, MEDIUM)
d16 = math.sqrt(6**2+9**2)
PP(SUB, "A-SET", "Functions and graphs", "MEDIUM",
   context="A map of a national park uses a grid where each unit is 1 km. A footpath runs in a straight line from a car park A(2, 3) to a lookout B(8, 12). A campsite is planned at C(14, 20).",
   parts=[
     part("Calculate", "Calculate the gradient of the path AB.", 2, ["(12 − 3)/(8 − 2) (1)", "1.5 (1)"], "A", "1.5"),
     part("Find", "Find the coordinates of the midpoint of AB.", 1, ["(5, 7.5) (1)"], "A", "(5, 7.5)"),
     part("Calculate", "Calculate the length of the path AB. Give your answer to 1 decimal place.", 2, ["√(6² + 9²) = √117 (1)", f"{g(d16,1)} km (1)"], "A", f"{g(d16,1)} km"),
     part("Show that", "Show that the equation of the line AB is y = 1.5x.", 2, ["y − 3 = 1.5(x − 2) (1)", "y = 1.5x (1)"], "C", "y = 1.5x"),
     part(["Determine", "Justify"], "Determine whether the campsite C lies on the line AB. Justify your answer.", 2, ["x = 14 gives y = 21 (1)", "21 ≠ 20 so C is not on AB (1)"], "C", "No"),
   ])

# ---------- Q17 candles linear function (Functions and graphs, MEDIUM)
PP(SUB, "A-SET", "Functions and graphs", "MEDIUM",
   context="A craft workshop tests two candles. Candle 1 is 24 cm tall when lit and burns down at a steady 1.5 cm per hour, so its height is h = 24 − 1.5t, where t is time in hours. Candle 2 is 30 cm tall when lit and burns at 2.5 cm per hour. Table for candle 1: t | 0 | 2 | 4 | 6 | 10 and h | 24 | __ | __ | __ | __.",
   parts=[
     part("Write down", "Write down the missing heights of candle 1.", 2, ["21 and 18 (1)", "15 and 9 (1)"], "A", "21, 18, 15, 9"),
     part("Explain", "Explain what the gradient −1.5 means in this situation.", 2, ["The height decreases (1)", "by 1.5 cm every hour (1)"], "C", "Height falls 1.5 cm per hour"),
     part("Calculate", "Calculate how long candle 1 takes to burn out completely.", 2, ["24 − 1.5t = 0 (1)", "16 hours (1)"], "A", "16 hours"),
     part("Find", "Find the time at which the two candles have the same height, and that height.", 3, ["24 − 1.5t = 30 − 2.5t (1)", "t = 6 hours (1)", "Height 15 cm (1)"], "A", "t = 6 h, 15 cm"),
   ])

pi = math.pi
# ---------- Q18 water tank cylinder (Geometry, EASY)
r, hh = 1.2, 2.5
V18 = pi*r*r*hh; L18 = V18*1000
A18 = pi*r*r + 2*pi*r*hh
mins = L18/45
PP(SUB, "A-SET", "Geometry and trigonometry", "EASY",
   context="A farm stores rainwater in a cylindrical tank with radius 1.2 m and height 2.5 m. The tank has a flat base but no lid. A pump fills the tank at 45 litres per minute. 1 m³ = 1000 litres.",
   parts=[
     part("Calculate", "Calculate the volume of the tank in m³. Give your answer to 3 significant figures.", 2, ["V = πr²h = π × 1.2² × 2.5 (1)", f"{g(V18,2)} m³ (1)"], "A", f"{g(V18,2)} m³"),
     part("Calculate", "Write the capacity of the tank in litres, to 3 significant figures.", 1, [f"11 300 litres, accept 11 310 (1)"], "A", "11 300 litres (accept 11 310)"),
     part("Calculate", "The outside of the tank (base and curved surface) is to be painted. Calculate the area to be painted.", 2, ["πr² + 2πrh (1)", f"{g(A18,1)} m² (1)"], "A", f"{g(A18,1)} m²"),
     part("Calculate", "Calculate the time taken to fill an empty tank. Give your answer in hours and minutes, to the nearest minute.", 2, [f"{g(L18,0)} ÷ 45 = {g(mins,1)} minutes (1)", f"{int(mins//60)} hours {round(mins-60*(mins//60))} minutes (1)"], "A", f"{int(mins//60)} h {round(mins-60*(mins//60))} min"),
   ])

# ---------- Q19 ice-cream cone (Geometry, HARD)
V19 = pi*25*12/3; C19 = pi*5*13; hc = V19/(pi*25)
PP(SUB, "A-SET", "Geometry and trigonometry", "HARD",
   context="A gelato shop sells ice cream in cones. Each cone has a circular base of radius 5 cm and a vertical height of 12 cm. The cone is filled exactly with ice cream. A customer's ice cream later melts completely into a cylindrical cup of radius 5 cm.",
   parts=[
     part("Show that", "Show that the slant height of the cone is 13 cm.", 2, ["5² + 12² = 169 (1)", "√169 = 13 cm (1)"], "C", "13 cm"),
     part("Calculate", "Calculate the volume of the cone. Give your answer to 1 decimal place.", 2, ["⅓ × π × 5² × 12 (1)", f"{g(V19,1)} cm³ (1)"], "A", f"{g(V19,1)} cm³"),
     part("Calculate", "Calculate the curved surface area of the cone, to 1 decimal place.", 2, ["πrl = π × 5 × 13 (1)", f"{g(C19,1)} cm² (1)"], "A", f"{g(C19,1)} cm²"),
     part("Hence", "Hence calculate the depth of the melted ice cream in the cup.", 2, ["π × 5² × h = 100π (1)", f"{g(hc,0)} cm (1)"], "A", f"{g(hc,0)} cm"),
   ])

# ---------- Q20 tent prism (Geometry, MEDIUM)
sl = math.sqrt(1.2**2+1.5**2); V20 = 0.5*2.4*1.5*3
SA20 = 2*sl*3 + 2*(0.5*2.4*1.5) + 2.4*3
PP(SUB, "A-SET", "Geometry and trigonometry", "MEDIUM",
   context="A camping tent is a triangular prism. The cross-section at each end is an isosceles triangle with base 2.4 m and vertical height 1.5 m. The tent is 3 m long. The two sloping sides, the two triangular ends and the floor are all made of fabric.",
   parts=[
     part("Calculate", "Calculate the volume of air inside the tent.", 2, ["½ × 2.4 × 1.5 = 1.8 m² (1)", f"1.8 × 3 = {g(V20,1)} m³ (1)"], "A", f"{g(V20,1)} m³"),
     part("Show that", "Show that the length of each sloping edge of the triangle is 1.92 m, correct to 3 significant figures.", 2, ["√(1.2² + 1.5²) (1)", f"√3.69 = {g(sl,2)} m (1)"], "C", "1.92 m"),
     part("Calculate", "Calculate the total area of fabric needed. Give your answer to 3 significant figures.", 3, [f"Two sloping rectangles 2 × {g(sl,2)} × 3 = {g(2*sl*3,2)} m² (1)", "Two ends 3.6 m² and floor 7.2 m² (1)", f"Total {g(SA20,1)} m² (1) accept {g(SA20,2)}"], "A", f"{g(SA20,1)} m²"),
   ])

# ---------- Q21 window cleaner ladder (Geometry, EASY)
ang21 = math.degrees(math.acos(2.5/6.5)); x21 = math.sqrt(6.5**2-6.4**2)
PP(SUB, "A-SET", "Geometry and trigonometry", "EASY",
   context="A window cleaner leans a 6.5 m ladder against a vertical wall. The foot of the ladder is on level ground 2.5 m from the wall. Safety guidance says the angle between the ladder and the ground should be between 65° and 75°.",
   parts=[
     part("Calculate", "Calculate how high up the wall the ladder reaches.", 2, ["6.5² − 2.5² = 36 (1)", "6 m (1)"], "A", "6 m"),
     part("Calculate", "Calculate the angle between the ladder and the ground, to 1 decimal place.", 2, ["cos θ = 2.5/6.5 (1)", f"{g(ang21,1)}° (1)"], "A", f"{g(ang21,1)}°"),
     part(["Determine", "Justify"], "Determine whether the ladder meets the safety guidance. Justify your answer.", 2, ["Yes (1)", f"{g(ang21,1)}° lies between 65° and 75° (1) (ECF)"], "C", "Yes"),
     part("Calculate", "The cleaner needs to reach a window 6.4 m high with the same ladder. Calculate the distance of the foot of the ladder from the wall. Give your answer to 2 decimal places.", 2, ["6.5² − 6.4² = 1.29 (1)", f"{g(x21,2)} m (1)"], "A", f"{g(x21,2)} m"),
   ])

# ---------- Q22 drone depression (Geometry, HARD)
H = 45
hd = H/math.tan(math.radians(28)); los = H/math.sin(math.radians(28))
hd2 = hd-30; ang22 = math.degrees(math.atan(H/hd2))
PP(SUB, "A-SET", "Geometry and trigonometry", "HARD",
   context="Diagram: a drone hovers at point D, 45 m vertically above level ground at point F. A landing pad is at point P on the ground. From D the angle of depression to P is 28°, so triangle DFP has a right angle at F.",
   parts=[
     part("State", "State the size of angle DPF, giving a reason.", 1, ["28° because alternate angles with the angle of depression (1)"], "A", "28°"),
     part("Calculate", "Calculate the horizontal distance FP, to 1 decimal place.", 2, ["tan 28° = 45/FP (1)", f"{g(hd,1)} m (1)"], "A", f"{g(hd,1)} m"),
     part("Calculate", "Calculate the direct distance DP from the drone to the pad, to 1 decimal place.", 2, ["sin 28° = 45/DP (1)", f"{g(los,1)} m (1)"], "A", f"{g(los,1)} m"),
     part("Hence", "The drone flies 30 m horizontally towards the pad at the same height. Hence calculate the new angle of depression to the pad, to 1 decimal place.", 3, [f"New horizontal distance {g(hd,2)} − 30 = {g(hd2,2)} m (1)", f"tan θ = 45/{g(hd2,2)} (1)", f"{g(ang22,1)}° (1)"], "A", f"{g(ang22,1)}°"),
   ])

# ---------- Q23 sailing cosine/sine rule (Geometry, HARD)
AB, AC, A = 800, 550, 52
BC = math.sqrt(AB**2+AC**2-2*AB*AC*math.cos(math.radians(A)))
Bang = math.degrees(math.asin(AC*math.sin(math.radians(A))/BC))
area23 = 0.5*AB*AC*math.sin(math.radians(A))
PP(SUB, "A-SET", "Geometry and trigonometry", "HARD",
   context="Three marker buoys A, B and C are laid out for a sailing race. AB = 800 m, AC = 550 m and angle BAC = 52°. The triangle ABC is the race course.",
   parts=[
     part("Calculate", "Calculate the length BC, to the nearest metre.", 3, ["BC² = 800² + 550² − 2 × 800 × 550 × cos 52° (1)", f"BC² = {g(BC**2,0)} (1)", f"BC = {g(BC,0)} m (1)"], "A", f"{g(BC,0)} m"),
     part("Calculate", "Calculate angle ABC, to 1 decimal place.", 3, ["sin B / 550 = sin 52° / BC (1)", f"sin B = {g(AC*math.sin(math.radians(A))/BC,4)} (1)", f"{g(Bang,1)}° (1)"], "A", f"{g(Bang,1)}°"),
     part("Calculate", "Calculate the area of the race course, to the nearest square metre.", 2, ["½ × 800 × 550 × sin 52° (1)", f"{g(area23,0)} m² (1)"], "A", f"{g(area23,0)} m²"),
   ])

# ---------- Q24 shadows similar triangles (Geometry, MEDIUM)
tree = 1.5*8.4/2.0; hyp = math.sqrt(tree**2+8.4**2); later = tree/1.5*3.0
PP(SUB, "A-SET", "Geometry and trigonometry", "MEDIUM",
   context="A forest ranger measures the height of a tree using shadows on level ground. At one moment, a ranger who is 1.5 m tall casts a shadow 2.0 m long. At the same moment the tree casts a shadow 8.4 m long. Both the ranger and the tree stand vertically.",
   parts=[
     part("Explain", "Explain why the triangle formed by the ranger and her shadow is similar to the triangle formed by the tree and its shadow.", 2, ["Both have a right angle at the ground (1)", "The sun's rays make the same angle with the ground, so all angles are equal (1)"], "C", "Equal angles"),
     part("Calculate", "Calculate the height of the tree.", 2, ["Scale factor 8.4 ÷ 2.0 = 4.2 (1)", f"1.5 × 4.2 = {g(tree,1)} m (1)"], "A", f"{g(tree,1)} m"),
     part("Calculate", "Calculate the distance from the top of the tree to the tip of its shadow.", 2, [f"√({g(tree,1)}² + 8.4²) (1)", f"{g(hyp,1)} m (1)"], "A", f"{g(hyp,1)} m"),
     part("Calculate", "Later the ranger's shadow is 3.0 m long. Calculate the length of the tree's shadow then.", 2, ["Scale factor tree/ranger = 4.2 (1)", f"3.0 × 4.2 = {g(later,1)} m (1)"], "A", f"{g(later,1)} m"),
   ])

# ---------- Q25 statue model scale factors (Geometry, MEDIUM)
PP(SUB, "A-SET", "Geometry and trigonometry", "MEDIUM",
   context="A sculptor makes a clay model of a bronze statue for a town square. The model is 12 cm tall and the statue will be 1.8 m tall. The model has a surface area of 150 cm² and a volume of 200 cm³. The statue is an exact enlargement of the model.",
   parts=[
     part("Calculate", "Calculate the linear scale factor of the enlargement.", 1, ["180 ÷ 12 = 15 (1)"], "A", "15"),
     part("Calculate", "Calculate the surface area of the statue in m².", 2, ["150 × 15² = 33 750 cm² (1)", "3.375 m² (1)"], "A", "3.375 m²"),
     part("Calculate", "Calculate the volume of the statue in m³.", 2, ["200 × 15³ = 675 000 cm³ (1)", "0.675 m³ (1)"], "A", "0.675 m³"),
     part("Calculate", "One litre of protective paint covers 2.5 m². Calculate the number of whole litres needed to paint the whole surface of the statue once.", 2, ["3.375 ÷ 2.5 = 1.35 (1)", "2 litres (1)"], "A", "2 litres"),
   ])

# ---------- Q26 roof truss congruent triangles (Geometry, HARD)
ang = math.degrees(math.acos(3/5))
PP(SUB, "A-SET", "Geometry and trigonometry", "HARD",
   context="Diagram: a roof truss is an isosceles triangle ABC with AB = BC = 5 m. A vertical beam BD joins the apex B to the midpoint D of the horizontal base AC, with AD = DC = 3 m. Angle BDA is a right angle.",
   parts=[
     part(["Select", "Justify"], "Select the condition that proves triangles ABD and CBD are congruent. A: SSS   B: SAS   C: ASA   D: RHS. Justify your choice.", 2,
          ["A (SSS) selected, accept D (RHS) (1)", "AB = CB, AD = CD and BD is common, so three pairs of equal sides (1)"], "C", "SSS (RHS also accepted)"),
     part("Show that", "Show that the beam BD is 4 m long.", 2, ["BD² = 5² − 3² = 16 (1)", "BD = 4 m (1)"], "C", "4 m"),
     part("Calculate", "Calculate the size of angle BAD, to 1 decimal place.", 2, ["cos A = 3/5 (1)", f"{g(ang,1)}° (1)"], "A", f"{g(ang,1)}°"),
     part("Hence", "Hence calculate the size of the apex angle ABC, to 1 decimal place.", 2, [f"Angle ABD = 90 − {g(ang,1)} = {g(90-ang,1)}° (1)", f"Angle ABC = 2 × {g(90-ang,1)} = {g(2*(90-ang),1)}° (1)"], "A", f"{g(2*(90-ang),1)}°"),
   ])

# ---------- Q27 tiling polygons (Geometry, EASY)
PP(SUB, "A-SET", "Geometry and trigonometry", "EASY",
   context="A tile designer is planning floor patterns using regular polygons. In a pattern, tiles meet at a point and the angles at that point must total 360° with no gaps or overlaps.",
   parts=[
     part("Calculate", "Calculate the exterior angle and the interior angle of a regular hexagon.", 2, ["360 ÷ 6 = 60° exterior (1)", "180 − 60 = 120° interior (1)"], "A", "60° and 120°"),
     part(["Select", "Justify"], "Select the combination that fits together around a point. A: 2 regular octagons and 1 square   B: 2 regular pentagons and 1 square   C: 3 regular octagons   D: 1 octagon and 2 squares. Justify your choice.", 2,
          ["A selected (1)", "135 + 135 + 90 = 360° (1)"], "C", "A"),
     part("Show that", "Show that regular pentagons alone cannot fill the floor with no gaps.", 2, ["Interior angle of a pentagon = 108° (1)", "360 ÷ 108 is not a whole number (1)"], "C", "360/108 = 3.33"),
     part("Calculate", "A regular polygon has an exterior angle of 18°. Calculate its number of sides.", 1, ["360 ÷ 18 = 20 (1)"], "A", "20"),
   ])

# ---------- Q28 garden sprinkler sector (Geometry, EASY)
sec_area = 140/360*pi*6.5**2; arc = 140/360*2*pi*6.5; per = arc+13
PP(SUB, "A-SET", "Geometry and trigonometry", "EASY",
   context="A garden sprinkler waters a sector of a circle of radius 6.5 m, turning through an angle of 140°. The watered sector lies completely inside a rectangular lawn of area 120 m².",
   parts=[
     part("Calculate", "Calculate the area of lawn watered. Give your answer to 1 decimal place.", 2, ["140/360 × π × 6.5² (1)", f"{g(sec_area,1)} m² (1)"], "A", f"{g(sec_area,1)} m²"),
     part("Calculate", "Calculate the length of the curved edge of the watered sector, to 1 decimal place.", 2, ["140/360 × 2 × π × 6.5 (1)", f"{g(arc,1)} m (1)"], "A", f"{g(arc,1)} m"),
     part("Calculate", "Calculate the perimeter of the watered sector.", 2, ["Add two radii 13 m (1)", f"{g(per,1)} m (1) (ECF)"], "A", f"{g(per,1)} m"),
     part("Calculate", "Calculate the percentage of the lawn that is watered, to the nearest whole number.", 2, ["51.6 ÷ 120 (1)", f"{g(sec_area/120*100,0)}% (1)"], "A", f"{g(sec_area/120*100,0)}%"),
   ])

# ---------- Q29 grain silo composite (Geometry, HARD)
vc = pi*4*6; vh = 2/3*pi*8; vt = vc+vh; mass = vt*0.75
csa = 2*pi*2*6 + 2*pi*4
PP(SUB, "A-SET", "Geometry and trigonometry", "HARD",
   context="A grain silo is made of a cylinder with radius 2 m and height 6 m, topped by a solid hemisphere of the same radius 2 m. The silo is completely full of grain whose density is 0.75 tonnes per m³.",
   parts=[
     part("Calculate", "Calculate the volume of the hemispherical top. Give your answer to 2 decimal places.", 2, ["⅔ × π × 2³ (1)", f"{g(vh,2)} m³ (1)"], "A", f"{g(vh,2)} m³"),
     part("Calculate", "Calculate the total volume of the silo, to 2 decimal places.", 2, [f"Cylinder π × 2² × 6 = {g(vc,2)} m³ (1)", f"Total {g(vt,2)} m³ (1)"], "A", f"{g(vt,2)} m³"),
     part("Hence", "Hence calculate the mass of grain in the silo in tonnes, to 1 decimal place.", 2, [f"{g(vt,2)} × 0.75 (1)", f"{g(mass,1)} tonnes (1)"], "A", f"{g(mass,1)} tonnes"),
     part("Calculate", "The curved surface of the cylinder and the hemisphere (not the base) is painted. Calculate the area painted, to 1 decimal place.", 3, [f"Cylinder 2π × 2 × 6 = {g(2*pi*12,2)} m² (1)", f"Hemisphere 2π × 2² = {g(2*pi*4,2)} m² (1)", f"Total {g(csa,1)} m² (1)"], "A", f"{g(csa,1)} m²"),
   ])

from fractions import Fraction as Fr
import statistics as st
# ---------- Q30 fairground spinners (Statistics and probability, EASY)
sums = [[a+b for b in (1,2,3)] for a in (1,2,3,4)]
win = sum(1 for row in sums for s in row if s >= 6)
even = sum(1 for row in sums for s in row if s % 2 == 0)
PP(SUB, "A-SET", "Statistics and probability", "EASY",
   context="At a fairground stall, a player spins two fair spinners. Spinner X has the numbers 1, 2, 3, 4 and spinner Y has the numbers 1, 2, 3. The player's score is the sum of the two numbers. Sample space table of sums (rows are spinner X, columns are spinner Y): X\Y | 1 | 2 | 3 ; 1 | 2 | 3 | 4 ; 2 | 3 | __ | 5 ; 3 | 4 | 5 | __ ; 4 | __ | 6 | 7.",
   parts=[
     part("Write down", "Write down the three missing values in the table.", 2, ["X=2, Y=2 gives 4 (1)", "X=3, Y=3 gives 6 and X=4, Y=1 gives 5 (1)"], "A", "4, 6, 5"),
     part("Calculate", "Write the probability that the score is at least 6.", 1, [f"{win}/12 = 1/4 (1)"], "A", "1/4"),
     part("Calculate", "Calculate the probability that the score is an even number.", 2, [f"Counts the even sums: {even} of 12 (1)", f"{even}/12 = 1/2 (1)"], "A", f"{even}/12"),
     part("Calculate", "The stall charges $2 to play and pays $6 when the score is at least 6. Calculate the expected payout per game and state whether the game favours the player or the stall.", 3,
          ["Expected payout 6 × 1/4 (1)", "$1.50 (1)", "Less than the $2 stake so it favours the stall (1)"], "C", "$1.50, favours the stall"),
   ])

# ---------- Q31 cafe lucky dip tree diagram (Statistics and probability, MEDIUM)
pRR = Fr(5,8)*Fr(4,7); pDiff = 2*Fr(5,8)*Fr(3,7)
PP(SUB, "A-SET", "Statistics and probability", "MEDIUM",
   context="A cafe runs a lucky dip. A bag holds 5 red tokens and 3 blue tokens. A customer takes two tokens one after the other without replacing the first. Tree diagram: first token red 5/8, blue 3/8. After a red first token: red __ , blue 3/7. After a blue first token: red __ , blue __.",
   parts=[
     part("Write down", "Write down the three missing probabilities on the tree diagram.", 2, ["4/7 (1)", "5/7 and 2/7 (1)"], "A", "4/7, 5/7, 2/7"),
     part("Calculate", "Calculate the probability that both tokens are red.", 2, ["5/8 × 4/7 (1)", f"{pRR} (1) accept 20/56"], "A", str(pRR)),
     part("Calculate", "Calculate the probability that the two tokens are different colours.", 2, ["5/8 × 3/7 + 3/8 × 5/7 (1)", f"{pDiff} (1) accept 30/56"], "A", str(pDiff)),
     part("Hence", "Hence calculate the probability that at least one token is blue.", 2, ["1 − P(both red) (1)", f"1 − {pRR} = {1-pRR} (1)"], "A", str(1-pRR)),
   ])

# ---------- Q32 Venn diagram clubs (Statistics and probability, HARD)
chess, robo, both, none_ = 22, 18, 7, 5
total = chess+robo-both+none_
PP(SUB, "A-SET", "Statistics and probability", "HARD",
   context="A school surveys its Year 10 students about lunchtime clubs. Of the students, 22 attend the chess club, 18 attend the robotics club, 7 attend both clubs and 5 attend neither. Venn diagram: a rectangle with two overlapping circles C (chess) and R (robotics); the overlap holds 7 students.",
   parts=[
     part("Write down", "Write down the number of students in C only, in R only, and the total number of students surveyed.", 3, [f"C only {chess-both} (1)", f"R only {robo-both} (1)", f"Total {total} (1)"], "A", f"{chess-both}, {robo-both}, {total}"),
     part("Calculate", "A student is chosen at random. Calculate the probability that the student attends chess only.", 1, [f"{chess-both}/{total} (1)"], "A", f"{chess-both}/{total}"),
     part("Calculate", "A chess club student is chosen at random. Calculate the probability that this student also attends robotics.", 2, ["Chess club total 22 (1)", "7/22 (1)"], "A", "7/22"),
     part(["Select", "Justify"], "Select the correct statement. A: P(chess or robotics) = 33/38   B: P(chess or robotics) = 40/38   C: P(chess or robotics) = 29/38. Justify your choice.", 2,
          ["A selected (1)", "22 + 18 − 7 = 33 students attend at least one club, out of 38 (1)"], "C", "A"),
   ])

# ---------- Q33 farmers market mean/median (Statistics and probability, EASY)
sales = [42,55,38,47,60,41,52,45,120]
srt = sorted(sales)
PP(SUB, "A-SET", "Statistics and probability", "EASY",
   context="A farmers' market stallholder records her takings in dollars over 9 days: 42, 55, 38, 47, 60, 41, 52, 45 and 120. The 120 was the day of a local festival.",
   parts=[
     part("Calculate", "Calculate the mean daily takings, to 2 decimal places.", 2, [f"Sum {sum(sales)} (1)", f"{sum(sales)}/9 = {g(st.mean(sales),2)} (1)"], "A", f"${g(st.mean(sales),2)}"),
     part("Find", "Find the median daily takings.", 2, [f"Ordered: {', '.join(map(str,srt))} (1)", f"Median ${st.median(sales)} (1)"], "A", f"${st.median(sales)}"),
     part("Calculate", "Calculate the range of the takings.", 1, [f"120 − 38 = {120-38} (1)"], "A", str(120-38)),
     part(["Select", "Justify"], "Select the average that best represents a typical day. A: the mean   B: the median. Justify your choice.", 2,
          ["B selected (1)", "The festival day 120 is an extreme value that pulls the mean up, the median is not affected (1)"], "C", "Median"),
     part("Calculate", "On day 10 she wants the mean of all 10 days to be exactly $52. Calculate the takings she needs on day 10.", 2, ["10 × 52 = 520 (1)", f"520 − {sum(sales)} = {520-sum(sales)} dollars (1)"], "A", f"${520-sum(sales)}"),
   ])

# ---------- Q34 airport queue cumulative frequency (Statistics and probability, HARD)
cls = [(0,5,6),(5,10,14),(10,15,26),(15,20,22),(20,25,8),(25,30,4)]
cf = []; run = 0
for a,b,f in cls:
    run += f; cf.append(run)
N = run
mid_mean = sum((a+b)/2*f for a,b,f in cls)/N
med = 10+(40-cf[1])/26*5
PP(SUB, "A-SET", "Statistics and probability", "HARD",
   context="An airport records the time t minutes that 80 passengers wait at security. Table: time | 0<t≤5 | 5<t≤10 | 10<t≤15 | 15<t≤20 | 20<t≤25 | 25<t≤30 and frequency | 6 | 14 | 26 | 22 | 8 | 4.",
   parts=[
     part("Write down", "Write down the cumulative frequencies for the six classes.", 2, [f"{cf[0]}, {cf[1]}, {cf[2]} (1)", f"{cf[3]}, {cf[4]}, {cf[5]} (1)"], "A", ", ".join(map(str,cf))),
     part("Estimate", "Estimate the median waiting time from a cumulative frequency graph, giving the cumulative frequency you use.", 2, ["Uses the 40th value (1)", f"About {g(med,1)} minutes (1) accept 13 to 14.5"], "A", f"About {g(med,1)} min"),
     part("Calculate", "Calculate the number of passengers who waited more than 20 minutes.", 1, [f"80 − {cf[3]} = {N-cf[3]} (1)"], "A", str(N-cf[3])),
     part("Estimate", "Estimate the mean waiting time using mid-interval values. Give your answer to 1 decimal place.", 3, ["Midpoints 2.5, 7.5, 12.5, 17.5, 22.5, 27.5 (1)", f"Σfx = {g(mid_mean*N,0)} (1)", f"{g(mid_mean*N,0)} ÷ 80 = {g(mid_mean,1)} minutes (1)"], "A", f"{g(mid_mean,1)} min"),
     part("Comment", "The airport aims for at least 90% of passengers to wait no more than 25 minutes. Comment on whether the data show the aim is met.", 2, [f"{cf[4]} of 80 = {g(cf[4]/80*100,0)}% waited up to 25 minutes (1)", "95% is at least 90% so the aim is met (1)"], "C", "Aim met, 95%"),
   ])

# ---------- Q35 beach kiosk scatter (Statistics and probability, HARD)
T = [18,20,22,24,26,28,30,32]; Sv = [35,44,52,61,70,74,88,95]
n = len(T); mx = sum(T)/n; my = sum(Sv)/n
b = sum((x-mx)*(y-my) for x,y in zip(T,Sv))/sum((x-mx)**2 for x in T)
a0 = my-b*mx

line = lambda x: 4.26*x-41.5
PP(SUB, "A-SET", "Statistics and probability", "HARD",
   context="A beach kiosk records the daily maximum temperature (°C) and the number of ice creams sold over 8 days. Table: temperature | 18 | 20 | 22 | 24 | 26 | 28 | 30 | 32 and ice creams sold | 35 | 44 | 52 | 61 | 70 | 74 | 88 | 95. A line of best fit for the data is y = 4.26x − 41.5, where x is the temperature and y the number sold.",
   parts=[
     part("Describe", "Describe the correlation between temperature and ice creams sold.", 1, ["Strong positive correlation (1)"], "A", "Strong positive"),
     part("Calculate", "Calculate the mean temperature and the mean number of ice creams sold. These give the mean point.", 2, [f"Mean temperature {mx:g} (1)", f"Mean sales {my:g} (1)"], "A", f"({mx:g}, {my:g})"),
     part("Calculate", "Use the line of best fit to estimate the ice creams sold when the temperature is 27°C. Give your answer to the nearest whole number.", 2, ["4.26 × 27 − 41.5 (1)", f"{round(line(27))} ice creams (1)"], "A", str(round(line(27)))),
     part("Explain", "Explain what the gradient 4.26 means in this situation.", 2, ["For each 1°C rise in temperature (1)", "about 4 more ice creams are sold (1)"], "C", "About 4.26 more ice creams per degree"),
     part("Comment", f"The owner uses the line to predict sales on a 10°C day and gets {g(line(10),1)}. Comment on whether this prediction is reliable.", 2, ["10°C is outside the data range 18 to 32°C (1)", "Extrapolation is unreliable, the relationship may not stay linear (1)"], "C", "Not reliable, extrapolation"),
   ])

# ---------- Q36 battery factory relative frequency (Statistics and probability, HARD)
rf = 18/500
PP(SUB, "A-SET", "Statistics and probability", "HARD",
   context="A factory tests a random sample of 500 phone batteries and finds that 18 are faulty. The factory then produces 12 000 batteries in a month. The quality manager claims that fewer than 5% of all its batteries are faulty. Assume batteries are faulty independently of each other.",
   parts=[
     part("Calculate", "Calculate the relative frequency of faulty batteries in the sample.", 1, [f"18/500 = {rf} (1)"], "A", str(rf)),
     part("Estimate", "Estimate the number of faulty batteries expected in the 12 000 produced.", 2, ["0.036 × 12 000 (1)", f"{round(rf*12000)} (1)"], "A", str(round(rf*12000))),
     part("Calculate", "Two batteries are chosen at random. Calculate the probability that both are faulty. Give your answer to 2 significant figures.", 2, ["0.036² (1)", f"{rf**2:.2g} (1) accept {rf**2:.6f}"], "A", f"{rf**2:.2g}"),
     part("Calculate", "Calculate the probability that neither of the two batteries is faulty, to 3 significant figures.", 2, ["0.964² (1)", f"{(1-rf)**2:.3g} (1)"], "A", f"{(1-rf)**2:.3g}"),
     part("Comment", "Comment on whether the sample supports the manager's claim.", 2, ["3.6% is below 5%, so the sample is consistent with the claim (1)", "A sample of 500 is only an estimate, so a larger sample would give more confidence (1)"], "C", "Supports the claim but only an estimate"),
   ])

write("pp-standard-mathematics-a.json")
