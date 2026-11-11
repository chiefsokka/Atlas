from pp2_s4_h import *
# Q1 container ship
n=14200; m=26000; kg=n*m; tonnes=kg/1000
hrs=5760/32; fuel=6.5*hrs; co2=fuel*3.2; per=co2*1000/n
tk=tonnes*5760; g=co2*1e6/tk; ratio=62/g
PP(S,D,"Number","EASY",global_context=GS,calc=True,
 context="A container ship leaves a port in Rotterdam carrying 14 200 containers. The average mass of cargo in each container is 26 000 kg. The ship burns 6.5 tonnes of fuel per hour, travels at a constant speed of 32 km per hour and sails 5 760 km on this voyage. Burning one tonne of fuel releases 3.2 tonnes of carbon dioxide (CO₂).",
 parts=[
  P("Calculate","Calculate the total mass of cargo in kg. Give your answer in the form a × 10ᵏ where 1 ≤ a < 10.",2,["14 200 × 26 000 (1)",f"{kg:.3e} → 3.692 × 10⁸ kg (1)"],"D","3.692 × 10⁸ kg"),
  P("Write down","Write down the total mass of cargo in tonnes.",1,["369 200 tonnes (accept 3.692 × 10⁵)"],"D","369 200 tonnes"),
  P("Calculate","Calculate the time taken for the voyage.",2,["5760 ÷ 32 (1)","180 hours (1)"],"D","180 hours"),
  P("Calculate","Calculate the total mass of fuel burned on the voyage.",2,["6.5 × 180 (1)",f"{f(fuel,0)} tonnes (1)"],"D",f"{f(fuel,0)} tonnes"),
  P("Calculate","Calculate the mass of CO₂ released per container, in kg, to the nearest kg.",3,[f"CO₂ total = 1170 × 3.2 = {f(co2,0)} tonnes (1)",f"{f(co2,0)} × 1000 ÷ 14 200 (1)",f"{round(per)} kg (1)"],"D",f"{round(per)} kg"),
  P("Compare","A lorry emits 62 g of CO₂ for each tonne of cargo carried one kilometre. Show that the ship emits about 1.8 g per tonne-kilometre and state how many times greater the lorry's emission is, to the nearest whole number.",3,[f"Tonne-km = 369 200 × 5 760 = {tk:.3e} (1)",f"{co2*1e6:.3e} g ÷ {tk:.3e} = {f(g,2)} g (1)",f"62 ÷ {f(g,2)} = {round(ratio)} times (1)"],"C",f"{round(ratio)} times"),
  P("Comment","A manager says that this result proves that shipping goods always has a smaller environmental impact than any other transport. Comment on this statement.",2,["Only compares with lorry on one route / ignores other emissions such as port, fuel type, speed (1)","Statement too general; one example does not prove 'always' (1)"],"C","Not proven; one comparison only"),
 ])
# Q2 garment wages
b=12500; nb=b*1.09; hr=nb/208; ot=hr*2*40; tot=nb+ot
short=(22000-tot)/22000*100; r1=9000/b*100; r2=9000*1.06/nb*100
from math import gcd
PP(S,D,"Number","EASY",global_context=FD,calc=True,
 context="Garment workers in a factory near Dhaka earn a basic wage of 12 500 taka (Tk) per month. A new national agreement raises basic wages by 9%. Workers are paid on the basis of 26 working days of 8 hours each per month. Overtime is paid at twice the normal hourly rate. A union study says that a living wage for one worker's family is Tk 22 000 per month.",
 parts=[
  P("Calculate","Calculate the new basic monthly wage.",2,["12 500 × 1.09 or 12 500 + 0.09 × 12 500 (1)","Tk 13 625 (1)"],"D","Tk 13 625"),
  P("Calculate","Calculate the normal hourly rate, to the nearest 0.01 Tk.",2,["26 × 8 = 208 hours (1)",f"13 625 ÷ 208 = Tk {f(hr)} (1)"],"D",f"Tk {f(hr)}"),
  P("Calculate","A worker does 40 hours of overtime in one month. Calculate the overtime pay.",2,[f"2 × {f(hr)} × 40 (1)",f"Tk {f(ot)} (1) (accept 5240 to 5241)"],"D",f"Tk {f(ot)}"),
  P("Calculate","Find the worker's total pay for that month and express the overtime pay as a percentage of the total.",3,[f"Total Tk {f(tot)} (1)",f"{f(ot)} ÷ {f(tot)} (1)",f"{f(ot/tot*100,1)}% (1)"],"D",f"Tk {f(tot)}; {f(ot/tot*100,1)}%"),
  P("Calculate","Calculate by what percentage the total pay in part (d) is below the living wage.",2,[f"(22 000 − {f(tot)}) ÷ 22 000 (1)",f"{f(short,1)}% (1)"],"D",f"{f(short,1)}%"),
  P("Write down","Write the ratio new basic wage : living wage in its simplest form.",2,["13 625 : 22 000 (1)","109 : 176 (1)"],"A","109 : 176"),
  P("Evaluate","A basket of goods costing Tk 9 000 rises in price by 6%. Calculate the basket cost as a percentage of the basic wage before and after the rise and comment on whether workers are better off.",3,[f"Before: 9000 ÷ 12 500 = {f(r1,1)}% (1)",f"After: 9540 ÷ 13 625 = {f(r2,1)}% (1)","Slightly better off, the basket takes a smaller share of the wage (1)"],"C","Better off: 72.0% to 70.0%"),
 ])
# Q3 PET collection
d=[42,38,51,47,38,66,29]; mean=sum(d)/7; med=sorted(d)[3]; m6=(sum(d)-66)/6
PP(S,D,"Statistics and probability","EASY",global_context=GS,calc=True,
 context="A recycling cooperative in Accra collects used plastic (PET) bottles from households. The mass collected (in kg) on each day of one week, Monday to Sunday, was 42, 38, 51, 47, 38, 66 and 29. The cooperative sells the bottles to a processor for Gh¢0.80 per kg and has set a target of 320 kg for the week.",
 parts=[
  P("State","Write down the mode.",1,["38"],"D","38 kg"),
  P("Find","Find the median.",2,["Ordered 29, 38, 38, 42, 47, 51, 66 (1)","42 (1)"],"D","42 kg"),
  P("Calculate","Calculate the mean mass collected per day, to 1 decimal place.",2,["311 ÷ 7 (1)",f"{f(mean,1)} kg (1)"],"D",f"{f(mean,1)} kg"),
  P("Calculate","Calculate the income from selling the whole week's collection and the percentage of the target achieved.",3,["311 × 0.80 = Gh¢248.80 (1)","311 ÷ 320 (1)",f"{f(311/320*100,1)}% (1)"],"D","Gh¢248.80; 97.2%"),
  P("Calculate","Saturday's amount was unusually large because of a school drive. Find the mean of the other six days.",2,["(311 − 66) ÷ 6 (1)",f"{f(m6,1)} kg (1)"],"D",f"{f(m6,1)} kg"),
  P("Justify","The cooperative wants one number to describe a typical day. Select the best option and justify your choice. A mode B median C mean excluding the outlier. ",3,["Median or mean excluding Saturday is acceptable (1)","Reason: not affected by / removes the extreme value (1)","Mode weakness: only two days equal, less representative (1) (accept equivalent)"],"C","Median, 42 kg, resistant to outlier"),
  P("Calculate","Calculate the percentage of the week's total that was collected on Saturday.",2,["66 ÷ 311 (1)",f"{f(66/311*100,1)}% (1)"],"D",f"{f(66/311*100,1)}%"),
 ])
# Q4 microfinance
fee=60000*0.03; wk=1350*48; extra=wk-60000
PP(S,D,"Algebra","EASY",global_context=FD,calc=True,
 context="A women's group in a village in Kenya borrows KSh 60 000 from a microfinance lender to buy sewing machines. The lender deducts a 3% processing fee from the loan before paying it out. The group must repay KSh 1 350 every week for 48 weeks. The business is expected to earn KSh 2 200 per week.",
 parts=[
  P("Calculate","Calculate the processing fee and the amount of money the group actually receives.",2,[f"3% of 60 000 = KSh {f(fee,0)} (1)",f"KSh {f(60000-fee,0)} (1)"],"D",f"Fee KSh {f(fee,0)}; receives KSh {f(60000-fee,0)}"),
  P("Calculate","Calculate the total amount repaid over the 48 weeks.",2,["1 350 × 48 (1)",f"KSh {f(wk,0)} (1)"],"D",f"KSh {f(wk,0)}"),
  P("Calculate","Calculate the total cost of borrowing (repayments minus the money received) as a percentage of the money received.",3,[f"Cost = {f(wk,0)} − {f(60000-fee,0)} = {f(wk-(60000-fee),0)} (1)",f"{f(wk-(60000-fee),0)} ÷ {f(60000-fee,0)} (1)",f"{f((wk-(60000-fee))/(60000-fee)*100,1)}% (1)"],"D",f"{f((wk-(60000-fee))/(60000-fee)*100,1)}%"),
  P("Write","Write an expression for the amount B (KSh) still owed after w weeks of repayments.",2,["B = total − 1350w (1)","B = 64 800 − 1 350w (1)"],"D","B = 64 800 − 1 350w"),
  P("Solve","Solve your equation to find after how many weeks the amount still owed is KSh 20 250.",2,["64 800 − 1 350w = 20 250 (1)","w = 33 (1)"],"D","33 weeks"),
  P("Calculate","Each member needs at least KSh 1 000 per week after repayments to meet family costs. Find the greatest weekly repayment that the business income of KSh 2 200 allows and decide whether the actual repayment is acceptable.",3,["2 200 − r ≥ 1 000 (1)","r ≤ 1 200 (1)","1 350 > 1 200 so it is not acceptable (1)"],"C","r ≤ 1 200; not acceptable"),
  P("Suggest","Suggest one change to the loan that would make it fairer for the group.",1,["e.g. longer repayment period / lower fee / flexible weekly repayments"],"C","Longer term or lower fee"),
 ])
# Q5 rooftop tank
V=math.pi*0.75**2*1.4; L=V*1000; days=L/540; rain=30*0.025*0.8*1000; sa=2*math.pi*0.75*1.4+math.pi*.75**2
PP(S,D,"Geometry and trigonometry","EASY",global_context=GS,calc=True,
 context="A family in Chennai installs a cylindrical rooftop tank to store rainwater. The tank has radius 0.75 m and height 1.4 m. The family has 4 people and each person uses 135 litres of water per day. The roof that collects the rain is a rectangle 6 m by 5 m, and 80% of the rain that falls on it is stored. (1 m³ = 1 000 litres)",
 parts=[
  P("Calculate","Calculate the volume of the tank in m³ to 3 significant figures.",2,["π × 0.75² × 1.4 (1)",f"{V:.3g} m³ (1)"],"D",f"{V:.3g} m³"),
  P("Calculate","Write down the capacity of the tank in litres, to the nearest litre.",1,[f"{round(L)} litres"],"D",f"{round(L)} litres"),
  P("Calculate","Calculate how many complete days a full tank would supply the family.",2,["4 × 135 = 540 litres per day (1)",f"{L:.0f} ÷ 540 = {days:.2f}, so 4 days (1)"],"D","4 days"),
  P("Calculate","A rainfall of 30 mm falls. Calculate the volume of water, in litres, stored from this rainfall.",3,["Rain volume = 6 × 5 × 0.03 = 0.9 m³ (1)","× 0.8 = 0.72 m³ (1)",f"{f(rain,0)} litres (1)"],"D",f"{f(rain,0)} litres"),
  P("Calculate","Express the water stored in part (d) as a percentage of the tank's capacity.",2,[f"{f(rain,0)} ÷ {round(L)} (1)",f"{f(rain/L*100,1)}% (1)"],"D",f"{f(rain/L*100,1)}%"),
  P("Calculate","The outside curved surface and the circular top of the tank are to be painted with sealant. Calculate the area to be painted, to 3 significant figures.",3,["Curved area 2πrh = 6.60 m² (1)","Top area πr² = 1.77 m² (1)",f"{sa:.3g} m² (1)"],"D",f"{sa:.3g} m²"),
  P("Suggest","Suggest one reason why the tank may not provide the family's whole water supply all year, and one way the family could reduce the problem.",2,["Dry season / uneven rainfall / the tank is small (1)","Reduce use / larger tank / extra storage (1)"],"C","Seasonal rain; store more or use less"),
 ])
# Q6 school enrolment
dist={"Northern":62,"Eastern":71,"Central":88,"Western":79,"Coastal":93,"Southern":54}
vals=list(dist.values()); mean=sum(vals)/6; med=(71+79)/2
ne=18400*0.46; extra=18400*0.36; cl=math.ceil(extra/40)
PP(S,D,"Statistics and probability","EASY",global_context=FD,calc=True,
 context="A national education report (invented data for this question) gives the percentage of primary-school-age children who are enrolled in school in six districts: Northern 62, Eastern 71, Central 88, Western 79, Coastal 93, Southern 54. The Southern district has 18 400 children of primary-school age. The government wants at least 90% enrolment in every district.",
 parts=[
  P("Find","Find the range of the enrolment percentages.",1,["93 − 54 = 39"],"D","39 percentage points"),
  P("Calculate","Calculate the mean enrolment percentage.",2,["447 ÷ 6 (1)","74.5% (1)"],"D","74.5%"),
  P("Find","Find the median enrolment percentage.",2,["Ordered 54, 62, 71, 79, 88, 93 (1)","(71 + 79) ÷ 2 = 75 (1)"],"D","75%"),
  P("Calculate","Calculate how many children in the Southern district are not enrolled.",2,["46% of 18 400 (1)",f"{f(ne,0)} children (1)"],"D",f"{f(ne,0)}"),
  P("Calculate","Find how many more children must enrol in the Southern district to reach the 90% target.",2,["90% − 54% = 36% (1)",f"{f(extra,0)} children (1)"],"D",f"{f(extra,0)}"),
  P("Calculate","Each classroom takes 40 children. Find the number of new classrooms needed for the children in part (e) and the total cost if each classroom costs $12 500.",3,[f"{f(extra,0)} ÷ 40 = {extra/40:.1f} (1)",f"{cl} classrooms (1)",f"${cl*12500:,} (1)"],"D",f"{cl} classrooms, ${cl*12500:,}"),
  P("Comment","A newspaper says that the mean shows most districts are close to the target. Comment on this claim using the data and suggest which districts should be helped first.",3,["Only one district (Coastal) is at or above 90% (1)","The mean 74.5% is well below 90% and hides low values such as 54% (1)","Southern and Northern first, as they are lowest (1)"],"C","Claim not supported; Southern first"),
 ])
# Q7 commute
dist=18*2*220; car=dist*0.17; tram=dist*0.035; trees=math.ceil(car/22)
PP(S,D,"Number","EASY",global_context=GS,calc=True,
 context="Mei travels 18 km each way to work for 220 days a year. A petrol car emits 0.17 kg of carbon dioxide (CO₂) per km. A tram emits 0.035 kg per km per passenger. Car fuel costs €0.11 per km. An annual tram pass costs €540. A tree absorbs about 22 kg of CO₂ per year.",
 parts=[
  P("Calculate","Calculate the distance Mei travels to and from work in one year.",2,["18 × 2 × 220 (1)","7 920 km (1)"],"D","7 920 km"),
  P("Calculate","Calculate the CO₂ emitted in a year if Mei goes by car.",2,["7 920 × 0.17 (1)",f"{f(car,1)} kg (1)"],"D",f"{f(car,1)} kg"),
  P("Calculate","Calculate the CO₂ emitted in a year if Mei goes by tram.",1,[f"{f(tram,1)} kg"],"D",f"{f(tram,1)} kg"),
  P("Calculate","Calculate the percentage reduction in CO₂ if Mei changes from car to tram, to 1 decimal place.",2,[f"({f(car,1)} − {f(tram,1)}) ÷ {f(car,1)} (1)",f"{f((car-tram)/car*100,1)}% (1)"],"D",f"{f((car-tram)/car*100,1)}%"),
  P("Calculate","Show that the tram pass is cheaper than the fuel for the year, and find the saving.",3,["Fuel cost 7 920 × 0.11 (1)",f"€{f(dist*.11)} (1)",f"Saving €{f(dist*.11-540)} (1)"],"D",f"Saving €{f(dist*.11-540)}"),
  P("Calculate","Calculate the number of whole trees needed to absorb the CO₂ from Mei's car journeys for one year.",2,[f"{f(car,1)} ÷ 22 = {car/22:.1f} (1)",f"{trees} trees (1)"],"D",f"{trees} trees"),
  P("Write","Write the ratio of car emissions : tram emissions per km in its simplest form.",2,["0.17 : 0.035 (1)","34 : 7 (1)"],"A","34 : 7"),
  P("Suggest","Suggest one factor, other than cost and CO₂, that Mei might consider when choosing how to travel.",1,["e.g. journey time / reliability / comfort / tram availability"],"C","Journey time"),
 ])
# Q8 cocoa
bar=3.20
PP(S,D,"Number","EASY",global_context=FD,calc=True,
 context="A chocolate bar sells for €3.20. In the conventional supply chain the cocoa farmer receives 6% of the price. In a Fair Trade scheme the shares of the price are: farmer 11%, manufacturer 27%, transport 5%, taxes 10% and retailer 47%. One bar contains 40 g of cocoa. A farmer produces 1.8 tonnes of cocoa per year (1 tonne = 1 000 000 g).",
 parts=[
  P("Calculate","Calculate the amount the farmer receives from one bar under (i) the conventional supply chain and (ii) the Fair Trade scheme.",2,[f"6% of 3.20 = €{f(bar*.06,3)} (1)",f"11% of 3.20 = €{f(bar*.11,3)} (1)"],"D","€0.192 and €0.352"),
  P("Calculate","Calculate the percentage increase in the farmer's amount per bar when changing to Fair Trade.",2,["(0.352 − 0.192) ÷ 0.192 (1)","83.3% (1)"],"D","83.3%"),
  P("Calculate","Calculate the number of bars that can be made from 1.8 tonnes of cocoa.",2,["1 800 000 ÷ 40 (1)","45 000 bars (1)"],"D","45 000"),
  P("Calculate","Calculate the farmer's yearly income from these bars under the Fair Trade scheme, and the extra income compared with the conventional scheme.",3,[f"45 000 × 0.352 = €{f(45000*bar*.11,0)} (1)",f"45 000 × 0.192 = €{f(45000*bar*.06,0)} (1)",f"Extra €{f(45000*bar*.05,0)} (1)"],"D",f"€{f(45000*bar*.11,0)}; extra €{f(45000*bar*.05,0)}"),
  P("Calculate","A pie chart shows the Fair Trade shares. Calculate the angle for the retailer's sector.",2,["47 ÷ 100 × 360 (1)","169.2° (1)"],"D","169.2°"),
  P("Calculate","A shipment of 12 000 bars has transport costs equal to the transport share. Calculate the transport cost for the shipment.",2,["5% of 3.20 = €0.16 per bar (1)","€1 920 (1)"],"D","€1 920"),
  P("Comment","Comment on whether the Fair Trade shares give the farmer a fair part of the price, using the percentages.",2,["The farmer's share is much smaller than the retailer's, 11% against 47% (1)","But it is almost double the conventional share / judged with a valid reason (1)"],"C","Fairer but still small"),
 ])
