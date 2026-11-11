from d4_common import *
import statistics as st

# E5 commuting carbon
km=18*2*5*46; car=km*170/1000; bus=km*68/1000; sav=car-bus; trees=math.ceil(sav/21)
trainkm=km*41/1000; extra_cost=(6.4-3.1)*230; extra_sav=bus-trainkm
Q("Number","EASY",GS,
"Rahul works in an office 18 km from his home and travels to work 5 days a week for 46 weeks each year, making a return journey every working day. A transport agency (illustrative figures) gives the carbon emissions per passenger for each kilometre: car 170 g, bus 68 g, train 41 g. A single tree absorbs about 21 kg of CO₂ per year. A return day ticket costs 3.10 USD by bus and 6.40 USD by train.",
[P("Calculate","Calculate the distance Rahul travels to work and back in one year.",2,["18 × 2 × 5 × 46 (1)",f"{km} km (1)"],"D",f"{km} km"),
 P("Calculate","Calculate the CO₂ produced in one year if he drives, in kilograms.",2,[f"{km} × 170 = {km*170:,} g (1)",f"{car:g} kg (1)"],"D",f"{car:g} kg"),
 P("Write","Write the amount of CO₂ in part (b) in grams in standard form.",1,["1.4076 × 10⁶ g (1)"],"D","1.4076 × 10⁶ g"),
 P("Calculate","Calculate how much CO₂ Rahul would save in a year by taking the bus instead of driving.",2,[f"Bus: {bus:g} kg (1)",f"Saving = {car:g} − {bus:g} = {sav:g} kg (1)"],"D",f"{sav:g} kg"),
 P("Calculate","Express the saving in part (d) as a percentage of the car emissions.",2,[f"{sav:g} ÷ {car:g} × 100 (1)","60% (1)"],"D","60%"),
 P("Calculate","Find the least number of trees needed to absorb the CO₂ saved in part (d) in one year.",2,[f"{sav:g} ÷ 21 = {sav/21:.1f} (1)",f"{trees} trees (1)"],"D",f"{trees}"),
 P("Justify","Rahul says, \"The train costs more, so the bus is the better choice for the environment per dollar.\" Justify whether this is correct, using the cost of each extra kilogram of CO₂ saved by the train compared with the bus (230 working days).",4,[f"Train emissions {trainkm:.2f} kg, so extra saving over bus {extra_sav:.2f} kg (1)",f"Extra ticket cost (6.40 − 3.10) × 230 = {extra_cost:.0f} USD (1)",f"{extra_cost:.0f} ÷ {extra_sav:.2f} = {extra_cost/extra_sav:.2f} USD per extra kg (1)","A valid judgement using the figure, e.g. bus gives large saving at no extra cost, train adds saving at a high cost per kg; accept either choice if justified (1)"],"C","Judgement with figures")])

# E6 canteen waste
kg=[42,35,28,31,54]; tot=sum(kg)
Q("Statistics and probability","EASY",GS,
"A school canteen in Nairobi weighs the food left on plates at the end of each school day. The waste for one week was: Monday 42 kg, Tuesday 35 kg, Wednesday 28 kg, Thursday 31 kg, Friday 54 kg. The canteen prepares 400 meals each day. Disposing of waste costs 1.35 USD per kilogram.",
[P("Calculate","Calculate the total mass of food waste for the week.",1,[f"{tot} kg (1)"],"D",f"{tot}"),
 P("Calculate","Calculate the mean daily waste.",1,[f"{tot/5:g} kg (1)"],"D",f"{tot/5:g}"),
 P("Calculate","Calculate Friday's waste as a percentage of the week's total, correct to 1 decimal place.",2,[f"54 ÷ {tot} × 100 (1)",f"{54/tot*100:.1f}% (1)"],"D",f"{54/tot*100:.1f}%"),
 P("Calculate","Calculate the mean mass of waste per meal on Monday, in grams.",2,["42 000 ÷ 400 (1)","105 g (1)"],"D","105 g"),
 P("Calculate","The canteen aims to cut weekly waste by 15%. Calculate the target mass of waste for a week.",2,[f"0.85 × {tot} (1)",f"{tot*0.85:g} kg (1)"],"D",f"{tot*0.85:g} kg"),
 P("Calculate","Assuming every week of the 38-week school year is like this one, calculate the yearly disposal cost.",2,[f"{tot} × 1.35 = {tot*1.35:.2f} USD per week (1)",f"{tot*1.35*38:.2f} USD (1)"],"D",f"{tot*1.35*38:.2f} USD"),
 P("Calculate","A pie chart shows each day's share of the week's waste. Calculate the angle for Friday, correct to the nearest degree.",2,[f"54 ÷ {tot} × 360 (1)",f"{round(54/tot*360)}° (1)"],"D",f"{round(54/tot*360)}°"),
 P("Suggest","Suggest a reason, linked to the data, for the high waste on Friday, and one action the canteen could take.",3,["Friday is 54 kg, well above the daily mean of 38 kg (1)","A plausible reason, e.g. students prefer the menu less / end-of-week appetite / too large portions (1)","A realistic action that targets that cause (1)"],"C","Reason and action")])

# E7 microfinance
Pn=24000; si=Pn*0.18; tot_si=Pn+si; wk=tot_si/52
cmp=Pn*1.014**12; extra=640; net=extra-wk; wks=math.ceil(Pn/640)
Q("Number","EASY",FD,
"Amina lives in a village in Bangladesh. She borrows 24 000 taka from a microfinance group to buy a sewing machine. The group charges simple interest at 18% per year, and the loan and interest are repaid in equal weekly payments over 52 weeks. A second lender offers the same loan with compound interest at 1.4% per month for 12 months. With the machine, Amina expects to earn an extra 640 taka each week.",
[P("Calculate","Calculate the interest Amina pays on the group loan.",2,["24 000 × 0.18 × 1 (1)",f"{si:g} taka (1)"],"D",f"{si:g} taka"),
 P("Calculate","Calculate the amount of each weekly repayment, to the nearest taka.",2,[f"Total {tot_si:g} taka (1)",f"{tot_si:g} ÷ 52 = {wk:.2f} ≈ {round(wk)} taka (1)"],"D",f"{round(wk)} taka"),
 P("Calculate","Calculate the total repaid on the second lender's loan after 12 months, to the nearest taka.",3,["24 000 × 1.014¹² (1)",f"{cmp:.2f} (1)",f"{round(cmp)} taka (1)"],"D",f"{round(cmp)} taka"),
 P("Select","Select which loan is cheaper: A the group loan, B the second lender's loan, C they cost exactly the same. Justify your choice.",2,[f"B. {round(cmp)} < {tot_si:g} (1)" if cmp<tot_si else f"A. {tot_si:g} < {round(cmp)} (1)","Reference to the two totals compared (1)"],"C","Compare totals"),
 P("Calculate","Calculate Amina's extra income per week after paying her weekly repayment to the group.",2,[f"640 − {wk:.2f} (1)",f"{net:.2f} taka (1)"],"D",f"{net:.2f} taka"),
 P("Calculate","Find the number of weeks Amina's extra income takes to equal the price of the machine.",2,["24 000 ÷ 640 = 37.5 (1)",f"{wks} weeks (1)"],"D",f"{wks} weeks"),
 P("Justify","Amina's neighbour says, \"Borrowing for the machine is not worth the interest.\" Justify whether Amina should take the loan.",3,[f"Extra income covers repayments with {net:.0f} taka left each week (1)","Machine pays for itself in under a year (1)","Conclusion with a risk noted, e.g. income may not be as high as expected (1)"],"C","Worthwhile")])
