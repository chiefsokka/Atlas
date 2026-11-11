import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part as P
def run():
    S="Standard Mathematics"; T="A-SET"
    w=(-3+math.sqrt(9+200))/4; l=2*w+3
    PP(S,T,"Algebra","HARD",
      "A festival team in Oaxaca paints a rectangular banner. The length of the banner is 3 m more than twice its width w metres, and the banner has an area of 25 m².",
      [P("Show","Show that 2w² + 3w − 25 = 0.",2,["w(2w + 3) = 25","2w² + 3w − 25 = 0"],"A","2w² + 3w − 25 = 0"),
       P("Solve","Use the quadratic formula to solve the equation. Give the positive solution to 3 significant figures and say why the other solution is rejected.",3,["w = (−3 ± √(9 + 200)) ÷ 4 (1)","w = "+f"{w:.2f}"+" m (1)","The other solution is negative, so it cannot be a width (1)"],"A",f"w = {w:.2f} m"),
       P("Calculate","Calculate the length of the banner to 3 significant figures.",1,[f"{l:.2f} m (ECF)"],"A",f"{l:.2f} m"),
       P("Show","Show that your width and length give an area of 25 m² to 3 significant figures.",1,[f"{w:.3f} × {l:.3f} = {w*l:.1f}"],"C","≈ 25 m²")], sub="Quadratic equations")
    PP(S,T,"Algebra","HARD",
      "A florist in Utrecht plants a rectangular flower bed of length x metres and width y metres. The perimeter of the bed is 20 m and its area is 21 m².",
      [P("Write","Write two equations in x and y.",2,["x + y = 10 (accept 2x + 2y = 20)","xy = 21"],"A","x + y = 10; xy = 21"),
       P("Show","Show that x² − 10x + 21 = 0.",2,["y = 10 − x so x(10 − x) = 21","x² − 10x + 21 = 0"],"A","x² − 10x + 21 = 0"),
       P("Solve","Solve the quadratic equation and state the dimensions of the bed.",2,["(x − 3)(x − 7) = 0 so x = 3 or 7 (1)","3 m by 7 m (1)"],"A","3 m by 7 m"),
       P(["Show","Justify"],"A second bed also has perimeter 20 m but an area of 30 m². Show that no such rectangle exists.",2,["x² − 10x + 30 = 0 has discriminant 100 − 120 (1)","= −20 < 0 so there is no real solution (1)"],"C","Discriminant −20")], sub="Simultaneous equations")
    PP(S,T,"Algebra","HARD",
      "A designer in Cape Town compares two glass panels. The area of panel A is (x² − 9) square units and the area of panel B is (x² + 6x + 9) square units, where x > 3.",
      [P("Factorise","Factorise x² − 9.",1,["(x − 3)(x + 3)"],"A","(x − 3)(x + 3)"),
       P("Factorise","Factorise x² + 6x + 9.",1,["(x + 3)²"],"A","(x + 3)²"),
       P("Simplify","Hence simplify (x² − 9)/(x² + 6x + 9) fully.",2,["(x − 3)(x + 3) ÷ (x + 3)(x + 3)","(x − 3)/(x + 3)"],"A","(x − 3)/(x + 3)"),
       P("Calculate","Calculate the ratio of the areas A : B when x = 5, giving the ratio in the form 1 : n.",1,["2/8 = 1/4 so 1 : 4"],"A","1 : 4"),
       P("Explain","Explain why the expression (x − 3)/(x + 3) cannot be used when x = −3.",2,["The denominator would be zero (1)","Division by zero is undefined (1)"],"C","Division by zero")], sub="Algebraic fractions")
    f10=5000*1.06**10
    PP(S,T,"Number","HARD",
      "A grandparent in Auckland places 5 000 dollars in a trust fund for a child's university education. The fund pays 6% interest per year, compounded annually, and nothing is withdrawn.",
      [P("Calculate","Calculate the value of the fund after 10 years, to the nearest cent.",2,["5 000 × 1.06¹⁰",f"${f10:,.2f}"],"A",f"${f10:,.2f}"),
       P("Determine","Determine the least whole number of years after which the fund first exceeds 10 000 dollars. Show your trials.",3,["1.06¹¹ = 1.898 (value $9 491.. < 10 000) (1)","1.06¹² = 2.012 (value $10 060.. > 10 000) (1)","12 years (1)"],"C","12 years"),
       P("Show","The grandparent considers 9% interest. Show that the fund then roughly doubles in 8 years.",2,["1.09⁸ = 1.9926… (1)","≈ 2 so 5 000 becomes ≈ $9 963 (accept approximately 10 000) (1)"],"C","1.09⁸ ≈ 1.99")], sub="Compound interest")
    orig=41000/0.94**3; tot=(1-0.94**3)*100
    PP(S,T,"Number","HARD",
      "A fisheries biologist in the Baltic Sea region records that the number of perch in a lake falls by 6% each year. After 3 years of decline there are 41 000 perch in the lake.",
      [P("State","State the yearly multiplier.",1,["0.94"],"A","0.94"),
       P("Calculate","Calculate the number of perch 3 years ago, to the nearest hundred.",3,["Original × 0.94³ = 41 000 (1)","41 000 ÷ 0.94³ (1)",f"{round(orig,-2):,.0f} (accept {orig:,.0f}) (1)"],"A",f"{round(orig,-2):,.0f}"),
       P("Calculate","Calculate the number of perch expected in 2 more years, to the nearest hundred.",2,["41 000 × 0.94²","36 200"],"A","36 200"),
       P(["Select","Justify"],"Select the total percentage fall over the 3 years. A: 18%   B: 16.9%   C: 17.0%   D: 6%. Justify your choice.",2,["B selected","1 − 0.94³ = 1 − 0.831 = 0.169, which is 16.9% (the falls do not simply add as 3 × 6%)"],"C","B: 16.9%")], sub="Compound interest")
    PP(S,T,"Algebra","HARD",
      "A lens in a camera obeys the formula 1/f = 1/u + 1/v, where f is the focal length, u the distance from the object to the lens and v the distance from the lens to the image, all in centimetres.",
      [P("Calculate","Calculate f when u = 30 and v = 6.",2,["1/f = 1/30 + 1/6 = 6/30","f = 5 cm"],"A","5 cm"),
       P("Rearrange","Rearrange the formula to make v the subject.",3,["1/v = 1/f − 1/u (1)","1/v = (u − f)/(uf) (1)","v = uf/(u − f) (1)"],"A","v = uf/(u − f)"),
       P("Calculate","Calculate v when u = 20 and f = 8, to 3 significant figures.",1,["160 ÷ 12 = 13.3 cm"],"A","13.3 cm"),
       P("Explain","Explain why u cannot equal f in your formula for v.",1,["The denominator u − f would be zero so v is undefined"],"C","Division by zero")], sub="Rearranging formulae")
    PP(S,T,"Number","HARD",
      "A photographer in Prague studies how the brightness I (in lux) of a lamp varies with the distance d (in metres) from it. The brightness is inversely proportional to the square of the distance, so I = k/d². At 2 m the brightness is 45 lux.",
      [P("Calculate","Calculate the value of k.",2,["45 = k ÷ 4","k = 180"],"A","180"),
       P("Calculate","Calculate the brightness at 5 m.",1,["7.2 lux"],"A","7.2 lux"),
       P("Calculate","Calculate the distance at which the brightness is 20 lux.",2,["d² = 180 ÷ 20 = 9","d = 3 m"],"A","3 m"),
       P(["Explain","Justify"],"The photographer triples the distance from the lamp. State what happens to the brightness and justify your answer.",2,["The brightness is divided by 9 (1)","1/(3d)² = 1/(9d²) (1)"],"C","Divided by 9")], sub="Proportion")
    PP(S,T,"Algebra","HARD",
      "At a mental-arithmetic competition in Sofia, contestants are taught to use factorising to make hard calculations easy. One of the challenges is to work out 1 003² − 997² without a calculator.",
      [P("Factorise","Factorise x² − y².",1,["(x + y)(x − y)"],"A","(x + y)(x − y)"),
       P("Hence","Hence evaluate 1 003² − 997² without a calculator.",2,["(1003 + 997)(1003 − 997) = 2000 × 6","12 000"],"A","12 000"),
       P("Factorise","Factorise 2ax + 2ay − bx − by by grouping.",2,["2a(x + y) − b(x + y) (1)","(x + y)(2a − b) (1)"],"A","(x + y)(2a − b)"),
       P("Evaluate","Evaluate your factorised expression when x = 7.5, y = 2.5, a = 3 and b = 4.",1,["10 × 2 = 20"],"A","20")], sub="Factorising")
    PP(S,T,"Number","HARD",
      "A choir in Reykjavik has altos and sopranos in the ratio 3 : 5. After 12 new singers join each section, the ratio of altos to sopranos becomes 5 : 7. Let the original numbers be 3k altos and 5k sopranos.",
      [P("Write","Write expressions for the numbers of altos and sopranos after the new singers join.",1,["3k + 12 and 5k + 12"],"A","3k + 12, 5k + 12"),
       P("Form","Show that this leads to the equation 7(3k + 12) = 5(5k + 12).",1,["(3k + 12)/(5k + 12) = 5/7 then cross-multiply"],"A","7(3k + 12) = 5(5k + 12)"),
       P("Solve","Solve the equation to find k.",3,["21k + 84 = 25k + 60 (1)","24 = 4k (1)","k = 6 (1)"],"A","k = 6"),
       P("Calculate","Calculate the number of singers in the choir now.",1,["30 + 42 = 72"],"A","72")], sub="Ratio and equations")
    PP(S,T,"Algebra","HARD",
      "A festival organiser in Edinburgh plans w workshops. To keep the programme lively she needs 3w − 5 > 7. To stay within budget she needs 2w + 1 ≤ 17. The number of workshops must be a whole number.",
      [P("Solve","Solve each inequality.",2,["w > 4","w ≤ 8"],"A","w > 4 and w ≤ 8"),
       P("List","List all the whole numbers of workshops that satisfy both inequalities.",2,["5, 6, 7, 8 (2 marks; 1 mark if one error)"],"A","5, 6, 7, 8"),
       P("Calculate","Calculate the sum of these whole numbers.",1,["26"],"A","26"),
       P("Solve","Solve −2x ≥ 10 and explain what happens to the inequality sign.",2,["x ≤ −5 (1)","The sign reverses when dividing by a negative number (1)"],"C","x ≤ −5")], sub="Inequalities")
    PP(S,T,"Number","HARD",
      "A camera on a weather satellite takes images of 2.4 × 10⁷ pixels each. It takes 5 images every second. The on-board storage can hold 1.5 × 10¹³ pixels.",
      [P("Calculate","Calculate the number of pixels recorded each second, in standard form.",1,["1.2 × 10⁸"],"A","1.2 × 10⁸"),
       P("Calculate","Calculate the number of pixels recorded each hour, in standard form.",2,["1.2 × 10⁸ × 3600","4.32 × 10¹¹"],"A","4.32 × 10¹¹"),
       P("Calculate","Calculate the number of complete hours before the storage is full.",2,["1.5 × 10¹³ ÷ 4.32 × 10¹¹ = 34.7…","34 hours"],"A","34 hours"),
       P("Calculate","Calculate the percentage of the storage used in one hour.",2,["4.32 × 10¹¹ ÷ 1.5 × 10¹³","2.88%"],"A","2.88%")], sub="Standard form")
    PP(S,T,"Number","HARD",
      "An online seller in Warsaw raises the price of a backpack by 20%, then advertises a 20% discount on the new price. The final price is 288 zloty.",
      [P("Show","Show that the final price is 96% of the original price.",2,["1.2 × 0.8","0.96"],"A","1.2 × 0.8 = 0.96"),
       P("Calculate","Calculate the original price.",2,["288 ÷ 0.96","300 zloty"],"A","300 zloty"),
       P("Calculate","Calculate the percentage increase needed to take the final price back to the original price, to 3 significant figures.",2,["12 ÷ 288 × 100","4.17%"],"A","4.17%"),
       P("Explain","Explain why a 20% increase followed by a 20% decrease does not return the original price.",1,["The 20% decrease is taken from the larger (increased) price so it is a bigger amount than the increase"],"C","Different base values")], sub="Percentage change")
    PP(S,T,"Number","HARD",
      "A rumour spreads through a school in Dunedin. The number of students who know the rumour after t hours is N = 3 × 2^t. The teacher later sets two more index equations for practice.",
      [P("Calculate","Calculate N when t = 4.",1,["48"],"A","48"),
       P("Solve","Calculate the time when 768 students know the rumour.",2,["2^t = 256","t = 8 hours"],"A","8 hours"),
       P("Solve","Solve 3^x = 1/27.",2,["1/27 = 3⁻³ (1)","x = −3 (1)"],"A","x = −3"),
       P("Solve","Solve 4^x = 8.",2,["2^(2x) = 2³ (1)","x = 1.5 (1)"],"A","x = 1.5")], sub="Indices")
    PP(S,T,"Algebra","HARD",
      "A market stall in Valencia sells lattes and cakes. Three lattes and two cakes cost €19.10. Two lattes and five cakes cost €27.95. Let a latte cost €l and a cake cost €c.",
      [P("Write","Write two equations in l and c.",2,["3l + 2c = 19.10","2l + 5c = 27.95"],"A","3l + 2c = 19.10; 2l + 5c = 27.95"),
       P("Solve","Use elimination to find the cost of a latte and the cost of a cake.",4,["Multiply to equal coefficients (e.g. ×2 and ×3) (1)","Subtract to eliminate one variable (1)","c = 4.15 (1)","l = 3.60 (1)"],"A","l = €3.60, c = €4.15"),
       P("Calculate","Calculate the cost of 4 lattes and 3 cakes.",1,["14.40 + 12.45 = €26.85"],"A","€26.85")], sub="Simultaneous equations")
    PP(S,T,"Number","HARD",
      "In the invented country of Veldia, income tax is charged in bands: the first 12 000 zeds earn no tax, income from 12 000 to 40 000 zeds is taxed at 20%, and income above 40 000 zeds is taxed at 40%.",
      [P("Calculate","Calculate the tax paid by a person who earns 55 000 zeds.",3,["20% of 28 000 = 5 600 (1)","40% of 15 000 = 6 000 (1)","11 600 zeds (1)"],"A","11 600 zeds"),
       P("Calculate","Calculate the tax in part (a) as a percentage of the income, to 3 significant figures.",1,["21.1%"],"A","21.1%"),
       P("Calculate","Another person pays 15 600 zeds tax. Calculate their income.",3,["15 600 − 5 600 = 10 000 taxed at 40% (1)","10 000 ÷ 0.4 = 25 000 above 40 000 (1)","65 000 zeds (1)"],"C","65 000 zeds")], sub="Percentages")
