from d4_common import *

# E13 banana split
unit=1.80/18; gr=3*unit; sup=10*unit
Q("Number","EASY",FD,
"A 1 kg pack of bananas sells in a supermarket for 1.80 euros. The price is shared between the grower, the shipping company, the ripening depot and the supermarket in the ratio 3 : 2 : 3 : 10. A fair-trade scheme proposes to raise the grower's payment to 0.42 euros per pack, with the supermarket's share reduced so that the shelf price stays the same.",
[P("Calculate","Calculate the total number of parts in the ratio and the value of one part.",2,["3 + 2 + 3 + 10 = 18 parts (1)","1.80 ÷ 18 = 0.10 euros (1)"],"D","18 parts; 0.10 euros"),
 P("Calculate","Calculate the amount the grower receives under the current ratio.",1,[f"3 × 0.10 = {gr:.2f} euros (1)"],"D","0.30 euros"),
 P("Calculate","Calculate the amount the supermarket currently receives.",1,[f"10 × 0.10 = {sup:.2f} euros (1)"],"D","1.00 euros"),
 P("Calculate","Calculate the percentage increase in the grower's payment under the fair-trade scheme.",2,["(0.42 − 0.30) ÷ 0.30 × 100 (1)","40% (1)"],"D","40%"),
 P("Calculate","Calculate the supermarket's new amount and the percentage decrease in its share.",3,["Supermarket new = 1.00 − 0.12 = 0.88 euros (1)","0.12 ÷ 1.00 × 100 (1)","12% (1)"],"D","0.88 euros; 12%"),
 P("Write","Write the new ratio of grower : supermarket in its simplest form.",2,["0.42 : 0.88 = 42 : 88 (1)","21 : 44 (1)"],"D","21 : 44"),
 P("Calculate","The cooperative sells 90 000 kg of bananas a year. Calculate its extra income under the scheme.",2,["90 000 × 0.12 (1)","10 800 euros (1)"],"D","10 800 euros"),
 P("Justify","A supermarket manager says the scheme is unfair because it takes money from the supermarket. Justify a response using the figures.",3,["Supermarket still receives the largest share, 0.88 of 1.80 euros (1)","Grower's gain of 0.12 euros is a 40% rise while supermarket's loss is 12% (1)","Conclusion linked to fairness/development, e.g. grower's income is raised substantially at small cost to the retailer (1)"],"C","Fair")])

# E14 regression
xs=[4.2,5.6,6.8,7.5,8.9,9.6,10.4,12.1]; ys=[2.1,3.0,3.9,4.2,5.8,6.1,7.4,9.2]
n=len(xs); mx=sum(xs)/n; my=sum(ys)/n
b=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs); a=my-b*mx
bb=round(b,2); aa=round(a,2)
Q("Statistics and probability","EASY",FD,
"A researcher compares the mean number of years of schooling (x) with the yearly income per person in thousands of US dollars (y) for eight regions. (Invented data.)\nRegion | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8\nYears of schooling x | 4.2 | 5.6 | 6.8 | 7.5 | 8.9 | 9.6 | 10.4 | 12.1\nIncome y (thousand USD) | 2.1 | 3.0 | 3.9 | 4.2 | 5.8 | 6.1 | 7.4 | 9.2\n"
f"The line of best fit is y = {bb}x {'−' if aa<0 else '+'} {abs(aa)}.",
[P("Describe","Describe the type and strength of the correlation between x and y.",2,["Positive correlation (1)","Strong (points close to a line) (1)"],"D","Strong positive"),
 P("Calculate","Calculate the mean of x and the mean of y.",2,[f"x̄ = {mx:.3f} (1)",f"ȳ = {my:.3f} (1)"],"D",f"{mx:.3f}; {my:.3f}"),
 P("Calculate","Use the line of best fit to estimate the income when x = 11.",2,[f"{bb} × 11 {'−' if aa<0 else '+'} {abs(aa)} (1)",f"{bb*11+aa:.2f} thousand USD (1)"],"D",f"{bb*11+aa:.2f}"),
 P("Explain","Interpret the gradient of the line in this context.",2,[f"Gradient {bb} (1)","Each extra year of schooling is associated with about this many thousand USD more income (1)"],"D","Income per extra year"),
 P("Calculate","Region 4 has income 4.2. Find the difference between its actual income and the income predicted by the line.",2,[f"Predicted = {bb*7.5+aa:.2f} (1)",f"Difference = {abs(4.2-(bb*7.5+aa)):.2f} thousand USD (1)"],"D",f"{abs(4.2-(bb*7.5+aa)):.2f}"),
 P("Explain","Explain why it would be unreliable to use the line to estimate income for x = 20.",2,["20 is far outside the data range 4.2 to 12.1 (extrapolation) (1)","The relationship may not stay linear (1)"],"C","Extrapolation"),
 P("Comment","A student says, \"The data proves that building more schools makes a region richer.\" Comment on this claim.",3,["Correlation does not prove causation (1)","Other factors, e.g. income may enable schooling, health, trade (1)","Data from only 8 regions is a small sample (1)"],"C","Not proven")])

# E15 bike share
A=lambda r:2.5*r; B=lambda r:12+0.5*r
Q("Algebra","EASY",GS,
"A city in the Netherlands offers two bike-share plans. Plan A charges 1 euro to unlock a bike and 0.15 euros per minute. Plan B charges 12 euros per month and 0.05 euros per minute with no unlock fee. Every ride a commuter makes lasts 10 minutes and replaces a 4 km car journey that would produce 170 g of CO₂ per kilometre. Let r be the number of rides in one month.",
[P("Calculate","Calculate the cost of one 10-minute ride on Plan A.",1,["1 + 0.15 × 10 = 2.50 euros (1)"],"D","2.50 euros"),
 P("Write","Write expressions in terms of r for the monthly cost of Plan A and of Plan B.",2,["A = 2.5r (1)","B = 12 + 0.5r (1)"],"D","A = 2.5r; B = 12 + 0.5r"),
 P("Calculate","A commuter makes 40 rides in a month. Calculate the cost on each plan.",2,[f"A: {A(40):g} euros (1)",f"B: {B(40):g} euros (1)"],"D","100; 32"),
 P("Solve","Solve 2.5r > 12 + 0.5r and state the smallest number of rides for which Plan B is cheaper, checking your answer by substitution.",4,["2r > 12 (1)","r > 6 (1)","7 rides (1)","Check: r = 7 gives A = 17.5 and B = 15.5 euros, so B is cheaper (1)"],"D","7 rides"),
 P("Calculate","Calculate the CO₂ avoided in a month by a commuter making 40 such rides instead of car journeys. Give your answer in kg.",2,["40 × 4 × 170 = 27 200 g (1)","27.2 kg (1)"],"D","27.2 kg"),
 P("Justify","A tourist expects to make 5 rides in a month. Justify which plan she should choose and state one other factor she might consider.",4,[f"Plan A: {A(5):g} euros (1)",f"Plan B: {B(5):g} euros (1)","Plan A is cheaper for 5 rides (1)","Another factor, e.g. convenience of a monthly commitment, bike availability (1)"],"C","Plan A")])
