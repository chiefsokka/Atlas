from pp2_s4_h import *
# Q16 plastic bag levy
N=lambda t:240*0.82**t
PP(S,D,"Functions and graphs","MEDIUM",global_context=GS,calc=True,
 context="After a levy on plastic carrier bags was introduced in the island nation of Vanora (invented), the number of bags used per person per year is modelled by N = 240 × 0.82ᵗ, where t is the number of years since the levy began. The nation has 2.4 million people. Each bag now costs a levy of $0.10, which is paid to an environmental fund.",
 parts=[
  P("State","Write down the number of bags used per person per year when the levy began.",1,["240"],"D","240"),
  P("Calculate","Calculate the number of bags used per person per year after 3 years, to the nearest whole number.",2,["240 × 0.82³ (1)",f"{round(N(3))} (1)"],"D",f"{round(N(3))}"),
  P("State","State the percentage decrease in bags used per person from one year to the next according to the model.",1,["18%"],"D","18%"),
  P("Calculate","Find the total number of bags used by the nation in year 3, in the form a × 10ᵏ where 1 ≤ a < 10.",2,[f"{N(3):.1f} × 2.4 × 10⁶ (1)",f"{N(3)*2.4e6:.2e} → 3.18 × 10⁸ (1)"],"D","3.18 × 10⁸"),
  P("Solve","Find the first whole number of years after which the number of bags used per person is below 60. Show your working.",3,["240 × 0.82ᵗ < 60 or 0.82ᵗ < 0.25 (1)",f"t > {math.log(.25)/math.log(.82):.2f} (or trial: N(6) = {N(6):.1f}, N(7) = {N(7):.1f}) (1)","7 years (1)"],"D","7 years"),
  P("Calculate","Calculate the money paid into the fund in year 1 from the levy, in dollars.",2,[f"N(1) = {N(1):.1f} bags per person (1)",f"{N(1)*2.4e6*.1:,.0f} dollars (1) (accept 47.2 million)"],"D",f"{N(1)*2.4e6*.1:,.0f}"),
  P("Comment","Comment on one weakness of the model for predicting the number of bags used after 30 years.",2,["The model gives a tiny but never zero value (1)","Real behaviour likely levels off / other factors such as bans change use (1)"],"C","Model limits"),
  P("Suggest","Suggest why the money paid to the fund will fall in future years even though the levy stays at $0.10.",1,["Fewer bags are used each year"],"C","Fewer bags"),
 ])
# Q17 market traders
fr=[8,17,20,10,5]; mids=[1,3,5,7,9]; cum=[8,25,45,55,60]; sfm=sum(a*b for a,b in zip(fr,mids)); mean=sfm/60
med=4+(30-25)/20*2; below3=8+17/2
rows=[["Daily earnings x (thousand naira)","Number of traders"],["0 < x ≤ 2",8],["2 < x ≤ 4",17],["4 < x ≤ 6",20],["6 < x ≤ 8",10],["8 < x ≤ 10",5]]
PP(S,D,"Statistics and probability","MEDIUM",global_context=FD,calc=True,
 context="A development agency in Lagos surveys 60 market traders about their daily earnings (invented data).\n"+t(rows)+"\nThe agency treats a daily income below 3 thousand naira as the poverty line for this study.",
 parts=[
  P("State","Write down the modal class.",1,["4 < x ≤ 6"],"D","4 < x ≤ 6"),
  P("Complete","Write down the cumulative frequencies.",2,["8, 25, 45 (1)","55, 60 (1)"],"D","8, 25, 45, 55, 60"),
  P("Estimate","Estimate the mean daily earnings, in thousand naira, to 2 decimal places.",3,["Midpoints 1, 3, 5, 7, 9 (1)",f"Σfx = {sfm} (1)",f"{sfm} ÷ 60 = {mean:.2f} (1)"],"D",f"{mean:.2f}"),
  P("Estimate","Use the cumulative frequency to estimate the median, assuming the traders in each class are evenly spread.",2,["30th value lies in 4 < x ≤ 6 (1)",f"{med:.1f} thousand naira (1) (accept 4.5 to 4.6)"],"D",f"{med:.1f}"),
  P("Estimate","Estimate the percentage of traders who are below the poverty line, assuming an even spread within classes.",3,["Traders up to 2: 8 (1)","8 + ½ × 17 = 16.5 (1)","27.5% (1)"],"D","27.5%"),
  P("Compare","A second survey of 50 female traders gives a mean of 3.9 thousand naira. Compare this with the mean of all 60 traders and comment on what this suggests about fairness.",2,["3.9 is below 4.57 (1)","Women appear to earn less on average; fewer traders in sample so cautious / other factors (1)"],"C","Women's mean lower"),
  P("Explain","Explain why the mean calculated in part (c) is only an estimate.",1,["The midpoints are used instead of actual values"],"A","Midpoints"),
  P("Suggest","Suggest one way the agency could improve its survey so that the results are more reliable.",1,["Larger sample / random sampling / record exact earnings"],"C","Larger random sample"),
 ])
# Q18 recycled paper
PP(S,D,"Algebra","MEDIUM",global_context=GS,calc=True,
 context="A paper mill in Kerala blends two grades of waste paper to make 40 tonnes of mixed feedstock. Office paper costs $120 per tonne and newsprint costs $75 per tonne. The mill pays $3 900 for the 40 tonnes. Let x be the tonnes of office paper and y the tonnes of newsprint. Office paper gives a pulp yield of 80% and newsprint gives 65%.",
 parts=[
  P("Write","Write two equations connecting x and y.",2,["x + y = 40 (1)","120x + 75y = 3 900 (1)"],"D","x + y = 40; 120x + 75y = 3900"),
  P("Solve","Solve the equations to find x and y.",3,["120x + 75(40 − x) = 3 900 (1)","45x = 900 (1)","x = 20, y = 20 (1)"],"D","x = 20, y = 20"),
  P("Calculate","Calculate the total mass of pulp produced from this blend.",2,["0.8 × 20 + 0.65 × 20 (1)","29 tonnes (1)"],"D","29 tonnes"),
  P("Calculate","Calculate the cost of the feedstock for each tonne of pulp produced, to the nearest cent.",2,["3 900 ÷ 29 (1)","$134.48 (1)"],"D","$134.48"),
  P("Solve","The mill's budget for the 40 tonnes is reduced to $3 500. Write and solve an inequality to find the greatest possible mass of office paper.",3,["120x + 75(40 − x) ≤ 3 500 (1)","45x ≤ 500 (1)","x ≤ 11.1 tonnes (1)"],"D","x ≤ 11.1 tonnes"),
  P("Calculate","Calculate the pulp produced if the mill uses 11 tonnes of office paper and 29 tonnes of newsprint, and compare it with part (c).",2,["0.8 × 11 + 0.65 × 29 = 27.65 tonnes (1)","Lower than 29 tonnes, so cheaper feedstock gives less pulp (1)"],"C","27.65 tonnes"),
  P("Evaluate","Evaluate whether the cheaper blend is better for the mill. Refer to cost per tonne of pulp.",1,["Cost per tonne of pulp 3 500 ÷ 27.65 = $126.58, lower, so cheaper per tonne of pulp (1)"],"C","$126.58 per tonne, so cheaper"),
 ])
# Q19 self-help group
A5=50000*1.065**5
PP(S,D,"Number","MEDIUM",global_context=FD,calc=True,
 context="A women's self-help group in Bihar keeps a joint fund of 50 000 rupees (INR) in a bank account that pays 6.5% interest per year, compounded annually. The group lends to its members at 2% simple interest per month. A local moneylender charges 5% simple interest per month. A member needs to borrow 12 000 INR for 18 months.",
 parts=[
  P("Calculate","Calculate the amount in the group's bank account after 5 years.",2,["50 000 × 1.065⁵ (1)",f"{A5:,.0f} INR (1) (accept 68 504)"],"D",f"{A5:,.0f} INR"),
  P("Calculate","Calculate the interest earned in 5 years, and express it as a percentage of the original fund.",2,[f"Interest {A5-50000:,.0f} (1)",f"{(A5-50000)/500:.1f}% (1)"],"D",f"{(A5-50000):,.0f}; {(A5-50000)/500:.1f}%"),
  P("Calculate","Calculate the interest the member pays to the group over 18 months.",2,["12 000 × 0.02 × 18 (1)","4 320 INR (1)"],"D","4 320 INR"),
  P("Calculate","Calculate the equal monthly instalment needed to repay the loan and interest from the group over 18 months.",2,["(12 000 + 4 320) ÷ 18 (1)","906.67 INR (1)"],"D","906.67 INR"),
  P("Calculate","Calculate the interest the member would pay the moneylender over 18 months.",2,["12 000 × 0.05 × 18 (1)","10 800 INR (1)"],"D","10 800 INR"),
  P("Calculate","Find how much less the member pays by borrowing from the group, and the percentage saving on the moneylender's interest.",3,["10 800 − 4 320 = 6 480 INR (1)","6 480 ÷ 10 800 (1)","60% (1)"],"D","6 480 INR; 60%"),
  P("Explain","Explain why compound interest at 6.5% per year for savers can still be considered less favourable to poor members than the loan's simple monthly interest is to borrowers. Refer to the percentages in your answer.",2,["Loan rate 2% per month = 24% per year, far higher than 6.5% (1)","Group members receive lower return on savings than they pay as borrowers / interest differences help the fund cover costs and risk (1)"],"C","24% a year versus 6.5%"),
 ])
# Q20 ferry
AC=math.hypot(18,12); ang=math.degrees(math.atan(12/18)); brg=40+ang; t=AC/24*60
E1=3.1*30; E2=3.1*AC; sav=(30-AC)/30*100; co2e=3.1*.4; 
PP(S,D,"Geometry and trigonometry","MEDIUM",global_context=GS,calc=True,
 context="An electric ferry operates between island ports. It sails from port A to port B, a distance of 18 km on a bearing of 040°, then from B to port C, a distance of 12 km on a bearing of 130°. The ferry uses 3.1 kWh of battery energy per km and travels at 24 km per hour. A diesel ferry on the same route emits 2.6 kg of CO₂ per km, while electricity from the grid emits 0.4 kg of CO₂ per kWh.",
 parts=[
  P("Show","Show that angle ABC = 90°.",2,["Bearing of A from B is 220° (1)","220° − 130° = 90° (1)"],"D","ABC = 90°"),
  P("Calculate","Calculate the direct distance AC, to 3 significant figures.",2,["√(18² + 12²) (1)",f"{AC:.3g} km (1)"],"D",f"{AC:.3g} km"),
  P("Calculate","Calculate the bearing of C from A, to the nearest degree.",3,["tan A = 12 ÷ 18 (1)",f"A = {ang:.1f}° (1)",f"Bearing {brg:.0f}° (1)"],"D",f"{brg:.0f}°"),
  P("Calculate","Calculate the time in minutes for a direct trip from A to C.",2,[f"{AC:.2f} ÷ 24 (1)",f"{t:.1f} minutes (1)"],"D",f"{t:.1f} min"),
  P("Calculate","Calculate the percentage reduction in the battery energy used when the ferry goes directly from A to C instead of via B.",3,[f"Via B: 30 km, {E1:.0f} kWh (1)",f"Direct: {E2:.1f} kWh (1)",f"{sav:.1f}% (1)"],"D",f"{sav:.1f}%"),
  P("Compare","Calculate the CO₂ per km for the electric ferry using grid electricity and state how many times greater the diesel ferry's emission per km is, to 1 decimal place.",2,[f"3.1 × 0.4 = {co2e:.2f} kg per km (1)",f"2.6 ÷ {co2e:.2f} = {2.6/co2e:.1f} times (1)"],"C",f"{co2e:.2f} kg per km; {2.6/co2e:.1f} times"),
  P("Suggest","Suggest one reason why the ferry operator might still use the route via B instead of the direct route AC.",2,["Passengers or goods at B (1)","e.g. shallow water/reef, shipping lane, timetable (1)"],"C","Stop at B"),
 ])
# Q21 coffee coop
R=lambda p:(p-2.5)*(400-40*p)
PP(S,D,"Functions and graphs","MEDIUM",global_context=FD,calc=True,
 context="A coffee cooperative in Ethiopia sells roasted coffee to a fair-trade buyer. When the price is p dollars per kg, the buyer demands q = 400 − 40p kg per month. It costs the cooperative $2.50 to produce each kg. The monthly profit is P = (p − 2.5)(400 − 40p) dollars. The fair-trade minimum price is $4.00 per kg.",
 parts=[
  P("Show","Show that P = −40p² + 500p − 1 000.",2,["p × 400 − 40p² − 1 000 + 100p (1)","−40p² + 500p − 1 000 (1)"],"D","Expansion"),
  P("Calculate","Calculate the profit when p = 5.",1,["$500"],"D","$500"),
  P("Solve","Find the two prices at which the profit is zero.",2,["(p − 2.5)(400 − 40p) = 0 (1)","p = 2.5 and p = 10 (1)"],"D","2.5 and 10"),
  P("Interpret","Explain what the two prices in part (c) mean for the cooperative.",2,["p = 2.5: price equals cost, no profit (1)","p = 10: demand is zero, nothing sold (1)"],"C","Break-even and no demand"),
  P("Calculate","Find the price that gives the greatest profit and state the greatest profit.",3,["Midpoint of the roots (2.5 + 10) ÷ 2 or −b ÷ 2a (1)","p = 6.25 (1)",f"P = ${R(6.25):.1f} (1)"],"D",f"p = 6.25, P = ${R(6.25):.1f}"),
  P("Calculate","Calculate the profit at the fair-trade minimum price of $4.00 and its percentage difference from the greatest profit.",3,[f"P(4) = {R(4):.0f} dollars (1)",f"({R(6.25):.1f} − {R(4):.0f}) ÷ {R(6.25):.1f} (1)",f"{(R(6.25)-R(4))/R(6.25)*100:.1f}% lower (1)"],"D",f"${R(4):.0f}; {(R(6.25)-R(4))/R(6.25)*100:.1f}% lower"),
  P("Evaluate","Evaluate whether a price of $6.25 would be fair for the farmers who grow the coffee, using the idea of profit and other factors.",2,["Highest profit but price is higher than minimum, so likely good for cooperative (1)","Consider consumers/other buyers; profit is not all shared equally with farmers (1)"],"C","Balanced evaluation"),
 ])
