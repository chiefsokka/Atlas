from d4_common import *

# M1 port growth
T=lambda n:1.4*1.045**n
first=next(n for n in range(1,60) if T(n)>2.0); cap=next(n for n in range(1,60) if T(n)>2.2)
Q("Functions and graphs","MEDIUM",GS,
"The container port of Mombasa handled 1.4 million twenty-foot containers (TEU) in 2020. Port managers model the yearly throughput T million TEU, n years after 2020, by T = 1.4 × 1.045ⁿ. The port's quay can handle at most 2.2 million TEU a year, and building a new terminal takes 3 years.",
[P("Calculate","Use the model to estimate the throughput in 2021 and in 2026, correct to 3 significant figures.",3,["2021: 1.4 × 1.045 = 1.463 ≈ 1.46 (1)",f"n = 6 (1)",f"2026: {T(6):.3g} million TEU (1)"],"D",f"{T(1):.3g}; {T(6):.3g}"),
 P("Explain","State what the numbers 1.4 and 1.045 represent in the model.",2,["1.4 is the throughput in 2020 in million TEU (1)","1.045 means throughput increases by 4.5% each year (1)"],"D","Initial value; 4.5% growth"),
 P("Calculate","Calculate the percentage increase in throughput between 2020 and 2026, correct to 1 decimal place.",2,[f"({T(6):.4f} − 1.4) ÷ 1.4 × 100 (1)",f"{(1.045**6-1)*100:.1f}% (1)"],"D",f"{(1.045**6-1)*100:.1f}%"),
 P("Calculate","Use trial and improvement (a table of values) to find the first year in which the throughput exceeds 2.0 million TEU.",3,[f"n = {first-1}: T = {T(first-1):.3f}, below 2.0 (1)",f"n = {first}: T = {T(first):.3f}, above 2.0 (1)",f"Year {2020+first} (1)"],"D",f"{2020+first}"),
 P("Calculate","Find the first year in which the model predicts the throughput exceeds the quay capacity of 2.2 million TEU.",2,[f"n = {cap-1}: {T(cap-1):.3f}; n = {cap}: {T(cap):.3f} (1)",f"{2020+cap} (1)"],"D",f"{2020+cap}"),
 P("Justify","The managers must decide on the new terminal early enough for it to be ready before capacity is exceeded. Justify the latest year in which the decision can be made, given the 3-year build time.",2,[f"Capacity is exceeded in {2020+cap}; building takes 3 years (1)",f"So the decision must be made by {2020+cap-3} (1)"],"C",f"{2020+cap-3}"),
 P("Suggest","Suggest one reason why throughput might not follow this model beyond 2030.",2,["Growth may slow due to economic downturn / competition from other ports / trade disruption (1)","Exponential growth cannot continue without limit because of capacity (1)"],"C","Model limits")])

# M2 tree planting AP
n4=next(n for n in range(1,50) if n/2*(2400+150*(n-1))>=20000)
u=lambda n:1200+150*(n-1); S=lambda n:n/2*(2*1200+(n-1)*150)
n3=next(n for n in range(1,100) if u(n)>3000)
Q("Sequences and series","MEDIUM",GS,
"A reforestation project in Costa Rica plants 1 200 trees in its first year. Each following year it plants 150 more trees than the year before. Only 80% of planted trees survive to maturity, and a mature tree absorbs about 22 kg of CO₂ each year. The project aims to have 20 000 trees planted in total.",
[P("Write","Write down the number of trees planted in years 2 and 3.",1,["1 350 and 1 500 (1)"],"D","1350; 1500"),
 P("Write","Find an expression for the number of trees planted in year n.",2,["Arithmetic sequence, a = 1 200, d = 150 (1)","uₙ = 1 200 + 150(n − 1) = 1 050 + 150n (1)"],"D","1050 + 150n"),
 P("Calculate","Calculate the number of trees planted in year 12.",1,[f"{u(12)} (1)"],"D",f"{u(12)}"),
 P("Calculate","Calculate the total number of trees planted in the first 10 years.",2,["S₁₀ = 10/2 (2 × 1 200 + 9 × 150) (1)",f"{S(10):.0f} trees (1)"],"D",f"{S(10):.0f}"),
 P("Calculate","Calculate the CO₂ absorbed per year by the trees from part (d) that survive, in tonnes.",3,[f"80% survive: {0.8*S(10):.0f} trees (1)",f"{0.8*S(10):.0f} × 22 = {0.8*S(10)*22:.0f} kg (1)",f"{0.8*S(10)*22/1000:.2f} tonnes (1)"],"D",f"{0.8*S(10)*22/1000:.2f} tonnes"),
 P("Calculate","Find the first year in which the project's cumulative planting reaches 20 000 trees.",3,["n/2 (2400 + 150(n − 1)) ≥ 20 000 (1)",f"n = {n4-1} gives {S(n4-1):.0f}, n = {n4} gives {S(n4):.0f} (1)",f"Year {n4} (1)"],"D",f"Year {n4}"),
 P("Suggest","Suggest two reasons why the number of trees that survive might be lower than 80%, and one way the project could improve survival.",3,["A valid reason, e.g. drought/pests (1)","A second valid reason, e.g. grazing / poor soil (1)","A practical improvement, e.g. watering, local species, fencing (1)"],"C","Reasons and improvement")])

# M3 quadratic
P_=lambda x:-2*x*x+60*x-300
r1=15-math.sqrt(75); r2=15+math.sqrt(75)
Q("Functions and graphs","MEDIUM",FD,
"A women's cooperative in Guatemala weaves cloth bags to sell at fair-trade fairs. The weekly profit P, in US dollars, when the cooperative makes x bags is modelled by P = −2x² + 60x − 300, for 0 ≤ x ≤ 30. Their loom space limits them to 30 bags a week.",
[P("Calculate","Calculate the profit when x = 10.",1,[f"−200 + 600 − 300 = {P_(10)} USD (1)"],"D",f"{P_(10)} USD"),
 P("Explain","Explain what P(0) = −300 means in this situation.",2,["Making no bags gives a loss of 300 USD (1)","Fixed costs such as rent and loom upkeep must still be paid (1)"],"D","Fixed costs"),
 P("Calculate","Solve −2x² + 60x − 300 = 0, giving your answers correct to 1 decimal place.",3,["x² − 30x + 150 = 0 (1)",f"x = 15 ± √75 (1)",f"x = {r1:.1f} and x = {r2:.1f} (1)"],"D",f"{r1:.1f}; {r2:.1f}"),
 P("Interpret","Hence state the range of whole numbers of bags for which the cooperative makes a profit.",2,[f"Profit between the roots {r1:.2f} and {r2:.2f} (1)","7 to 23 bags (1)"],"D","7 to 23"),
 P("Calculate","Find the number of bags that gives the maximum profit and the value of the maximum profit.",3,["Axis of symmetry x = −60 ÷ (2 × −2) = 15 (1)",f"P(15) = {P_(15)} (1)","15 bags and 150 USD (1)"],"D","15 bags; 150 USD"),
 P("Justify","A buyer offers to purchase all 30 bags each week. Justify whether the cooperative should accept, and state what price change would make the offer worthwhile.",4,[f"P(30) = {P_(30)} USD (1)","This is a loss (1)","Reject, unless the price rises; making fewer bags gives a higher profit (1)","A sensible condition, e.g. a higher price per bag or lower cost per bag (1)"],"C","Reject: loss of 300")])

# M4 income distribution
cls=[(0,200,18),(200,400,46),(400,600,70),(600,800,40),(800,1200,26)]
mids=[100,300,500,700,1000]; N=sum(c[2] for c in cls); mean=sum(m*c[2] for m,c in zip(mids,cls))/N
cum=[18,64,134,174,200]; med=400+(100-64)/70*200; pov=64/N*100
Q("Statistics and probability","MEDIUM",FD,
"A survey of 200 households in a town records monthly income m in US dollars (USD).\nIncome m (USD) | 0 ≤ m < 200 | 200 ≤ m < 400 | 400 ≤ m < 600 | 600 ≤ m < 800 | 800 ≤ m < 1200\nNumber of households | 18 | 46 | 70 | 40 | 26\nThe national poverty line is 400 USD per month for a household. A government report says that \"fewer than 10% of households in this town are poor\".",
[P("Complete","Complete the cumulative frequency for each class: 18, __, __, __, __.",2,["64 and 134 (1)","174 and 200 (1)"],"D","64, 134, 174, 200"),
 P("Calculate","Calculate an estimate of the mean monthly income.",3,["Midpoints 100, 300, 500, 700, 1 000 (1)",f"Σfm = {sum(m*c[2] for m,c in zip(mids,cls)):.0f} (1)",f"{mean:g} USD (1)"],"D",f"{mean:g} USD"),
 P("Calculate","Use linear interpolation within the median class to estimate the median income, correct to the nearest USD.",3,["Median is the 100th household, in 400 ≤ m < 600 (1)","400 + (100 − 64) ÷ 70 × 200 (1)",f"{round(med)} USD (1)"],"D",f"{round(med)} USD"),
 P("Calculate","Calculate the percentage of households below the poverty line.",2,["64 households have m < 400 (1)",f"{pov:g}% (1)"],"D",f"{pov:g}%"),
 P("Comment","Comment on the government report using your answer to part (d).",2,["32% is far more than 10% (1)","So the report is not supported by the survey data (1)"],"C","Report not supported"),
 P("Justify","The upper class has the widest interval. Justify whether the mean or the median better describes a typical household here.",3,["Mean uses midpoint 1 000, which is only an estimate for the wide top class (1)","Large incomes in the top class raise the mean above the median (1)","Median is more representative of the typical household; the median 503 is below the mean 523 (1)"],"C","Median")])

# M5 simultaneous
x=30;y=20
Q("Algebra","MEDIUM",FD,
"A fair-trade roaster in Hamburg buys washed coffee beans from Ethiopia at 4.20 euros per kg and natural beans from a Rwandan cooperative at 3.60 euros per kg. To make one 50 kg batch of house blend she pays 198 euros for the beans. Let x be the mass of washed beans in kg and y the mass of natural beans in kg in one batch.",
[P("Write","Write two equations for x and y.",2,["x + y = 50 (1)","4.2x + 3.6y = 198 (1)"],"D","x + y = 50; 4.2x + 3.6y = 198"),
 P("Solve","Solve your equations to find x and y.",3,["Eliminates one variable, e.g. 0.6x = 18 (1)","x = 30 (1)","y = 20 (1)"],"D","x = 30, y = 20"),
 P("Calculate","The blend sells at 6.80 euros per kg. Calculate the profit on one batch before other costs.",2,["50 × 6.80 = 340 euros (1)","340 − 198 = 142 euros (1)"],"D","142 euros"),
 P("Calculate","Next season, the price of washed beans rises by 5% (the natural beans' price is unchanged). Calculate the cost of the same batch.",3,["New price 4.41 euros (1)","30 × 4.41 = 132.30 (1)","132.30 + 72 = 204.30 euros (1)"],"D","204.30 euros"),
 P("Solve","Find the greatest mass of washed beans she can use in a 50 kg batch if the batch must cost no more than 198 euros at the new prices.",3,["4.41x + 3.6(50 − x) ≤ 198 (1)","0.81x ≤ 18 (1)","x ≤ 22.2 kg (1)"],"D","22.2 kg"),
 P("Justify","The roaster wants to keep paying farmers fair prices. Justify whether she should raise the shelf price or change the blend.",3,["States a choice (1)","Supports it with figures, e.g. price rise of 6.30 euros per batch is about 0.13 euros/kg (1)","Considers the effect on farmers, e.g. using less washed coffee cuts the Ethiopian cooperative's sales (1)"],"C","Raise the price, with reasons")])
