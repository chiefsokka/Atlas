from pp_common import PP, part

def run():
    PP("Extended Mathematics","A-SET","Number","MEDIUM",
    "A hiker's pedometer shows 8400 steps for a mountain trail, correct to the nearest 100 steps. The hiker's average step length is 0.7 m, correct to 1 decimal place.",
    [part("State","Write down the lower bound and the upper bound for the number of steps.",2,["Lower bound 8350 (1)","Upper bound 8450 (1)"],"A","8350 ≤ steps < 8450"),
     part("Calculate","Calculate the upper bound for the length of the trail in metres.",2,["Step length upper bound 0.75 (1)","8450 × 0.75 = 6337.5 m (1)"],"A","6337.5 m"),
     part("Calculate","Calculate the lower bound for the length of the trail.",1,["8350 × 0.65 = 5427.5 m (1)"],"A","5427.5 m"),
     part("Select","The trail guide says it is 6 km long. Select the correct statement.  A: the hiker's data show it must be shorter   B: the data are consistent with 6 km   C: the data show it must be longer.  Justify your choice.",2,["Selects B (1)","5427.5 ≤ 6000 ≤ 6337.5 so 6 km lies within the possible range (1)"],"C","B")])
    PP("Extended Mathematics","A-SET","Number","MEDIUM",
    "A pharmacist models the amount of a drug in a patient's blood. After t hours, the amount C, in mg, is C = 80 × 0.85ᵗ. The drug stops being effective when C falls below 20 mg.",
    [part("Calculate","Calculate C when t = 3. Give your answer to 2 decimal places.",2,["80 × 0.85³ (1)","49.13 mg (1)"],"A","49.13 mg"),
     part("Select","Select the equation to find when C = 20.  A: 0.85ᵗ = 0.25   B: 0.85ᵗ = 4   C: 0.15ᵗ = 0.25   D: 0.85ᵗ = 60.  Justify your choice.",2,["Selects A (1)","80 × 0.85ᵗ = 20 so 0.85ᵗ = 20/80 = 0.25 (1)"],"C","A"),
     part("Solve","Use logarithms to solve your equation. Give t to 2 decimal places.",3,["t = log 0.25 / log 0.85 (1)","Evaluation (1)","8.53 hours (1)"],"A","t ≈ 8.53 hours"),
     part("Convert","Write your answer to part (c) in hours and minutes, to the nearest minute.",1,["8 hours 32 minutes (1)"],"A","8 h 32 min")])
    PP("Extended Mathematics","A-SET","Number","MEDIUM",
    "A glazier fits a ceramic backsplash with rectangular tiles. One tile has length (2 + √5) cm and width (3 − √5) cm.",
    [part("Simplify","Show that the area of the tile is (1 + √5) cm².",2,["(2 + √5)(3 − √5) = 6 − 2√5 + 3√5 − 5 (1)","= 1 + √5 (1)"],"A","1 + √5"),
     part("Show","Show that the perimeter of the tile is a whole number and find it.",2,["Sum of length and width = 5 (1)","Perimeter = 10 cm (1)"],"A","10 cm"),
     part("Rationalise","Rationalise the denominator of 6/√3.",2,["6√3/3 (1)","2√3 (1)"],"A","2√3"),
     part("Simplify","Write 1/(√5 − 1) in the form (a + √5)/b.",2,["Multiply by (√5 + 1)/(√5 + 1): (√5 + 1)/(5 − 1) (1)","(1 + √5)/4 (1)"],"A","(1 + √5)/4")])
    PP("Extended Mathematics","A-SET","Algebra","MEDIUM",
    "Two e-scooter companies rent scooters. Company A charges $3 plus $1.60 per kilometre. Company B charges $5 plus $1.20 per kilometre. The cost for d kilometres is $C.",
    [part("Write","Write an equation for C in terms of d for each company.",2,["A: C = 3 + 1.6d (1)","B: C = 5 + 1.2d (1)"],"A","C = 3 + 1.6d; C = 5 + 1.2d"),
     part("Solve","Solve the equations simultaneously to find the distance at which both companies charge the same.",3,["3 + 1.6d = 5 + 1.2d (1)","0.4d = 2, d = 5 km (1)","C = $11 (1)"],"A","5 km, $11"),
     part("Select","A rider travels 8 km. Select the cheaper company.  A: Company A   B: Company B   C: the same.  Justify your choice.",2,["Selects B (1)","A costs $15.80 and B costs $14.60 (1)"],"C","B"),
     part("State","State the distances for which Company B is cheaper.",1,["d > 5 km (1)"],"A","d > 5")])
    PP("Extended Mathematics","A-SET","Algebra","MEDIUM",
    "Two e-bike couriers deliver along the same 24 km coastal route. Courier A rides at x km/h. Courier B rides at 4 km/h faster than A and arrives 30 minutes (0.5 h) earlier.",
    [part("Complete","Complete the table.  Courier A: speed x km/h, time ___ h.  Courier B: speed ___ km/h, time ___ h.",2,["Time for A = 24/x (1)","Speed of B = x + 4 and time = 24/(x + 4) (1)"],"A","24/x; x + 4; 24/(x + 4)"),
     part("Show","Show that x² + 4x − 192 = 0.",3,["24/x − 24/(x + 4) = 0.5 (1)","48(x + 4) − 48x = x(x + 4) (1)","192 = x² + 4x, so x² + 4x − 192 = 0 (1)"],"A","x² + 4x − 192 = 0"),
     part("Solve","Solve the equation and state the speed of each courier.",3,["(x + 16)(x − 12) = 0 (1)","x = 12 (reject −16) (1)","A 12 km/h, B 16 km/h (1)"],"A","12 and 16 km/h")])
    PP("Extended Mathematics","A-SET","Algebra","MEDIUM",
    "A camera lens obeys the formula 1/f = 1/u + 1/v, where f is the focal length, u is the distance from the lens to the object and v is the distance from the lens to the image, all in cm.",
    [part("Calculate","Calculate v when f = 20 and u = 30.",2,["1/v = 1/20 − 1/30 = 1/60 (1)","v = 60 cm (1)"],"A","60 cm"),
     part("Rearrange","Rearrange the formula to make v the subject.",3,["1/v = 1/f − 1/u = (u − f)/(uf) (1)","v = uf/(u − f) (1)","Correct combination of fractions shown (1)"],"A","v = uf/(u − f)"),
     part("Calculate","Use your formula to find v when u = 45 and f = 15.",1,["675/30 = 22.5 cm (1)"],"A","22.5 cm"),
     part("Suggest","Suggest what happens to v as the object distance u gets very close to f (u > f). Use your formula.",2,["Denominator u − f approaches 0 (1)","v becomes very large (image very far away) (1)"],"C","v becomes very large")])
    PP("Extended Mathematics","A-SET","Algebra","MEDIUM",
    "A greenhouse grow-lamp gives a light intensity I (lux) at distance d (m) that obeys an inverse square law, I = k/d². At a distance of 2 m the intensity is 64 lux.",
    [part("Calculate","Find the value of k.",2,["64 = k/4 (1)","k = 256 (1)"],"A","256"),
     part("Calculate","Calculate the intensity at 4 m.",1,["256/16 = 16 lux (1)"],"A","16 lux"),
     part("Calculate","Find the distance at which the intensity is 4 lux.",2,["d² = 256/4 = 64 (1)","d = 8 m (1)"],"A","8 m"),
     part("Select","The distance is tripled. Select the effect on I.  A: I ÷ 3   B: I ÷ 9   C: I × 3   D: I × 9.  Justify your choice.",2,["Selects B (1)","d becomes 3d so I = k/(9d²), one ninth of the original (1)"],"C","B")])
    PP("Extended Mathematics","A-SET","Algebra","MEDIUM",
    "A rooftop padel court charges x dollars per booking. The daily profit, in hundreds of dollars, is modelled by P = −x² + 12x − 20. The court makes a profit when P > 0.",
    [part("Factorise","Show that P > 0 leads to x² − 12x + 20 < 0 and factorise x² − 12x + 20.",2,["−x² + 12x − 20 > 0 so x² − 12x + 20 < 0 (1)","(x − 2)(x − 10) (1)"],"A","(x − 2)(x − 10)"),
     part("Solve","Solve the inequality to find the prices that give a profit.",3,["Critical values 2 and 10 (1)","Parabola opens upward so product is negative between them (1)","2 < x < 10 (1)"],"A","2 < x < 10"),
     part("Calculate","The best price is halfway between the critical values. Calculate the greatest daily profit in dollars.",2,["x = 6, P = −36 + 72 − 20 = 16 (1)","$1600 (1)"],"A","$1600")])
    PP("Extended Mathematics","A-SET","Number","MEDIUM",
    "Biologists track an invasive carp population in a reservoir. After t years the number of fish is modelled by N = 50 × 3^(t/2).",
    [part("Calculate","Calculate N when t = 4.",1,["50 × 9 = 450 (1)"],"A","450"),
     part("Solve","Find t when N = 1350.",3,["3^(t/2) = 27 (1)","3^(t/2) = 3³ (1)","t = 6 (1)"],"A","t = 6"),
     part("Solve","Solve 27ˣ = 9^(x + 1).",2,["3^(3x) = 3^(2x + 2) (1)","x = 2 (1)"],"A","x = 2"),
     part("Select","Select the expression equal to 3^(t/2).  A: (√3)ᵗ   B: 3ᵗ/2   C: 1.5ᵗ   D: 9ᵗ.  Justify your choice.",2,["Selects A (1)","3^(t/2) = (3^(1/2))ᵗ = (√3)ᵗ (1)"],"C","A")])
    PP("Extended Mathematics","A-SET","Number","MEDIUM",
    "A spacecraft designer compares travel to the nearest star, which is 4.0 × 10¹³ km away, with a probe that travels at 2.4 × 10⁴ km/h. Light travels 9.46 × 10¹² km in one year.",
    [part("Calculate","Calculate the probe's travel time in hours. Give your answer in standard form to 3 significant figures.",2,["4.0 × 10¹³ ÷ 2.4 × 10⁴ (1)","1.67 × 10⁹ hours (1)"],"A","1.67 × 10⁹ h"),
     part("Calculate","Convert your answer to years, using 1 year = 8760 hours. Give the answer to 2 significant figures in standard form.",2,["1.667 × 10⁹ ÷ 8760 (1)","1.9 × 10⁵ years (1)"],"A","1.9 × 10⁵ years"),
     part("Calculate","Calculate the distance to the star in light-years, to 3 significant figures.",2,["4.0 × 10¹³ ÷ 9.46 × 10¹² (1)","4.23 light-years (1)"],"A","4.23")])
    PP("Extended Mathematics","A-SET","Algebra","MEDIUM",
    "A boutique designer laser-cuts acrylic panels. The panel dimensions involve the quadratic 2x² + 7x + 3 and the expression 9x² − 16, where x is in cm.",
    [part("Factorise","Factorise 2x² + 7x + 3.",2,["(2x + 1) or (x + 3) found (1)","(2x + 1)(x + 3) (1)"],"A","(2x + 1)(x + 3)"),
     part("Solve","Hence solve 2x² + 7x + 3 = 0.",1,["x = −1/2 or x = −3 (1)"],"A","x = −0.5 or −3"),
     part("Select","Select the correct factorisation of 9x² − 16.  A: (3x − 4)²   B: (3x − 4)(3x + 4)   C: (9x − 4)(x + 4)   D: (3x − 16)(3x + 1).  Justify your choice.",2,["Selects B (1)","Difference of two squares: (3x)² − 4² (1)"],"C","B"),
     part("Factorise","Factorise fully ax + ay + 3x + 3y.",2,["a(x + y) + 3(x + y) (1)","(a + 3)(x + y) (1)"],"A","(a + 3)(x + y)")])
    PP("Extended Mathematics","A-SET","Algebra","MEDIUM",
    "A zip-line cable crosses a canyon. On a grid in metres, the zip-line is the line y = x + 2 and the canyon floor profile is the curve y = x² − 4.",
    [part("Show","Show that the x-coordinates where the line meets the curve satisfy x² − x − 6 = 0.",2,["x² − 4 = x + 2 (1)","x² − x − 6 = 0 (1)"],"A","x² − x − 6 = 0"),
     part("Solve","Solve x² − x − 6 = 0.",2,["(x − 3)(x + 2) = 0 (1)","x = 3 or x = −2 (1)"],"A","3 or −2"),
     part("Find","Find the coordinates of the two points of intersection.",2,["(3, 5) (1)","(−2, 0) (1)"],"A","(3, 5), (−2, 0)"),
     part("Calculate","Calculate the exact distance between the two points.",2,["√(5² + 5²) = √50 (1)","5√2 m (1)"],"A","5√2 m")])
    PP("Extended Mathematics","A-SET","Number","MEDIUM",
    "A museum weighs a bronze statue. Its mass is 245 kg, correct to the nearest kilogram, and its volume is 0.028 m³, correct to 2 significant figures. Density = mass ÷ volume.",
    [part("State","Write down the lower and upper bounds of the mass and of the volume.",2,["Mass 244.5 ≤ m < 245.5 (1)","Volume 0.0275 ≤ V < 0.0285 (1)"],"A","244.5, 245.5; 0.0275, 0.0285"),
     part("Calculate","Calculate the upper bound of the density in kg/m³.",2,["245.5 ÷ 0.0275 (1)","8927 kg/m³ (accept 8930) (1)"],"A","8927 kg/m³"),
     part("Calculate","Calculate the lower bound of the density in kg/m³.",2,["244.5 ÷ 0.0285 (1)","8579 kg/m³ (accept 8580) (1)"],"A","8579 kg/m³"),
     part("Justify","The museum states the density as 9000 kg/m³ to 1 significant figure. Justify that this is the only value it can give to 1 significant figure.",2,["Lower bound 8579 rounds to 9000 (1)","Upper bound 8927 rounds to 9000, so every possible value rounds to 9000 (1)"],"C","Both bounds round to 9000")])
    PP("Extended Mathematics","A-SET","Algebra","MEDIUM",
    "A school robotics arena is a rectangle with sides x m and (x + 3) m. Safety rules say the perimeter of the fence must be at least 30 m and at most 54 m.",
    [part("Write","Write a compound inequality in x for the perimeter.",1,["30 ≤ 4x + 6 ≤ 54 (1)"],"A","30 ≤ 4x + 6 ≤ 54"),
     part("Solve","Solve the compound inequality.",3,["24 ≤ 4x (1)","4x ≤ 48 (1)","6 ≤ x ≤ 12 (1)"],"A","6 ≤ x ≤ 12"),
     part("State","State the number of whole-number values of x that are possible.",1,["7 (1)"],"A","7"),
     part("Select","Select the number line for the solution.  A: open circles at 6 and 12, line between   B: closed circles at 6 and 12, line between   C: closed circles at 6 and 12, lines outwards   D: open circles at 6 and 12, lines outwards.  Justify your choice.",2,["Selects B (1)","≤ includes the end values (closed circles) and x lies between them (1)"],"C","B"),
     part("Calculate","Calculate the greatest possible area of the arena.",2,["x = 12 (1)","12 × 15 = 180 m² (1)"],"A","180 m²")])
    PP("Extended Mathematics","A-SET","Algebra","MEDIUM",
    "A stone-oven pizzeria sets the price of a pizza proportional to the square of its diameter d (cm). The 20 cm pizza costs $9.",
    [part("Calculate","Write the price as p = kd² and find k.",2,["9 = k × 400 (1)","k = 0.0225 (1)"],"A","k = 0.0225"),
     part("Calculate","Find the price of a 30 cm pizza.",1,["0.0225 × 900 = $20.25 (1)"],"A","$20.25"),
     part("Select","A 30 cm pizza is also sold at $19. Select the correct statement.  A: it is cheaper than the pricing rule   B: it is dearer than the pricing rule   C: it follows the rule exactly.  Justify your choice.",2,["Selects A (1)","The rule gives $20.25 and $19 < $20.25 (1)"],"C","A"),
     part("Calculate","Find the diameter of a pizza that costs $36.",2,["d² = 36/0.0225 = 1600 (1)","d = 40 cm (1)"],"A","40 cm")])
