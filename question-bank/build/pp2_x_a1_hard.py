from pp_common import PP, part

def run():
    PP("Extended Mathematics","A-SET","Number","HARD",
    "A synthesizer uses octaves: each octave doubles the frequency. For a note of frequency f Hz, the number of octaves above the base note of 55 Hz is n = log₂(f/55).",
    [part("Calculate","Find n for a note of 880 Hz.",1,["880/55 = 16 = 2⁴ so n = 4 (1)"],"A","4"),
     part("Calculate","Find n for a note of 1000 Hz, to 2 decimal places.",2,["log₂(1000/55) (1)","4.18 (1)"],"A","4.18"),
     part("Solve","A filter setting x satisfies log₂(x + 2) + log₂(x − 2) = 5. Show that x² = 36 and solve, giving the valid solution.",4,["log₂[(x + 2)(x − 2)] = 5 (1)","x² − 4 = 2⁵ = 32 (1)","x² = 36 so x = ±6 (1)","x = 6; −6 rejected because log₂(x − 2) is undefined (1)"],"A","x = 6")])
    PP("Extended Mathematics","A-SET","Number","HARD",
    "A stained-glass maker cuts a rectangular pane with width (5 + 2√3) cm and height (5 − 2√3) cm.",
    [part("Show","Show that the area of the pane is 13 cm².",2,["25 − (2√3)² = 25 − 12 (1)","13 (1)"],"A","13"),
     part("Calculate","Find the exact length of the diagonal of the pane.",2,["(5 + 2√3)² + (5 − 2√3)² = 2(25 + 12) = 74 (1)","√74 cm (1)"],"A","√74 cm"),
     part("Show","Another pane has area 13 cm² and width (5 + 2√3) cm. Show, by rationalising, that its height is (5 − 2√3) cm.",3,["13/(5 + 2√3) (1)","Multiply by (5 − 2√3)/(5 − 2√3): 13(5 − 2√3)/(25 − 12) (1)","= 5 − 2√3 (1)"],"A","5 − 2√3"),
     part("Expand","Expand and simplify (5 + 2√3)².",2,["25 + 20√3 + 12 (1)","37 + 20√3 (1)"],"A","37 + 20√3")])
    PP("Extended Mathematics","A-SET","Number","HARD",
    "A research vessel's library has a shelf of width 2.4 m, correct to 1 decimal place. Each book is 3.2 cm thick, correct to the nearest millimetre.",
    [part("State","Write down the bounds for the shelf width in cm and for the thickness of a book in cm.",2,["235 ≤ width < 245 (1)","3.15 ≤ thickness < 3.25 (1)"],"A","235–245 cm; 3.15–3.25 cm"),
     part("Calculate","Calculate the greatest number of books that could possibly fit on the shelf.",3,["245 ÷ 3.15 (1)","77.8 (1)","77 books (1)"],"A","77"),
     part("Justify","The librarian plans to put 70 books on the shelf. Justify whether 70 books will certainly fit.",3,["Least space needed per book is for the lower bound; the worst case is 235 cm shelf and 3.25 cm books (1)","235 ÷ 3.25 = 72.3 so at least 72 books fit (1)","70 < 72, so 70 books will certainly fit (1)"],"C","Yes, at least 72 fit")])
    PP("Extended Mathematics","A-SET","Algebra","HARD",
    "A dog-agility club builds a rectangular pen. Its perimeter is 34 m and its diagonal is 13 m. Let the length be x m and the width y m.",
    [part("Write","Write two equations connecting x and y.",2,["x + y = 17 (1)","x² + y² = 169 (1)"],"A","x + y = 17; x² + y² = 169"),
     part("Show","Show that y² − 17y + 60 = 0.",3,["x = 17 − y substituted (1)","(17 − y)² + y² = 169 gives 289 − 34y + 2y² = 169 (1)","2y² − 34y + 120 = 0 so y² − 17y + 60 = 0 (1)"],"A","y² − 17y + 60 = 0"),
     part("Solve","Solve the equation and state the dimensions of the pen.",3,["(y − 5)(y − 12) = 0 (1)","y = 5 or 12 (1)","Dimensions 12 m by 5 m (1)"],"A","12 m by 5 m"),
     part("Calculate","Calculate the area of the pen.",1,["60 m² (1)"],"A","60 m²")])
    PP("Extended Mathematics","A-SET","Algebra","HARD",
    "Pipe A alone can refill a koi pond in x hours. Pipe B alone takes 3 hours longer than pipe A. Together the two pipes refill the pond in 2 hours.",
    [part("Write","Write the fraction of the pond each pipe fills in one hour.",1,["A: 1/x and B: 1/(x + 3) (1)"],"A","1/x; 1/(x + 3)"),
     part("Show","Show that x² − x − 6 = 0.",4,["1/x + 1/(x + 3) = 1/2 (1)","Common denominator, e.g. (2x + 3)/(x(x + 3)) = 1/2 or 2(x + 3) + 2x = x(x + 3) (1)","4x + 6 = x² + 3x (1)","x² − x − 6 = 0 (1)"],"A","x² − x − 6 = 0"),
     part("Solve","Solve the equation and state the time each pipe takes alone.",3,["(x − 3)(x + 2) = 0 (1)","x = 3, reject −2 (1)","A takes 3 hours, B takes 6 hours (1)"],"A","3 h and 6 h")])
    PP("Extended Mathematics","A-SET","Algebra","HARD",
    "An electronics student connects two resistors R₁ and R₂ (in ohms) in parallel for an LED strip. The combined resistance R is given by R = R₁R₂/(R₁ + R₂).",
    [part("Calculate","Calculate R when R₁ = 6 and R₂ = 3.",1,["18/9 = 2 ohms (1)"],"A","2 ohms"),
     part("Rearrange","Make R₁ the subject of the formula.",4,["R(R₁ + R₂) = R₁R₂ (1)","RR₁ + RR₂ = R₁R₂ (1)","RR₂ = R₁R₂ − RR₁ = R₁(R₂ − R) (1)","R₁ = RR₂/(R₂ − R) (1)"],"A","R₁ = RR₂/(R₂ − R)"),
     part("Calculate","Calculate R₁ when R = 4 and R₂ = 12.",1,["48/8 = 6 ohms (1)"],"A","6 ohms"),
     part("Explain","Explain, using your formula, why R₂ must be greater than R.",2,["R₂ − R must be positive for R₁ to be positive (1)","In parallel the combined resistance is always smaller than either resistor (1)"],"C","R₂ > R")])
    PP("Extended Mathematics","A-SET","Algebra","HARD",
    "The power P (kW) produced by a wind turbine is directly proportional to the cube of the wind speed v (m/s). At a wind speed of 10 m/s the turbine produces 1200 kW.",
    [part("Calculate","Find the formula P = kv³ by finding k.",2,["1200 = k × 1000 (1)","k = 1.2 (1)"],"A","P = 1.2v³"),
     part("Calculate","Calculate the power at 14 m/s.",1,["1.2 × 2744 = 3292.8 kW (1)"],"A","3292.8 kW"),
     part("Calculate","Find the wind speed that produces 2400 kW. Give your answer to 3 significant figures.",2,["v³ = 2000 (1)","v = 12.6 m/s (1)"],"A","12.6 m/s"),
     part("Calculate","The wind speed increases by 20%. Calculate the percentage increase in power.",3,["New speed 1.2v (1)","Power factor 1.2³ = 1.728 (1)","72.8% increase (1)"],"D","72.8%")])
    PP("Extended Mathematics","A-SET","Algebra","HARD",
    "A mosque courtyard measures 10 m by 7 m. Gardeners lay a lawn in the middle and pave a border of uniform width w metres all round it. The lawn area is 40 m².",
    [part("Show","Show that 2w² − 17w + 15 = 0.",3,["Lawn dimensions (10 − 2w) and (7 − 2w) (1)","(10 − 2w)(7 − 2w) = 40 gives 70 − 34w + 4w² = 40 (1)","4w² − 34w + 30 = 0 so 2w² − 17w + 15 = 0 (1)"],"A","2w² − 17w + 15 = 0"),
     part("Solve","Solve the equation.",2,["(2w − 15)(w − 1) = 0 (1)","w = 7.5 or w = 1 (1)"],"A","w = 1 or 7.5"),
     part("Justify","Justify which solution is not valid.",1,["w = 7.5 is invalid because 7 − 2w would be negative (the border cannot be wider than the courtyard) (1)"],"C","w = 7.5 invalid"),
     part("Calculate","Paving costs $42 per m². Calculate the cost of paving the border.",2,["Border area 70 − 40 = 30 m² (1)","30 × 42 = $1260 (1)"],"A","$1260")])
    PP("Extended Mathematics","A-SET","Algebra","HARD",
    "A lab culture grows with the number of cells doubling every hour. A biologist models the net change in cells, in thousands, after x hours by D = 4ˣ − 5(2ˣ) + 4.",
    [part("Show","Show that, with y = 2ˣ, D = y² − 5y + 4.",2,["4ˣ = (2ˣ)² = y² (1)","D = y² − 5y + 4 (1)"],"A","y² − 5y + 4"),
     part("Factorise","Factorise y² − 5y + 4.",2,["Factors −1 and −4 (1)","(y − 1)(y − 4) (1)"],"A","(y − 1)(y − 4)"),
     part("Solve","Hence solve D = 0.",3,["y = 1 or y = 4 (1)","2ˣ = 1 gives x = 0 (1)","2ˣ = 4 gives x = 2 (1)"],"A","x = 0 or 2"),
     part("Explain","Explain what the solution x = 0 means in this context.",1,["At the start of the experiment the net change is zero (1)"],"C","Start of experiment")])
    PP("Extended Mathematics","A-SET","Number","HARD",
    "A gold-plating firm studies a 1.0 kg gold bar. The mass of one gold atom is 3.27 × 10⁻²⁵ kg and each atom has diameter 2.9 × 10⁻¹⁰ m. Light travels 3.0 × 10⁸ m each second.",
    [part("Calculate","Calculate the number of atoms in the bar. Give your answer in standard form to 3 significant figures.",2,["1.0 ÷ 3.27 × 10⁻²⁵ (1)","3.06 × 10²⁴ (1)"],"A","3.06 × 10²⁴"),
     part("Calculate","If all the atoms were placed in a straight line, touching, calculate its length in metres, in standard form to 3 significant figures.",2,["3.06 × 10²⁴ × 2.9 × 10⁻¹⁰ (1)","8.87 × 10¹⁴ m (1)"],"A","8.87 × 10¹⁴ m"),
     part("Calculate","Calculate the time light takes to travel this length, in seconds, to 3 significant figures in standard form.",2,["8.87 × 10¹⁴ ÷ 3.0 × 10⁸ (1)","2.96 × 10⁶ s (1)"],"A","2.96 × 10⁶ s"),
     part("Convert","Convert this time to days, to 1 decimal place.",1,["2.96 × 10⁶ ÷ 86 400 = 34.2 days (1)"],"A","34.2 days")])
    PP("Extended Mathematics","A-SET","Number","HARD",
    "A cloud-storage company offers tier n with a capacity of 2ⁿ gigabytes. A customer compares tier (n + 3) with tier n.",
    [part("Show","Show that 2^(n + 3) − 2ⁿ = 7 × 2ⁿ.",2,["2^(n + 3) = 8 × 2ⁿ (1)","8 × 2ⁿ − 2ⁿ = 7 × 2ⁿ (1)"],"A","7 × 2ⁿ"),
     part("Evaluate","Hence evaluate (2⁴³ − 2⁴⁰)/7 without a calculator.",2,["Use n = 40: 2⁴³ − 2⁴⁰ = 7 × 2⁴⁰ (1)","2⁴⁰ (1)"],"A","2⁴⁰"),
     part("Simplify","Simplify (27a⁶)^(2/3).",2,["27^(2/3) = 9 (1)","9a⁴ (1)"],"A","9a⁴"),
     part("Solve","Solve 8^(x − 1) = 1/16.",2,["2^(3x − 3) = 2⁻⁴ (1)","x = −1/3 (1)"],"A","x = −1/3")])
    PP("Extended Mathematics","A-SET","Algebra","HARD",
    "A firework shell is launched from a platform 25 m above the ground. Its height h metres after t seconds is h = −5t² + 20t + 25.",
    [part("Write","Write h in the form a(t − p)² + q.",3,["−5(t² − 4t) + 25 (1)","−5(t − 2)² + 20 + 25 (1)","h = −5(t − 2)² + 45 (1)"],"A","−5(t − 2)² + 45"),
     part("State","Hence state the greatest height reached and when it occurs.",2,["45 m (1)","t = 2 s (1)"],"A","45 m at t = 2 s"),
     part("Solve","Solve h = 0 to find when the shell lands.",3,["−5(t² − 4t − 5) = 0 (1)","(t − 5)(t + 1) = 0 (1)","t = 5 s (reject −1) (1)"],"A","t = 5 s")])
    PP("Extended Mathematics","A-SET","Algebra","HARD",
    "A coffee roaster blends Arabica beans costing $9 per kg with Robusta beans costing $5 per kg. She makes 24 kg of blend with a total ingredient cost of $156.",
    [part("Write","Let x be the mass of Arabica and y the mass of Robusta. Write two equations.",2,["x + y = 24 (1)","9x + 5y = 156 (1)"],"A","x + y = 24; 9x + 5y = 156"),
     part("Solve","Solve the equations.",3,["9x + 5(24 − x) = 156 (1)","4x = 36, x = 9 (1)","y = 15 (1)"],"A","9 kg Arabica, 15 kg Robusta"),
     part("Calculate","She sells the blend at a 20% mark-up on cost. Calculate the selling price per kg.",1,["156/24 × 1.2 = $7.80 (1)"],"D","$7.80"),
     part("Justify","A customer asks for a blend costing $4.50 per kg. Justify whether this is possible.",2,["The cheapest bean costs $5 per kg (1)","Any mixture costs at least $5 per kg, so $4.50 is impossible (1)"],"C","Not possible")])
    PP("Extended Mathematics","A-SET","Algebra","HARD",
    "In a pressure cooker the gas pressure P (kPa) is directly proportional to the temperature T (kelvin) and inversely proportional to the volume V (litres), so P = kT/V. When T = 300 K and V = 2 L, P = 100 kPa.",
    [part("Calculate","Find the value of k.",2,["100 = k × 300/2 (1)","k = 2/3 (accept 0.667) (1)"],"A","k = 2/3"),
     part("Calculate","Calculate P when T = 360 K and V = 1.5 L.",2,["(2/3) × 360/1.5 (1)","160 kPa (1)"],"A","160 kPa"),
     part("Calculate","The volume is halved and the temperature is doubled. Calculate the new pressure when the starting pressure is 100 kPa.",2,["Pressure is multiplied by 2 ÷ 0.5 = 4 (1)","400 kPa (1)"],"D","400 kPa"),
     part("Rearrange","Make T the subject of P = kT/V.",1,["T = PV/k (1)"],"A","T = PV/k")])
    PP("Extended Mathematics","A-SET","Algebra","HARD",
    "A bicycle workshop assembles x road bikes and y e-bikes each week. There are 50 work bays, so x + y ≤ 50. Technician time gives the constraint 3x + 2y ≤ 120. Profit is $400 per road bike and $300 per e-bike.",
    [part("Solve","Find the values of x and y where the lines x + y = 50 and 3x + 2y = 120 meet.",3,["3x + 2(50 − x) = 120 (1)","x = 20 (1)","y = 30 (1)"],"A","(20, 30)"),
     part("Calculate","Calculate the weekly profit at this point.",1,["8000 + 9000 = $17 000 (1)"],"D","$17 000"),
     part("Determine","The other corners of the feasible region are (0, 0), (40, 0) and (0, 50). Determine which corner gives the greatest profit.",2,["Profits: $0, $16 000, $15 000 and $17 000 (1)","(20, 30) gives the greatest profit (1)"],"D","(20, 30)"),
     part("Select","The manager proposes 35 road bikes and 10 e-bikes. Select the correct statement.  A: it satisfies both constraints   B: it breaks the bay constraint only   C: it breaks the technician-time constraint only   D: it breaks both.  Justify your choice.",2,["Selects C (1)","35 + 10 = 45 ≤ 50 but 3(35) + 2(10) = 125 > 120 (1)"],"C","C")])
