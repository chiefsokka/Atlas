import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part as P
def run():
    S="Standard Mathematics"; T="A-SET"
    v=8000*1.045**6; i=v-8000; si=8000*0.045*6
    PP(S,T,"Number","MEDIUM",
      "A village energy co-operative in Gujarat borrows 8 000 dollars to buy solar panels. The lender charges interest at 4.5% per year, compounded annually, and the loan is repaid in one payment after 6 years.",
      [P("State","State the yearly multiplier for 4.5% compound interest.",1,["1.045"],"A","1.045"),
       P("Calculate","Calculate the amount to be repaid after 6 years, to the nearest cent.",2,["8 000 × 1.045⁶","$"+f"{v:,.2f}"],"A","$"+f"{v:,.2f}"),
       P("Calculate","Calculate the amount of interest charged over the 6 years.",1,["$"+f"{i:,.2f}"+" (ECF)"],"A","$"+f"{i:,.2f}"),
       P(["Select","Justify"],"Simple interest at 4.5% for 6 years would give a smaller repayment. Select the reason. A: simple interest is calculated on the original loan only   B: simple interest has a higher rate   C: compound interest is charged once only. Justify your choice.",2,["A selected","With compound interest the interest from earlier years is added to the balance and earns interest itself"],"A","A")], sub="Compound interest")
    PP(S,T,"Number","MEDIUM",
      "A camera shop in Cape Town reduces all prices by 12% in a sale. A camera now costs R3 300 in the sale. In South Africa, a sales tax (VAT) of 15% is included in the price shown on the label.",
      [P("State","State the percentage of the original price that a customer pays in the sale.",1,["88%"],"A","88%"),
       P("Calculate","Calculate the original price of the camera.",2,["3300 ÷ 0.88","R3 750"],"A","R3 750"),
       P("Explain","A student works out the original price as 3300 × 1.12 = R3 696. Explain why this method is incorrect.",2,["The 12% was taken off the original price, not off the sale price","12% of the original is not equal to 12% of the sale price (so the multiplier 1.12 does not reverse it)"],"C","12% of the original is more than 12% of the sale price"),
       P("Calculate","Calculate the sale price of the camera before VAT was added.",2,["3300 ÷ 1.15","R"+f"{3300/1.15:.2f}".replace('.',' ',0)],"A",f"R{3300/1.15:.2f}")], sub="Percentages")
    inc=(1450-1250)/1250*100; n=1450*0.92
    PP(S,T,"Number","MEDIUM",
      "A tea estate in Darjeeling harvested 1 250 kg of leaf in 2023 and 1 450 kg in 2024. Because of a dry season, the harvest in 2025 fell by 8% compared with 2024.",
      [P("Calculate","Calculate the increase in the harvest from 2023 to 2024.",1,["200 kg"],"A","200 kg"),
       P("Calculate","Calculate the percentage increase from 2023 to 2024.",2,["200 ÷ 1250 × 100","16%"],"A","16%"),
       P("Calculate","Calculate the harvest in 2025.",2,["1450 × 0.92","1 334 kg"],"A","1 334 kg"),
       P("Calculate","Calculate the overall percentage change in the harvest from 2023 to 2025.",2,["(1334 − 1250) ÷ 1250 × 100","6.72% increase (accept 6.7%)"],"A","6.72% increase")], sub="Percentage change")
    PP(S,T,"Number","MEDIUM",
      "A builder repairing a retaining wall in the Andes mixes cement, sand and gravel by volume. The standard mix is cement : sand : gravel = 1 : 2 : 4, and she needs 3.5 cubic metres of mixture.",
      [P("Calculate","Calculate the volume of cement, sand and gravel in the 3.5 cubic metres.",2,["3.5 ÷ 7 = 0.5 (1)","0.5, 1 and 2 cubic metres (1)"],"A","0.5, 1, 2 m³"),
       P("Calculate","The builder uses 15 buckets of sand in a smaller batch. Calculate the number of buckets of gravel.",1,["30"],"A","30"),
       P(["Select","Justify"],"A stronger mix has a greater fraction of cement. Select the mix that is strongest. A: 1 : 2 : 4   B: 1 : 3 : 5   C: 2 : 3 : 7   D: 1 : 1 : 6. Justify your choice using fractions.",3,["C selected","Cement fractions 1/7, 1/9, 2/12 and 1/8 (accept decimals 0.143, 0.111, 0.167, 0.125)","2/12 = 0.167 is the largest"],"C","C")], sub="Ratio")
    PP(S,T,"Number","MEDIUM",
      "A laboratory in Uppsala monitors dust in a clean room. One dust particle has a mass of 2.5 × 10⁻⁹ g. A filter collects 6.4 × 10⁵ particles in one day.",
      [P("Calculate","Calculate the total mass of the particles collected in one day. Give your answer in standard form.",2,["6.4 × 10⁵ × 2.5 × 10⁻⁹","1.6 × 10⁻³ g"],"A","1.6 × 10⁻³ g"),
       P("Calculate","Calculate the number of particles in 1 g, in standard form.",2,["1 ÷ 2.5 × 10⁻⁹","4 × 10⁸"],"A","4 × 10⁸"),
       P("Convert","Write your answer to part (a) in milligrams.",1,["1.6 mg"],"A","1.6 mg"),
       P("Calculate","A second filter collects 3.2 × 10⁻³ g of dust. Calculate the total mass collected by both filters, in standard form.",2,["1.6 × 10⁻³ + 3.2 × 10⁻³","4.8 × 10⁻³ g"],"A","4.8 × 10⁻³ g")], sub="Standard form")
    PP(S,T,"Number","MEDIUM",
      "A traveller from London changes £400 into Japanese yen before a trip. The exchange rate used at the airport is £1 = ¥187.5 (an invented rate for this question), and the airport takes a commission of 2.5% of the yen received.",
      [P("Calculate","Calculate the yen received before commission.",1,["¥75 000"],"A","¥75 000"),
       P("Calculate","Calculate the amount of yen after the commission is taken.",2,["75 000 × 0.975 (accept 75 000 − 1 875)","¥73 125"],"A","¥73 125"),
       P("Calculate","A bowl of ramen costs ¥1 150. Calculate its cost in pounds, using the rate £1 = ¥187.5, to the nearest penny.",2,["1150 ÷ 187.5","£6.13"],"A","£6.13"),
       P("Compare","An online service offers £1 = ¥185 with no commission. Calculate the yen received for £400 and state whether the online service is better.",2,["¥74 000 (1)","Online service gives ¥875 more, so it is better (1)"],"C","¥74 000; online better")], sub="Exchange rates")
    PP(S,T,"Algebra","MEDIUM",
      "An orchard café in Porto is building a rectangular courtyard. The width is x metres and the length is (x + 7) metres. The courtyard has an area of 144 m².",
      [P("Show","Show that x² + 7x − 144 = 0.",2,["x(x + 7) = 144","x² + 7x − 144 = 0"],"A","x² + 7x − 144 = 0"),
       P("Factorise","Factorise x² + 7x − 144.",2,["Numbers with product −144 and sum 7: 16 and −9 (1)","(x + 16)(x − 9) (1)"],"A","(x + 16)(x − 9)"),
       P(["Solve","Justify"],"Solve the equation and state the width of the courtyard. Justify why one solution is rejected.",2,["x = 9 or x = −16 (1)","Width 9 m; −16 rejected because a length cannot be negative (1)"],"C","x = 9 m"),
       P("Calculate","Calculate the perimeter of the courtyard.",1,["2(9 + 16) = 50 m"],"A","50 m")], sub="Factorising")
    PP(S,T,"Algebra","MEDIUM",
      "A pharmacist in Accra writes on a label that the number of tablets per day, d, must satisfy 5 ≤ 3d − 4 < 20. Patients may only take a whole number of tablets.",
      [P("Solve","Solve the inequality 5 ≤ 3d − 4 < 20.",3,["9 ≤ 3d (1)","3d < 24 (1)","3 ≤ d < 8 (1)"],"A","3 ≤ d < 8"),
       P("List","List all the whole numbers of tablets that are allowed.",1,["3, 4, 5, 6, 7"],"A","3, 4, 5, 6, 7"),
       P(["Select","Justify"],"Select the number line for the solution. A: closed circle at 3 and open circle at 8   B: open circle at 3 and closed circle at 8   C: closed circles at both 3 and 8   D: open circles at both 3 and 8. Justify your choice.",2,["A selected","3 is included (≤) so closed; 8 is not included (<) so open"],"C","A")], sub="Inequalities")
    a=(0-625)/(2*500); u=math.sqrt(16+60)
    PP(S,T,"Algebra","MEDIUM",
      "Engineers on a metro line in Santiago model braking using the formula v² = u² + 2as, where u is the initial speed, v the final speed, a the acceleration and s the distance (all in metres and seconds).",
      [P("Rearrange","Make a the subject of the formula.",2,["2as = v² − u²","a = (v² − u²) ÷ 2s"],"A","a = (v² − u²)/(2s)"),
       P("Calculate","A train slows from u = 25 m/s to v = 0 m/s over s = 500 m. Calculate the acceleration.",2,["(0 − 625) ÷ 1000","−0.625 m/s²"],"A","−0.625 m/s²"),
       P("Rearrange","Make u the subject of the formula.",2,["u² = v² − 2as (1)","u = √(v² − 2as) (1)"],"A","u = √(v² − 2as)"),
       P("Calculate","Calculate u when v = 4, a = −0.5 and s = 60, to 3 significant figures.",2,["√(16 + 60) = √76","8.72 m/s"],"A","8.72 m/s")], sub="Rearranging formulae")
    PP(S,T,"Algebra","MEDIUM",
      "A farmer in Wales is building a rectangular pen for goats. The perimeter is 46 m and the length l is 5 m more than the width w. Fencing costs €12.50 per metre.",
      [P("Write","Write two equations in l and w.",2,["2l + 2w = 46 (accept l + w = 23)","l = w + 5"],"A","2l + 2w = 46; l = w + 5"),
       P("Solve","Solve the equations by substitution to find l and w.",3,["(w + 5) + w = 23 (1)","w = 9 (1)","l = 14 (1)"],"A","w = 9 m, l = 14 m"),
       P("Calculate","Calculate the area of the pen.",1,["126 m²"],"A","126 m²"),
       P("Calculate","Calculate the cost of the fencing.",1,["46 × 12.50 = €575"],"A","€575")], sub="Simultaneous equations")
    PP(S,T,"Number","MEDIUM",
      "The power P kilowatts produced by a wind turbine in Denmark is directly proportional to the cube of the wind speed v metres per second, so P = kv³. At a wind speed of 6 m/s the turbine produces 54 kW.",
      [P("Calculate","Calculate the value of k.",2,["54 = k × 216","k = 0.25"],"A","0.25"),
       P("Calculate","Calculate the power at a wind speed of 10 m/s.",1,["250 kW"],"A","250 kW"),
       P(["Calculate","Justify"],"The wind speed doubles. State how many times greater the power becomes and justify your answer.",2,["8 times greater (1)","(2v)³ = 8v³ so P is multiplied by 2³ = 8 (1)"],"C","8 times"),
       P("Calculate","Calculate the wind speed when the power is 432 kW.",2,["v³ = 1728","v = 12 m/s"],"A","12 m/s")], sub="Proportion")
    PP(S,T,"Algebra","MEDIUM",
      "A trail runner in the Dolomites plans a two-stage run. With a planning formula, stage 1 takes (x + 3)/2 hours and stage 2 takes (x − 1)/3 hours, where x is a planning number. Stage 1 takes 4 hours longer than stage 2.",
      [P("Write","Write an equation in x using this information.",1,["(x + 3)/2 − (x − 1)/3 = 4"],"A","(x + 3)/2 − (x − 1)/3 = 4"),
       P("Show","Show that the equation simplifies to x + 11 = 24.",3,["Multiply every term by 6 (1)","3(x + 3) − 2(x − 1) = 24 (1)","3x + 9 − 2x + 2 = 24 so x + 11 = 24 (1)"],"A","x + 11 = 24"),
       P("Solve","Solve the equation.",1,["x = 13"],"A","13"),
       P("Calculate","Calculate the time for each stage and check that they differ by 4 hours.",2,["Stage 1 = 8 h and stage 2 = 4 h (1)","8 − 4 = 4 (1)"],"C","8 h and 4 h")], sub="Equations")
    PP(S,T,"Number","MEDIUM",
      "A hobbyist in Hamburg uses a 3D printer. A spool holds 12.4 m of filament, measured to 1 decimal place. Each print uses 0.8 m of filament, measured to 1 decimal place.",
      [P("State","State the lower bound and upper bound of the length on the spool.",2,["12.35 m (1)","12.45 m (1)"],"A","12.35 m and 12.45 m"),
       P("Calculate","Calculate the number of prints that can be guaranteed from one spool.",3,["Lower bound of spool 12.35 and upper bound of print 0.85 (1)","12.35 ÷ 0.85 = 14.5… (1)","14 prints (1)"],"A","14"),
       P("Calculate","Using the values 12.4 and 0.8 as given, calculate the whole number of prints.",1,["12.4 ÷ 0.8 = 15.5 so 15"],"A","15"),
       P("Explain","Explain why the answer to part (b) is less than the answer to part (c).",2,["The measurements are rounded, so the true values could differ","Part (b) uses the worst case (smallest spool and largest print) to guarantee the number"],"C","Worst-case bounds")], sub="Estimation and bounds")
    d=18000*0.85**3
    PP(S,T,"Number","MEDIUM",
      "An electric delivery van bought in Oslo for 18 000 euros loses 15% of its value at the end of each year.",
      [P("State","State the multiplier for a 15% decrease.",1,["0.85"],"A","0.85"),
       P("Calculate","Calculate the value of the van after 3 years.",2,["18 000 × 0.85³",f"€{d:,.2f}"],"A",f"€{d:,.2f}"),
       P("Calculate","Calculate the total loss in value after 3 years.",1,[f"€{18000-d:,.2f} (ECF)"],"A",f"€{18000-d:,.2f}"),
       P("Determine","Determine the number of whole years after which the van is first worth less than half its original value. Show your working.",2,["0.85⁴ = 0.522 (still more than 0.5) (1)","0.85⁵ = 0.444 so 5 years (1)"],"C","5 years")], sub="Depreciation")
    PP(S,T,"Algebra","MEDIUM",
      "A kite maker in Ahmedabad cuts a triangular sail with sides of lengths (2x + 1) cm, (3x − 4) cm and (x + 7) cm. Two of the sides, (2x + 1) and (3x − 4), are equal in length.",
      [P("Solve","Form and solve an equation to find x.",2,["2x + 1 = 3x − 4","x = 5"],"A","x = 5"),
       P("Calculate","Calculate the length of each side of the sail.",2,["11 cm and 11 cm (1)","12 cm (1)"],"A","11, 11, 12 cm"),
       P("Calculate","Calculate the perimeter.",1,["34 cm"],"A","34 cm"),
       P("Show","Show that these three lengths can form a triangle.",2,["Two shorter sides added: 11 + 11 = 22 (1)","22 > 12, so the sum of any two sides is greater than the third (1)"],"C","11 + 11 > 12")], sub="Equations")
