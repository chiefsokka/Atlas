from pp2_s4_h import *
# Q9 compost bin
V=1.2*.8*.9; mass=V*400; days=mass/18; SA=2*(1.2*.8+1.2*.9+.8*.9)
PP(S,D,"Geometry and trigonometry","EASY",global_context=GS,calc=True,
 context="A café in Lisbon sends its food scraps to a wooden compost bin in the shape of a cuboid measuring 1.2 m long, 0.8 m wide and 0.9 m high. Compost has a density of 400 kg per m³. The café produces 18 kg of food scraps each day, which is 30% of all its waste. A student builds a scale model of the bin at a scale of 1 : 8. Timber for the real bin costs €14 per m².",
 parts=[
  P("Calculate","Calculate the volume of the real bin in m³.",2,["1.2 × 0.8 × 0.9 (1)",f"{V:.3f} m³ (1)"],"D",f"{V:.3f} m³"),
  P("Calculate","Calculate the mass of compost the bin can hold when full.",2,[f"{V:.3f} × 400 (1)",f"{mass:.1f} kg (1)"],"D",f"{mass:.1f} kg"),
  P("Calculate","Calculate the number of complete days the café can add scraps before the bin is full.",3,["Total ÷ 18 (1)",f"{mass:.1f} ÷ 18 = {days:.2f} (1)","19 days (1)"],"D","19 days"),
  P("Calculate","Find the total mass of the café's waste each day.",2,["18 ÷ 0.30 (1)","60 kg (1)"],"D","60 kg"),
  P("Write down","Write down the length, width and height of the model in cm.",2,["Divide by 8 (1)","15 cm, 10 cm, 11.25 cm (1)"],"D","15, 10, 11.25 cm"),
  P("Calculate","Calculate the volume of the model in cm³.",2,["15 × 10 × 11.25 (1)","1 687.5 cm³ (1) (accept 1 690)"],"D","1 687.5 cm³"),
  P("Calculate","Calculate the total area of timber for all six faces of the real bin and the cost.",2,[f"Area = {SA:.2f} m² (1)",f"Cost €{SA*14:.2f} (1)"],"D",f"{SA:.2f} m², €{SA*14:.2f}"),
 ])
# Q10 remittance
fee=1800*.025; rec=(1800-fee)*15.2; alt=(1800-20)*15.0
PP(S,D,"Number","EASY",global_context=FD,calc=True,
 context="A nurse working in Dubai sends 1 800 dirhams (AED) home to her family in the Philippines every month. Service A charges a fee of 2.5% of the amount sent and converts at 1 AED = 15.2 Philippine pesos (PHP). Service B charges a fixed fee of 20 AED and converts at 1 AED = 15.0 PHP. The fee is taken from the 1 800 AED before it is converted.",
 parts=[
  P("Calculate","Calculate the fee charged by Service A in AED.",1,["45 AED"],"D","45 AED"),
  P("Calculate","Calculate the amount in PHP the family receives using Service A.",2,["(1 800 − 45) × 15.2 (1)",f"{f(rec,0)} PHP (1)"],"D",f"{f(rec,0)} PHP"),
  P("Calculate","Calculate the amount in PHP the family receives using Service B.",2,["(1 800 − 20) × 15.0 (1)",f"{f(alt,0)} PHP (1)"],"D",f"{f(alt,0)} PHP"),
  P("Justify","State which service the nurse should choose and justify your answer using your calculations.",2,["Service B (1)",f"It gives {f(alt-rec,0)} PHP more each month (1) (ECF)"],"C","Service B"),
  P("Calculate","Calculate the difference in fees paid over one year (12 months) between the two services.",2,["A: 45 × 12 = 540 AED and B: 20 × 12 = 240 AED (1)","300 AED (1)"],"D","300 AED"),
  P("Calculate","Express Service B's fee as a percentage of the amount sent, to 2 decimal places.",2,["20 ÷ 1 800 (1)","1.11% (1)"],"D","1.11%"),
  P("Calculate","The family spends 40% of the PHP received through Service B on school fees. Calculate this amount.",2,["0.40 × 26 700 (1)","10 680 PHP (1)"],"D","10 680 PHP"),
  P("Suggest","Suggest one reason why exchange rates make it hard for the family to plan their spending.",2,["Rates change from month to month (1)","So the pesos received vary / the family cannot be sure of the amount (1)"],"C","Rates fluctuate"),
 ])
# Q11 bike share
PP(S,D,"Functions and graphs","EASY",global_context=GS,calc=True,
 context="A bike-share scheme in Medellín offers two ways to pay. Pay-as-you-go: a $1.00 unlock fee plus $0.15 per minute. Monthly pass: $12 per month plus $0.05 per minute. Let t be the total minutes of riding in a month. Replacing a 3 km car journey by bike saves about 0.51 kg of carbon dioxide (CO₂).",
 parts=[
  P("Write down","Write down the cost C₁ (in dollars) of pay-as-you-go for one ride of t minutes, and the monthly cost C₂ with the pass.",2,["C₁ = 1 + 0.15t (1)","C₂ = 12 + 0.05t (1)"],"D","C₁ = 1 + 0.15t; C₂ = 12 + 0.05t"),
  P("Calculate","Calculate the cost of 35 minutes of riding in a month with the pass, and for one 35 minute ride pay-as-you-go.",2,["C₂ = 12 + 1.75 = $13.75 (1)","C₁ = 1 + 5.25 = $6.25 (1)"],"D","$13.75 and $6.25"),
  P("State","State what the number 0.05 represents in the model C₂.",1,["The cost per minute with the pass / the gradient"],"A","Cost per minute"),
  P("Solve","Treat C₁ as the cost of all riding in a month, using t as total minutes with a single unlock fee. Solve 1 + 0.15t = 12 + 0.05t.",3,["0.10t = 11 (1)","t = 110 (1)","Costs equal at 110 minutes, $17.50 (1)"],"D","t = 110"),
  P("Justify","A student rides 150 minutes per month. Select the cheaper option, A pay-as-you-go or B pass, and justify with costs.",2,["B pass (1)","A: $23.50, B: $19.50 (1)"],"C","Pass"),
  P("Calculate","A rider with the pass has $20 to spend in a month. Calculate the greatest number of whole 14-minute rides he can take.",2,["(20 − 12) ÷ (0.05 × 14) = 11.4 (1)","11 rides (1)"],"D","11 rides"),
  P("Calculate","Replacing a 3 km car trip by a bike ride saves 0.51 kg of CO₂. Calculate the CO₂ saved in a month with 40 such rides.",3,["40 × 0.51 (1)","20.4 kg (1)","Correct units (1) (accept 0.0204 tonnes)"],"D","20.4 kg"),
 ])
# Q12 attendance
PP(S,D,"Statistics and probability","EASY",global_context=FD,calc=True,
 context="Researchers survey 240 children in a rural region about school attendance. They record how far each child lives from school and whether the child attends regularly (misses less than one week per term). Results (invented data):\nDistance | Regular | Not regular | Total\nUnder 3 km | 96 | 24 | 120\n3 km or more | 62 | 58 | 120\nTotal | a | b | 240",
 parts=[
  P("Complete","Find the values of a and b.",2,["a = 158 (1)","b = 82 (1)"],"D","a = 158, b = 82"),
  P("Find","A child is chosen at random. Find the probability that the child does not attend regularly, as a fraction in simplest form and as a decimal to 3 decimal places.",2,["41/120 (1)","0.342 (1)"],"D","41/120 = 0.342"),
  P("Find","A child who does not attend regularly is chosen. Find the probability that this child lives 3 km or more from school.",2,["58/82 (1)","29/41 = 0.707 (1)"],"D","29/41"),
  P("Calculate","Calculate the percentage of children who are not regular attenders in each distance group.",2,["Under 3 km: 20% (1)","3 km or more: 48.3% (1)"],"D","20% and 48.3%"),
  P("Estimate","In a nearby district, 3 600 children live 3 km or more from school. Use your answer to estimate how many do not attend regularly.",2,["48.3% × 3 600 (1)","1 740 children (1) (accept 1 739 or 1 740)"],"D","1 740"),
  P("Show","Show that attending regularly is not independent of distance, using probabilities.",3,["P(3 km or more) × P(not regular) = 0.5 × 0.342 = 0.171 (1)","P(both) = 58/240 = 0.242 (1)","The values differ so the events are not independent (1)"],"C","Not independent"),
  P("Suggest","Suggest one action that a government could take to improve attendance for children who live far from school.",2,["e.g. school buses / bicycles / new local school (1)","Link to the data: reduces the travelling barrier (1)"],"C","Transport"),
 ])
# Q13 solar lantern
PP(S,D,"Algebra","EASY",global_context=GS,calc=True,
 context="Families in a Ugandan village use kerosene lanterns, costing $0.60 per week for fuel. A solar lantern costs $18 to buy and $0.05 per week to charge at a community kiosk. A kerosene lantern gives off about 0.9 kg of carbon dioxide (CO₂) per week and a solar lantern none. Let w be the number of weeks of use.",
 parts=[
  P("Write down","Write an expression for the total cost of (i) the kerosene lantern and (ii) the solar lantern after w weeks.",2,["0.6w (1)","18 + 0.05w (1)"],"D","0.6w; 18 + 0.05w"),
  P("Solve","Solve the inequality 18 + 0.05w < 0.6w to find when the solar lantern becomes the cheaper option.",3,["18 < 0.55w (1)","w > 32.7 (1)","33 weeks (1)"],"D","33 weeks"),
  P("Calculate","Calculate the total cost of each lantern after two years (104 weeks) and the saving from using the solar lantern.",3,["Kerosene $62.40 (1)","Solar $23.20 (1)","Saving $39.20 (1)"],"D","$39.20"),
  P("Calculate","Express the saving in part (c) as a percentage of the kerosene cost.",2,["39.20 ÷ 62.40 (1)","62.8% (1)"],"D","62.8%"),
  P("Calculate","Calculate the CO₂ avoided over 104 weeks and write it in tonnes in standard form (1 tonne = 1 000 kg).",3,["0.9 × 104 = 93.6 kg (1)","0.0936 tonnes (1)","9.36 × 10⁻² tonnes (1)"],"D","9.36 × 10⁻² tonnes"),
  P("Explain","Explain why even a cheaper long-term option may be unfair for the poorest families.",2,["Large upfront cost of $18 (1)","Poor families cannot afford it / cannot save, so keep paying more over time (1)"],"C","Upfront cost barrier"),
 ])
# Q14 path
import math as m
ang=m.degrees(m.atan(2.7/3.6)); tw=(3.6+2.7)/4*60; td=4.5/4*60
PP(S,D,"Geometry and trigonometry","EASY",global_context=FD,calc=True,
 context="Children in the village of Dunya live at H. Their school S is 3.6 km east and 2.7 km north of H, but a river blocks the direct route. The only crossing is a bridge at B, 3.6 km due east of H, and the path from B to S runs due north. The community plans a footbridge that would let children walk directly from H to S. Children walk at 4 km per hour and attend school on 190 days per year, making a return trip every day.",
 parts=[
  P("Calculate","Calculate the distance a child currently walks from H to S via B, and how much longer this is than the direct distance of 4.5 km.",2,["6.3 km (1)","1.8 km longer (1)"],"D","6.3 km; 1.8 km"),
  P("Show","Show that the direct distance HS is 4.5 km.",2,["√(3.6² + 2.7²) (1)","= 4.5 km (1)"],"D","4.5 km"),
  P("Calculate","Calculate the time for the one-way journey in minutes via the bridge at B and directly.",2,[f"6.3 ÷ 4 × 60 = {tw:.1f} min (1)",f"4.5 ÷ 4 × 60 = {td:.1f} min (1)"],"D","94.5 min; 67.5 min"),
  P("Calculate","Calculate the percentage reduction in the journey time with a direct footbridge.",2,["(94.5 − 67.5) ÷ 94.5 (1)",f"{(tw-td)/tw*100:.1f}% (1)"],"D",f"{(tw-td)/tw*100:.1f}%"),
  P("Calculate","Calculate the bearing of S from H, to 1 decimal place.",3,["tan θ = 2.7 ÷ 3.6 (1)",f"θ = {ang:.1f}° from east (1)",f"Bearing = 90 − {ang:.1f} = {90-ang:.1f}° (1)"],"D",f"{90-ang:.1f}°"),
  P("Calculate","Calculate the distance a child saves over one school year with the direct footbridge.",2,["(6.3 − 4.5) × 2 × 190 (1)","684 km (1)"],"D","684 km"),
  P("Comment","Comment on whether the benefit of the footbridge goes beyond the saving in time, in terms of fair access to education.",2,["Less tiredness / safer / more children able to attend (1)","Links to fairness: reduces disadvantage of remote location (1)"],"C","Fairer access"),
 ])
# Q15 wind farm
cap=24*3.2; e=cap*.35*8760; kwh=e*1000; homes=kwh/3400; co2=kwh*.9/1000
PP(S,D,"Number","EASY",global_context=GS,calc=True,
 context="A wind farm off the coast of Denmark has 24 turbines. Each turbine has a maximum power output of 3.2 megawatts (MW). Because the wind varies, the farm produces on average 35% of its maximum output. There are 8 760 hours in a year. A typical household uses 3 400 kWh of electricity per year (1 MWh = 1 000 kWh). Each kWh from coal power would release 0.9 kg of carbon dioxide (CO₂).",
 parts=[
  P("Calculate","Calculate the maximum power output of the whole wind farm.",1,["76.8 MW"],"D","76.8 MW"),
  P("Calculate","Calculate the energy produced in one year in MWh, to 3 significant figures.",3,["76.8 × 0.35 = 26.88 MW average (1)","26.88 × 8 760 (1)",f"{e:.3g} MWh (1)"],"D",f"{e:.3g} MWh"),
  P("Write","Write your answer to part (b) in kWh in the form a × 10ᵏ where 1 ≤ a < 10.",2,["× 1 000 (1)","2.35 × 10⁸ kWh (1)"],"D","2.35 × 10⁸ kWh"),
  P("Calculate","Calculate the number of households the wind farm can supply, to the nearest hundred.",2,["2.35 × 10⁸ ÷ 3 400 (1)",f"{round(homes,-2):.0f} (1) (accept 69 000 to 69 300)"],"D",f"about {round(homes,-2):.0f}"),
  P("Calculate","Calculate the mass of CO₂, in tonnes, avoided each year if this energy replaced coal power.",3,["235 468 800 × 0.9 (1)","≈ 2.12 × 10⁸ kg (1)",f"≈ {co2:,.0f} tonnes (accept 2.12 × 10⁵) (1)"],"D",f"≈ {co2:,.0f} tonnes"),
  P("Calculate","The region uses 1.1 × 10⁶ MWh per year. Calculate the percentage of the region's demand met by the wind farm.",2,["235 469 ÷ 1.1 × 10⁶ (1)",f"{e/1.1e6*100:.1f}% (1)"],"D",f"{e/1.1e6*100:.1f}%"),
  P("Comment","Comment on one reason why a wind farm alone cannot guarantee a steady supply.",2,["Wind speed varies (1)","Needs storage / back-up supply (1)"],"C","Variable wind"),
 ])
