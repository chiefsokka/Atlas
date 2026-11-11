import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write
from fractions import Fraction as F
sin = lambda d: math.sin(math.radians(d)); cos = lambda d: math.cos(math.radians(d)); tan = lambda d: math.tan(math.radians(d))
pi = math.pi
def sf(x, n):
    return f"{float(f'{x:.{n}g}'):g}"
AL, GT = "Algebra", "Geometry and trigonometry"
NUM, SP, FG, SS = "Number", "Statistics and probability", "Functions and graphs", "Sequences and series"

# 1 cafe expressions EASY
PP("Extended Mathematics", "A-SET", AL, "EASY", sub="Equivalent expressions and inequalities",
 context="A café owner models the weekly profit, in hundreds of dollars, with the expression 3(2x − 5) − 4(x − 2), where x is the price of a coffee in dollars. The owner's weekly cost is modelled by x² − 49.",
 parts=[
  part("Select", "Select the expression equivalent to 3(2x − 5) − 4(x − 2).  A: 2x − 7   B: 2x − 23   C: 10x − 7   D: 2x + 7.  Justify your choice.", 2,
       ["Selects A (1)", "Justification: 6x − 15 − 4x + 8 = 2x − 7 (1)"], "A", "A (2x − 7)"),
  part("Solve", "The café makes a good profit when 2x − 7 > 9. Solve this inequality.", 2,
       ["2x > 16 (1)", "x > 8 (1)"], "A", "x > 8"),
  part("Select", "Select the number line that shows the solution to part (b).  A: open circle at 8, arrow pointing right   B: closed circle at 8, arrow pointing right   C: open circle at 8, arrow pointing left   D: closed circle at 8, arrow pointing left.  Justify your choice.", 2,
       ["Selects A (1)", "Open circle because 8 is not included (strict inequality) and arrow right because x is greater than 8 (1)"], "C", "A"),
  part(["Factorise", "Hence"], f"Factorise x² − 49. Hence evaluate 53² − 49 without a calculator.", 3,
       ["(x − 7)(x + 7) (1)", "(53 − 7)(53 + 7) = 46 × 60 (1)", "2760 (1)"], "A", "(x − 7)(x + 7); 2760"),
 ])

# 2 drone battery MEDIUM
PP("Extended Mathematics", "A-SET", AL, "MEDIUM", sub="Inequalities",
 context="A delivery drone's battery level B (%) after t minutes of flight is modelled by B = 100 − 8t. For safety the battery level must stay at least 20%. The drone may only return to base once the level has fallen below 60%.",
 parts=[
  part("Select", "Select the inequality that shows the safety condition.  A: 100 − 8t < 20   B: 100 − 8t ≤ 20   C: 100 − 8t ≥ 20   D: 100 − 8t > 20.  Justify your choice.", 2,
       ["Selects C (1)", "'At least 20' means greater than or equal to 20 (1)"], "A", "C"),
  part("Solve", "Solve 100 − 8t ≥ 20.", 2, ["80 ≥ 8t (1)", "t ≤ 10 (1)"], "A", "t ≤ 10"),
  part("Solve", "Solve 100 − 8t < 60.", 2, ["40 < 8t (1)", "t > 5 (1)"], "A", "t > 5"),
  part("State", "Hence write down all the whole-number values of t for which the drone is allowed to return to base.", 1,
       ["6, 7, 8, 9, 10"], "C", "6, 7, 8, 9, 10"),
  part("Rearrange", "Rearrange B = 100 − 8t to make t the subject.", 2,
       ["8t = 100 − B (1)", "t = (100 − B)/8 (1)"], "A", "t = (100 − B)/8"),
 ])

# 3 app growth HARD
PP("Extended Mathematics", "A-SET", AL, "HARD", sub="Algebraic fractions",
 context="A fitness app's weekly growth ratio is modelled by R = (x² − 4x − 12)/(x² − 36), where x is the number of weeks after launch and x ≠ 6 and x ≠ −6.",
 parts=[
  part("Select", "Select the expression equivalent to R.  A: (x + 2)/(x + 6)   B: (x − 2)/(x − 6)   C: (x + 2)/(x − 6)   D: (x − 12)/(x − 36).  Justify your choice by factorising.", 3,
       ["Selects A (1)", "Numerator (x − 6)(x + 2) (1)", "Denominator (x − 6)(x + 6), cancel (x − 6) (1)"], "A", "A"),
  part("Explain", "Explain why R is not defined when x = 6 or x = −6.", 2,
       ["x² − 36 = 0 at x = ±6 (1)", "Division by zero is undefined (1)"], "C", "denominator is zero"),
  part(["Hence", "Solve"], "Hence solve R = 3/4.", 3,
       ["(x + 2)/(x + 6) = 3/4 so 4(x + 2) = 3(x + 6) (1)", "4x + 8 = 3x + 18 (1)", "x = 10 (1)"], "A", "x = 10"),
  part("Show that", "Show that R = 1 − 4/(x + 6).", 2,
       ["(x + 6 − 4)/(x + 6) or (x+2)/(x+6) = ((x+6) − 4)/(x+6) (1)", "Splits into 1 − 4/(x + 6) (1)"], "C", "shown"),
 ])

# 4 video app EASY indices
PP("Extended Mathematics", "A-SET", NUM, "EASY", sub="Laws of indices",
 context="A video-sharing app records the number of views V of a new clip using V = 400 × 2^t, where t is the number of hours since the clip was posted.",
 parts=[
  part("Calculate", "Calculate the number of views after 6 hours.", 2, ["400 × 2⁶ (1)", "25 600 (1)"], "A", "25 600"),
  part("Select", "Select the expression equal to 2^(t+3).  A: 8 × 2^t   B: 2^t + 8   C: 6^t   D: 2^(3t).  Justify your choice.", 2,
       ["Selects A (1)", "2^(t+3) = 2^t × 2³ = 8 × 2^t (1)"], "A", "A"),
  part("Show that", "Show that the clip has 51 200 views after exactly 7 hours.", 3,
       ["400 × 2⁷ (1)", "400 × 128 (1)", "= 51 200 (1)"], "A", "400 × 128 = 51 200"),
  part("Show that", "Show that V(t + 2) ÷ V(t) is a constant and state its value.", 2,
       ["400 × 2^(t+2) ÷ (400 × 2^t) = 2² (1)", "= 4 (1)"], "C", "4"),
 ])

# 5 sound HARD? MEDIUM logs
I_ = 3.2e-5; L5 = 10 * math.log10(I_ / 1e-12)
PP("Extended Mathematics", "A-SET", NUM, "MEDIUM", sub="Logarithms",
 context="Sound engineers at a concert venue measure the sound level L (decibels) from the sound intensity I (W/m²) using L = 10 log₁₀(I / 10⁻¹²).",
 parts=[
  part("Evaluate", "Write log₂ 64 − log₂ 4 as a single number.", 2, ["log₂64 = 6 and log₂4 = 2 (1)", "4 (1)"], "A", "4"),
  part("Select", "Select the expression equal to 2 log x + log y.  A: log(x²y)   B: log(2xy)   C: log(x² + y)   D: 2 log(xy).  Justify your choice.", 2,
       ["Selects A (1)", "2 log x = log x² and log a + log b = log ab (1)"], "A", "A"),
  part("Calculate", "The intensity near the speakers is 3.2 × 10⁻⁵ W/m². Calculate L, correct to 3 significant figures.", 3,
       ["L = 10 log₁₀(3.2 × 10⁻⁵ / 10⁻¹²) (1)", "10 log₁₀(3.2 × 10⁷) (1)", f"{sf(L5,3)} dB (1)"], "A", f"{sf(L5,3)} dB"),
  part("Determine", "At the loudest moment L = 100 dB. Find the sound intensity I.", 2,
       ["log₁₀(I / 10⁻¹²) = 10 so I / 10⁻¹² = 10¹⁰ (1)", "I = 10⁻² W/m² (accept 0.01) (1)"], "A", "10⁻² W/m²"),
 ])

# 6 savings HARD
t6 = math.log(1.5) / math.log(1.04); v18 = 2000 * 1.04 ** 18; r6 = (1.4 ** (1 / 8) - 1) * 100
PP("Extended Mathematics", "A-SET", NUM, "HARD", sub="Exponential equations and logarithms",
 context="Bella invests $2000 in a savings account that pays 4% compound interest per year. After t years the value is A = 2000 × 1.04^t dollars.",
 parts=[
  part("Show that", "Show that the value reaches $3000 when 1.04^t = 1.5.", 1, ["2000 × 1.04^t = 3000 so 1.04^t = 1.5 (1)"], "A", "shown"),
  part(["Hence", "Solve"], "Hence solve for t, giving your answer to 3 significant figures.", 3,
       ["Takes logs: t log 1.04 = log 1.5 (1)", "t = log 1.5 / log 1.04 (1)", f"t = {sf(t6,3)} years (1)"], "A", f"t = {sf(t6,3)}"),
  part("Select", f"Bella says: 'My money will have more than doubled after 18 years.' Select the correct statement.  A: Bella is correct; after 18 years the value is more than $4000.   B: Bella is incorrect; after 18 years the value is less than $4000.   C: Bella is incorrect; it takes 25 years to double.  Justify your choice with a calculation.", 2,
       ["Selects A (1)", f"2000 × 1.04¹⁸ = ${v18:.2f} > $4000 (1)"], "A", "A"),
  part("Calculate", "A second account pays r% compound interest per year, so that 2000(1 + r/100)⁸ = 2800. Find r correct to 3 significant figures.", 3,
       ["(1 + r/100)⁸ = 1.4 (1)", "1 + r/100 = 1.4^(1/8) (1)", f"r = {r6:.2f} (accept 4.30) (1)"], "A", f"r = {r6:.2f}"),
 ])

# 7 floor tile EASY surds
PP("Extended Mathematics", "A-SET", NUM, "EASY", sub="Surds",
 context="A designer cuts a square floor tile that has an area of 72 cm². She needs exact lengths for her cutting plan.",
 parts=[
  part("Show that", "Show that the side length of the tile is 6√2 cm.", 2, ["Side = √72 (1)", "√(36 × 2) = 6√2 (1)"], "A", "6√2"),
  part("Calculate", f"Find the perimeter of the tile in exact form, then correct to 1 decimal place.", 2,
       ["24√2 (1)", f"{24*math.sqrt(2):.1f} cm (1)"], "A", f"24√2 = {24*math.sqrt(2):.1f} cm"),
  part("Select", "Select the expression equal to √18 + √8.  A: √26   B: 5√2   C: 6√2   D: 2√13.  Justify your choice.", 2,
       ["Selects B (1)", "3√2 + 2√2 = 5√2 (1)"], "A", "B"),
  part("Show that", "Show that the diagonal of the tile is exactly 12 cm.", 2,
       ["d² = (6√2)² + (6√2)² = 72 + 72 (1)", "d = √144 = 12 cm (1)"], "C", "12 cm"),
 ])

# 8 sail HARD surds
tn = (11 + 6 * math.sqrt(2)) / 7; ang = math.degrees(math.atan(tn))
PP("Extended Mathematics", "A-SET", NUM, "HARD", sub="Surds",
 context="A triangular sail on a racing dinghy is right-angled. Its two shorter sides measure (3 + √2) m and (3 − √2) m. Angle θ is opposite the longer of these two sides.",
 parts=[
  part("Show that", "Show that the longest side of the sail is √22 m.", 2,
       ["(3+√2)² + (3−√2)² = 11 + 6√2 + 11 − 6√2 (1)", "= 22 so hypotenuse = √22 (1)"], "A", "√22"),
  part("Find", "Find the exact area of the sail.", 2,
       ["½ × (3+√2)(3−√2) (1)", "½ × 7 = 7/2 m² (1)"], "A", "7/2 m²"),
  part("Show that", "Show that tan θ = (11 + 6√2)/7.", 3,
       ["tan θ = (3+√2)/(3−√2) (1)", "Multiplies by (3+√2)/(3+√2) (1)", "(9 + 6√2 + 2)/(9 − 2) = (11 + 6√2)/7 (1)"], "A", "shown"),
  part(["Hence", "Calculate"], "Hence calculate θ to the nearest degree.", 2,
       [f"tan θ = {tn:.3f} (1)", f"θ = {round(ang)}° (1)"], "A", f"{round(ang)}°"),
 ])

# 9 clubs Venn EASY
PP("Extended Mathematics", "A-SET", SP, "EASY", sub="Venn diagrams and conditional probability",
 context="In a survey of 40 students, 18 belong to the chess club (C), 15 belong to the robotics club (R) and 6 belong to both clubs. Diagram: a Venn diagram with two overlapping circles C and R inside a rectangle of 40 students.",
 parts=[
  part("Complete", "Find the number of students in (i) chess only, (ii) robotics only, (iii) neither club.", 3,
       ["Chess only 12 (1)", "Robotics only 9 (1)", "Neither 40 − (12 + 6 + 9) = 13 (1)"], "A", "12, 9, 13"),
  part("Find", "A student is chosen at random. Find P(R).", 1, ["15/40 = 3/8"], "A", "3/8"),
  part("Find", "Find P(C | R), the probability the student is in the chess club given that they are in the robotics club.", 2,
       ["6/15 (1)", "= 2/5 (1)"], "A", "2/5"),
  part("Select", "Select the correct statement about C and R.  A: they are mutually exclusive   B: they are independent   C: they are neither mutually exclusive nor independent.  Justify your choice.", 2,
       ["Selects C (1)", "6 students are in both so not mutually exclusive; P(C)×P(R) = 0.45 × 0.375 = 0.169 ≠ P(C∩R) = 0.15 so not independent (1)"], "C", "C"),
 ])

# 10 penalties MEDIUM tree
PP("Extended Mathematics", "A-SET", SP, "MEDIUM", sub="Probability without replacement",
 context="A football coach picks two players at random, one after the other and without replacement, to take penalties. The squad has 5 forwards and 3 defenders.",
 parts=[
  part("State", "State the probability that the second player is a forward, given that the first player was a forward.", 1, ["4/7"], "A", "4/7"),
  part("Calculate", "Find the probability that both players are forwards.", 2, ["5/8 × 4/7 (1)", "= 5/14 (accept 20/56) (1)"], "A", "5/14"),
  part("Calculate", "Find the probability that one player is a forward and the other is a defender.", 3,
       ["P(F then D) = 5/8 × 3/7 = 15/56 (1)", "P(D then F) = 3/8 × 5/7 = 15/56 (1)", "Sum = 15/28 (1)"], "A", "15/28"),
  part("Select", "Select the correct expression for P(at least one defender).  A: 1 − 5/14   B: 1 − 15/28   C: 3/8 + 2/7.  Justify your choice.", 2,
       ["Selects A (1)", "Complement of 'both forwards'; value 9/14 (1)"], "C", "A (= 9/14)"),
 ])

# 11 app users two-way HARD
PP("Extended Mathematics", "A-SET", SP, "HARD", sub="Conditional probability and two-way tables",
 context="A games company surveyed 120 app users. The table shows their phone type and plan; some values are missing (shown as ?).\nPhone | Free plan | Premium plan | Total\nAndroid | 38 | ? | 60\niOS | ? | 30 | ?\nTotal | 68 | 52 | 120",
 parts=[
  part("Complete", "Find the three missing values in the table.", 3, ["Android premium 22 (1)", "iOS free 30 (1)", "iOS total 60 (1)"], "A", "22, 30, 60"),
  part("Find", "One user is chosen at random. Find the probability they have the premium plan.", 1, ["52/120 = 13/30"], "A", "13/30"),
  part("Find", "A premium user is chosen at random. Find the probability they use iOS.", 2, ["30/52 (1)", "= 15/26 (1)"], "A", "15/26"),
  part("Calculate", "Two premium users are chosen at random without replacement. Find the probability that both use iOS, correct to 3 significant figures.", 3,
       ["30/52 × 29/51 (1)", "= 145/442 (1)", f"= {sf(30/52*29/51,3)} (1)"], "A", f"145/442 = {sf(30/52*29/51,3)}"),
  part("Select", "Sam says that a free-plan user is more likely to use Android than iOS. Select the correct response.  A: Sam is correct   B: Sam is incorrect   C: There is not enough information.  Justify with calculation.", 2,
       ["Selects A (1)", "P(Android | free) = 38/68 = 0.559 > 0.5 (30/68 for iOS) (1)"], "C", "A"),
 ])

# 12 farm tank EASY
vt = pi * 1.2 ** 2 * 2.5; at = pi * 1.2 ** 2 + 2 * pi * 1.2 * 2.5
PP("Extended Mathematics", "A-SET", GT, "EASY", sub="Volume of solids",
 context="A farm has a cylindrical water tank with internal radius 1.2 m and height 2.5 m. The tank has a closed base and an open top.",
 parts=[
  part("Show that", "Show that the volume of the tank is 11.3 m³, correct to 3 significant figures.", 2,
       ["V = π × 1.2² × 2.5 (1)", f"{vt:.4f} = 11.3 m³ (1)"], "A", "11.3 m³"),
  part("Hence", "Hence find the capacity of the tank in litres, to the nearest 10 litres (1 m³ = 1000 litres). Use the unrounded volume.", 1,
       [f"{round(vt*1000, -1):.0f} litres"], "A", f"{round(vt*1000,-1):.0f} L"),
  part("Calculate", "The outside of the base and curved surface is to be painted. Find the area to be painted, to 3 significant figures.", 2,
       ["π × 1.2² + 2π × 1.2 × 2.5 (1)", f"{sf(at,3)} m² (1)"], "A", f"{sf(at,3)} m²"),
  part("Select", "The radius is doubled and the height stays the same. By what factor does the volume increase?  A: 2   B: 4   C: 8   D: 16.  Justify your choice.", 2,
       ["Selects B (1)", "V ∝ r² so (2r)² = 4r² (1)"], "C", "B"),
 ])

# 13 ice cream MEDIUM
sl = math.sqrt(109); csa = pi * 3 * sl + 18 * pi; vol = 48 * pi
PP("Extended Mathematics", "A-SET", GT, "MEDIUM", sub="Volume and surface area of composite solids",
 context="An ice-cream is made from a cone with radius 3 cm and vertical height 10 cm, topped with a solid hemisphere of radius 3 cm that sits on the cone's circular top.",
 parts=[
  part("Show that", "Show that the slant height of the cone is 10.4 cm, correct to 3 significant figures.", 2,
       ["√(3² + 10²) = √109 (1)", f"{sl:.2f} ≈ 10.4 cm (1)"], "A", "10.4 cm"),
  part("Show that", "Show that the total volume of the ice-cream is 48π cm³.", 3,
       ["Cone ⅓π(3²)(10) = 30π (1)", "Hemisphere ⅔π(3³) = 18π (1)", "Sum 48π (1)"], "A", "48π cm³"),
  part("Calculate", "A wrapper covers the curved surface of the cone and the curved surface of the hemisphere. Calculate its area to 4 significant figures.", 3,
       [f"Cone curved π × 3 × √109 = {pi*3*sl:.2f} (1)", f"Hemisphere curved 2π × 3² = {18*pi:.2f} (1)", f"Total {sf(csa,4)} cm² (1)"], "A", f"{sf(csa,4)} cm²"),
  part(["Hence", "Calculate"], f"A 5-litre tub of ice-cream (1 litre = 1000 cm³) is used to fill cones. Hence find the greatest whole number of ice-creams this volume can make.", 2,
       [f"5000 ÷ {vol:.1f} = {5000/vol:.2f} (1)", f"{int(5000//vol)} ice-creams (1)"], "D", f"{int(5000//vol)}"),
 ])

# 14 bottles HARD similar solids
PP("Extended Mathematics", "A-SET", GT, "HARD", sub="Similarity and scale",
 context="A shop sells similar cylindrical drink bottles. The small bottle is 12 cm tall and holds 300 mL. The large bottle is 18 cm tall. The label on the large bottle has an area of 252 cm². A third bottle is similar to the small one and holds 2400 mL.",
 parts=[
  part("Write", "Write the ratio of heights small : large in its simplest form.", 1, ["12 : 18 = 2 : 3"], "A", "2 : 3"),
  part("Calculate", "Calculate the capacity of the large bottle.", 2, ["Volume scale factor (3/2)³ = 27/8 (1)", "300 × 27/8 = 1012.5 mL (1)"], "A", "1012.5 mL"),
  part("Calculate", "Find the area of the label on the small bottle.", 2, ["Area scale factor (3/2)² = 9/4 (1)", "252 × 4/9 = 112 cm² (1)"], "A", "112 cm²"),
  part("Calculate", "Find the height of the third bottle.", 3, ["Volume ratio 2400/300 = 8 (1)", "Length scale factor ∛8 = 2 (1)", "12 × 2 = 24 cm (1)"], "A", "24 cm"),
 ])

# 15 ladder EASY
h15 = 4.5 * sin(70); b15 = 4.5 * cos(70); a15 = math.degrees(math.acos(1.2 / 4.5))
PP("Extended Mathematics", "A-SET", GT, "EASY", sub="Right-angled trigonometry",
 context="A painter leans a 4.5 m ladder against a vertical wall. The ladder makes an angle of 70° with the level ground. A safety guide says the angle between the ladder and the ground should be between 73° and 78°.",
 parts=[
  part("Calculate", "Calculate how high up the wall the ladder reaches, to 3 significant figures.", 2, ["4.5 × sin 70° (1)", f"{sf(h15,3)} m (1)"], "A", f"{sf(h15,3)} m"),
  part("Calculate", "Calculate the distance from the foot of the ladder to the wall, to 3 significant figures.", 2, ["4.5 × cos 70° (1)", f"{sf(b15,3)} m (1)"], "A", f"{sf(b15,3)} m"),
  part("Calculate", "The painter moves the foot of the ladder to 1.2 m from the wall. Calculate the new angle with the ground, to 1 decimal place.", 2,
       ["cos θ = 1.2 / 4.5 (1)", f"θ = {a15:.1f}° (1)"], "A", f"{a15:.1f}°"),
  part("Select", "Select the correct statement.  A: both positions follow the guide   B: only the second position follows the guide   C: only the first position follows the guide   D: neither follows the guide.  Justify your choice.", 2,
       ["Selects B (1)", f"70° is below 73° but {a15:.1f}° is between 73° and 78° (1)"], "C", "B"),
 ])

# 16 drone depression MEDIUM
dp = 35 / tan(28); dq = 35 / tan(15)
PP("Extended Mathematics", "A-SET", GT, "MEDIUM", sub="Angles of elevation and depression",
 context="A survey drone hovers 35 m directly above a point D on level ground. Person P stands due east of D. The angle of depression from the drone to P is 28°. Person Q stands further east on the same line, and the angle of depression from the drone to Q is 15°.",
 parts=[
  part("Explain", "Explain why the angle of elevation from P to the drone is also 28°.", 2,
       ["The horizontal line from the drone and the ground are parallel (1)", "Alternate angles are equal (1)"], "C", "alternate angles"),
  part("Calculate", "Calculate the horizontal distance DP, to 3 significant figures.", 2, ["tan 28° = 35 / DP (1)", f"DP = {sf(dp,3)} m (1)"], "A", f"{sf(dp,3)} m"),
  part("Calculate", "Calculate the horizontal distance DQ, to 3 significant figures.", 2, ["DQ = 35 / tan 15° (1)", f"{sf(dq,3)} m (1)"], "A", f"{sf(dq,3)} m"),
  part(["Hence", "Calculate"], "Hence find the distance PQ, to 3 significant figures.", 2, [f"{dq:.2f} − {dp:.2f} (1)", f"{sf(dq-dp,3)} m (accept 64.8 ± 0.1) (1)"], "A", f"{sf(dq-dp,3)} m"),
 ])

# 17 lookouts MEDIUM sine rule
AF = 1.2 * sin(71) / sin(55); area17 = 0.5 * 1.2 * AF * sin(54)
PP("Extended Mathematics", "A-SET", GT, "MEDIUM", sub="Sine and cosine rules",
 context="Two fire lookout towers, A and B, are 1.2 km apart on level ground. A fire is seen at F. The angle FAB is 54° and the angle ABF is 71°.",
 parts=[
  part("Show that", "Show that angle AFB = 55°.", 1, ["180 − 54 − 71 = 55°"], "A", "55°"),
  part("Select", "Select the best rule for finding AF.  A: sine rule   B: cosine rule   C: Pythagoras' theorem.  Justify your choice.", 2,
       ["Selects A (1)", "Two angles and one side opposite a known angle are known (1)"], "C", "A"),
  part("Calculate", "Calculate AF, to 3 significant figures.", 2, ["AF / sin 71° = 1.2 / sin 55° (1)", f"AF = {sf(AF,3)} km (1)"], "A", f"{sf(AF,3)} km"),
  part("Calculate", "Calculate the area of triangle ABF, to 3 significant figures.", 2, ["½ × 1.2 × AF × sin 54° (1)", f"{sf(area17,3)} km² (1)"], "A", f"{sf(area17,3)} km²"),
 ])

# 18 field HARD cosine
c18 = (85**2 + 110**2 - 130**2) / (2*85*110); A18 = math.degrees(math.acos(c18)); ar = 0.5*85*110*sin(A18); cost = ar*12
PP("Extended Mathematics", "A-SET", GT, "HARD", sub="Sine and cosine rules",
 context="A triangular community sports field has sides of 85 m, 110 m and 130 m. The council will resurface the whole field at a cost of $12 per square metre.",
 parts=[
  part("Select", "To find the largest angle, select the correct rule to use first.  A: sine rule   B: cosine rule   C: Pythagoras' theorem.  Justify your choice.", 2,
       ["Selects B (1)", "All three sides are known and no angle is known (1)"], "C", "B"),
  part("Show that", "Show that the largest angle is 82.5°, correct to 1 decimal place.", 3,
       ["cos θ = (85² + 110² − 130²) / (2 × 85 × 110) (1)", f"= {c18:.4f} (1)", f"θ = {A18:.1f}° (1)"], "A", "82.5°"),
  part(["Hence", "Calculate"], "Hence calculate the area of the field, to 3 significant figures.", 2,
       ["½ × 85 × 110 × sin 82.5° (1)", f"{sf(ar,3)} m² (1)"], "A", f"{sf(ar,3)} m²"),
  part("Calculate", "Find the cost of resurfacing, to the nearest $100.", 2,
       [f"{ar:.1f} × 12 = {cost:.0f} (1)", f"${round(cost,-2):,.0f} (1)"], "D", f"${round(cost,-2):,.0f}"),
 ])

# 19 flagpole EASY similar triangles
PP("Extended Mathematics", "A-SET", GT, "EASY", sub="Similar triangles",
 context="At noon a student 1.6 m tall casts a shadow of 2.4 m on level ground. At the same time a vertical flagpole casts a shadow of 12 m.",
 parts=[
  part("Explain", "Explain why the triangle formed by the student and the triangle formed by the flagpole are similar.", 1,
       ["Parallel sun rays give equal angles and both objects are vertical (right angles), so the triangles are equiangular"], "C", "equal angles"),
  part("Show that", "Show that the scale factor from the student's triangle to the flagpole's triangle is 5.", 1, ["12 ÷ 2.4 = 5"], "A", "5"),
  part("Calculate", "Calculate the height of the flagpole.", 2, ["1.6 × 5 (1)", "8 m (1)"], "A", "8 m"),
  part("Calculate", "Calculate the distance from the top of the flagpole to the tip of its shadow, to 3 significant figures.", 2,
       ["√(8² + 12²) = √208 (1)", "14.4 m (1)"], "A", "14.4 m"),
 ])

# 20 truss MEDIUM congruence
PP("Extended Mathematics", "A-SET", GT, "MEDIUM", sub="Congruent triangles",
 context="A bridge truss is an isosceles triangle ABC with AB = AC = 13 m and base BC = 10 m. A vertical support AD joins A to the midpoint D of BC.",
 parts=[
  part("Select", "Select the condition that proves triangles ABD and ACD are congruent.  A: SSS   B: SAS   C: ASA   D: RHS.  Justify your choice.", 2,
       ["Selects A (1)", "AB = AC, BD = DC and AD is common to both (1)"], "A", "A (SSS)"),
  part("Explain", "Hence explain why angle ADB = 90°.", 2,
       ["Congruent so angle ADB = angle ADC (1)", "They lie on a straight line and sum to 180°, so each is 90° (1)"], "C", "each is 90°"),
  part("Calculate", "Calculate the length of the support AD.", 2, ["AD² = 13² − 5² = 144 (1)", "AD = 12 m (1)"], "A", "12 m"),
  part("Calculate", "Calculate the area of triangle ABC.", 1, ["½ × 10 × 12 = 60 m²"], "A", "60 m²"),
 ])

# 21 football quadratic EASY
PP("Extended Mathematics", "A-SET", FG, "EASY", sub="Quadratic functions",
 context="A football is kicked from the ground. Its height h metres at a horizontal distance of x metres from the kick is modelled by h = 16 − (x − 4)².",
 parts=[
  part("State", "State the coordinates of the highest point of the ball's path.", 2, ["x = 4 (1)", "h = 16, i.e. (4, 16) (1)"], "A", "(4, 16)"),
  part("Show that", "Show that h = 8x − x².", 2, ["16 − (x² − 8x + 16) (1)", "= 8x − x² (1)"], "A", "shown"),
  part("Solve", "Solve h = 0 and hence state how far the ball travels before landing.", 2, ["x(8 − x) = 0, x = 0 or 8 (1)", "8 m (1)"], "A", "8 m"),
  part("Select", "Select the height of the ball when x = 6.  A: 12 m   B: 4 m   C: 16 m   D: 28 m.  Justify your choice.", 2,
       ["Selects A (1)", "16 − (6 − 4)² = 12 (1)"], "C", "A"),
 ])

# 22 bakery MEDIUM completing the square
PP("Extended Mathematics", "A-SET", FG, "MEDIUM", sub="Completing the square",
 context="A bakery models its daily cost, in hundreds of dollars, as C = 2x² − 12x + 25, where x is the number of hundreds of loaves baked.",
 parts=[
  part("Write", "Write C in the form a(x − p)² + q.", 3, ["2(x² − 6x) + 25 (1)", "2[(x − 3)² − 9] + 25 (1)", "2(x − 3)² + 7 (1)"], "A", "2(x − 3)² + 7"),
  part("State", "Hence state the minimum cost and the value of x at which it occurs.", 2, ["Minimum C = 7 (hundreds of dollars), i.e. $700 (1)", "at x = 3, i.e. 300 loaves (1)"], "A", "C = 7 at x = 3"),
  part("Solve", "Solve C = 25.", 2, ["2x² − 12x = 0 so 2x(x − 6) = 0 (1)", "x = 0 or x = 6 (1)"], "A", "x = 0 or 6"),
  part("Select", "The owner claims the cost could be as low as 5 (hundred dollars). Select the correct response.  A: the claim is possible   B: the claim is impossible   C: it depends on x being negative.  Justify.", 2,
       ["Selects B (1)", "The minimum value is 7 > 5 (1)"], "C", "B"),
 ])

# 23 bridge transformations HARD
PP("Extended Mathematics", "A-SET", FG, "HARD", sub="Transformations of graphs",
 context="Engineers model the main cable of a footbridge by g(x) = (x − 3)² + 2, which is obtained by transforming the basic curve f(x) = x². A second design uses h(x) = g(x + 1) − 5.",
 parts=[
  part("Describe", "Describe fully the single transformation that maps y = x² onto y = (x − 3)² + 2.", 2,
       ["Translation (1)", "by vector (3, 2) (3 right, 2 up) (1)"], "A", "translation (3, 2)"),
  part("Show that", "Show that g(x) = x² − 6x + 11.", 2, ["x² − 6x + 9 + 2 (1)", "= x² − 6x + 11 (1)"], "A", "shown"),
  part("Write", "Write h(x) in the form (x − p)² + q and state the coordinates of its vertex.", 3,
       ["g(x + 1) = (x − 2)² + 2 (1)", "h(x) = (x − 2)² − 3 (1)", "Vertex (2, −3) (1)"], "A", "h(x) = (x − 2)² − 3; (2, −3)"),
  part(["Hence", "Solve"], "Hence find the exact x-intercepts of h.", 2, ["(x − 2)² = 3 (1)", f"x = 2 ± √3 (≈ {2+math.sqrt(3):.2f}, {2-math.sqrt(3):.2f}) (1)"], "A", "x = 2 ± √3"),
 ])

# 24 stadium EASY arithmetic
PP("Extended Mathematics", "A-SET", SS, "EASY", sub="Arithmetic sequences",
 context="In a stadium, the first row of seats has 20 seats. Each following row has 3 more seats than the row before it.",
 parts=[
  part("State", "Write down the common difference of this sequence.", 1, ["3"], "A", "3"),
  part("Find", "Find a formula for the number of seats u_n in row n.", 2, ["u_n = 20 + 3(n − 1) (1)", "u_n = 3n + 17 (1)"], "A", "u_n = 3n + 17"),
  part("Find", "Which row has exactly 62 seats?", 2, ["3n + 17 = 62 (1)", "n = 15 (1)"], "A", "row 15"),
  part(["Show that", "Hence"], "Show that row 25 has 92 seats. Hence find the total number of seats in the first 25 rows.", 3,
       ["3(25) + 17 = 92 (1)", "S = 25/2 × (20 + 92) (1)", "= 1400 (1)"], "A", "1400"),
 ])

# 25 podcast MEDIUM geometric
w6 = 2500 * 1.12 ** 5; s6 = 2500 * (1.12 ** 6 - 1) / 0.12
PP("Extended Mathematics", "A-SET", SS, "MEDIUM", sub="Geometric sequences",
 context="A podcast has 2500 downloads in week 1. Each week the number of downloads is 12% higher than in the previous week.",
 parts=[
  part("Select", "Select the formula for the downloads u_n in week n.  A: 2500 × 1.12^n   B: 2500 × 1.12^(n − 1)   C: 2500 + 0.12(n − 1).  Justify your choice.", 2,
       ["Selects B (1)", "Geometric with first term 2500 and ratio 1.12, so the power is n − 1 (1)"], "A", "B"),
  part("Calculate", "Calculate the downloads in week 6, to the nearest whole number.", 2, ["2500 × 1.12⁵ (1)", f"{round(w6)} (1)"], "A", f"{round(w6)}"),
  part("Determine", "Find the first week in which downloads exceed 10 000.", 3,
       ["1.12^(n − 1) > 4 (1)", f"n − 1 > log 4 / log 1.12 = {math.log(4)/math.log(1.12):.2f} (1)", "n = 14 (1)"], "A", "week 14"),
  part("Calculate", "Calculate the total downloads in the first 6 weeks, to the nearest whole number.", 2,
       ["2500(1.12⁶ − 1)/0.12 (1)", f"{round(s6)} (1)"], "A", f"{round(s6)}"),
 ])

# 26 ride share HARD functions
PP("Extended Mathematics", "A-SET", FG, "HARD", sub="Function notation and composite functions",
 context="A ride-share app calculates a fare in dollars as f(x) = 1.8x + 3.5 for a trip of x kilometres. A promotion then takes 10% off the fare, described by g(y) = 0.9y.",
 parts=[
  part("Calculate", "Find f(8).", 1, ["1.8 × 8 + 3.5 = 17.9"], "A", "17.9"),
  part("Find", "Find gf(x) in the form ax + b.", 2, ["0.9(1.8x + 3.5) (1)", "1.62x + 3.15 (1)"], "A", "1.62x + 3.15"),
  part(["Find", "Explain"], "Find f⁻¹(x) and explain what it represents.", 3,
       ["x = 1.8y + 3.5 swap/rearrange (1)", "f⁻¹(x) = (x − 3.5)/1.8 (1)", "It gives the trip distance for a given undiscounted fare (1)"], "A", "f⁻¹(x) = (x − 3.5)/1.8"),
  part("Solve", "Rani paid $19.35 after the promotion. Find the length of her trip.", 2,
       ["1.62x + 3.15 = 19.35 (1)", "x = 10 km (1)"], "D", "10 km"),
 ])

# 27 hiking trail coordinate EASY
PP("Extended Mathematics", "A-SET", AL, "EASY", sub="Gradient and equation of a line",
 context="On a hiking map, a straight trail joins the lookout A(2, 3) to the mountain hut B(10, 7). One unit on the map represents 1 km.",
 parts=[
  part("Calculate", "Calculate the gradient of AB.", 2, ["(7 − 3)/(10 − 2) (1)", "1/2 (1)"], "A", "1/2"),
  part("Show that", "Show that the length of the trail is 4√5 km.", 2, ["√(8² + 4²) = √80 (1)", "= 4√5 (1)"], "A", "4√5"),
  part("Find", "Find the equation of the line AB in the form y = mx + c.", 2, ["y − 3 = ½(x − 2) (1)", "y = ½x + 2 (1)"], "A", "y = ½x + 2"),
  part("Select", "A second trail is perpendicular to AB. Select its gradient.  A: 2   B: −2   C: −1/2   D: 1/2.  Justify your choice.", 2,
       ["Selects B (1)", "Product of perpendicular gradients is −1: ½ × (−2) = −1 (1)"], "C", "B"),
 ])

# 28 robots HARD coordinate
PP("Extended Mathematics", "A-SET", AL, "HARD", sub="Gradient and equation of a line",
 context="Two warehouse robots move along straight paths on a grid where each unit is 1 m. Robot 1 follows y = 2x − 3. Robot 2 follows x + 2y = 14.",
 parts=[
  part("Rearrange", "Rewrite the path of Robot 2 in the form y = mx + c and state its gradient.", 2, ["y = −½x + 7 (1)", "gradient −1/2 (1)"], "A", "y = −x/2 + 7"),
  part("Show that", "Show that the two paths are perpendicular.", 2, ["Gradients 2 and −1/2 (1)", "2 × (−1/2) = −1 (1)"], "A", "shown"),
  part("Find", "Find the coordinates of the point where the paths cross.", 3, ["2x − 3 = −½x + 7 (1)", "x = 4 (1)", "y = 5, so (4, 5) (1)"], "A", "(4, 5)"),
  part("Calculate", "The two paths and the y-axis form a triangle. Calculate its area.", 3,
       ["y-intercepts −3 and 7, base 10 (1)", "Height = 4 (x-coordinate of crossing) (1)", "Area = ½ × 10 × 4 = 20 m² (1)"], "D", "20 m²"),
 ])

# 29 rescue boat vectors MEDIUM
PP("Extended Mathematics", "A-SET", GT, "MEDIUM", sub="Vectors",
 context="A rescue boat leaves harbour O and sails to buoy A with displacement vector p = (4, −3) km, then to buoy B with displacement vector q = (2, 5) km. The first part of the journey takes 20 minutes. (x is east, y is north.)",
 parts=[
  part("Calculate", "Calculate the magnitude of p.", 2, ["√(4² + (−3)²) (1)", "5 km (1)"], "A", "5 km"),
  part("Find", "Write down the vector OB.", 1, ["(6, 2)"], "A", "(6, 2)"),
  part("Calculate", "Calculate the straight-line distance OB, to 3 significant figures.", 2, ["√(6² + 2²) = √40 (1)", f"{sf(math.sqrt(40),3)} km (1)"], "A", f"{sf(math.sqrt(40),3)} km"),
  part("Calculate", "Calculate the average speed of the boat on the first part, in km/h.", 2, ["5 km ÷ (1/3 h) (1)", "15 km/h (1)"], "D", "15 km/h"),
 ])

# 30 tent HARD vectors
PP("Extended Mathematics", "A-SET", GT, "HARD", sub="Vectors",
 context="Diagram: the triangular front of a tent has corners O, A and B, with OA = a and OB = b. M is the midpoint of AB and P is the point on OA such that OP = (2/3)a.",
 parts=[
  part("Show that", "Write OM in terms of a and b.", 2, ["OM = OA + ½AB = a + ½(b − a) (1)", "OM = ½(a + b) (1)"], "A", "½(a + b)"),
  part("Show that", "Show that PM = ½b − (1/6)a.", 3, ["PM = OM − OP (1)", "½a + ½b − (2/3)a (1)", "= ½b − (1/6)a (1)"], "A", "shown"),
  part("Select", "Select a vector parallel to PM.  A: a   B: b   C: −a + 3b   D: a + b.  Justify your choice.", 2,
       ["Selects C (1)", "PM = (1/6)(−a + 3b) (1)"], "C", "C"),
  part("Calculate", "Now a = (6, 0) and b = (2, 4). Calculate |PM|.", 2, ["PM = (0, 2) (1)", "|PM| = 2 (1)"], "A", "2"),
 ])

# 31 sprinter MEDIUM bounds
ub = 100.5 / 11.25; lb = 99.5 / 11.35
PP("Extended Mathematics", "A-SET", NUM, "MEDIUM", sub="Bounds and estimation",
 context="A coach times a sprinter over a 100 m race. The distance is measured correct to the nearest metre and the time is 11.3 s, correct to the nearest 0.1 s.",
 parts=[
  part("State", "Write down the lower bound and the upper bound of the distance.", 2, ["99.5 m (1)", "100.5 m (1)"], "A", "99.5 m, 100.5 m"),
  part("State", "Write down the lower bound and the upper bound of the time.", 2, ["11.25 s (1)", "11.35 s (1)"], "A", "11.25 s, 11.35 s"),
  part("Calculate", "Calculate the upper bound of the sprinter's speed, to 4 significant figures.", 2, ["100.5 / 11.25 (1)", f"{sf(ub,4)} m/s (1)"], "A", f"{sf(ub,4)} m/s"),
  part(["Calculate", "Justify"], "Calculate the lower bound of the speed to 4 significant figures. Hence state the speed to a suitable degree of accuracy and justify your answer.", 3,
       [f"99.5 / 11.35 = {sf(lb,4)} m/s (1)", f"Bounds {sf(lb,4)} and {sf(ub,4)} agree only when rounded to 1 s.f. (1)", "Speed = 9 m/s (1)"], "C", "9 m/s"),
 ])

# 32 vegetable plot HARD bounds
PP("Extended Mathematics", "A-SET", NUM, "HARD", sub="Bounds and estimation",
 context="A farmer measures a rectangular vegetable plot. The length is 12.4 m and the width is 7.6 m, each correct to the nearest 0.1 m. Fencing is sold only in 5 m rolls.",
 parts=[
  part("State", "Write down the upper bound of the length and the lower bound of the width.", 2, ["12.45 m (1)", "7.55 m (1)"], "A", "12.45 m, 7.55 m"),
  part("Calculate", "Calculate the upper bound of the perimeter.", 2, ["2(12.45 + 7.65) (1)", "40.2 m (1)"], "A", "40.2 m"),
  part("Calculate", "Calculate the lower bound of the area, to 3 significant figures.", 2, ["12.35 × 7.55 (1)", "93.2 m² (1)"], "A", "93.2 m²"),
  part("Select", "The farmer buys 8 rolls (40 m). Select the correct statement.  A: the fencing is definitely enough   B: the fencing is definitely not enough   C: the fencing may or may not be enough.  Justify your choice.", 2,
       ["Selects C (1)", "The perimeter lies between 39.8 m and 40.2 m, which includes 40 m (1)"], "C", "C"),
 ])

# 33 theatre tickets EASY simultaneous
PP("Extended Mathematics", "A-SET", AL, "EASY", sub="Simultaneous equations",
 context="A school theatre sold 120 tickets for a play. Adult tickets cost $8 and child tickets cost $5. The total income from ticket sales was $735.",
 parts=[
  part("Formulate", "Let a be the number of adult tickets and c the number of child tickets. Write two equations.", 2, ["a + c = 120 (1)", "8a + 5c = 735 (1)"], "A", "a + c = 120; 8a + 5c = 735"),
  part("Solve", "Solve the equations to find a and c.", 3, ["8a + 5(120 − a) = 735 (1)", "3a = 135 so a = 45 (1)", "c = 75 (1)"], "A", "a = 45, c = 75"),
  part("Calculate", "For the next play, the adult ticket price rises to $9 and the child price stays $5. If the same numbers are sold, find the income.", 2, ["45 × 9 + 75 × 5 (1)", "$780 (1)"], "D", "$780"),
 ])

# 34 cable car HARD linear+quadratic
PP("Extended Mathematics", "A-SET", AL, "HARD", sub="Simultaneous equations",
 context="A cable car crosses a valley. On a map with units of 10 m, the valley floor profile is y = x² − 2x − 3 and the straight cable is y = x + 1. The cable meets the valley profile at two points.",
 parts=[
  part("Show that", "Show that the x-coordinates of these points satisfy x² − 3x − 4 = 0.", 2, ["x² − 2x − 3 = x + 1 (1)", "x² − 3x − 4 = 0 (1)"], "A", "shown"),
  part("Solve", "Solve x² − 3x − 4 = 0.", 2, ["(x − 4)(x + 1) = 0 (1)", "x = 4 or x = −1 (1)"], "A", "x = 4, −1"),
  part("Find", "Find the coordinates of the two points.", 2, ["(4, 5) (1)", "(−1, 0) (1)"], "A", "(4, 5), (−1, 0)"),
  part("Calculate", "Calculate the real distance between the two points on the cable, in metres to 3 significant figures.", 2, ["√(5² + 5²) = 5√2 units (1)", f"{sf(50*math.sqrt(2),3)} m (1)"], "D", f"{sf(50*math.sqrt(2),3)} m"),
 ])

# 35 delivery times MEDIUM stats
mids = [15, 25, 35, 45, 55, 65]; fr = [6, 14, 25, 20, 10, 5]
mean35 = sum(m*f for m, f in zip(mids, fr)) / 80
PP("Extended Mathematics", "A-SET", SP, "MEDIUM", sub="Cumulative frequency",
 context="A food-delivery app records the delivery times of 80 orders.\nTime t (minutes) | 10<t≤20 | 20<t≤30 | 30<t≤40 | 40<t≤50 | 50<t≤60 | 60<t≤70\nFrequency | 6 | 14 | 25 | 20 | 10 | 5\nCumulative frequency | 6 | 20 | 45 | ? | ? | ?",
 parts=[
  part("Complete", "Find the three missing cumulative frequencies.", 2, ["65 (1)", "75 and 80 (1)"], "A", "65, 75, 80"),
  part("Estimate", "Estimate the median delivery time using linear interpolation on the cumulative frequency curve.", 2, ["40th value lies in 30<t≤40: 30 + (40 − 20)/25 × 10 (1)", "38 minutes (accept 37 to 39 from a graph) (1)"], "A", "38 min"),
  part("Estimate", "Estimate the interquartile range.", 3, ["Q1 at 20th value = 30 (1)", "Q3 at 60th value = 40 + (60 − 45)/20 × 10 = 47.5 (1)", "IQR = 17.5 minutes (1)"], "A", "17.5 min"),
  part("Estimate", "Estimate the mean delivery time using the midpoints of the classes, to 3 significant figures.", 3,
       ["Uses midpoints 15, 25, 35, 45, 55, 65 (1)", "Σfx = 3090 (1)", f"3090 ÷ 80 = {sf(mean35,3)} minutes (1)"], "A", f"{sf(mean35,3)} min"),
 ])

# 36 basketball EASY averages
PP("Extended Mathematics", "A-SET", SP, "EASY", sub="Averages and spread",
 context="A basketball player scored these points in her first six games: 12, 15, 18, 18, 21 and 30.",
 parts=[
  part("Show that", "Show that her mean score is 19 points.", 2, ["12 + 15 + 18 + 18 + 21 + 30 = 114 (1)", "114 ÷ 6 = 19 (1)"], "A", "19"),
  part("State", "State the median score.", 1, ["(18 + 18)/2 = 18"], "A", "18"),
  part("Calculate", "After the seventh game her mean score for all seven games is 20. Find her score in the seventh game.", 2, ["7 × 20 − 114 (1)", "26 points (1)"], "A", "26"),
  part("Select", "Which average is changed more by the unusually high score of 30?  A: the mean   B: the median   C: the mode.  Justify your choice.", 2,
       ["Selects A (1)", "The mean uses every value so an extreme value pulls it up, while the median and mode depend only on the middle or most common values (1)"], "C", "A"),
 ])

# difficulty overrides check
write("pp-extended-mathematics-a.json")
