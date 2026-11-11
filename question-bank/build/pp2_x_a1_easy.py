import math
from pp_common import PP, part

def run():
    # E1
    PP("Extended Mathematics","A-SET","Number","EASY",
    "A nanotechnology lab grows silicon nanowires. Each nanowire has a diameter of 8.5 × 10⁻⁸ m and a length of 3.4 × 10⁻⁵ m.",
    [part("Select","Select the number written correctly in standard form.  A: 85 × 10⁻⁹   B: 8.5 × 10⁻⁸   C: 0.85 × 10⁻⁷   D: 8.5 × 10⁸.  Justify your choice.",2,["Selects B (1)","Justification: 8.5 is between 1 and 10 and the power of 10 is an integer; A and C have a first number outside 1 ≤ a < 10, D has the wrong sign of power (1)"],"A","B"),
     part("Calculate","Work out how many diameters fit along the length of one nanowire. Give your answer in standard form.",2,["3.4 × 10⁻⁵ ÷ 8.5 × 10⁻⁸ (1)","4 × 10² (accept 400) (1)"],"A","4 × 10²"),
     part("Calculate","2.5 × 10⁴ nanowires are laid end to end. Calculate the total length in metres, in standard form.",2,["3.4 × 10⁻⁵ × 2.5 × 10⁴ (1)","8.5 × 10⁻¹ m (accept 0.85 m) (1)"],"A","8.5 × 10⁻¹ m")])
    # E2
    PP("Extended Mathematics","A-SET","Algebra","EASY",
    "A glass-blowing studio reheats a vase in an annealing oven. The oven temperature T (°C) after t minutes is modelled by T = 20 + 15t, until the target temperature is reached.",
    [part("Select","The vase must reach 305 °C. Select the correct equation.  A: 20 + 15t = 305   B: 15 + 20t = 305   C: 35t = 305   D: 20t = 305 + 15.  Justify your choice.",2,["Selects A (1)","Starts at 20 °C and rises 15 °C per minute so T = 20 + 15t (1)"],"A","A"),
     part("Solve","Solve your equation to find the time needed.",2,["15t = 285 (1)","t = 19 minutes (1)"],"A","19 minutes"),
     part("Rearrange","Rearrange T = 20 + 15t to make t the subject.",2,["15t = T − 20 (1)","t = (T − 20)/15 (1)"],"A","t = (T − 20)/15"),
     part("Calculate","Hence calculate the time needed to reach 650 °C.",1,["t = 630/15 = 42 minutes (1)"],"A","42 minutes")])
    # E3
    PP("Extended Mathematics","A-SET","Number","EASY",
    "A bakery keeps a sourdough starter. The number of yeast cells N, in thousands, after t hours is modelled by N = 500 × 2ᵗ.",
    [part("Calculate","Calculate N when t = 6.",1,["500 × 64 = 32 000 (1)"],"A","32 000"),
     part("Select","Select the expression equal to 2⁵ × 2³.  A: 2⁸   B: 2¹⁵   C: 4⁸   D: 4¹⁵.  Justify your choice.",2,["Selects A (1)","Add the powers when multiplying with the same base: 5 + 3 = 8 (1)"],"A","A"),
     part("Solve","Find t when N = 64 000.",2,["2ᵗ = 128 (1)","t = 7 (1)"],"A","7 hours"),
     part("Write","Write 2⁻³ as a fraction.",1,["1/8 (1)"],"A","1/8")])
    # E4
    PP("Extended Mathematics","A-SET","Algebra","EASY",
    "A community garden group builds a rectangular raised bed. Its area is (x² + 7x + 12) m², where x is a positive number in metres.",
    [part("Factorise","Factorise x² + 7x + 12.",2,["Factors with product 12 and sum 7: 3 and 4 (1)","(x + 3)(x + 4) (1)"],"A","(x + 3)(x + 4)"),
     part("Write","The length of the bed is (x + 4) m. Write down its width.",1,["(x + 3) m (1)"],"A","(x + 3) m"),
     part("Show","Show that the perimeter of the bed is (4x + 14) m.",2,["2[(x + 4) + (x + 3)] (1)","= 2(2x + 7) = 4x + 14 (1)"],"A","4x + 14"),
     part("Calculate","Calculate the area when x = 5.",1,["8 × 9 = 72 m² (1)"],"A","72 m²")])
    # E5
    s=math.sqrt
    PP("Extended Mathematics","A-SET","Number","EASY",
    "A craft club cuts square origami sheets of side 9 cm. For a design they fold along a diagonal of the sheet and want its exact length.",
    [part("Show","Show that the diagonal of the sheet is 9√2 cm.",2,["d² = 9² + 9² = 162 (1)","d = √162 = √81 × √2 = 9√2 (1)"],"A","9√2"),
     part("Simplify","Simplify √50 + √8, giving your answer in the form a√2.",2,["5√2 + 2√2 (1)","7√2 (1)"],"A","7√2"),
     part("Select","Select the rational number.  A: √50   B: (√2)²   C: √2 + √3   D: √8.  Justify your choice.",2,["Selects B (1)","(√2)² = 2, which is an integer (rational); the others are irrational (1)"],"C","B")])
    # E6
    PP("Extended Mathematics","A-SET","Algebra","EASY",
    "A climbing gym charges $p for a day pass and $r to rent shoes. Two day passes with three pairs of rented shoes cost $41. One day pass with two pairs of rented shoes costs $23.",
    [part("Write","Write two equations in p and r.",2,["2p + 3r = 41 (1)","p + 2r = 23 (1)"],"A","2p + 3r = 41; p + 2r = 23"),
     part("Solve","Solve the equations to find p and r.",3,["Eliminate or substitute, e.g. p = 23 − 2r (1)","r = 5 (1)","p = 13 (1)"],"A","p = 13, r = 5"),
     part("Calculate","Calculate the cost of three day passes and four pairs of rented shoes.",1,["3×13 + 4×5 = $59 (1)"],"A","$59")])
    # E7
    PP("Extended Mathematics","A-SET","Algebra","EASY",
    "A 3D printer uses 24 g of filament for every 40 minutes of printing. The amount of filament used is directly proportional to the printing time.",
    [part("Calculate","Calculate the mass of filament used in 150 minutes.",2,["24 ÷ 40 = 0.6 g per minute (1)","0.6 × 150 = 90 g (1)"],"A","90 g"),
     part("Calculate","A spool holds 1.2 kg of filament. Calculate how many hours of printing it lasts. Give your answer in hours and minutes.",3,["1200 ÷ 0.6 (1)","2000 minutes (1)","33 hours 20 minutes (1)"],"A","33 h 20 min"),
     part("Select","Select the graph of filament used against time.  A: straight line through the origin   B: straight line not through the origin   C: curve getting steeper   D: horizontal line.  Justify your choice.",2,["Selects A (1)","Direct proportion: doubling the time doubles the mass, so zero time gives zero mass (1)"],"C","A")])
    # E8
    PP("Extended Mathematics","A-SET","Algebra","EASY",
    "A warehouse freight lift can carry at most 650 kg. A trolley of mass 80 kg is loaded with n identical boxes, each of mass 12 kg.",
    [part("Write","Write an inequality in n for the total mass the lift can carry.",1,["80 + 12n ≤ 650 (1)"],"A","80 + 12n ≤ 650"),
     part("Solve","Solve your inequality.",2,["12n ≤ 570 (1)","n ≤ 47.5 (1)"],"A","n ≤ 47.5"),
     part("State","State the greatest number of boxes that can be loaded.",1,["47 (1)"],"A","47"),
     part("Determine","The lift only operates if the load is at least 100 kg. Hence find how many different numbers of boxes are possible.",2,["80 + 12n ≥ 100 gives n ≥ 1.67, so n ≥ 2 (1)","2 to 47 inclusive: 46 values (1)"],"A","46")])
    # E9
    PP("Extended Mathematics","A-SET","Algebra","EASY",
    "A stunt scooter rider leaves a ramp. The rider's kinetic energy E (joules) is given by E = ½mv², where m is the total mass in kg and v is the speed in m/s.",
    [part("Rearrange","Make m the subject of the formula.",2,["2E = mv² (1)","m = 2E/v² (1)"],"A","m = 2E/v²"),
     part("Calculate","Calculate m when E = 900 and v = 10.",1,["m = 1800/100 = 18 kg (1)"],"A","18 kg"),
     part("Rearrange","Make v the subject of the formula.",2,["v² = 2E/m (1)","v = √(2E/m) (1)"],"A","v = √(2E/m)"),
     part("Calculate","Calculate v when E = 1250 and m = 25.",1,["√100 = 10 m/s (1)"],"A","10 m/s")])
    # E10
    PP("Extended Mathematics","A-SET","Number","EASY",
    "A gardener tests soil for hydrangeas. The pH of soil is defined by pH = −log₁₀[H⁺], where [H⁺] is the hydrogen ion concentration in mol/dm³.",
    [part("Evaluate","Evaluate log₁₀ 1000.",1,["3 (1)"],"A","3"),
     part("Calculate","Find the pH of soil with [H⁺] = 10⁻⁴.",1,["pH = 4 (1)"],"A","4"),
     part("Simplify","Write log₁₀ 2 + log₁₀ 5 as a single number.",2,["log₁₀(2 × 5) = log₁₀ 10 (1)","1 (1)"],"A","1"),
     part("Select","Soil A has pH 3 and soil B has pH 5. Select the correct statement.  A: [H⁺] in A is 2 times that in B   B: [H⁺] in A is 100 times that in B   C: [H⁺] in A is 1/100 of that in B   D: [H⁺] is equal.  Justify your choice.",2,["Selects B (1)","[H⁺] = 10⁻³ in A and 10⁻⁵ in B; 10⁻³ ÷ 10⁻⁵ = 10² = 100 (1)"],"C","B")])
    # E11
    PP("Extended Mathematics","A-SET","Algebra","EASY",
    "A school hires a coach for a field trip. The total cost is $(x² + 5x), shared equally between x students.",
    [part("Simplify","Show that the cost per student is $(x + 5).",2,["(x² + 5x)/x = x(x + 5)/x (1)","= x + 5 (1)"],"A","x + 5"),
     part("Calculate","Calculate the cost per student when x = 12.",1,["$17 (1)"],"A","$17"),
     part("Write","A fixed extra charge of $10 is also shared between the x students. Write the new cost per student as a single fraction.",2,["x + 5 + 10/x (1)","(x² + 5x + 10)/x (1)"],"A","(x² + 5x + 10)/x"),
     part("Calculate","Calculate this cost when x = 20.",1,["510/20 = $25.50 (1)"],"A","$25.50")])
    # E12
    PP("Extended Mathematics","A-SET","Number","EASY",
    "A chess federation runs a knockout tournament that starts with 64 players. After each round, half of the remaining players are eliminated.",
    [part("Write","Write 64 as a power of 2.",1,["2⁶ (1)"],"A","2⁶"),
     part("Calculate","Find the number of players left after 4 rounds.",1,["64 ÷ 2⁴ = 4 (1)"],"A","4"),
     part("Simplify","Simplify (3x²)(4x⁵).",2,["12 (1)","x⁷ (1)"],"A","12x⁷"),
     part("Evaluate","Evaluate 8^(2/3) without a calculator.",2,["Cube root of 8 is 2 (1)","2² = 4 (1)"],"A","4")])
    # E13
    PP("Extended Mathematics","A-SET","Algebra","EASY",
    "A rectangular banner for a robotics fair is 3 m longer than it is wide. Its area is 28 m². Let the width be w metres.",
    [part("Show","Show that w² + 3w − 28 = 0.",2,["w(w + 3) = 28 (1)","w² + 3w − 28 = 0 (1)"],"A","w² + 3w − 28 = 0"),
     part("Solve","Solve the equation by factorising.",2,["(w + 7)(w − 4) = 0 (1)","w = −7 or w = 4 (1)"],"A","w = 4 or −7"),
     part("Justify","Justify which solution is not possible.",1,["w = −7 is rejected because a length cannot be negative (1)"],"C","w = −7 rejected"),
     part("Calculate","Calculate the perimeter of the banner.",1,["2(4 + 7) = 22 m (1)"],"A","22 m")])
    # E14
    PP("Extended Mathematics","A-SET","Algebra","EASY",
    "Six volunteers take 10 days to paint a long community mural. All volunteers work at the same rate, so the number of days d is inversely proportional to the number of volunteers v.",
    [part("Calculate","Calculate the total number of volunteer-days needed to finish the mural.",1,["6 × 10 = 60 (1)"],"A","60"),
     part("Calculate","Calculate how many days 8 volunteers would take.",2,["60 ÷ 8 (1)","7.5 days (1)"],"A","7.5 days"),
     part("Select","Select the relationship between d and v.  A: d = kv   B: d = k/v   C: d = k + v   D: d = kv².  Justify your choice.",2,["Selects B (1)","More volunteers means fewer days and the product dv is constant (1)"],"C","B"),
     part("Calculate","The mural must be finished in 4 days. Find the number of volunteers needed.",1,["60 ÷ 4 = 15 (1)"],"A","15")])
    # E15
    PP("Extended Mathematics","A-SET","Number","EASY",
    "A builder mixes mortar from cement, sand and gravel in the ratio 1 : 2 : 4 by mass. A second mix, used for foundations, has the ratio 2 : 5 : 9.",
    [part("Write","Write the fraction of the first mix that is cement.",1,["1/7 (1)"],"A","1/7"),
     part("Calculate","The builder needs 280 kg of the first mix. Calculate the mass of each material.",2,["Share 280 in 7 parts, 1 part = 40 kg (1)","Cement 40 kg, sand 80 kg, gravel 160 kg (1)"],"A","40, 80, 160 kg"),
     part("Calculate","The builder has 50 kg of cement. Calculate the mass of sand needed for the first mix.",1,["100 kg (1)"],"A","100 kg"),
     part("Select","Select the mix with the greater proportion of cement.  A: the first mix   B: the second mix   C: they are equal.  Justify your choice.",2,["Selects A (1)","1/7 ≈ 0.143 is greater than 2/16 = 0.125 (1)"],"C","A")])
