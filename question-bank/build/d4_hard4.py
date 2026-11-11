from d4_common import *

# H13 carbon budget
Sn=lambda n:80*(1-0.97**n)/0.03
nb=math.log(0.4375)/math.log(0.97); nbi=math.ceil(nb)
Q("Sequences and series","HARD",GS,
"A country emitted 80 million tonnes (Mt) of carbon dioxide in 2025. Its government promises to cut emissions by 3% each year, so each year's emissions are 97% of the previous year's. Scientists say the country has a remaining carbon budget of 1 500 Mt of CO₂ in total starting from 2025 (the emissions of 2025 count towards the budget).",
[P("Calculate","Calculate the country's emissions in 2026 and in 2030, correct to 3 significant figures.",3,["2026: 80 × 0.97 = 77.6 Mt (1)","2030: n = 5, 80 × 0.97⁵ (1)",f"{80*0.97**5:.3g} Mt (1)"],"D",f"77.6; {80*0.97**5:.3g}"),
 P("Write","Write down the first term and the common ratio of this geometric sequence.",1,["a = 80, r = 0.97 (1)"],"D","80; 0.97"),
 P("Calculate","Calculate the total emissions from 2025 to 2034 inclusive (10 years), correct to 3 significant figures.",3,["S₁₀ = 80(1 − 0.97¹⁰) ÷ (1 − 0.97) (1)",f"1 − 0.97¹⁰ = {1-0.97**10:.4f} (1)",f"{Sn(10):.3g} Mt (1)"],"D",f"{Sn(10):.3g} Mt"),
 P("Calculate","Use logarithms to find the number of years of emissions after which the total first exceeds the 1 500 Mt budget.",4,["80(1 − 0.97ⁿ) ÷ 0.03 > 1 500 (1)","0.97ⁿ < 0.4375 (1)",f"n > log 0.4375 ÷ log 0.97 = {nb:.1f} (1)",f"{nbi} years, i.e. during {2025+nbi-1} (1)"],"D",f"{nbi} years"),
 P("Calculate","Show that the sum to infinity of this sequence is more than the budget.",2,["S∞ = 80 ÷ (1 − 0.97) (1)","= 2 667 Mt > 1 500 Mt (1)"],"D","2 667 Mt"),
 P("Calculate","Find the smallest yearly percentage cut, p, for which the sum to infinity does not exceed 1 500 Mt. Give p to 2 decimal places.",2,["80 ÷ p ≤ 1 500, with r = 1 − p/100 (1)","p ≥ 5.33% (1)"],"D","5.33%"),
 P("Justify","A minister says that the 3% yearly cut is enough because \"emissions keep falling every year\". Justify whether this statement is correct.",3,["Emissions do fall each year (1)","But total emissions still exceed the budget around the stated year (1)","So falling emissions are not enough; the cut must be at least 5.33% or reach net zero (1)"],"C","Not enough")])

# H14 progressive tax
T=lambda x:0 if x<=5000 else (0.1*(x-5000) if x<=20000 else 1500+0.25*(x-20000))
x0=(6500+3500)/0.25; xb=3500/0.13
Q("Functions and graphs","HARD",FD,
"A country uses a progressive income tax on yearly income x US dollars. Nothing is paid on the first 5 000 USD. The next part of income, from 5 000 USD to 20 000 USD, is taxed at 10%. Any income above 20 000 USD is taxed at 25%. A political party proposes replacing this with a flat tax of 12% on all income.",
[P("Calculate","Calculate the tax paid by a person earning 14 000 USD.",2,["10% of (14 000 − 5 000) (1)",f"{T(14000):.0f} USD (1)"],"D",f"{T(14000):.0f} USD"),
 P("Calculate","Calculate the tax paid by a person earning 30 000 USD, and the percentage of income this represents, correct to 1 decimal place.",3,["10% of 15 000 = 1 500 (1)","25% of 10 000 = 2 500, total 4 000 USD (1)",f"{4000/30000*100:.1f}% (1)"],"D",f"4 000 USD; {4000/30000*100:.1f}%"),
 P("Show that","Show that for x > 20 000 the tax is T = 0.25x − 3 500.",2,["T = 1 500 + 0.25(x − 20 000) (1)","= 1 500 + 0.25x − 5 000 = 0.25x − 3 500 (1)"],"D","Shown"),
 P("Calculate","A person pays 6 500 USD in tax. Find their income.",2,["0.25x − 3 500 = 6 500 (1)","x = 40 000 USD (1)"],"D","40 000 USD"),
 P("Calculate","Find the income at which the progressive tax and the flat 12% tax are equal, correct to the nearest dollar.",3,["0.25x − 3 500 = 0.12x (1)","0.13x = 3 500 (1)",f"x = {round(xb)} USD (1)"],"D",f"{round(xb)} USD"),
 P("Justify","Justify whether the flat tax proposal would benefit a person earning 10 000 USD and a person earning 100 000 USD, and comment on its fairness.",4,[f"At 10 000: progressive tax {T(10000):.0f} USD, flat {0.12*10000:.0f} USD, so the low earner pays more under the flat tax (1)",f"At 100 000: progressive {T(100000):.0f} USD, flat {0.12*100000:.0f} USD, so the high earner pays far less (1)","The flat tax benefits high earners and hurts low earners (1)","Fairness comment, e.g. progressive tax links payment to ability to pay; flat tax is simpler but increases inequality (1)"],"C","Flat tax favours high earners")])

# H15 rational
Cn=lambda n:(600+0.9*n)/n
Q("Functions and graphs","HARD",GS,
"A food-rescue charity in Johannesburg collects unsold food from supermarkets and turns it into meals. Each day its fixed costs for the kitchen are 600 rand and each meal costs a further 0.90 rand in ingredients and packaging. The cost per meal is C = (600 + 0.9n) ÷ n, where n is the number of meals prepared in a day. The kitchen can prepare up to 1 500 meals a day.",
[P("Calculate","Calculate the cost per meal when n = 100 and when n = 400.",2,[f"n = 100: {Cn(100):g} rand (1)",f"n = 400: {Cn(400):g} rand (1)"],"D",f"{Cn(100):g}; {Cn(400):g}"),
 P("Show that","Show that C = 600 ÷ n + 0.9.",1,["Dividing each term by n (1)"],"D","Shown"),
 P("Describe","Describe what happens to C as n becomes very large and state the equation of the horizontal asymptote.",2,["C approaches 0.9 rand (1)","y = 0.9 (1)"],"D","C → 0.9"),
 P("Solve","The charity wants a cost of no more than 1.20 rand per meal. Find the least number of meals needed.",3,["600 ÷ n + 0.9 ≤ 1.2 (1)","600 ÷ n ≤ 0.3 (1)","n ≥ 2 000 (1)"],"D","2 000"),
 P("Calculate","Find the lowest cost per meal that the charity can achieve using its kitchen capacity, and the percentage by which it is more than the 0.90 rand variable cost.",3,[f"C(1 500) = {Cn(1500):g} rand (1)","(1.3 − 0.9) ÷ 0.9 (1)",f"{(Cn(1500)-0.9)/0.9*100:.1f}% (1)"],"D",f"{Cn(1500):g} rand; {(Cn(1500)-0.9)/0.9*100:.1f}%"),
 P("Justify","Justify whether the target in part (d) can be met and suggest a change that would help.",3,["Target needs 2 000 meals; capacity is 1 500 (1)","So the target cannot be met with the present kitchen (1)","A sensible change, e.g. second kitchen / extend capacity / reduce fixed costs by sharing premises (1)"],"C","Cannot be met"),
 P("Comment","Comment on the idea that a meal costing 1.30 rand to produce is good value compared with food that would otherwise be thrown away.",2,["Rescued food would have been wasted so cost saved in disposal / emissions avoided (1)","Judgement comparing the price with the value to hungry families (1)"],"C","Good value")])
