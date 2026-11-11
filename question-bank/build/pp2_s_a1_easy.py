import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part as P
def run():
    S="Standard Mathematics"; T="A-SET"
    PP(S,T,"Number","EASY",
      "A chess club in Tallinn runs a knockout tournament. In round 1 there are 64 players, and the number of players is halved after every round, so after r rounds the number of players left is 64 ÷ 2^r. The club secretary also stores game records using codes written as powers of 2.",
      [P("Write","Write 64 as a power of 2.",1,["2⁶"],"A","2⁶"),
       P(["Select","Justify"],"Select the expression equal to 2³ × 2². A: 2⁵   B: 2⁶   C: 4⁵   D: 2¹. Justify your choice.",2,["A selected","Add the powers when multiplying with the same base: 3 + 2 = 5"],"A","A: 2⁵"),
       P("Calculate","Calculate the number of players left after 4 rounds.",2,["64 ÷ 2⁴ = 64 ÷ 16","4 players"],"A","4"),
       P("Write","Write 2⁻² as a fraction.",1,["1/4"],"A","1/4")], sub="Indices")
    PP(S,T,"Number","EASY",
      "A radio telescope in the Atacama Desert detects a faint star. The star is 4.2 × 10¹³ km from Earth. Light travels 9.46 × 10¹² km in one year.",
      [P("Write","Write 0.000 045 in standard form.",1,["4.5 × 10⁻⁵"],"A","4.5 × 10⁻⁵"),
       P(["Select","Justify"],"Select all the numbers that are written in standard form. A: 42 × 10³   B: 4.2 × 10⁴   C: 0.42 × 10⁵   D: 4.2 × 10⁻⁴. Justify your choice.",2,["B and D selected","Each has a number from 1 up to (not including) 10 multiplied by a power of 10; A and C do not"],"A","B and D"),
       P("Calculate","Calculate how many years the light from the star takes to reach Earth. Give your answer to 3 significant figures.",2,["4.2 × 10¹³ ÷ 9.46 × 10¹² (accept 4.2e13 / 9.46e12)","4.44 years"],"A","4.44 years"),
       P("Calculate","A second star is 3 × 10¹² km further away than the first. Calculate the distance of the second star in standard form.",2,["42 × 10¹² + 3 × 10¹² = 45 × 10¹² (accept 4.2 × 10¹³ + 0.3 × 10¹³)","4.5 × 10¹³ km"],"A","4.5 × 10¹³ km")], sub="Standard form")
    PP(S,T,"Number","EASY",
      "A bicycle shop in Ghent advertises a city bike at €240 in its winter sale, with 15% off the normal price. Accessories in the shop are priced without sales tax, and 21% sales tax (VAT) is added at the till.",
      [P("Calculate","Calculate 15% of €240.",1,["€36"],"A","€36"),
       P("Calculate","Calculate the sale price of the bike.",1,["€204"],"A","€204"),
       P(["Select","Justify"],"Select the multiplier that gives the sale price directly. A: 0.15   B: 0.85   C: 1.15   D: 1.85. Justify your choice.",2,["B selected","100% − 15% = 85% = 0.85 of the price is paid"],"A","B: 0.85"),
       P("Calculate","A helmet costs €45 before tax. Calculate its price including 21% VAT.",2,["45 × 1.21 (accept 45 + 9.45)","€54.45"],"A","€54.45")], sub="Percentages")
    PP(S,T,"Number","EASY",
      "A theatre workshop in Leeds mixes red, white and blue paint for a stage backdrop in the ratio 2 : 3 : 5. The workshop mixes 40 litres of paint in total.",
      [P("Write","Write down the total number of parts in the ratio 2 : 3 : 5.",1,["10"],"A","10"),
       P("Calculate","Calculate the volume of each colour in the 40 litres.",2,["40 ÷ 10 = 4 litres per part (accept any one correct volume)","Red 8 litres, white 12 litres, blue 20 litres"],"A","8 L, 12 L, 20 L"),
       P(["Select","Justify"],"Select the ratio that is equivalent to 2 : 3 : 5. A: 4 : 6 : 10   B: 4 : 5 : 7   C: 6 : 9 : 10   D: 20 : 30 : 40. Justify your choice.",2,["A selected","Each term of 2 : 3 : 5 is multiplied by 2 (accept B, C, D fail to keep every term in proportion)"],"A","A"),
       P("Calculate","For another backdrop the workshop uses 24 litres of white paint in the same ratio. Calculate the volume of blue paint needed.",2,["24 ÷ 3 = 8 litres per part","8 × 5 = 40 litres"],"A","40 litres")], sub="Ratio")
    PP(S,T,"Algebra","EASY",
      "A taxi company in Nairobi charges a fixed fee of 150 shillings plus 45 shillings for every kilometre travelled. The total fare is F shillings for a journey of k kilometres.",
      [P("Write","Write a formula for F in terms of k.",1,["F = 150 + 45k"],"A","F = 150 + 45k"),
       P("Calculate","Calculate the fare for an 8 km journey.",1,["510 shillings"],"A","510 shillings"),
       P("Solve","Solve 150 + 45k = 645 to find the distance travelled.",2,["45k = 495","k = 11 km"],"A","11 km"),
       P(["Select","Justify"],"Select the correct rearrangement to make k the subject. A: k = (F − 150) ÷ 45   B: k = F − 150 ÷ 45   C: k = (F + 150) ÷ 45   D: k = 45(F − 150). Justify your choice.",2,["A selected","Subtract 150 from both sides first, then divide both sides (the whole of F − 150) by 45"],"A","A")], sub="Equations")
    PP(S,T,"Algebra","EASY",
      "A lift in an office block in Lagos can carry a maximum mass of 600 kg. A cleaner of mass 78 kg pushes a trolley carrying n identical boxes, each of mass 24 kg, into the lift.",
      [P("Write","Write an inequality in n for the mass allowed in the lift.",2,["78 + 24n (1)","≤ 600 giving 78 + 24n ≤ 600 (1)"],"A","78 + 24n ≤ 600"),
       P("Solve","Solve your inequality.",2,["24n ≤ 522","n ≤ 21.75"],"A","n ≤ 21.75"),
       P("State","State the greatest number of boxes the cleaner can take in one trip.",1,["21 (whole number)"],"A","21"),
       P("Select","The second lift only runs when there are at least 3 passengers, p. Select the inequality. A: p > 3   B: p ≥ 3   C: p ≤ 3   D: p < 3.",1,["B"],"A","B: p ≥ 3")], sub="Inequalities")
    PP(S,T,"Algebra","EASY",
      "A landscaper in Kyoto designs a rectangular moss garden. The length is (x + 5) metres and the width is (x + 3) metres, where x is a positive number.",
      [P("Expand","Expand and simplify (x + 3)(x + 5).",2,["x² + 5x + 3x + 15","x² + 8x + 15"],"A","x² + 8x + 15"),
       P(["Select","Justify"],"Select the expression for the perimeter. A: 4x + 16   B: 2x + 16   C: 4x + 8   D: x² + 16. Justify your choice.",2,["A selected","2(x + 5) + 2(x + 3) = 4x + 16"],"A","A"),
       P("Calculate","Calculate the area of the garden when x = 4.",1,["63 m²"],"A","63 m²"),
       P("Expand","Expand and simplify 3(x + 2) − 2(x − 1).",2,["3x + 6 − 2x + 2","x + 8"],"A","x + 8")], sub="Expanding")
    PP(S,T,"Algebra","EASY",
      "A mosaic maker in Lisbon sells rectangular panels. The area of one panel is modelled by A = 6x² + 9x cm², where x is a positive number.",
      [P("Factorise","Factorise 6x² + 9x fully.",2,["Common factor 3x identified","3x(2x + 3)"],"A","3x(2x + 3)"),
       P("State","The width of the panel is 3x cm. State an expression for its length.",1,["(2x + 3) cm"],"A","2x + 3"),
       P("Calculate","Calculate the length, width and area of the panel when x = 5.",2,["Length 13 cm and width 15 cm (1)","Area 195 cm² (1)"],"A","13 cm, 15 cm, 195 cm²"),
       P(["Select","Justify"],"Select the factorisation of x² − 49. A: (x − 7)²   B: (x + 7)(x − 7)   C: (x − 49)(x + 1)   D: (x + 7)². Justify your choice.",2,["B selected","Difference of two squares: (x + 7)(x − 7) expands to x² − 49"],"A","B")], sub="Factorising")
    PP(S,T,"Algebra","EASY",
      "A baker in Montreal follows a recipe written in degrees Fahrenheit (F). Her oven is set in degrees Celsius (C), so she uses the formula F = 9C/5 + 32.",
      [P("Calculate","Calculate F when C = 200.",1,["392 °F"],"A","392 °F"),
       P("Rearrange","Rearrange the formula to make C the subject.",2,["F − 32 = 9C/5 (1)","C = 5(F − 32)/9 (1)"],"A","C = 5(F − 32)/9"),
       P("Calculate","The recipe says 350 °F. Calculate the oven setting in °C, to the nearest degree.",2,["5 × 318 ÷ 9 = 176.67","177 °C"],"A","177 °C"),
       P("Calculate","Calculate the temperature at which F and C have the same value in the formula, by putting C = −40.",1,["F = −40"],"A","−40")], sub="Rearranging formulae")
    PP(S,T,"Algebra","EASY",
      "At a school concert, 2 adult tickets and 3 child tickets cost $45 in total, while 3 adult tickets and 2 child tickets cost $50 in total. Let an adult ticket cost $a and a child ticket cost $c.",
      [P("Write","Write two equations in a and c.",2,["2a + 3c = 45","3a + 2c = 50"],"A","2a + 3c = 45; 3a + 2c = 50"),
       P("Show","Show that multiplying the first equation by 3 and the second by 2, then subtracting, gives 5c = 35.",2,["6a + 9c = 135 and 6a + 4c = 100","Subtracting: 5c = 35"],"A","5c = 35"),
       P("Hence","Hence find the cost of a child ticket and an adult ticket.",2,["c = 7","a = 12"],"A","c = 7, a = 12"),
       P("Calculate","Calculate the cost of 2 adult tickets and 4 child tickets.",1,["$52"],"A","$52")], sub="Simultaneous equations")
    v=(48.7*19.6)/0.52
    PP(S,T,"Number","EASY",
      "A race organiser in Rotterdam estimates the number of paper cups needed for the water stations using the calculation (48.7 × 19.6) ÷ 0.52.",
      [P("Round","Round each of the three numbers to 1 significant figure.",1,["50, 20 and 0.5"],"A","50, 20, 0.5"),
       P("Estimate","Hence estimate the number of cups.",2,["(50 × 20) ÷ 0.5","2000"],"A","2000"),
       P("Calculate","Calculate the exact value, to the nearest whole number.",1,[f"{round(v)}"],"A",str(round(v))),
       P(["Select","Justify"],"Select the statement that is true. A: the estimate is greater than the exact value   B: the estimate is less than the exact value   C: the estimate equals the exact value. Justify your choice.",2,["A selected","The top numbers were rounded up and the number divided by (0.52) was rounded down to 0.5, so the result is larger (accept comparison 2000 > 1836)"],"A","A")], sub="Estimation")
    PP(S,T,"Number","EASY",
      "A fishing boat in Hokkaido uses 18 litres of fuel for every 40 km. The fuel used, f litres, is in direct proportion to the distance d km. A crew of four sailors takes 12 hours to scrub the hull of the boat.",
      [P("Calculate","Calculate the fuel needed for a 250 km trip.",2,["250 ÷ 40 × 18 (accept 0.45 × 250)","112.5 litres"],"A","112.5 litres"),
       P(["Select","Justify"],"Select the equation connecting f and d. A: f = 0.45d   B: f = 18d   C: f = d ÷ 0.45   D: f = d + 0.45. Justify your choice.",2,["A selected","f ÷ d is constant: 18 ÷ 40 = 0.45"],"A","A"),
       P("Calculate","The time to scrub the hull is inversely proportional to the number of sailors. Calculate the time taken by 6 sailors.",2,["4 × 12 = 48 sailor-hours","48 ÷ 6 = 8 hours"],"A","8 hours")], sub="Proportion")
    PP(S,T,"Number","EASY",
      "A credit union in Kingston pays simple interest of 3.5% per year on savings. Maria deposits $1 200 for 4 years. The simple interest formula is I = PRT ÷ 100, where P is the amount deposited, R the yearly rate in % and T the time in years.",
      [P("Calculate","Calculate the interest Maria earns each year.",1,["$42"],"A","$42"),
       P("Calculate","Calculate the total interest after 4 years.",1,["$168"],"A","$168"),
       P("Calculate","Calculate the total value of Maria's savings after 4 years.",1,["$1 368"],"A","$1 368"),
       P("Calculate","Another customer deposits $2 000 for 5 years and earns $250 interest. Calculate the yearly rate of interest.",2,["250 = 2000 × R × 5 ÷ 100","R = 2.5%"],"A","2.5%"),
       P(["Select","Justify"],"Select the correct statement about simple interest. A: it is the same amount every year   B: it increases every year   C: it is added to the deposit each year before interest is found. Justify your choice.",2,["A selected","It is always calculated on the original deposit only"],"A","A")], sub="Simple interest")
    PP(S,T,"Algebra","EASY",
      "A mobile phone company in Manila offers two data plans. Plan A costs 20 + 4g pesos per month and Plan B costs 8 + 6g pesos per month, where g is the number of gigabytes of data used.",
      [P("Calculate","Calculate the cost of Plan A for 5 gigabytes.",1,["40 pesos"],"A","40 pesos"),
       P("Write","Write an equation for the value of g where both plans cost the same.",1,["20 + 4g = 8 + 6g"],"A","20 + 4g = 8 + 6g"),
       P("Solve","Solve your equation.",2,["12 = 2g","g = 6"],"A","g = 6"),
       P(["Calculate","Justify"],"A customer uses 10 gigabytes. Calculate the cost of each plan and state which plan is cheaper.",2,["Plan A 60 pesos and Plan B 68 pesos (1)","Plan A is cheaper (1)"],"A","Plan A (60 vs 68)")], sub="Equations")
    PP(S,T,"Algebra","EASY",
      "A game designer at a studio in Seoul writes the rules for loading levels using algebra. Her notes use powers of a letter x, and she checks them against a few simple number facts.",
      [P("Simplify","Simplify a⁵ ÷ a².",1,["a³"],"A","a³"),
       P("Simplify","Simplify 4x³ × 3x².",2,["12 (1)","x⁵ (1)"],"A","12x⁵"),
       P("Evaluate","Evaluate 5⁰ + 3².",1,["10"],"A","10"),
       P(["Select","Justify"],"Select the expression equal to 1/x³. A: x⁻³   B: −x³   C: x^(1/3)   D: −3x. Justify your choice.",2,["A selected","A negative power means the reciprocal: x⁻³ = 1/x³"],"A","A")], sub="Indices")
