from d4_common import *

# E1 coffee shipping
mass = 320*60; hrs = 9800/20; days = hrs/24; cpk = 4350/mass; share = 1.85/6.40*100
co2 = mass/1000*9800*12
gap = 6.40-1.85; sp = cpk/gap*100
Q("Number","EASY",GS,
"A cooperative in Brazil ships 320 bags of green coffee, each of mass 60 kg, in a single container from the port of Santos to Rotterdam. The ship travels 9 800 km at an average speed of 20 km/h. Shipping the container costs 4 350 US dollars (USD). The importer pays 6.40 USD per kilogram of coffee, of which the farmers receive 1.85 USD.",
[P("Calculate","Calculate the total mass of coffee in the container, in kilograms.",1,[f"320 × 60 = {mass} kg (1)"],"D",f"{mass} kg"),
 P("Write","Write your answer to part (a) in standard form.",1,[f"1.92 × 10⁴ kg (1)"],"D","1.92 × 10⁴ kg"),
 P("Calculate","Calculate the time taken for the voyage, in hours.",2,["time = distance ÷ speed = 9 800 ÷ 20 (1)",f"{g(hrs)} hours (1)"],"D",f"{g(hrs)} h"),
 P("Calculate","Convert your answer to part (c) to days, correct to 1 decimal place.",1,[f"{g(hrs)} ÷ 24 = {g(days,1)} days (1)"],"D",f"{g(days,1)} days"),
 P("Calculate","Calculate the shipping cost per kilogram of coffee, in cents, correct to 2 significant figures.",2,[f"4 350 ÷ {mass} = {cpk:.4f} USD (1)", f"{cpk*100:.2f} cents ≈ 23 cents (1)"],"D","23 cents"),
 P("Calculate","Calculate the percentage of the 6.40 USD price that the farmers receive, correct to 1 decimal place.",2,["1.85 ÷ 6.40 × 100 (1)",f"{share:.1f}% (1)"],"D",f"{share:.1f}%"),
 P("Calculate","The ship produces 12 g of CO₂ for every tonne of cargo carried for 1 km. Calculate the CO₂ produced by this container's journey. Give your answer in grams in standard form, correct to 3 significant figures.",3,[f"Mass = {g(mass/1000)} tonnes (1)", f"{g(mass/1000)} × 9 800 × 12 = {co2:,.0f} g (1)", "2.26 × 10⁶ g (1)"],"D","2.26 × 10⁶ g"),
 P("Justify","A trader claims, \"Shipping costs are the main reason farmers receive such a small share of the price.\" Justify whether the data supports this claim.",4,["Money not going to farmers = 6.40 − 1.85 = 4.55 USD per kg (1)",f"Shipping is about {cpk:.2f} USD per kg (1)",f"Shipping is only about {sp:.0f}% of the gap (1)","Conclusion: claim not supported; other costs/profits (roasting, retail, margins) account for most of the gap (1)"],"C","Claim not supported")])

# E2 aluminium
used=400; rec=used*0.62; energy=rec*14000; saved=energy*0.95
extra=used*0.8-rec; n=math.ceil((80-62)/3); hh=saved/3600
Q("Number","EASY",GS,
"In 2023 the residents of the town of Tamarin used 400 tonnes of aluminium cans, and 62% of this metal was collected for recycling. Making one tonne of new aluminium takes 14 000 kWh of energy, but making one tonne from recycled cans uses only 5% of that energy. The council wants to raise the recycling rate to 80%.",
[P("Calculate","Calculate the mass of aluminium recycled in 2023.",2,["0.62 × 400 (1)",f"{g(rec)} tonnes (1)"],"D",f"{g(rec)} tonnes"),
 P("Calculate","Calculate the energy needed to make this mass of aluminium from new material. Give your answer in standard form.",2,[f"{g(rec)} × 14 000 = {energy:,.0f} kWh (1)","3.472 × 10⁶ kWh (1)"],"D","3.472 × 10⁶ kWh"),
 P("Calculate","Calculate the energy saved by recycling this mass of aluminium rather than making it new.",2,["Saving is 95% of the energy (1)",f"0.95 × {energy:,.0f} = {saved:,.0f} kWh (1)"],"D",f"{saved:,.0f} kWh"),
 P("Calculate","A household uses 3 600 kWh of electricity per year. Find how many households could be supplied for a year with the energy in part (c), to the nearest whole number.",2,[f"{saved:,.0f} ÷ 3 600 (1)",f"{round(hh)} households (1)"],"D",f"{round(hh)}"),
 P("Calculate","Calculate how many extra tonnes must be recycled each year to reach the 80% target.",2,[f"0.8 × 400 = 320 tonnes (1)",f"320 − {g(rec)} = {g(extra)} tonnes (1)"],"D",f"{g(extra)} tonnes"),
 P("Calculate","The council predicts the recycling rate will rise by 3 percentage points each year after 2023. Find the number of years needed to reach at least 80%.",3,["62 + 3n ≥ 80 (1)","n ≥ 6 (1)","6 years (1)"],"D","6 years"),
 P("Explain","Explain why the council's model 62 + 3n cannot be used for many years into the future.",2,["For n = 13 the model gives 101% (1)","A rate cannot exceed 100%, so the model is only valid up to n = 12 (1)"],"C","Exceeds 100%")])

# E3 garment wages
w=[118,125,130,130,135,140,142,150,155,160,390]
import statistics as st
mean=st.mean(w); med=st.median(w); rng=max(w)-min(w); under=sum(1 for x in w if x<200)
Q("Statistics and probability","EASY",FD,
"A garment factory in Dhaka employs 11 workers on one production line. Their monthly wages, in US dollars (USD), are: 118, 125, 130, 130, 135, 140, 142, 150, 155, 160, 390. The highest wage belongs to the line supervisor. A local charity says a living wage in Dhaka is 200 USD per month.",
[P("State","Write down the modal wage.",1,["130 USD (1)"],"D","130"),
 P("State","Find the median wage.",1,["140 USD (1)"],"D","140"),
 P("Calculate","Calculate the mean wage, correct to 1 decimal place.",2,[f"Sum = {sum(w)} (1)",f"{sum(w)} ÷ 11 = {mean:.1f} USD (1)"],"D",f"{mean:.1f}"),
 P("Calculate","Find the range of the wages.",1,[f"390 − 118 = {rng} USD (1)"],"D",f"{rng}"),
 P("Calculate","Calculate the percentage of the workers who earn less than the living wage, correct to 1 decimal place.",2,[f"{under} of 11 workers (1)",f"{under/11*100:.1f}% (1)"],"D",f"{under/11*100:.1f}%"),
 P("Justify","The factory owner advertises the mean wage. Justify whether the mean or the median gives a fairer picture of what a typical worker earns.",3,["Mean is pulled up by the supervisor's 390 USD (outlier) (1)",f"Mean {mean:.1f} is higher than 10 of the 11 workers' wages (1)","Median 140 is more typical, so the median is fairer (1)"],"C","Median"),
 P("Show that","The union asks for a flat rise of 20 USD for everyone. Show that this is a larger percentage rise for the worker on 118 USD than for the worker on 160 USD.",3,[f"20 ÷ 118 × 100 = {20/118*100:.1f}% (1)",f"20 ÷ 160 × 100 = 12.5% (1)",f"{20/118*100:.1f}% > 12.5% (1)"],"D","16.9% > 12.5%"),
 P("Suggest","Suggest one reason why a flat rise may be fairer to low-paid workers than a rise of 10% for everyone.",2,["10% of a low wage gives a small amount (1)","A flat rise gives all workers the same extra money, narrowing the gap (1)"],"C","Flat rise helps low-paid more")])

# E4 water kiosk
K=lambda x:4+0.5*x; V=lambda x:1.2*x
x_eq=4/0.7; use=25*6*30/100
Q("Algebra","EASY",FD,
"In a settlement outside Kisumu, households can buy water from a community kiosk or from a vendor carrying jerrycans. The kiosk charges a fixed monthly fee of 4 USD plus 0.50 USD for every 100 litres. The vendor charges 1.20 USD for every 100 litres with no fixed fee. Let x be the volume of water used in a month, measured in units of 100 litres.",
[P("Calculate","Calculate the monthly cost at the kiosk and with the vendor for 12 units (1 200 litres).",2,[f"Kiosk: 4 + 0.5 × 12 = {K(12):g} USD (1)",f"Vendor: 1.2 × 12 = {V(12):g} USD (1)"],"D","10 USD; 14.40 USD"),
 P("Write","Write expressions for the monthly cost, K at the kiosk and V with the vendor, in terms of x.",2,["K = 4 + 0.5x (1)","V = 1.2x (1)"],"D","K = 4 + 0.5x; V = 1.2x"),
 P("Calculate","Solve 4 + 0.5x = 1.2x and interpret your solution in litres, correct to the nearest 10 litres.",3,["0.7x = 4 (1)",f"x = {x_eq:.2f} (1)",f"About {round(x_eq*100,-1):.0f} litres: above this the kiosk is cheaper (1)"],"D","About 570 litres"),
 P("Explain","State what the gradient 0.5 means in the kiosk cost model.",1,["Cost in USD of each extra 100 litres (1)"],"D","0.50 USD per 100 L"),
 P("Calculate","A household of 6 people uses 25 litres per person per day for 30 days. Calculate the monthly saving from using the kiosk instead of the vendor.",3,[f"Use = 4 500 L = {use:g} units (1)",f"Kiosk {K(use):g} USD, vendor {V(use):g} USD (1)",f"Saving {V(use)-K(use):g} USD (1)"],"D",f"{V(use)-K(use):g} USD"),
 P("Justify","The council's guideline says that water should cost no more than 3% of household income. A household earns 90 USD per month and uses the kiosk for 4 500 litres. Justify whether the guideline is met.",3,[f"3% of 90 = 2.70 USD (1)",f"Kiosk cost {K(use):g} USD is {K(use)/90*100:.1f}% of income (1)","Guideline not met because 29.4% is far above 3% (1)"],"C","Not met"),
 P("Suggest","Suggest one way the council could make kiosk water more affordable for low-income households.",2,["A practical measure, e.g. subsidised first block of water / lower fixed fee (1)","Linked to reducing the cost as a share of income (1)"],"C","Subsidy / lower fee")])
