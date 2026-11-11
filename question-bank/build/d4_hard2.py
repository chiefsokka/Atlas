from d4_common import *
d=math.degrees; rad=math.radians

# H4 shipping cosine rule
AC=math.sqrt(420**2+310**2-2*420*310*math.cos(rad(100)))
Ang=d(math.asin(math.sin(rad(100))*310/AC)); brg=70+Ang
Q("Geometry and trigonometry","HARD",GS,
"A cargo ship sails from port A to port B, a distance of 420 km on a bearing of 070°. It then sails from B to port C, a distance of 310 km on a bearing of 150°. Port B is where half of the cargo is unloaded. The ship burns fuel that produces 0.35 tonnes of CO₂ for every kilometre travelled.",
[P("Show that","Show that angle ABC = 100°.",2,["Bearing of A from B = 070° + 180° = 250° (1)","250° − 150° = 100° (1)"],"D","100°"),
 P("Calculate","Calculate the direct distance AC, correct to 3 significant figures.",3,["AC² = 420² + 310² − 2 × 420 × 310 × cos 100° (1)",f"AC² = {AC**2:.0f} (1)",f"AC = {AC:.0f} = {AC:.3g} km (1)"],"D",f"{AC:.3g} km"),
 P("Calculate","Calculate angle BAC, correct to 1 decimal place.",2,["sin A ÷ 310 = sin 100° ÷ AC (1)",f"A = {Ang:.1f}° (1)"],"D",f"{Ang:.1f}°"),
 P("Calculate","Hence find the bearing of C from A, correct to the nearest degree.",2,[f"070° + {Ang:.1f}° (1)",f"{round(brg):03d}° (1)"],"D",f"{round(brg):03d}°"),
 P("Calculate","Calculate the CO₂ saved by sailing directly from A to C instead of via B.",3,[f"Via B: 730 km (1)",f"Direct: {AC:.0f} km, saving {730-AC:.0f} km (1)",f"{(730-AC)*0.35:.0f} tonnes (1)"],"D",f"{(730-AC)*0.35:.0f} tonnes"),
 P("Justify","A shipping manager suggests the ship should skip port B to save CO₂. Justify whether this is a good decision, considering the sustainability and fairness of trade.",3,["Saving is about the amount calculated, a large reduction (1)","B's businesses lose trade and port workers lose jobs / cargo for B would not be delivered (1)","A balanced judgement, e.g. keep B for the half-load and look for fuel-saving alternatives (1)"],"C","Balanced judgement")])

# H5 loan
B=lambda n:60000-40000*1.02**n
n21=math.ceil(math.log(1.5)/math.log(1.02)); last=B(20)*1.02
tot=20*1200+last; eff=(1.02**12-1)*100
Q("Sequences and series","HARD",FD,
"A microfinance bank lends a farmer in Peru 20 000 soles. Interest of 2% is added to the outstanding balance at the end of each month, and then the farmer makes a repayment of 1 200 soles. Let Bₙ be the balance owed after n monthly repayments, so B₀ = 20 000.",
[P("Calculate","Calculate B₁ and B₂.",2,["B₁ = 20 000 × 1.02 − 1 200 = 19 200 (1)","B₂ = 19 200 × 1.02 − 1 200 = 18 384 (1)"],"D","19 200; 18 384"),
 P("Write","Write a recurrence relation for Bₙ in terms of Bₙ₋₁.",1,["Bₙ = 1.02Bₙ₋₁ − 1 200 (1)"],"D","Bₙ = 1.02Bₙ₋₁ − 1200"),
 P("Show that","The solution of the recurrence is Bₙ = 60 000 − 40 000 × 1.02ⁿ. Show that this formula gives B₂ = 18 384.",2,["1.02² = 1.0404 (1)","60 000 − 40 000 × 1.0404 = 18 384 (1)"],"D","18 384"),
 P("Calculate","Use logarithms to find the smallest number of repayments needed to clear the debt.",3,["60 000 − 40 000 × 1.02ⁿ ≤ 0, 1.02ⁿ ≥ 1.5 (1)","n ≥ log 1.5 ÷ log 1.02 = 20.5 (1)",f"{n21} repayments (1)"],"D",f"{n21}"),
 P("Calculate","The final repayment is smaller than 1 200 soles. Calculate its value, correct to the nearest sol.",3,[f"B₂₀ = {B(20):.2f} (1)",f"Interest added: × 1.02 = {last:.2f} (1)",f"{round(last)} soles (1)"],"D",f"{round(last)} soles"),
 P("Calculate","Calculate the total amount repaid and the total interest paid, to the nearest sol.",2,[f"Total = 20 × 1 200 + {round(last)} = {round(tot)} soles (1)",f"Interest = {round(tot-20000)} soles (1)"],"D",f"{round(tot)}; {round(tot-20000)}"),
 P("Justify","The bank advertises \"only 2% interest\". Justify whether this description is fair to borrowers, using the equivalent yearly interest rate.",3,[f"1.02¹² = {1.02**12:.4f} (1)",f"Equivalent yearly rate about {eff:.1f}% (1)","2% is per month, so the advert can mislead; a fairer description states the annual rate (1)"],"C",f"{eff:.1f}% per year")])

# H6 conditional probability
Q("Statistics and probability","HARD",FD,
"A charity surveyed 80 families in a city district about two forms of support. 48 families use the food bank (F). 35 families receive free school meals (S). 20 families use both.",
[P("Complete","Complete a Venn diagram by stating the number of families in each region: both, food bank only, school meals only, neither.",3,["Both 20 (1)","F only 28, S only 15 (1)","Neither 80 − 63 = 17 (1)"],"D","20, 28, 15, 17"),
 P("Calculate","A family is chosen at random. Find the probability that it uses the food bank but does not receive free school meals.",2,["28 ÷ 80 (1)","0.35 (1)"],"D","0.35"),
 P("Calculate","Find the probability that a family uses the food bank, given that it receives free school meals.",2,["P(F | S) = 20 ÷ 35 (1)","4/7 = 0.571 (1)"],"D","0.571"),
 P("Show that","Show that using the food bank and receiving school meals are not independent events.",3,["P(F) = 0.6 and P(S) = 0.4375 (1)","P(F) × P(S) = 0.2625 (1)","P(F ∩ S) = 0.25 ≠ 0.2625, so not independent (1)"],"D","Not independent"),
 P("Calculate","Three of the 35 families receiving school meals are chosen at random without replacement. Find the probability that all three use the food bank, correct to 3 significant figures.",3,["20/35 × 19/34 × 18/33 (1)","= 6 840 ÷ 39 270 (1)",f"{6840/39270:.3f} (1)"],"D",f"{6840/39270:.3f}"),
 P("Justify","The charity can only phone one group to offer a new support programme. Justify whether it should contact families who receive school meals or those who do not, using probabilities.",3,["P(F | S) = 0.571 and P(F | not S) = 28 ÷ 45 = 0.622 (1)","Families without school meals use the food bank at a higher rate (1)","A justified choice linked to need, noting school-meal families may need different support (1)"],"C","Reasoned choice")])

# H7 remittances
mid=56.60
A=(500-8)*56.10; Bq=500*(1-0.025)*56.40; Cq=500*55.40; M=500*mid
Q("Number","HARD",FD,
"A worker in Qatar sends 500 US dollars (USD) home each month to her family in the Philippines. The mid-market exchange rate is 1 USD = 56.60 Philippine pesos (PHP). Three services are available.\nService | Fee | Exchange rate used\nA | 8 USD taken from the 500 USD | 1 USD = 56.10 PHP\nB | 2.5% of 500 USD taken before exchange | 1 USD = 56.40 PHP\nC | no fee | 1 USD = 55.40 PHP",
[P("Calculate","Calculate the pesos received using each service.",4,[f"A: 492 × 56.10 = {A:,.1f} PHP (1)".replace(","," "),f"B: fee 12.50, so 487.50 × 56.40 = {Bq:,.0f} PHP (1)".replace(","," "),f"C: 500 × 55.40 = {Cq:,.0f} PHP (1)".replace(","," "),"All three amounts calculated correctly (1)"],"D",f"A {A:,.1f}; B {Bq:,.0f}; C {Cq:,.0f}".replace(","," ")),
 P("Calculate","Calculate how many pesos she would receive at the mid-market rate, and the percentage lost to service A, correct to 2 decimal places.",3,[f"500 × 56.60 = {M:,.0f} PHP (1)".replace(","," "),f"Loss {M-A:,.1f} PHP (1)".replace(","," "),f"{(M-A)/M*100:.2f}% (1)"],"D",f"{(M-A)/M*100:.2f}%"),
 P("Select","Select the service which gives her family the most pesos: A, B or C. Justify your choice.",2,["C (1)","Gives the greatest amount, 27 700 PHP (1)"],"C","C"),
 P("Calculate","Calculate how many extra pesos her family receives in one year using the best service rather than B.",2,[f"Extra per month {Cq-Bq:,.0f} (1)".replace(","," "),f"× 12 = {12*(Cq-Bq):,.0f} PHP (1)".replace(","," ")],"D",f"{12*(Cq-Bq):,.0f} PHP".replace(","," ")),
 P("Calculate","The family saves 10% of the amount they receive each month in an account earning 3.2% interest per year, compounded annually. Calculate the value of one month's savings, using the best service, after 5 years, to the nearest peso.",3,[f"10% of {Cq:,.0f} = {Cq*0.1:,.0f} PHP (1)".replace(","," "),"× 1.032⁵ (1)",f"{Cq*0.1*1.032**5:,.0f} PHP (1)".replace(","," ")],"D",f"{Cq*0.1*1.032**5:,.0f} PHP".replace(","," ")),
 P("Comment","Comment on why the best service in this situation might not be the cheapest-looking one, and on the fairness of such costs for low-income migrant workers.",3,["Service C advertises 'no fee' but loses money through the exchange rate (1)","Costs are hidden in the rate, so comparison needs the final amount received (1)","These costs reduce the income of families depending on remittances, and fall hardest on low earners (1)"],"C","Hidden costs")])

# H8 supplier quadratic vs linear
disc=400**2-4*7500; r1=(400-math.sqrt(disc))/2; r2=(400+math.sqrt(disc))/2
Q("Algebra","HARD",FD,
"A rural water board in Tamil Nadu compares two ways to supply a village. A borehole system costs C₁ = 0.002x² + 0.5x + 20 US dollars per month for x cubic metres of water. Buying from a pipeline costs C₂ = 1.3x + 5 US dollars per month. The village uses between 0 and 500 cubic metres per month.",
[P("Calculate","Calculate the cost of each system for 100 cubic metres in a month.",2,["C₁ = 20 + 50 + 20 = 90 USD (1)","C₂ = 130 + 5 = 135 USD (1)"],"D","90; 135"),
 P("Show that","Show that C₁ = C₂ leads to x² − 400x + 7 500 = 0.",2,["0.002x² + 0.5x + 20 = 1.3x + 5 (1)","0.002x² − 0.8x + 15 = 0, × 500 gives x² − 400x + 7 500 = 0 (1)"],"D","Shown"),
 P("Solve","Solve x² − 400x + 7 500 = 0, giving your answers correct to 1 decimal place.",3,["Uses formula or completing the square (1)",f"x = (400 ± √{disc}) ÷ 2 (1)",f"x = {r1:.1f} and x = {r2:.1f} (1)"],"D",f"{r1:.1f}; {r2:.1f}"),
 P("Determine","Hence state the range of x for which the borehole is cheaper than the pipeline.",2,["Test a value between the roots, e.g. x = 100 gives C₁ < C₂ (1)",f"{r1:.1f} < x < {r2:.1f} (1)"],"D",f"{r1:.1f} < x < {r2:.1f}"),
 P("Calculate","Find the volume at which the monthly saving from the borehole is greatest and the value of the saving.",3,["Saving S = C₂ − C₁ = −0.002x² + 0.8x − 15 (1)","x = 0.8 ÷ 0.004 = 200 (1)","S = 65 USD (1)"],"D","200 m³; 65 USD"),
 P("Justify","The village uses 150 cubic metres in a normal month but 450 cubic metres in a dry month when the borehole yield is low. Justify which system the board should choose for the village and one other factor to consider.",3,["At 150 m³ the borehole is cheaper (1)","At 450 m³ the pipeline is cheaper (1)","A decision that considers variability and another factor, e.g. reliability, ownership, upfront cost (1)"],"C","Mixed / reasoned")])
