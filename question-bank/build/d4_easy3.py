from d4_common import *
import statistics as st

# E8 rainwater
area=25*12; rain=area*0.64; harv=rain*0.8; tank=math.pi*1.5**2*2.2; ntank=math.ceil(harv/tank)
flush=900*3*6; days=tank*1000/flush; need=flush*190/1000
Q("Geometry and trigonometry","EASY",GS,
"A school in Chennai plans to collect rainwater from a rectangular roof 25 m long and 12 m wide. The yearly rainfall is 640 mm and 80% of the rain falling on the roof can be collected. The water is stored in cylindrical tanks of radius 1.5 m and height 2.2 m. The school's 900 pupils each flush a toilet 3 times a day, using 6 litres per flush.",
[P("Calculate","Calculate the area of the roof.",1,["25 × 12 = 300 m² (1)"],"D","300 m²"),
 P("Calculate","Calculate the volume of rain falling on the roof in a year, in cubic metres.",2,["0.64 m of rain (1)",f"300 × 0.64 = {rain:g} m³ (1)"],"D",f"{rain:g} m³"),
 P("Calculate","Calculate the volume of water that can be collected in a year.",1,[f"0.8 × {rain:g} = {harv:g} m³ (1)"],"D",f"{harv:g} m³"),
 P("Calculate","Calculate the volume of one tank, correct to 3 significant figures.",2,["V = πr²h = π × 1.5² × 2.2 (1)",f"{tank:.1f} m³ = {tank:.3g} m³ (1)"],"D",f"{tank:.3g} m³"),
 P("Calculate","Find the least number of tanks needed to store the whole year's collected water.",2,[f"{harv:g} ÷ {tank:.2f} = {harv/tank:.2f} (1)",f"{ntank} tanks (1)"],"D",f"{ntank}"),
 P("Calculate","Calculate the volume of water used for flushing in one day, in litres, and the number of days one full tank lasts, correct to 1 decimal place.",3,[f"900 × 3 × 6 = {flush} litres (1)",f"Tank holds {tank*1000:.0f} litres (1)",f"{days:.1f} days (1)"],"D",f"{flush} L; {days:.1f} days"),
 P("Justify","Justify whether the collected water could supply the flushing for 190 school days, and suggest one change that would help.",4,[f"Needed: {flush} × 190 = {flush*190:,} L = {need:g} m³ (1)",f"Collected {harv:g} m³ is much less than needed (1)",f"Supplies only about {harv/need*100:.0f}% of the flushing, so another source is needed (1)","A sensible suggestion, e.g. reuse greywater or fit low-flush cisterns (1)"],"C","Not enough")])

# E9 transit pass
Q("Number","EASY",GS,
"A city in Colombia runs a bus rapid transit system. A single trip costs 1.60 USD. A monthly pass costs 38 USD for unlimited trips. An annual pass costs the same as 11 monthly passes. Students receive 35% off the monthly pass. Last year the system carried 52 000 passengers per day and this year it carries 58 760.",
[P("Calculate","Calculate the cost of 30 single trips in one month.",1,["30 × 1.60 = 48 USD (1)"],"D","48 USD"),
 P("Show that","Show that a monthly pass is cheaper than single trips only when a passenger makes 24 or more trips in a month.",2,["38 ÷ 1.60 = 23.75 (1)","23 trips cost 36.80 and 24 trips cost 38.40, so 24 or more trips (1)"],"D","24 trips"),
 P("Calculate","Calculate the cost of an annual pass and the percentage saved compared with paying for 12 monthly passes, correct to 1 decimal place.",3,["11 × 38 = 418 USD (1)","12 × 38 = 456 USD, saving 38 USD (1)",f"38 ÷ 456 × 100 = {38/456*100:.1f}% (1)"],"D",f"418 USD; {38/456*100:.1f}%"),
 P("Calculate","Calculate the price of a student monthly pass.",2,["0.65 × 38 (1)","24.70 USD (1)"],"D","24.70 USD"),
 P("Write","Write an inequality, in terms of n trips, which shows when a monthly pass is cheaper than single trips, and solve it.",2,["38 < 1.6n (1)","n > 23.75 (1)"],"D","n > 23.75"),
 P("Calculate","Calculate the percentage increase in the number of passengers per day.",2,["(58 760 − 52 000) ÷ 52 000 × 100 (1)","13% (1)"],"D","13%"),
 P("Justify","Suggest and justify one fare policy that would encourage more commuters to leave their cars at home.",3,["States a specific policy (e.g. cheaper pass, free transfers) (1)","Links to cost for a typical commuter using a figure from the stem (1)","Explains how it reduces car use or congestion/emissions (1)"],"C","Policy with reason")])

# E10 enrolment
dist={"A":(12400,9920),"B":(8500,5950),"C":(15200,13224),"D":(4800,2880)}
T_=sum(v[0] for v in dist.values()); E_=sum(v[1] for v in dist.values())
Q("Statistics and probability","EASY",FD,
"A ministry of education in a Nepalese province records the number of school-age children (aged 6 to 15) and the number enrolled in school in four districts.\nDistrict | A | B | C | D\nSchool-age children | 12 400 | 8 500 | 15 200 | 4 800\nEnrolled | 9 920 | 5 950 | 13 224 | 2 880\nThe ministry wants every district to reach at least 90% enrolment.",
[P("Calculate","Calculate the percentage of school-age children enrolled in district B.",1,["5 950 ÷ 8 500 × 100 = 70% (1)"],"D","70%"),
 P("Write","Write the fraction of children enrolled in district D in its simplest form.",1,["2 880 ÷ 4 800 = 3/5 (1)"],"D","3/5"),
 P("Calculate","Calculate the overall percentage enrolled across all four districts, correct to 1 decimal place.",3,[f"Total school-age {T_} (1)",f"Total enrolled {E_} (1)",f"{E_/T_*100:.1f}% (1)"],"D",f"{E_/T_*100:.1f}%"),
 P("Calculate","A child is chosen at random from all school-age children in the four districts. Find the probability that the child is not enrolled, correct to 3 significant figures.",2,[f"{T_-E_} ÷ {T_} (1)",f"{(T_-E_)/T_:.3f} (1)"],"D",f"{(T_-E_)/T_:.3f}"),
 P("Calculate","Calculate how many more children must enrol in district D to reach 90%.",2,["0.9 × 4 800 = 4 320 (1)","4 320 − 2 880 = 1 440 (1)"],"D","1 440"),
 P("Calculate","Each new classroom holds 45 pupils. Find the number of classrooms needed for the extra children in part (e).",2,["1 440 ÷ 45 = 32 (1)","32 classrooms (1)"],"D","32"),
 P("Comment","A planner says, \"District C needs the most help because it has the most children out of school.\" Comment on this claim using the table, and state which district should be given priority with your reason.",4,[f"Not enrolled: C {15200-13224}, A {12400-9920} (1)","A has more children out of school than C (1)","Claim not supported; district D has the lowest enrolment rate of 60%, so rate and number should both be considered (1)","A priority district stated with a reason from the data (1)"],"C","Claim false")])

# E11 solar lantern
kerosene_year=0.04*365*1.3; nd=math.ceil(18/0.052); litres=0.04*365; co2k=litres*2.5
Q("Algebra","EASY",FD,
"In a village in northern Uganda, families light their homes with kerosene lamps. A lamp burns 0.04 litres of kerosene each night and kerosene costs 1.30 USD per litre. A solar lantern costs 18 USD to buy, has no running costs and lasts 3 years. Burning 1 litre of kerosene produces about 2.5 kg of CO₂. The village has 320 homes and one quarter of them use kerosene lamps.",
[P("Calculate","Calculate the cost of kerosene for one family in a year of 365 nights.",2,["0.04 × 365 × 1.30 (1)",f"{kerosene_year:.2f} USD (1)"],"D",f"{kerosene_year:.2f} USD"),
 P("Write","Write an expression for the total kerosene cost K after d nights and solve K = 18 to find after how many nights the solar lantern becomes cheaper.",3,["K = 0.052d (1)","d = 18 ÷ 0.052 = 346.2 (1)",f"{nd} nights (1)"],"D",f"{nd} nights"),
 P("Calculate","Calculate how much a family saves over the 3-year life of the lantern.",2,[f"3 × {kerosene_year:.2f} = {3*kerosene_year:.2f} USD (1)",f"{3*kerosene_year-18:.2f} USD (1)"],"D",f"{3*kerosene_year-18:.2f} USD"),
 P("Calculate","Calculate the CO₂ produced by one lamp in a year, in kilograms.",2,[f"{litres:.1f} litres per year (1)",f"{co2k:g} kg (1)"],"D",f"{co2k:g} kg"),
 P("Calculate","Calculate the CO₂ per year avoided if all kerosene homes in the village switch to solar lanterns. Give your answer in tonnes.",2,["320 ÷ 4 = 80 homes (1)",f"80 × {co2k:g} = {80*co2k:g} kg = {80*co2k/1000:g} tonnes (1)"],"D",f"{80*co2k/1000:g} tonnes"),
 P("Justify","A family earns 2 USD per day. Justify whether they can easily afford the lantern, and suggest a way to help them.",4,["Lantern costs 9 days of income (1)","Pays for itself within a year, but 18 USD upfront is hard to find at once (1)","A realistic scheme, e.g. weekly instalments or a microloan (1)","Explains how the scheme overcomes the upfront cost (1)"],"C","Upfront cost barrier")])

# E12 textile recycling
prof=lambda t:75*t-5600
Q("Algebra","EASY",GS,
"A recycling plant in Prato, Italy sorts used clothing into reusable and recyclable fabric. Each month its fixed costs are 5 600 euros and sorting costs a further 35 euros per tonne. The sorted fabric is sold for 110 euros per tonne. The plant can sort at most 150 tonnes per month. Let t be the number of tonnes sorted and sold in a month.",
[P("Write","Write an expression for the total monthly cost C and for the monthly revenue R.",2,["C = 5 600 + 35t (1)","R = 110t (1)"],"D","C = 5600 + 35t; R = 110t"),
 P("Calculate","Calculate the profit in a month when 80 tonnes are sorted.",3,["C = 8 400 and R = 8 800 (1)","Profit = R − C (1)","400 euros (1)"],"D","400 euros"),
 P("Calculate","Show that the profit is P = 75t − 5 600 and find the least whole number of tonnes needed to avoid a loss.",3,["110t − (5 600 + 35t) = 75t − 5 600 (1)","75t ≥ 5 600, t ≥ 74.67 (1)","75 tonnes (1)"],"D","75 tonnes"),
 P("Explain","Explain what the number 35 means in this context.",1,["The cost in euros of sorting each extra tonne (1)"],"D","Variable cost per tonne"),
 P("Calculate","Find the maximum possible monthly profit.",2,["t = 150 (1)",f"75 × 150 − 5 600 = {prof(150)} euros (1)"],"D",f"{prof(150)} euros"),
 P("Justify","A fall in clothing donations means only 60 tonnes arrive. Justify whether the plant should stay open, using the profit model and one non-financial factor.",4,[f"P(60) = {prof(60)} euros (1)","This is a loss (1)","Conclusion: not sustainable unless costs fall or donations rise; accept a valid argument weighing social/environmental benefit (1)","One non-financial factor identified, e.g. jobs or landfill avoided (1)"],"C","Loss of 1 100")])
