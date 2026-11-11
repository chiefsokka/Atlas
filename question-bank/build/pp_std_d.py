import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part as P, write
S = "Standard Mathematics"
D = "D-REALLIFE"
def f(x, d=2): return f"{x:.{d}f}"
def t(rows): return "\n".join(" | ".join(str(c) for c in r) for r in rows)
GC_OS = "orientation in space and time"
GC_ID = "identities and relationships"
GC_PC = "personal and cultural expression"
GC_ST = "scientific and technical innovation"
GC_GS = "globalization and sustainability"
GC_FD = "fairness and development"

# ---------- Q1 commute (EASY) ----------
cl = ["0 ≤ t < 10", "10 ≤ t < 20", "20 ≤ t < 30", "30 ≤ t < 40", "40 ≤ t < 50"]
fr = [6, 14, 12, 6, 2]; mids = [5, 15, 25, 35, 45]; n = sum(fr)
cum = [sum(fr[:i+1]) for i in range(5)]
sfm = sum(a*b for a, b in zip(fr, mids)); mean = sfm/n
new_mean = (sfm + 12*38)/(n+12)
rows = [["Time t (minutes)", "Frequency"]] + [[c, x] for c, x in zip(cl, fr)]
PP(S, D, "Statistics and probability", "EASY", global_context=GC_OS, calc=True,
   context="A school in Karachi surveys 40 students about how long their journey to school takes. The results are grouped in the table below. The school bus company will add a new route only if more than 25% of students travel for 30 minutes or more.\n" + t(rows),
   parts=[
    P("State", "Write down the modal class.", 1, ["10 ≤ t < 20"], "D", "10 ≤ t < 20"),
    P("Write down", "Write down the cumulative frequencies for the five classes, in order.", 2, [f"Correct first three values {cum[:3]} (1)", f"Correct last two values {cum[3:]} (1)"], "D", str(cum)),
    P("Estimate", "Estimate the mean journey time.", 3, ["Uses midpoints 5, 15, 25, 35, 45 (1)", f"Σfm = {sfm} (1)", f"{sfm} ÷ {n} = {f(mean,1)} minutes (1)"], "D", f"{f(mean,1)} minutes"),
    P("Decide", "Decide whether the bus company should add the new route. Show your working.", 3, [f"{fr[3]+fr[4]} students travel 30 minutes or more (1)", f"{(fr[3]+fr[4])/n*100:.0f}% (1)", "20% is not more than 25%, so no new route (1) (accept ECF)"], "C", "No, 20% < 25%"),
    P("Estimate", "Use the cumulative frequencies to estimate the median journey time and comment on how it compares with the mean.", 3, [f"Median at 20th value = 20 minutes (1) (accept 20 to 21)", "Mean (21.0) is slightly greater than the median (1)", "A few long journeys pull the mean up / distribution slightly skewed to the right (1)"], "C", "Median about 20 min; mean slightly larger"),
    P("Explain", "Explain why the mean calculated in part (c) is only an estimate.", 1, ["Exact times are unknown; midpoints of classes are used (1)"], "A", "Midpoints used"),
    P("Calculate", "A new housing estate adds 12 students whose journey times have a mean of 38 minutes. Estimate the new mean for all 52 students.", 2, [f"({sfm} + 12 × 38) ÷ 52 (1)", f"{f(new_mean,1)} minutes (1)"], "D", f"{f(new_mean,1)} minutes"),
   ])

# ---------- Q2 simple interest (EASY) ----------
P0 = 800
i4 = P0*0.035*4; yrs = math.ceil(200/(P0*0.035))
cB4 = P0*1.03**4; cA8 = P0+P0*0.035*8; cB8 = P0*1.03**8; c35 = P0*1.035**4
PP(S, D, "Number", "EASY", global_context=GC_FD, calc=True,
   context="Amira is saving for a laptop that costs $1000. She deposits $800 in Bank A, which pays 3.5% simple interest per year. Bank B offers 3% interest per year, compounded annually. She will not add any more money to the account.",
   parts=[
    P("Calculate", "Calculate the interest Amira earns in Bank A after 4 years.", 2, ["800 × 0.035 × 4 (1)", f"${f(i4)} (1)"], "D", f"${f(i4)}"),
    P("State", "Write down the total amount in Bank A after 4 years.", 1, [f"${f(P0+i4)} (ECF)"], "D", f"${f(P0+i4)}"),
    P("Calculate", "Find the smallest whole number of years after which Amira has enough money in Bank A to buy the laptop.", 3, ["Interest needed $200 (1)", "Annual interest $28, so 200 ÷ 28 = 7.14... (1)", "8 years (1)"], "D", "8 years"),
    P("Calculate", "Calculate the amount in Bank B after 4 years.", 2, ["800 × 1.03⁴ (1)", f"${f(cB4)} (1)"], "D", f"${f(cB4)}"),
    P("Compare", "Calculate the amount in each bank after 8 years and recommend which bank Amira should choose if she will wait 8 years. Justify your answer.", 3, [f"Bank A: ${f(cA8)} (1)", f"Bank B: ${f(cB8)} (1)", "Bank A is better because it gives more money after 8 years (1)"], "C", "Bank A"),
    P("Calculate", "Amira's friend says that 3.5% compound interest would give a much larger amount than 3.5% simple interest after 4 years. Calculate the difference between the two amounts and comment on her friend's claim.", 2, [f"800 × 1.035⁴ = ${f(c35)}, difference ${f(c35-(P0+i4))} (1)", "The difference is small so the claim is not true for this time period (1)"], "C", f"Difference ${f(c35-(P0+i4))}"),
    P("Suggest", "Suggest one reason why the calculations in this question might not give the amount Amira actually receives.", 2, ["Interest rate may change / bank may alter rate (1)", "Price of the laptop may change / tax on interest, so the amounts differ (1)"], "C", "Rates or prices may change"),
   ])

# ---------- Q3 recipe scaling (EASY) ----------
tomatoes = 750; tins = math.ceil(tomatoes/400)
cost = 1.125*1.80 + tins*0.95 + 0.225*6.40 + 3*0.40
pp_ = cost/15; margin = (1.20-pp_)/1.20*100
PP(S, D, "Number", "EASY", global_context=GC_PC, calc=True,
   context="A community kitchen prepares jollof rice for a cultural festival. The recipe for 6 portions uses: rice 450 g, tomatoes 300 g, cooking oil 90 ml and stock 1.2 litres. The kitchen must make 15 portions. Prices: rice $1.80 per kg, tomatoes $0.95 per 400 g tin, oil $6.40 per litre, stock $0.40 per litre.",
   parts=[
    P("Calculate", "Calculate the amount of rice, tomatoes and stock needed for 15 portions.", 3, ["Scale factor 2.5 used (1 for method, awarded with first correct value)", "Rice 1125 g and tomatoes 750 g (1)", "Stock 3 litres (1)"], "D", "Rice 1125 g, tomatoes 750 g, stock 3 L"),
    P("Write", "Write the ratio rice : tomatoes in its simplest form.", 1, ["3 : 2"], "A", "3 : 2"),
    P("Calculate", "Tomatoes can only be bought in whole tins. How many tins are needed for 15 portions, and how many grams will be left over?", 2, ["750 ÷ 400 = 1.875 so 2 tins (1)", "800 − 750 = 50 g left over (1)"], "D", "2 tins, 50 g left"),
    P("Calculate", "Calculate the total cost of the ingredients for 15 portions.", 3, ["Rice 1.125 × 1.80 = $2.03 and oil 0.225 × 6.40 = $1.44 (1)", "Tomatoes 2 × 0.95 = $1.90 and stock 3 × 0.40 = $1.20 (1)", f"Total ${f(cost)} (1) (accept $6.56 to $6.57)"], "D", f"${f(cost)}"),
    P("Calculate", "Each portion is sold for $1.20. Calculate the profit as a percentage of the selling price.", 3, [f"Cost per portion ${f(pp_,3)} (1)", f"Profit per portion ${f(1.20-pp_,3)} (1)", f"{f(margin,1)}% (1) (accept 63% to 64%)"], "D", f"{f(margin,1)}%"),
    P("Calculate", "A healthier version uses 35% less oil. Find the amount of oil needed for 6 portions.", 2, ["90 × 0.65 or 90 − 0.35 × 90 (1)", "58.5 ml (1)"], "D", "58.5 ml"),
    P("Comment", "A cook says that cooking time will also be 2.5 times longer for 15 portions. Comment on whether this is likely to be true.", 2, ["Not necessarily: ingredients scale proportionally but time does not (1)", "Reason, e.g. a bigger pot cooks at the same rate / heat is the same (1)"], "C", "Not necessarily"),
   ])

# ---------- Q4 garden (EASY) ----------
area = 12*8; soil = area-7.5; per = 2*(12+8); fence = per*14.5
bags = math.ceil(soil/4); bagc = bags*6.20; tot = fence+bagc; rem = 750-tot
pf = 2*(3+2.5); pfc = pf*14.5; tot2 = tot+pfc
PP(S, D, "Geometry and trigonometry", "EASY", global_context=GC_GS, calc=True,
   context="A community garden is a rectangle 12 m long and 8 m wide. A rectangular pond measuring 3 m by 2.5 m will be built inside it, and the rest is covered with soil. Fencing costs $14.50 per metre. One bag of soil covers 4 m² and costs $6.20. The committee's budget is $750.",
   parts=[
    P("Calculate", "Calculate the area of the whole garden.", 1, ["96 m²"], "D", "96 m²"),
    P("Calculate", "Calculate the area that must be covered with soil.", 2, ["Pond area 3 × 2.5 = 7.5 m² (1)", "96 − 7.5 = 88.5 m² (1)"], "D", "88.5 m²"),
    P("Calculate", "Calculate the cost of fencing around the outside of the garden.", 3, ["Perimeter 2(12 + 8) (1)", "40 m (1)", "40 × 14.50 = $580 (1)"], "D", "$580"),
    P("Calculate", "Calculate the number of whole bags of soil needed and their total cost.", 3, ["88.5 ÷ 4 = 22.125 (1)", "23 bags (1)", f"23 × 6.20 = ${f(bagc)} (1)"], "D", f"23 bags, ${f(bagc)}"),
    P("Determine", "Show that the total cost is within budget and find how much of the budget is left.", 2, [f"580 + {f(bagc)} = ${f(tot)} (1)", f"${f(rem)} left (1)"], "D", f"${f(rem)}"),
    P("Calculate", "The committee also decides to put a fence around the pond. Calculate the new total cost and state by how much it exceeds the budget. Suggest one change to bring the cost within budget.", 3, [f"Pond fence 11 m × 14.50 = ${f(pfc)} (1)", f"New total ${f(tot2)}, over budget by ${f(tot2-750)} (1)", "Any sensible change, e.g. smaller pond, cheaper fence, fewer soil bags (1)"], "C", f"${f(tot2)}, ${f(tot2-750)} over"),
    P("Calculate", "The garden is later made 10 m wide (length stays 12 m). Calculate the percentage increase in area.", 2, ["120 m² (1)", "(120 − 96) ÷ 96 × 100 = 25% (1)"], "D", "25%"),
   ])

# ---------- Q5 depreciation (EASY) ----------
V = lambda k: 900*0.8**k
PP(S, D, "Functions and graphs", "EASY", global_context=GC_ST, calc=True,
   context="A new smartphone costs $900. Its value V dollars after t years is modelled by V = 900 × 0.8^t. A shop also uses a straight-line model, V = 900 − 150t, to estimate trade-in values.",
   parts=[
    P("State", "Write down the value of the phone when t = 0.", 1, ["$900"], "D", "$900"),
    P("Calculate", "Calculate the value of the phone after 3 years using the first model.", 2, ["900 × 0.8³ (1)", "$460.80 (1)"], "D", "$460.80"),
    P("State", "State the percentage by which the value falls each year in the first model.", 1, ["20%"], "A", "20%"),
    P("Complete", "Find V (to the nearest cent) when t = 2, 4 and 5.", 3, [f"t = 2: ${f(V(2))} (1)", f"t = 4: ${f(V(4))} (1)", f"t = 5: ${f(V(5))} (1)"], "D", f"{f(V(2))}, {f(V(4))}, {f(V(5))}"),
    P("Determine", "Use your values to find the first whole year in which the value falls below $300.", 2, [f"t = 4 gives ${f(V(4))} which is above 300 (1)", f"t = 5 gives ${f(V(5))}, so 5 years (1)"], "D", "5 years"),
    P("Compare", "After 5 years, find the value given by the straight-line model. State which model gives the higher value after 5 years and suggest which is more realistic for a phone.", 3, ["900 − 150 × 5 = $150 (1)", "The first (exponential) model gives the higher value (1)", "Justified choice, e.g. phones lose most value early so the exponential model is more realistic; the linear model would reach $0 after 6 years (1)"], "C", "$150; exponential higher"),
    P("Calculate", "Express the value after 5 years as a percentage of the original price.", 1, [f"{f(V(5)/900*100,1)}%"], "D", f"{f(V(5)/900*100,1)}%"),
    P("Comment", "Comment on one limitation of the first model.", 2, ["It never reaches zero / assumes constant percentage loss (1)", "Real values depend on condition, new releases or damage, so actual values differ (1)"], "C", "Limitation of model"),
   ])

# ---------- Q6 water bills (EASY) ----------
use = [18, 16, 15, 17, 22, 27, 31, 33, 26, 20, 17, 16]
su = sorted(use); mn = sum(use)/12; md = (su[5]+su[6])/2; rg = max(use)-min(use)
ann = sum(use)*2.4+12*9; summer = sum(use[5:9]); sav = summer*0.3*2.4; pay = 600/sav
PP(S, D, "Statistics and probability", "EASY", global_context=GC_GS, calc=True,
   context="A household records its water use (in m³) each month from January to December: 18, 16, 15, 17, 22, 27, 31, 33, 26, 20, 17, 16. The water company charges $2.40 per m³ plus a fixed fee of $9 per month. The household is considering a rainwater tank costing $600 that would cut water use by 30% in the four months June to September.",
   parts=[
    P("Calculate", "Calculate the mean monthly water use.", 2, [f"Sum = {sum(use)} (1)", f"{sum(use)} ÷ 12 = {f(mn,1)} m³ (1)"], "D", f"{f(mn,1)} m³"),
    P("Calculate", "Find the median monthly water use.", 2, ["Ordered values with the 6th and 7th being 18 and 20 (1)", f"Median {f(md,0)} m³ (1)"], "D", f"{f(md,0)} m³"),
    P("Calculate", "Find the range.", 1, [f"{rg} m³"], "D", f"{rg} m³"),
    P("Explain", "Explain why the mean is greater than the median for this data.", 2, ["A few high summer values (27 to 33) (1)", "These pull the mean up but affect the median much less (1)"], "C", "High summer months raise the mean"),
    P("Calculate", "Calculate the household's total water bill for the year.", 3, [f"Usage charge {sum(use)} × 2.40 = ${f(sum(use)*2.4)} (1)", "Fixed fees 12 × 9 = $108 (1)", f"Total ${f(ann)} (1)"], "D", f"${f(ann)}"),
    P("Calculate", "Calculate the money saved per year by the rainwater tank.", 3, [f"Water used June to September = {summer} m³ (1)", f"30% of {summer} = {f(summer*0.3,1)} m³ (1)", f"× 2.40 = ${f(sav)} (1)"], "D", f"${f(sav)}"),
    P("Evaluate", "Calculate how many years the tank takes to pay for itself, and comment on whether it is worthwhile financially.", 3, [f"600 ÷ {f(sav)} (1)", f"{f(pay,1)} years (1)", "Valid comment, e.g. a long payback but the tank also helps the environment / lifetime of tank matters (1)"], "C", f"{f(pay,1)} years"),
   ])

# ---------- Q7 currency (EASY) ----------
A_ = 450*35.2; B_ = 450*0.975*36; comm = 450*0.025; need = 16800/35.2; back = 1250/34.5
PP(S, D, "Number", "EASY", global_context=GC_GS, calc=True,
   context="Jin is travelling to Thailand for 7 days with a budget of 2400 Thai baht (THB) per day. Exchange office A offers 1 USD = 35.2 THB with no commission. Exchange office B offers 1 USD = 36.0 THB but charges a commission of 2.5% of the US dollars handed over, deducted before the exchange. Jin plans to exchange $450.",
   parts=[
    P("Calculate", "Calculate how many baht Jin receives from office A.", 2, ["450 × 35.2 (1)", f"{A_:,.0f} THB (1)"], "D", f"{A_:,.0f} THB"),
    P("Calculate", "Calculate how many baht Jin receives from office B.", 3, [f"Commission 2.5% of 450 = ${f(comm)} (1)", f"450 − {f(comm)} = ${f(450-comm)} (1)", f"× 36 = {B_:,.0f} THB (1)"], "D", f"{B_:,.0f} THB"),
    P("Show that", "Show that, after commission, office B gives 35.1 THB for each US dollar.", 2, ["36 × 0.975 (1)", "= 35.1 (1)"], "D", "36 × 0.975 = 35.1"),
    P("Calculate", "Find the total number of baht Jin needs for the trip and the number of US dollars needed from office A, correct to the nearest cent.", 3, ["7 × 2400 = 16 800 THB (1)", "16 800 ÷ 35.2 (1)", f"${f(need)} (accept $477.27) (1)"], "D", f"${f(need)}"),
    P("Recommend", "Recommend which office Jin should use. Justify your answer and mention one other factor Jin should consider.", 2, ["Office A, because 35.2 > 35.1 THB per dollar (1)", "Other factor, e.g. travel distance to the office, opening times, or changing rates (1)"], "C", "Office A"),
    P("Calculate", "At the end of the trip Jin has 1250 THB left and converts it back at 34.5 THB per USD. Calculate the dollars received.", 2, ["1250 ÷ 34.5 (1)", f"${f(back)} (1)"], "D", f"${f(back)}"),
    P("Comment", "Comment on why the exchange rate used to convert baht back into dollars is lower in value than the rate used to buy baht.", 1, ["Offices make a profit by buying and selling at different rates (1)"], "C", "Offices make profit"),
   ])

# ---------- Q8 taxi (EASY) ----------
cA = lambda d: 3.5+1.2*d; cB = lambda d: 1.5+1.7*d
PP(S, D, "Algebra", "EASY", global_context=GC_OS, calc=True,
   context="Two taxi firms in a city charge as follows. Firm A: a fixed charge of $3.50 plus $1.20 per kilometre. Firm B: a fixed charge of $1.50 plus $1.70 per kilometre. Let C be the cost in dollars and d the distance in kilometres.",
   parts=[
    P("Calculate", "Calculate the cost of an 8 km journey with Firm A.", 2, ["3.50 + 1.20 × 8 (1)", f"${f(cA(8))} (1)"], "D", f"${f(cA(8))}"),
    P("Calculate", "Write down a formula for C in terms of d for Firm B and use it to find the cost of an 8 km journey.", 2, ["C = 1.5 + 1.7d (1)", f"${f(cB(8))} (1)"], "D", f"${f(cB(8))}"),
    P("Solve", "Solve an equation to find the distance for which both firms charge the same.", 3, ["3.5 + 1.2d = 1.5 + 1.7d (1)", "2 = 0.5d (1)", "d = 4 km (1)"], "D", "4 km"),
    P("Justify", "A passenger travels 10 km. State which firm is cheaper and justify your answer using calculations.", 3, [f"Firm A: ${f(cA(10))} (1)", f"Firm B: ${f(cB(10))} (1)", "Firm A is cheaper (1)"], "C", "Firm A"),
    P("Calculate", "A passenger has $20. Find the greatest distance Firm A can drive them.", 2, ["3.5 + 1.2d = 20 (1)", "d = 13.75 km (1)"], "D", "13.75 km"),
    P("Calculate", "Five students share a 9 km journey with Firm A equally. Calculate the cost per student.", 2, [f"Total ${f(cA(9))} (1)", f"${f(cA(9)/5)} each (1)"], "D", f"${f(cA(9)/5)}"),
    P("Comment", "Comment on one reason why the fares predicted by these formulas may not match the amount actually paid.", 1, ["Traffic / waiting time / tolls are not included (1)"], "C", "Traffic or waiting time"),
   ])

# ---------- Q9 ramp (EASY) ----------
ang = math.degrees(math.asin(0.45/5.4)); hz = math.sqrt(5.4**2-0.45**2); minL = 0.45/math.sin(math.radians(4.5)); n_ = hz/0.45
extra = (minL-5.4)*420
PP(S, D, "Geometry and trigonometry", "EASY", global_context=GC_FD, calc=True,
   context="A library entrance is 0.45 m above the pavement. A straight ramp of length 5.4 m is built from the pavement to the entrance (a right-angled triangle with the ramp as hypotenuse and the vertical rise of 0.45 m). An accessibility guideline says the ramp must make an angle of no more than 4.5° with the horizontal.",
   parts=[
    P("Calculate", "Calculate the angle the ramp makes with the horizontal.", 3, ["sin θ = 0.45 ÷ 5.4 (1)", "θ = sin⁻¹(0.0833) (1)", f"{f(ang,1)}° (1)"], "D", f"{f(ang,1)}°"),
    P("Calculate", "Calculate the horizontal distance covered by the ramp.", 3, ["Pythagoras: 5.4² − 0.45² (1)", "√28.9575 (1)", f"{f(hz)} m (1)"], "D", f"{f(hz)} m"),
    P("State", "State whether the ramp meets the guideline.", 1, [f"No, because {f(ang,1)}° is greater than 4.5°"], "C", "No"),
    P("Calculate", "Calculate the shortest ramp length that would meet the guideline for the same rise.", 2, ["0.45 ÷ sin 4.5° (1)", f"{f(minL)} m (1)"], "D", f"{f(minL)} m"),
    P("Calculate", "The gradient is written as 1 : n, where n = horizontal distance ÷ rise. Find n for the original ramp.", 2, [f"{f(hz)} ÷ 0.45 (1)", f"n = {f(n_,1)} (accept 12) (1)"], "D", f"n = {f(n_,1)}"),
    P("Calculate", "Building the ramp costs $420 per metre of length. Calculate the extra cost of making the ramp the length found in part (d).", 2, [f"({f(minL)} − 5.4) × 420 (1)", f"${f(extra,0)} (accept $140 to $141) (1)"], "D", f"about ${f(extra,0)}"),
    P("Suggest", "Suggest an alternative design to meet the guideline if there is not enough space for a longer straight ramp.", 2, ["Ramp that turns back on itself / zigzag with a level landing (1)", "Reason it works, e.g. increases length without needing a longer straight space (1)"], "C", "Zigzag ramp with landing"),
   ])

# ---------- Q10 two-way table (EASY) ----------
PP(S, D, "Statistics and probability", "EASY", global_context=GC_ID, calc=True,
   context="A school council surveys 120 students in Years 9, 10 and 11 about where they eat lunch.\nYear | Canteen | Packed lunch | Off campus | Total\n9 | 20 | 15 | 5 | 40\n10 | 18 | 14 | 10 | 42\n11 | 12 | 16 | 10 | 38\nTotal | 50 | 45 | 25 | 120",
   parts=[
    P("Calculate", "One student is chosen at random from the 120. Find the probability that the student eats in the canteen.", 1, ["50/120 = 5/12 (accept 0.417)"], "D", "5/12"),
    P("Calculate", "Find the probability that the student is in Year 10 and brings a packed lunch.", 1, ["14/120 = 7/60 (accept 0.117)"], "D", "7/60"),
    P("Calculate", "A Year 11 student is chosen at random. Find the probability that the student has a packed lunch.", 2, ["Denominator 38 (1)", "16/38 = 8/19 (accept 0.421) (1)"], "D", "8/19"),
    P("Estimate", "The school has 800 students and the survey is representative. Estimate how many eat in the canteen.", 2, ["800 × 50/120 (1)", "333 students (accept 333.3) (1)"], "D", "333"),
    P("Compare", "Compare the proportion of Year 9 students who eat off campus with the proportion of Year 11 students who do. Use percentages.", 3, ["Year 9: 5/40 = 12.5% (1)", "Year 11: 10/38 = 26.3% (1)", "Year 11 students are about twice as likely to eat off campus (1)"], "C", "12.5% vs 26.3%"),
    P("Select", "Select the statement best supported by the data and justify your choice.\nA: Most students prefer packed lunches.\nB: The canteen is the most common choice in every year group.\nC: Off-campus eating is least common in Year 9.", 2, ["Option C (1)", "Year 9 has the lowest off-campus percentage 12.5% (or numbers). B is false in Year 11 where packed lunch (16) is more than canteen (12) (1)"], "C", "C"),
    P("Calculate", "Two different Year 11 students are chosen at random. Find the probability that both eat off campus.", 3, ["10/38 (1)", "× 9/37 (1)", "90/1406 = 0.0640 (1)"], "D", "0.0640"),
    P("Comment", "Comment on one reason why this survey may not represent all students' lunch habits.", 2, ["Taken on one day only / only three year groups / self-reported (1)", "Explains the effect on results, e.g. weather or menu may change choices (1)"], "C", "Limitation of sampling"),
   ])

# ---------- Q11 standard form (EASY) ----------
pop = 3.2e6; lpp = 140; tot_l = pop*lpp; tot_m3 = tot_l/1000; days = int(6.2e7/tot_m3)
pools = tot_m3/2500; leak = 1.8e4/tot_m3*100; pop5 = pop*1.03**5
PP(S, D, "Number", "EASY", global_context=GC_GS, calc=True,
   context="A city has a population of 3.2 × 10⁶ people. Each person uses an average of 1.4 × 10² litres of water per day. The city's reservoir holds 6.2 × 10⁷ m³ of water. 1 m³ = 1000 litres. A standard swimming pool holds 2.5 × 10³ m³. Leaks in the pipes lose 1.8 × 10⁴ m³ of water each day.",
   parts=[
    P("Calculate", "Calculate the total number of litres used by the city each day. Give your answer in standard form.", 2, ["3.2 × 10⁶ × 1.4 × 10² (1)", "4.48 × 10⁸ litres (1)"], "D", "4.48 × 10⁸ L"),
    P("Convert", "Write your answer to part (a) in m³ per day, in standard form.", 1, ["4.48 × 10⁵ m³"], "D", "4.48 × 10⁵ m³"),
    P("Calculate", "Calculate the number of complete days the reservoir could supply the city if it were not refilled.", 3, ["6.2 × 10⁷ ÷ 4.48 × 10⁵ (1)", "138.39... (1)", "138 days (1)"], "D", "138 days"),
    P("Calculate", "A campaign reduces each person's use by 12%. Find the new average use per person per day.", 2, ["140 × 0.88 (1)", "123.2 litres (1)"], "D", "123.2 L"),
    P("Calculate", "Calculate the leaked water as a percentage of the city's daily use.", 2, ["1.8 × 10⁴ ÷ 4.48 × 10⁵ × 100 (1)", f"{f(leak,1)}% (1)"], "D", f"{f(leak,1)}%"),
    P("Calculate", "How many swimming pools could the city's daily use fill?", 2, ["4.48 × 10⁵ ÷ 2.5 × 10³ (1)", f"{f(pools,1)} pools (accept 179) (1)"], "D", f"{f(pools,1)}"),
    P("Write", "Write the capacity of the reservoir in litres in standard form.", 1, ["6.2 × 10¹⁰ litres"], "A", "6.2 × 10¹⁰ L"),
    P("Calculate", "The population grows by 3% each year. Calculate the population after 5 years in standard form (3 significant figures).", 2, ["3.2 × 10⁶ × 1.03⁵ (1)", f"{pop5:.3g} → 3.71 × 10⁶ (1)"], "D", "3.71 × 10⁶"),
   ])

# ---------- Q12 stadium sequence (EASY) ----------
def un(k): return 3*k+17
def Sn(k): return k/2*(2*20+(k-1)*3)
mn_ = next(k for k in range(1, 100) if Sn(k) >= 1500)
PP(S, D, "Algebra", "EASY", global_context=GC_OS, calc=True,
   context="A new stadium has curved rows of seats. Row 1 has 20 seats and each row has 3 more seats than the row in front of it. The number of seats in row n forms an arithmetic sequence. The total number of seats in the first n rows is given by S = n/2 (2a + (n − 1)d), where a is the first term and d the common difference.",
   parts=[
    P("Write down", "Write down the number of seats in rows 3 and 4.", 1, ["26 and 29 (both needed)"], "D", "26, 29"),
    P("Find", "Find a formula for the number of seats in row n.", 2, ["d = 3 used, uₙ = 20 + 3(n − 1) (1)", "uₙ = 3n + 17 (1)"], "D", "3n + 17"),
    P("Calculate", "Find the number of seats in row 25.", 1, [f"{un(25)}"], "D", f"{un(25)}"),
    P("Solve", "Row k has 68 seats. Find k.", 2, ["3k + 17 = 68 (1)", "k = 17 (1)"], "D", "17"),
    P("Calculate", "Calculate the total number of seats in the first 10 rows.", 3, ["S = 10/2 (2 × 20 + 9 × 3) (1)", "5 × 67 (1)", f"{Sn(10):.0f} seats (1)"], "D", f"{Sn(10):.0f}"),
    P("Determine", "The stadium needs at least 1500 seats. By trying values of n, find the smallest number of rows required.", 3, [f"n = {mn_-1}: {Sn(mn_-1):.0f} seats (below 1500) (1)", f"n = {mn_}: {Sn(mn_):.0f} seats (at least 1500) (1)", f"{mn_} rows (1)"], "D", f"{mn_} rows"),
    P("Comment", "Calculate the number of seats in the last row from part (f) and comment on whether the arithmetic model is realistic for a real stadium.", 2, [f"Row {mn_} has {un(mn_)} seats (1)", "Valid comment, e.g. rows would be unrealistically long / upper rows are further away so spacing changes (1)"], "C", f"{un(mn_)} seats"),
    P("Calculate", "Two seats in every row are reserved for wheelchair users and cannot be sold. Find the number of seats that can be sold in the first 10 rows.", 2, ["2 × 10 = 20 seats removed (1)", f"{Sn(10)-20:.0f} seats (1)"], "D", f"{Sn(10)-20:.0f}"),
   ])

# ---------- Q13 sapling heights (MEDIUM) ----------
cls = ["0 ≤ h < 20", "20 ≤ h < 40", "40 ≤ h < 60", "60 ≤ h < 80", "80 ≤ h < 100"]
fa = [4, 10, 16, 7, 3]; fb = [8, 14, 10, 6, 2]; m5 = [10, 30, 50, 70, 90]
cuma = [sum(fa[:i+1]) for i in range(5)]
sa = sum(a*b for a, b in zip(fa, m5)); sb = sum(a*b for a, b in zip(fb, m5))
tbl = [["Height h (cm)", "Site A frequency", "Site B frequency"]] + [[c, a, b] for c, a, b in zip(cls, fa, fb)]
PP(S, D, "Statistics and probability", "MEDIUM", global_context=GC_GS, calc=True,
   context="A forestry team plants 40 saplings at each of two sites, A and B, and measures every sapling's height after one year. The results are shown below.\n" + t(tbl),
   parts=[
    P("Write down", "Write down the cumulative frequencies for Site A.", 2, [f"{cuma[:3]} (1)", f"{cuma[3:]} (1)"], "D", str(cuma)),
    P("Estimate", "Estimate the mean height of the saplings at Site A.", 3, ["Midpoints 10, 30, 50, 70, 90 (1)", f"Σfm = {sa} (1)", f"{sa} ÷ 40 = {sa/40} cm (1)"], "D", f"{sa/40} cm"),
    P("Show that", "Show that the estimated mean height at Site B is 40 cm.", 3, ["Midpoints used (1)", f"Σfm = {sb} (1)", f"{sb} ÷ 40 = {sb/40:.0f} (1)"], "D", "40 cm"),
    P("Determine", "Write down the number and percentage of saplings taller than 60 cm at each site (using the table).", 2, ["Site A: 10 saplings, 25% (1)", "Site B: 8 saplings, 20% (1)"], "D", "A 25%, B 20%"),
    P("Compare", "Compare the two sites using the means and the percentages from part (d).", 3, ["A has a higher mean (47.5 against 40 cm) (1)", "A has a larger percentage over 60 cm (1)", "Conclusion that saplings grow better at Site A (1)"], "C", "Site A taller"),
    P("State", "State the median class for each site.", 2, ["Site A 40 ≤ h < 60 (1)", "Site B 20 ≤ h < 40 (1)"], "D", "A: 40-60, B: 20-40"),
    P("Recommend", "The team will plant 2000 more saplings at one site. Recommend a site and give one other factor, not shown in the data, that should affect the decision.", 2, ["Site A, supported by data (1)", "Other factor, e.g. soil type, rainfall, cost of access (1)"], "C", "Site A"),
   ])

# ---------- Q14 scatter (MEDIUM) ----------
T_ = [18, 20, 22, 24, 26, 28, 30, 32]; Sd = [120, 142, 180, 205, 232, 268, 298, 325]
n8 = 8; mt = sum(T_)/n8; ms_ = sum(Sd)/n8
b = sum((x-mt)*(y-ms_) for x, y in zip(T_, Sd))/sum((x-mt)**2 for x in T_); a = ms_-b*mt
b1 = round(b, 1); a1 = round(a, 0)
mod = lambda x: b1*x+a1
res = 298-mod(30)
tt = (250-a1)/b1; zero = -a1/b1
PP(S, D, "Statistics and probability", "MEDIUM", global_context=GC_ST, calc=True,
   context="A kiosk owner records the midday temperature (T °C) and the number of cold drinks sold (S) on eight days.\nT | 18 | 20 | 22 | 24 | 26 | 28 | 30 | 32\nS | 120 | 142 | 180 | 205 | 232 | 268 | 298 | 325\n" + f"A line of best fit for this data is S = {b1}T {'+' if a1>=0 else '−'} {abs(a1):.0f}.",
   parts=[
    P("Calculate", "Calculate the mean temperature and the mean number of drinks sold.", 2, [f"Mean T = {mt} °C (1)", f"Mean S = {ms_} (1)"], "D", f"{mt} °C, {ms_}"),
    P("State", "Describe the correlation between temperature and sales.", 1, ["Strong positive correlation"], "A", "Strong positive"),
    P("Calculate", "Use the line of best fit to predict sales when the temperature is 27 °C.", 2, [f"S = {b1} × 27 {'+' if a1>=0 else '−'} {abs(a1):.0f} (1)", f"{mod(27):.1f} → about {mod(27):.0f} drinks (1)"], "D", f"{mod(27):.0f}"),
    P("Interpret", "Interpret the gradient of the line in the context of the kiosk.", 2, [f"Sales rise by about {b1} drinks (1)", "for each 1 °C increase in temperature (1)"], "C", f"{b1} more drinks per °C"),
    P("Calculate", "The actual sales on the 30 °C day were 298. Calculate the difference between this and the prediction from the line.", 2, [f"Predicted {mod(30):.1f} (1)", f"Difference {abs(res):.1f} (1)"], "D", f"{abs(res):.1f}"),
    P("Solve", "Find the temperature at which the line predicts 250 drinks will be sold.", 2, [f"{b1}T {'+' if a1>=0 else '−'} {abs(a1):.0f} = 250 (1)", f"T = {tt:.1f} °C (1)"], "D", f"{tt:.1f} °C"),
    P("Evaluate", f"Use the line to predict sales at 10 °C. Evaluate how reliable the line is for this temperature.", 3, [f"Prediction {mod(10):.0f} (1)", "10 °C is outside the data range (extrapolation) (1)", "Unreliable; a negative or very small sales value is not realistic (1)"], "C", f"{mod(10):.0f}; unreliable"),
    P("Suggest", "Suggest one other variable, besides temperature, that could affect cold drink sales.", 1, ["Any sensible factor, e.g. number of visitors, price, events, rain"], "C", "Visitors, price etc."),
   ])

# ---------- Q15 fountain quadratic (MEDIUM) ----------
h = lambda x: -0.5*x*x+3*x+1
land = 3+math.sqrt(11)
PP(S, D, "Functions and graphs", "MEDIUM", global_context=GC_PC, calc=True,
   context="A water jet in a festival fountain leaves a nozzle and follows a curved path. The height h metres of the water above the ground, when it is x metres horizontally from the nozzle, is modelled by h = −0.5x² + 3x + 1. The circular pool around the fountain has its edge 6 m from the nozzle.",
   parts=[
    P("State", "Write down the height of the nozzle above the ground.", 1, ["1 m"], "D", "1 m"),
    P("Calculate", "Calculate the height of the water when x = 2.", 2, ["−0.5(4) + 3(2) + 1 (1)", "5 m (1)"], "D", "5 m"),
    P("Determine", "Find the greatest height reached by the water and the horizontal distance at which it occurs.", 3, ["Axis of symmetry x = −b/2a = 3 (1)", "h = −4.5 + 9 + 1 (1)", "5.5 m at x = 3 m (1)"], "D", "5.5 m at x = 3"),
    P("Solve", "Solve −0.5x² + 3x + 1 = 0 to find how far from the nozzle the water lands on the ground. Give your answer to 2 decimal places.", 3, ["x² − 6x − 2 = 0 (1) or correct use of formula", "x = (6 ± √44)/2 (1)", f"x = {land:.2f} m (positive root only) (1)"], "D", f"{land:.2f} m"),
    P("Show that", "Show that the water is still 1 m above the ground at the pool edge, x = 6. State what this means for the design.", 2, ["−18 + 18 + 1 = 1 (1)", "Water lands beyond the pool edge (1)"], "C", "h(6) = 1"),
    P("Solve", "Find the two values of x at which the water is 4.5 m high. Give 2 decimal places.", 3, ["−0.5x² + 3x + 1 = 4.5 → x² − 6x + 7 = 0 (1)", "x = 3 ± √2 (1)", "x = 1.59 and 4.41 (1)"], "D", "1.59 m and 4.41 m"),
    P("Comment", "Comment on one reason why the model may not predict the real jet exactly.", 2, ["Wind / air resistance / changing water pressure (1)", "Effect on the path, e.g. shortens or distorts the curve (1)"], "C", "Wind and pressure"),
   ])

# ---------- Q16 loan (MEDIUM) ----------
o1 = 2400*1.06**3; o2 = 98*30; mon = (1+0.06/12)**36*2400
PP(S, D, "Number", "MEDIUM", global_context=GC_FD, calc=True,
   context="Sana needs $2400 for a bicycle to travel to her work. Option 1 is a bank loan at 6% interest per year, compounded annually, repaid as a single payment after 3 years. Option 2 is a dealer's plan of 30 monthly payments of $98.",
   parts=[
    P("Calculate", "Calculate the amount Sana repays with Option 1.", 2, ["2400 × 1.06³ (1)", f"${f(o1)} (1)"], "D", f"${f(o1)}"),
    P("Calculate", "Calculate the interest paid in Option 1.", 1, [f"${f(o1-2400)}"], "D", f"${f(o1-2400)}"),
    P("Calculate", "Calculate the total cost of Option 2 and the extra amount paid above $2400.", 2, ["30 × 98 = $2940 (1)", "$540 extra (1)"], "D", "$2940; $540"),
    P("Calculate", "Express the extra amount in Option 2 as a percentage of $2400.", 2, ["540 ÷ 2400 (1)", "22.5% (1)"], "D", "22.5%"),
    P("Calculate", "Express the interest in Option 1 as a percentage of $2400, and find the flat simple-interest rate per year equivalent to Option 2 over its 2.5 years.", 2, [f"{(o1-2400)/2400*100:.1f}% (1)", "540 ÷ (2400 × 2.5) = 9% per year (1)"], "D", f"{(o1-2400)/2400*100:.1f}%; 9%"),
    P("Recommend", "Recommend an option for Sana and justify your choice. Refer to the total cost and to how she would find the money.", 3, ["Option 1 costs less in total ($2858.44 < $2940) (1)", "Option 2 spreads payments evenly / no large lump sum (1)", "A clear justified recommendation linked to her situation (1)"], "C", "Either, justified"),
    P("Calculate", "The bank changes to compounding monthly at the same 6% per year (0.5% per month). Calculate the amount owed after 36 months.", 2, ["2400 × 1.005³⁶ (1)", f"${f(mon)} (1)"], "D", f"${f(mon)}"),
    P("Explain", "Explain why compounding more often gives a larger amount even though the yearly rate is the same.", 2, ["Interest is added more often (1)", "So later interest is earned on interest already added (1)"], "A", "Interest on interest sooner"),
   ])

# ---------- Q17 solar panels (MEDIUM) ----------
H17 = 1.7*math.sin(math.radians(35)); B17 = 1.7*math.cos(math.radians(35)); sh = H17/math.tan(math.radians(25))
reach = B17+sh; arr = 20*1.7*1.0; pk = arr*0.18; day = pk*5
PP(S, D, "Geometry and trigonometry", "MEDIUM", global_context=GC_ST, calc=True,
   context="Solar panels are mounted in rows on a flat roof. Each panel is 1.7 m long (down its slope) and 1.0 m wide, and is tilted at 35° to the horizontal. Diagram: a right-angled triangle with hypotenuse 1.7 m (the panel), the horizontal base along the roof and the vertical height as the third side. The next row's lowest edge is placed 3.0 m horizontally behind the lowest edge of the first row.",
   parts=[
    P("Calculate", "Calculate the vertical height of the top edge of the panel above the roof.", 2, ["1.7 sin 35° (1)", f"{H17:.2f} m (1)"], "D", f"{H17:.2f} m"),
    P("Calculate", "Calculate the horizontal width of the triangle (the base).", 2, ["1.7 cos 35° (1)", f"{B17:.2f} m (1)"], "D", f"{B17:.2f} m"),
    P("Calculate", "At midday in winter the sun's angle of elevation is 25°. Calculate the length of the horizontal shadow cast by the top edge of the panel.", 3, ["tan 25° = height ÷ shadow (1)", f"{H17:.3f} ÷ tan 25° (1)", f"{sh:.2f} m (1)"], "D", f"{sh:.2f} m"),
    P("Show that", "Show that the shadow reaches the second row.", 2, [f"Shadow tip is {B17:.2f} + {sh:.2f} = {reach:.2f} m from the first row's lowest edge (1)", f"{reach:.2f} > 3.0 so shadow reaches the second row by {reach-3:.2f} m (1)"], "D", f"{reach:.2f} > 3.0"),
    P("State", "State the smallest row spacing, to the nearest 0.1 m, that avoids this shadow.", 1, [f"{math.ceil(reach*10)/10:.1f} m (accept 3.5 m)"], "D", f"{math.ceil(reach*10)/10:.1f} m"),
    P("Calculate", "The roof carries 20 panels. Each panel converts 18% of sunlight falling on it, with peak sunlight of 1000 W per m². Calculate the total panel area and the peak power output in kilowatts.", 3, [f"Area 20 × 1.7 × 1.0 = {arr:.0f} m² (1)", f"Power 0.18 × 1000 × {arr:.0f} (1)", f"{pk:.2f} kW (1)"], "D", f"{arr:.0f} m², {pk:.2f} kW"),
    P("Calculate", "Assume the panels work at peak power equivalent for 5 hours each day. Find the energy in kWh per day and its value at $0.15 per kWh.", 2, [f"{day:.1f} kWh (1)", f"${day*0.15:.2f} (1)"], "D", f"{day:.1f} kWh, ${day*0.15:.2f}"),
    P("Comment", "Comment on one assumption made in part (g) that could make the real value lower.", 2, ["Cloud / season / dirt / angle of the sun changes output (1)", "Explained effect (1)"], "C", "Weather and season"),
   ])

# ---------- Q18 sprinkler (MEDIUM) ----------
arc = 120/360*2*math.pi*8; sec = 120/360*math.pi*64; pct = sec/150*100
ns = math.ceil(150/sec); water = sec*1.5; cst = water/1000*2.80
sec150 = 150/360*math.pi*64
PP(S, D, "Geometry and trigonometry", "MEDIUM", global_context=GC_GS, calc=True,
   context="A rotating sprinkler on a school field waters a sector of a circle of radius 8 m through an angle of 120°. The lawn to be watered is a rectangle 15 m by 10 m. Each square metre needs 1.5 litres of water per watering, and water costs $2.80 per m³.",
   parts=[
    P("Calculate", "Calculate the length of the curved edge (arc) of the watered sector.", 2, ["120/360 × 2π × 8 (1)", f"{arc:.2f} m (1)"], "D", f"{arc:.2f} m"),
    P("Calculate", "Calculate the area watered by one sprinkler.", 2, ["120/360 × π × 8² (1)", f"{sec:.2f} m² (1)"], "D", f"{sec:.2f} m²"),
    P("Calculate", "Calculate the percentage of the lawn covered by one sprinkler (assume the sector is entirely on the lawn).", 2, ["150 m² lawn (1)", f"{pct:.1f}% (1)"], "D", f"{pct:.1f}%"),
    P("Estimate", "Estimate the least number of sprinklers needed to cover the lawn, assuming no overlap.", 2, [f"150 ÷ {sec:.2f} = {150/sec:.2f} (1)", f"{ns} sprinklers (1)"], "D", f"{ns}"),
    P("Calculate", "Calculate the cost of water for one watering by one sprinkler, and for 30 waterings.", 3, [f"{sec:.2f} × 1.5 = {water:.1f} litres (1)", f"{cst:.3f} m³ cost ${cst:.2f} per watering (1)", f"30 waterings ${cst*30:.2f} (1) (accept $8.4 to $8.5)"], "D", f"${cst*30:.2f}"),
    P("Calculate", "The sprinkler angle is changed to 150°. Find the percentage increase in the area watered.", 2, [f"New area {sec150:.2f} m² (1)", "25% increase (1)"], "D", "25%"),
    P("Suggest", "Suggest one way the school could reduce the water used and say how the mathematics above would help check that it works.", 2, ["Water only on dry days / use a timer / collect rainwater (1)", "Compare litres per m² or monthly cost before and after (1)"], "C", "Timer or rainwater"),
   ])

# ---------- Q19 discounts/tax (MEDIUM) ----------
s1 = 120*0.85; s2 = s1*1.08; opt1 = 3*s2; opt2 = 240*1.08; sv = (opt1-opt2)/opt1*100
PP(S, D, "Number", "MEDIUM", global_context=GC_GS, calc=True,
   context="An online shop in Nairobi sells headphones with a list price of $120. During a sale there is a 15% discount, and 8% sales tax is then added to the discounted price. Customers who import items from abroad also pay import duty. A customer wants to buy three pairs of headphones for a school club.",
   parts=[
    P("Calculate", "Calculate the price after the 15% discount.", 1, [f"${f(s1)}"], "D", f"${f(s1)}"),
    P("Calculate", "Calculate the price after adding the 8% tax to the discounted price.", 2, ["102 × 1.08 (1)", f"${f(s2)} (1)"], "D", f"${f(s2)}"),
    P("Show that", "Show that adding the 8% tax first and then taking 15% off gives the same final price.", 2, ["120 × 1.08 = 129.60 and 129.60 × 0.85 (1)", f"= ${f(s2)} (1)"], "D", "Same price"),
    P("Calculate", "Find the overall percentage change from the list price to the final price in part (b).", 2, [f"{s2:.2f} ÷ 120 = 0.918 (1)", "8.2% decrease (1)"], "D", "8.2% decrease"),
    P("Calculate", "A different imported headphone has a displayed price of $198.00 which includes 20% import duty. Find the price before the duty was added.", 2, ["198 ÷ 1.2 (1)", "$165.00 (1)"], "D", "$165.00"),
    P("Compare", "Option 1: buy three at the discounted price including tax. Option 2: a 3-for-2 offer at the list price (pay for two), with the 8% tax added. Calculate the total for each option and recommend one, justifying your choice.", 3, [f"Option 1: ${f(opt1)} (1)", f"Option 2: ${f(opt2)} (1)", "Option 2 is cheaper (1)"], "C", "Option 2"),
    P("Calculate", "Calculate the percentage saved by choosing Option 2 rather than Option 1.", 2, [f"({f(opt1)} − {f(opt2)}) ÷ {f(opt1)} (1)", f"{sv:.1f}% (1)"], "D", f"{sv:.1f}%"),
    P("Comment", "The club only needs two pairs. Comment on whether Option 2 is still the better choice.", 2, ["Two pairs at list price with tax = 259.20 compared with 220.32 for the discount (1)", "So the discount is cheaper when only two are needed (1)"], "C", "Discount better for two"),
   ])

# ---------- Q20 concert simultaneous (MEDIUM) ----------
PP(S, D, "Algebra", "MEDIUM", global_context=GC_PC, calc=True,
   context="A school music club sells adult tickets (price $a) and child tickets (price $c) for its concert. On Friday it sold 30 adult and 45 child tickets, raising $465. On Saturday it sold 42 adult and 28 child tickets, raising $476. The hall seats 200 people.",
   parts=[
    P("Write", "Write two equations in a and c to represent the information.", 2, ["30a + 45c = 465 (1)", "42a + 28c = 476 (1)"], "D", "30a + 45c = 465; 42a + 28c = 476"),
    P("Solve", "Solve the equations to find the price of each type of ticket.", 4, ["Simplify or multiply to equalise one variable, e.g. 2a + 3c = 31 and 3a + 2c = 34 (1)", "Eliminate to get a or c (1)", "a = 8 (1)", "c = 5 (1)"], "D", "Adult $8, child $5"),
    P("Calculate", "Sunday sales are 50 adult and 60 child tickets. Calculate the revenue.", 1, ["$700"], "D", "$700"),
    P("Calculate", "A family ticket for 2 adults and 3 children costs $26. Find the percentage saving compared with buying single tickets.", 2, ["Single prices total 16 + 15 = $31 (1)", "5/31 = 16.1% (1)"], "D", "16.1%"),
    P("Determine", "The club needs at least $1200 from a full hall of 200 people. If x are adults and the rest children, write an inequality and find the smallest number of adults needed.", 3, ["8x + 5(200 − x) ≥ 1200 (1)", "3x ≥ 200 (1)", "x = 67 adults (1)"], "D", "67 adults"),
    P("Calculate", "The club gives 10% of the Friday and Saturday revenue to charity. Calculate the donation.", 2, ["465 + 476 = 941 (1)", "$94.10 (1)"], "D", "$94.10"),
    P("Comment", "Comment on one assumption made in part (e).", 2, ["Assumes every seat is sold (1)", "Real attendance varies, so the target may not be met (1)"], "C", "Full hall assumed"),
   ])

# ---------- Q21 tree diagram (MEDIUM) ----------
p_late = 0.3*0.4+0.7*0.1; p_on = 1-p_late
PP(S, D, "Statistics and probability", "MEDIUM", global_context=GC_OS, calc=True,
   context="Dev takes a bus to school. The probability it rains on a school day is 0.3. If it rains, the probability the bus is on time is 0.6. If it does not rain, the probability the bus is on time is 0.9. There are 20 school days in a month.",
   parts=[
    P("Write down", "Write down the probabilities of: no rain; late given rain; late given no rain.", 2, ["0.7 (1)", "0.4 and 0.1 (1)"], "D", "0.7, 0.4, 0.1"),
    P("Calculate", "Find the probability that it rains and the bus is late.", 1, ["0.3 × 0.4 = 0.12"], "D", "0.12"),
    P("Calculate", "Find the probability that the bus is on time on a given day.", 3, ["0.3 × 0.6 = 0.18 (1)", "0.7 × 0.9 = 0.63 (1)", "0.81 (1)"], "D", "0.81"),
    P("Calculate", "The bus is late on one day. Find the probability that it was raining.", 3, [f"P(late) = {p_late:.2f} (1)", f"0.12 ÷ {p_late:.2f} (1)", f"{0.12/p_late:.3f} (1)"], "D", f"{0.12/p_late:.3f}"),
    P("Estimate", "Estimate the number of school days in a month on which the bus is late.", 2, [f"20 × {p_late:.2f} (1)", f"{20*p_late:.1f} days (accept 4) (1)"], "D", f"{20*p_late:.1f}"),
    P("Calculate", "Find the probability that the bus is on time on two particular days in a row, assuming the days are independent.", 2, ["0.81 × 0.81 (1)", "0.656 (1)"], "D", "0.656"),
    P("Comment", "The bus company claims that at least 85% of its buses are on time. Comment on this claim and on the assumption of independence in part (f).", 3, ["81% < 85%, so the claim is not supported (1)", "Rain on consecutive days is likely to be linked (1)", "So independence is probably not valid (1)"], "C", "Claim not supported"),
    P("Suggest", "Suggest how Dev could collect better evidence about the bus.", 1, ["Record arrival times over several months"], "C", "Record data"),
   ])

# ---------- Q22 inverse proportion (MEDIUM) ----------
tt_ = lambda n: 72/n; need22 = math.ceil(72/2.5)
c29 = 60+4.5*need22; c12 = 60+4.5*12
PP(S, D, "Functions and graphs", "MEDIUM", global_context=GC_GS, calc=True,
   context="Volunteers clean a polluted beach. The time T hours to finish the job is inversely proportional to the number n of volunteers. With 12 volunteers it takes 6 hours. Supplies cost $60 plus $4.50 per volunteer.",
   parts=[
    P("Find", "Find the constant k in T = k/n.", 1, ["k = 12 × 6 = 72"], "D", "72"),
    P("Calculate", "Find the time needed with 18 volunteers.", 2, ["72 ÷ 18 (1)", "4 hours (1)"], "D", "4 h"),
    P("Complete", "Find T when n = 8, 9 and 24.", 3, ["n = 8: 9 hours (1)", "n = 9: 8 hours (1)", "n = 24: 3 hours (1)"], "D", "9, 8, 3"),
    P("Determine", "Find the least number of volunteers needed to finish the job within 2.5 hours.", 3, ["72/n ≤ 2.5 (1)", "n ≥ 28.8 (1)", "29 volunteers (1)"], "D", "29"),
    P("Describe", "Describe the shape of the graph of T against n and what happens to T as n gets very large.", 2, ["Curve that falls steeply and then levels off (decreasing hyperbola) (1)", "T approaches zero but never reaches it (1)"], "A", "Falling curve towards zero"),
    P("Compare", f"Compare the supply cost of 29 volunteers and of 12 volunteers. Recommend which to use, justifying your answer using both time and cost.", 3, [f"29 volunteers: ${f(c29)} (1)", f"12 volunteers: ${f(c12)} (1)", "Recommendation justified, e.g. 29 gives 2.5 h at $76.50 more, 12 is cheaper but takes 6 h (1)"], "C", f"${f(c29)} vs ${f(c12)}"),
    P("Comment", "Comment on one reason why the model may not be valid for a very large number of volunteers.", 2, ["Crowding / not enough tools or rubbish to collect (1)", "Time cannot fall to zero and the work cannot be divided without limit (1)"], "C", "Crowding"),
   ])

# ---------- Q23 rainwater tank (MEDIUM) ----------
vt = math.pi*0.9**2*2.2*1000; col = 55*0.018*1000; fills = vt/col; days = int(vt/120)
col85 = col*0.85; sav_ = vt/1000*3.20; nf = math.ceil(480/sav_)
PP(S, D, "Geometry and trigonometry", "MEDIUM", global_context=GC_GS, calc=True,
   context="A family installs a cylindrical rainwater tank with diameter 1.8 m and height 2.2 m to water their garden. Their roof has a catchment area of 55 m². One millimetre of rain falling on 1 m² collects 1 litre of water. Mains water costs $3.20 per m³. The tank costs $480. 1 m³ = 1000 litres.",
   parts=[
    P("Calculate", "Calculate the volume of the tank in litres.", 3, ["r = 0.9 m (1)", "π × 0.9² × 2.2 = 5.598 m³ (1)", f"{vt:.0f} litres (1)"], "D", f"{vt:.0f} L"),
    P("Calculate", "A rainfall of 18 mm falls. Calculate the volume of water collected from the roof in litres.", 2, ["55 × 18 (1)", f"{col:.0f} litres (1)"], "D", f"{col:.0f} L"),
    P("Calculate", "How many rainfalls of 18 mm, each collecting the amount in part (b), are needed to fill the empty tank?", 2, [f"{vt:.0f} ÷ {col:.0f} = {fills:.2f} (1)", f"{math.ceil(fills)} rainfalls (1)"], "D", f"{math.ceil(fills)}"),
    P("Calculate", "The family uses 120 litres of tank water per day. For how many complete days does a full tank last?", 2, [f"{vt:.0f} ÷ 120 = {vt/120:.1f} (1)", f"{days} days (1)"], "D", f"{days} days"),
    P("Calculate", "The first 15% of every rainfall is discarded to keep the tank clean. Calculate the volume collected from an 18 mm rainfall.", 2, ["0.85 × 990 (1)", f"{col85:.1f} litres (1)"], "D", f"{col85:.1f} L"),
    P("Calculate", "Calculate the value of a full tank in mains water, and the number of full tanks the family must use before the tank has paid for itself.", 3, [f"{vt/1000:.3f} × 3.20 = ${sav_:.2f} (1)", f"480 ÷ {sav_:.2f} = {480/sav_:.1f} (1)", f"{nf} full tanks (1)"], "D", f"{nf} tanks"),
    P("Evaluate", "Evaluate whether the tank is a good investment, referring to your answer to part (f).", 2, ["Needs many full tanks, so a long payback time (1)", "Other benefits, e.g. less demand on mains water / garden in water restrictions (1)"], "C", "Judgement with reasons"),
   ])

# ---------- Q24 five-number / screen time (MEDIUM) ----------
g = [1.5, 2, 2.5, 2.5, 3, 3, 3.5, 4, 4, 4.5, 5, 5.5, 6, 6.5, 9]
mean24 = sum(g)/15; over = len([x for x in g if x > 3.5])
g2 = g[:-1]+[4]; mean24b = sum(g2)/15
PP(S, D, "Statistics and probability", "MEDIUM", global_context=GC_ID, calc=True,
   context="A student council member asks 15 students in Group A about their daily screen time for leisure (hours): 1.5, 2, 2.5, 2.5, 3, 3, 3.5, 4, 4, 4.5, 5, 5.5, 6, 6.5, 9. For Group B the summary values are: minimum 1, lower quartile 2, median 3, upper quartile 4, maximum 6. A health guideline recommends under 3.5 hours.",
   parts=[
    P("Write down", "Find the minimum, lower quartile, median, upper quartile and maximum for Group A.", 3, ["Min 1.5 and max 9 (1)", "Median 4 (1)", "Q1 = 2.5 and Q3 = 5.5 (1)"], "D", "1.5, 2.5, 4, 5.5, 9"),
    P("Calculate", "Calculate the interquartile range for Group A.", 1, ["3 hours"], "D", "3"),
    P("Determine", "A value is an outlier if it is more than 1.5 × IQR above the upper quartile. Determine whether 9 hours is an outlier.", 2, ["5.5 + 1.5 × 3 = 10 (1)", "9 < 10 so not an outlier (1)"], "D", "Not an outlier"),
    P("Compare", "Compare the screen times of the two groups using the median and the IQR.", 3, ["Group A median 4 higher than B 3 (1)", "Group A IQR 3 larger than B IQR 2 (1)", "Group A uses screens more and is more varied (1)"], "C", "A higher and more spread"),
    P("Calculate", "Calculate the mean screen time for Group A.", 2, [f"Sum = {sum(g):.1f} (1)", f"{sum(g)/15:.1f} hours (1)"], "D", f"{mean24:.1f} h"),
    P("Evaluate", "One 9-hour value is found to have been recorded wrongly and should have been 4. Find the new mean and comment on how the mean and median are each affected.", 4, [f"New mean {mean24b:.2f} (1)", "Median stays 4 (1)", "Mean changes by about 0.33, the median is unchanged (1)", "The mean is more sensitive to extreme values (1)"], "C", f"{mean24b:.2f}"),
    P("Calculate", "What percentage of Group A have screen time above the guideline of 3.5 hours?", 2, [f"{over} students (1)", f"{over/15*100:.1f}% (1)"], "D", f"{over/15*100:.1f}%"),
    P("Comment", "Comment on one reason the council member's sample may not represent all students.", 1, ["Small sample / chosen from one group / self-reporting (1)"], "C", "Small sample"),
   ])

# ---------- Q25 compound doubling (HARD) ----------
def Vq(y): return 5000*(1.0105)**(4*y)
ann5 = 5000*1.043**5; real5 = Vq(5)/1.025**5; ear = (1.0105**4-1)*100
PP(S, D, "Number", "HARD", global_context=GC_FD, calc=True,
   context="Kwame invests $5000 in a savings scheme for his daughter's education. The scheme pays 4.2% per year, compounded quarterly (1.05% each quarter). The value after y years is V = 5000 × 1.0105^(4y). A second scheme pays 4.3% per year compounded annually. Inflation is 2.5% per year.",
   parts=[
    P("Calculate", "Calculate the value of the first investment after 5 years.", 3, ["Quarters = 20 (1)", "5000 × 1.0105²⁰ (1)", f"${f(Vq(5))} (1)"], "D", f"${f(Vq(5))}"),
    P("Calculate", "Calculate the interest earned in 5 years.", 1, [f"${f(Vq(5)-5000)}"], "D", f"${f(Vq(5)-5000)}"),
    P("Determine", "Use the formula to find the first whole number of years after which the investment is worth more than $10 000. Show the values for two consecutive years.", 3, [f"16 years: ${f(Vq(16))} (below 10 000) (1)", f"17 years: ${f(Vq(17))} (above 10 000) (1)", "17 years (1)"], "D", "17 years"),
    P("Compare", "Calculate the value after 5 years of the second scheme and state which scheme is better. Justify using a calculation.", 3, [f"5000 × 1.043⁵ = ${f(ann5)} (1)", f"First scheme ${f(Vq(5))} (1)", "The first scheme is better (compounding quarterly gives more) (1)" if Vq(5) > ann5 else "The second scheme is better (1)"], "C", "First scheme" if Vq(5) > ann5 else "Second scheme"),
    P("Calculate", "Calculate the value of the first investment after 5 years in today's money, by dividing by 1.025⁵.", 3, ["1.025⁵ = 1.1314 (1)", f"{f(Vq(5))} ÷ 1.025⁵ (1)", f"${f(real5)} (accept ECF) (1)"], "D", f"${f(real5)}"),
    P("Calculate", "Show that the effective annual interest rate of the first scheme is 4.27% to 3 significant figures.", 2, ["1.0105⁴ = 1.04267 (1)", f"{ear:.2f}% (accept 4.27%) (1)"], "D", f"{ear:.2f}%"),
    P("Evaluate", "Evaluate the claim that, because inflation is 2.5%, saving in this scheme is a good way to protect the value of the money. Refer to your answers above.", 2, ["Real growth is only about 1.7% per year (1)", "Value is protected but only slightly; rates and inflation can change (1)"], "C", "Limited protection"),
   ])

# ---------- Q26 wildlife decline (HARD) ----------
Pw = lambda t: 1200*0.94**t
tt26 = next(t for t in range(1, 100) if Pw(t) < 600)
k = (1200-Pw(12))/35; kk = math.ceil(k)
dec15 = (1200-Pw(15))/1200*100
err = abs(905-Pw(4))/905*100
PP(S, D, "Functions and graphs", "HARD", global_context=GC_GS, calc=True,
   context="Conservationists model the number of animals P in a protected reserve t years after counting began by P = 1200 × 0.94^t. In year 4 the actual count was 905 animals. If the population falls by more than 60% within 15 years, the species is classified as critically endangered.",
   parts=[
    P("Calculate", "Calculate the population predicted by the model when t = 5.", 2, ["1200 × 0.94⁵ (1)", f"{Pw(5):.0f} (1)"], "D", f"{Pw(5):.0f}"),
    P("State", "State the percentage decrease each year in the model.", 1, ["6%"], "A", "6%"),
    P("Determine", "Find the first whole year in which the model predicts the population is less than 600. Show values for two consecutive years.", 3, [f"t = {tt26-1}: {Pw(tt26-1):.1f} (above 600) (1)", f"t = {tt26}: {Pw(tt26):.1f} (below 600) (1)", f"{tt26} years (1)"], "D", f"{tt26} years"),
    P("Calculate", "Calculate the percentage error of the model's prediction at t = 4 compared with the actual count of 905.", 2, [f"Model {Pw(4):.1f} (1)", f"|905 − {Pw(4):.1f}| ÷ 905 × 100 = {err:.1f}% (1)"], "D", f"{err:.1f}%"),
    P("Determine", f"A recovery programme starts in year {tt26} and adds 35 animals per year (linear growth from the population at year {tt26}, P = {Pw(tt26):.1f} + 35k). Find the number of whole years k until the population returns to 1200.", 3, [f"1200 − {Pw(tt26):.1f} = {1200-Pw(tt26):.1f} (1)", f"{1200-Pw(tt26):.1f} ÷ 35 = {k:.2f} (1)", f"{kk} years (1)"], "D", f"{kk} years"),
    P("Determine", "Decide whether the species is classified as critically endangered according to the model at t = 15.", 3, [f"P(15) = {Pw(15):.1f} (1)", f"Decrease = {dec15:.1f}% (1)", "More than 60% so critically endangered, but only narrowly (1)"], "D", f"{dec15:.1f}%: yes"),
    P("Evaluate", "Evaluate the usefulness of the exponential model for predicting the population over a long period. Refer to at least two factors.", 3, ["Assumes a constant 6% fall each year (1)", "Ignores changes in habitat, breeding, or protection measures (1)", "Population cannot fall below zero; model never reaches zero, and small populations may behave differently (1)"], "C", "Model limitations"),
   ])

# ---------- Q27 pen quadratic (HARD) ----------
A27 = lambda x: x*(36-2*x)
r1 = (18+math.sqrt(24))/2; r2 = (18-math.sqrt(24))/2
PP(S, D, "Algebra", "HARD", global_context=GC_GS, calc=True,
   context="A community farm builds a rectangular vegetable plot against a long straight wall using 36 m of fencing for the three other sides. The two sides perpendicular to the wall each have length x metres, and the side parallel to the wall uses the rest of the fencing. Diagram: a rectangle with one long side formed by the wall.",
   parts=[
    P("Show that", "Show that the area A of the plot is A = 36x − 2x².", 2, ["Length parallel to wall = 36 − 2x (1)", "A = x(36 − 2x) = 36x − 2x² (1)"], "D", "A = 36x − 2x²"),
    P("Calculate", "Calculate the area when x = 6.", 1, ["144 m²"], "D", "144"),
    P("Complete", "Find the area when x = 4, 8 and 10.", 3, [f"x = 4: {A27(4)} m² (1)", f"x = 8: {A27(8)} m² (1)", f"x = 10: {A27(10)} m² (1)"], "D", f"{A27(4)}, {A27(8)}, {A27(10)}"),
    P("Determine", "Find the value of x that gives the maximum area, and the maximum area. Give the dimensions of the plot.", 3, ["Symmetry/vertex x = 36 ÷ 4 = 9 (1)", "Area 162 m² (1)", "Dimensions 9 m by 18 m (1)"], "D", "x = 9; 162 m²"),
    P("Solve", "Solve 36x − 2x² = 150 to find the values of x, to 2 decimal places.", 4, ["2x² − 36x + 150 = 0 → x² − 18x + 75 = 0 (1)", "Formula with discriminant 24 (1)", f"x = {r1:.2f} (1)", f"x = {r2:.2f} (1)"], "D", f"{r1:.2f} and {r2:.2f}"),
    P("Determine", "The farm wants the side parallel to the wall to be at least twice as long as the width x. Decide which solution in part (e) can be used and state the dimensions of that plot.", 2, [f"36 − 2x ≥ 2x so x ≤ 9, hence x = {r2:.2f} (1)", f"Dimensions {r2:.2f} m by {36-2*r2:.2f} m (1)"], "C", f"x = {r2:.2f}"),
    P("Comment", "Comment on whether a square plot is possible using the wall and 36 m of fencing, and on one practical factor not included in the model.", 2, ["Gate/posts/uneven ground reduce the usable fence (1)", "Square: x = 36 − 2x gives x = 12, area 144 m², which is not the maximum (1)"], "C", "Square x = 12; 144 m²"),
   ])

# ---------- Q28 bearings (HARD) ----------
HC = math.sqrt(12**2+9**2-2*12*9*math.cos(math.radians(100)))
Hang = math.degrees(math.asin(9*math.sin(math.radians(100))/HC)); brg = 70+Hang
back = (brg+180)%360
t_dir = HC/18*60; t_via = 21/18*60; fuel_save = (21-HC)*2.5
PP(S, D, "Geometry and trigonometry", "HARD", global_context=GC_OS, calc=True,
   context="A research boat leaves harbour H and sails 12 km on a bearing of 070° to a buoy B. It then sails 9 km on a bearing of 150° to a marker C. The boat's speed is 18 km/h, it uses 2.5 litres of fuel per km, and fuel costs $1.35 per litre. Cosine rule: a² = b² + c² − 2bc cos A. Sine rule: sin A / a = sin B / b.",
   parts=[
    P("Show that", "Show that angle HBC = 100°.", 2, ["Bearing of H from B is 250° (070° + 180°) (1)", "250° − 150° = 100° (1)"], "D", "100°"),
    P("Calculate", "Calculate the direct distance HC.", 3, ["HC² = 12² + 9² − 2 × 12 × 9 × cos 100° (1)", f"HC² = {HC**2:.1f} (1)", f"HC = {HC:.1f} km (1)"], "D", f"{HC:.1f} km"),
    P("Calculate", "Calculate the bearing of C from H.", 3, [f"sin H = 9 sin 100° ÷ {HC:.2f} (1)", f"Angle BHC = {Hang:.1f}° (1)", f"070° + {Hang:.1f}° = {brg:.0f}° (accept 103°) (1)"], "D", f"{brg:.0f}°"),
    P("State", "State the bearing of H from C.", 1, [f"{back:.0f}° (ECF)"], "D", f"{back:.0f}°"),
    P("Calculate", "Calculate the time taken to sail directly from H to C. Give your answer in minutes.", 2, [f"{HC:.2f} ÷ 18 (1)", f"{t_dir:.0f} minutes (1)"], "D", f"{t_dir:.0f} min"),
    P("Calculate", "The boat actually sails H to B to C. Calculate how much longer this takes than the direct route, in minutes.", 2, [f"21 ÷ 18 × 60 = {t_via:.0f} minutes (1)", f"{t_via-t_dir:.0f} minutes longer (1)"], "D", f"{t_via-t_dir:.0f} min"),
    P("Calculate", "Calculate the cost of the fuel saved by the direct route.", 2, [f"(21 − {HC:.1f}) × 2.5 = {fuel_save:.1f} litres (1)", f"× 1.35 = ${fuel_save*1.35:.2f} (1)"], "D", f"${fuel_save*1.35:.2f}"),
    P("Comment", "The researchers must pass the buoy B to collect data. Comment on how this affects the decision about which route to use, and on one factor that may change the real journey time.", 2, ["The longer route is necessary for the data collection (1)", "Currents/wind/tide would change speed and time (1)"], "C", "Route needed; currents"),
   ])

# ---------- Q29 unknown frequency (HARD) ----------
fq = [8, 10, 15, 12, 5]; mm = [5, 15, 25, 35, 45]
sfx = sum(a*b for a, b in zip(fq, mm)); N = sum(fq); mean29 = sfx/N
newm = (sfx+20*30)/(N+20); c29c = [sum(fq[:i+1]) for i in range(5)]
pr = (5/50)*(4/49)
PP(S, D, "Statistics and probability", "HARD", global_context=GC_FD, calc=True,
   context="A charity records the donations it receives in one week from 50 donors. The table shows the donation d (in dollars). The frequency of the second class is x, an unknown number.\nDonation d ($) | Frequency\n0 ≤ d < 10 | 8\n10 ≤ d < 20 | x\n20 ≤ d < 30 | 15\n30 ≤ d < 40 | 12\n40 ≤ d < 50 | 5\nThe charity's report states that the estimated mean donation is $24.20, and that the target for the week was $1500.",
   parts=[
    P("Write", "Write an expression for the total number of donors and an expression for the sum of (frequency × midpoint) in terms of x.", 2, ["Total 40 + x (1)", "Σfm = 1060 + 15x (1)"], "D", "40 + x; 1060 + 15x"),
    P("Solve", "Use the mean of 24.20 to write an equation in x and solve it.", 4, ["(1060 + 15x) ÷ (40 + x) = 24.2 (1)", "1060 + 15x = 968 + 24.2x (1)", "92 = 9.2x (1)", "x = 10 (1)"], "D", "x = 10"),
    P("Write down", "Complete the cumulative frequency column using your value of x.", 2, [f"{c29c[:3]} (1)", f"{c29c[3:]} (1)"], "D", str(c29c)),
    P("State", "Write down the class that contains the median.", 1, ["20 ≤ d < 30"], "D", "20 ≤ d < 30"),
    P("Calculate", "Calculate the estimated total amount raised and how far it is from the target.", 2, [f"24.2 × 50 = ${sfx} (1)", f"Shortfall ${1500-sfx} (1)"], "D", f"${sfx}, short by ${1500-sfx}"),
    P("Calculate", "Next week 20 more donors give a mean of $30 each. Find the new estimated mean for all 70 donors.", 2, [f"({sfx} + 600) ÷ 70 (1)", f"${newm:.2f} (accept $25.9) (1)"], "D", f"${newm:.2f}"),
    P("Evaluate", "Calculate the percentage of the 50 donors who gave $30 or more. Comment on whether the mean is a good description of a typical donation.", 3, ["17 donors, 34% (1)", "Most donors (66%) gave less than $30 (1)", "Mean is reasonable but is influenced by large gifts; median class 20 to 30 is similar so it is fairly representative (1)"], "C", "34%"),
    P("Calculate", "Two donors are chosen at random without replacement. Find the probability both gave $40 or more.", 2, ["5/50 × 4/49 (1)", f"{pr:.4f} (1)"], "D", f"{pr:.4f}"),
   ])

# ---------- Q30 electricity tariff (HARD) ----------
C_ = lambda n: 12.5+0.14*min(n, 200)+0.22*max(n-200, 0)
solar = 450*0.65
PP(S, D, "Algebra", "HARD", global_context=GC_ST, calc=True,
   context="An electricity company charges a fixed amount of $12.50 per month, plus $0.14 per kWh for the first 200 kWh used and $0.22 per kWh for every kWh above 200. A family currently pays $95.50 in a winter month. They are considering solar panels costing $5400 which would reduce their electricity use by 35%.",
   parts=[
    P("Calculate", "Calculate the bill for a month in which 150 kWh is used.", 2, ["12.5 + 150 × 0.14 (1)", f"${C_(150):.2f} (1)"], "D", f"${C_(150):.2f}"),
    P("Calculate", "Calculate the bill for a month in which 320 kWh is used.", 3, ["First 200 kWh: 200 × 0.14 = $28 (1)", "Extra 120 × 0.22 = $26.40 (1)", f"Plus fixed charge: ${C_(320):.2f} (1)"], "D", f"${C_(320):.2f}"),
    P("Show that", "Show that for n > 200 kWh the monthly bill is C = 0.22n − 3.5.", 2, ["C = 12.5 + 28 + 0.22(n − 200) (1)", "= 40.5 + 0.22n − 44 = 0.22n − 3.5 (1)"], "D", "C = 0.22n − 3.5"),
    P("Calculate", "Use the formula to find the number of kWh used in the winter month when the bill was $95.50.", 3, ["0.22n − 3.5 = 95.5 (1)", "0.22n = 99 (1)", "n = 450 kWh (1)"], "D", "450 kWh"),
    P("Calculate", "Calculate the bill if the use of 450 kWh is reduced by 35% by solar panels, and the saving per month.", 3, ["450 × 0.65 = 292.5 kWh (1)", f"Bill = ${C_(solar):.2f} (1)", f"Saving = ${95.5-C_(solar):.2f} (1)"], "D", f"${C_(solar):.2f}; saving ${95.5-C_(solar):.2f}"),
    P("Calculate", "Using the saving in part (e), find the number of months for the solar panels to pay for themselves.", 2, [f"5400 ÷ {95.5-C_(solar):.2f} (1)", f"{5400/(95.5-C_(solar)):.0f} months (about {5400/(95.5-C_(solar))/12:.1f} years) (1)"], "D", f"{math.ceil(5400/(95.5-C_(solar)))} months"),
    P("Evaluate", "The family assumes that they use 450 kWh every month. Evaluate this assumption and comment on whether the two-rate tariff is fair to families who use more electricity.", 3, ["Winter use is likely higher than average, so payback would take longer (1)", "Heavy users pay more per kWh, which encourages saving energy (1)", "But large families have little choice, so they may argue it is unfair (1)"], "C", "Assumption unrealistic"),
   ])

# ---------- Q31 subscriptions (HARD) ----------
PP(S, D, "Algebra", "HARD", global_context=GC_GS, calc=True,
   context="A streaming service offers three plans for n films watched per month. Plan A: $12 per month, unlimited films. Plan B: no monthly fee, $2.50 per film. Plan C: $5 per month plus $1.20 per film.",
   parts=[
    P("Calculate", "Find the monthly cost of each plan when n = 4.", 3, ["Plan A $12 (1)", "Plan B $10 (1)", "Plan C $9.80 (1)"], "D", "12, 10, 9.80"),
    P("Solve", "Solve the inequality 2.5n < 5 + 1.2n to find when Plan B is cheaper than Plan C.", 3, ["1.3n < 5 (1)", "n < 3.846... (1)", "n ≤ 3 for whole numbers (1)"], "D", "n ≤ 3"),
    P("Solve", "Solve 5 + 1.2n < 12 to find when Plan C is cheaper than Plan A.", 2, ["1.2n < 7 (1)", "n < 5.83..., so n ≤ 5 (1)"], "D", "n ≤ 5"),
    P("Determine", "Hence state the numbers of films per month for which each plan is the cheapest. Justify your answer.", 3, ["Plan B for 0 to 3 films (1)", "Plan C for 4 or 5 films (1)", "Plan A for 6 or more films (n = 6: C costs $12.20 > $12) (1)"], "C", "B: ≤3, C: 4-5, A: ≥6"),
    P("Recommend", "Rhea watches 4 films in some months and 5 in others. Recommend a plan and calculate the cost for each case.", 2, ["Plan C (1)", "$9.80 for 4 films and $11.00 for 5 films (1)"], "C", "Plan C"),
    P("Calculate", "If Rhea watched 5 films every month for a year, find how much she would save by choosing Plan C rather than Plan A.", 2, ["12 − 11 = $1 per month (1)", "$12 per year (1)"], "D", "$12"),
    P("Evaluate", "The company charges lower prices in some countries than others. Comment on whether this is fair and one way the mathematics could help a customer compare plans.", 2, ["Valid view about fairness, e.g. based on average incomes or costs (1)", "Customers can use formulas or graphs to find the cheapest plan for their viewing (1)"], "C", "Discussion"),
   ])

# ---------- Q32 scale model (HARD) ----------
real_swept = math.pi*35**2; mass = 0.85*250**3
fnd = 120*250**3/1e6; land = 30*(5*70)**2/1e6
PP(S, D, "Geometry and trigonometry", "HARD", global_context=GC_ST, calc=True,
   context="An engineering student builds a model of a wind turbine. The model tower and blades stand 36 cm tall, and the real turbine will be 90 m tall. The model's rotor (the circle swept by the blades) has a diameter of 28 cm. The model has a mass of 0.85 kg and its base has a volume of 120 cm³.",
   parts=[
    P("Calculate", "Calculate the scale of the model in the form 1 : n.", 2, ["90 m = 9000 cm (1)", "9000 ÷ 36 = 250 so 1 : 250 (1)"], "D", "1 : 250"),
    P("Calculate", "Calculate the real rotor diameter in metres.", 1, ["28 × 250 = 7000 cm = 70 m"], "D", "70 m"),
    P("State", "State the scale factor for areas and calculate the area swept by the real rotor.", 2, ["Area scale factor 250² = 62 500 (1)", f"π × 35² = {real_swept:.0f} m² (1)"], "D", f"62 500; {real_swept:.0f} m²"),
    P("Calculate", "If the real turbine were built from the same material as the model, calculate its mass in kilograms in standard form (2 significant figures).", 3, ["Volume scale factor 250³ = 15 625 000 (1)", "0.85 × 15 625 000 (1)", f"{mass:.2g} → 1.3 × 10⁷ kg (1)"], "D", "1.3 × 10⁷ kg"),
    P("Explain", "Explain why a real turbine cannot be built with the same density distribution as the model.", 2, ["Mass scales with the cube, strength with the square of the dimensions (1)", "Real tower would be too heavy for its supports; real turbines are hollow/lighter materials (1)"], "A", "Mass grows faster than strength"),
    P("Calculate", "The real base has a volume that corresponds to the model's 120 cm³. Calculate the real volume in m³.", 3, ["120 × 250³ cm³ (1)", "1.875 × 10⁹ cm³ (1)", f"{fnd:.0f} m³ (1)"], "D", f"{fnd:.0f} m³"),
    P("Calculate", "A wind farm needs 30 turbines, each with a square of side 5 rotor diameters. Calculate the total area needed in km².", 2, ["(5 × 70)² = 122 500 m² each (1)", f"30 × 122 500 = {land:.3f} km² (1)"], "D", f"{land:.3f} km²"),
    P("Evaluate", "Evaluate one benefit and one drawback of using a model to test the turbine design.", 2, ["Benefit, e.g. cheaper to test / safe (1)", "Drawback, e.g. wind and material behaviour do not scale exactly (1)"], "C", "Benefit and drawback"),
   ])

# ---------- Q33 exponential growth fit (HARD) ----------
yv = [1.5*1.2**k for k in range(5)]
lin = lambda tq: 1.5+(yv[4]-1.5)/4*tq
y8 = 1.5*1.2**8; t10 = next(k for k in range(100) if 1.5*1.2**k > 10); t12 = next(k for k in range(100) if 1.5*1.2**k > 12)
PP(S, D, "Functions and graphs", "HARD", global_context=GC_ST, calc=True,
   context="A telecom company records the number of customers using its mobile app (in millions) at the end of each year t, starting at t = 0.\nt | 0 | 1 | 2 | 3 | 4\nCustomers (millions) | 1.5 | 1.80 | 2.16 | 2.592 | 3.1104\nThe company wants a model to predict future numbers. The country has a population of 12 million people.",
   parts=[
    P("Calculate", "Calculate the year-to-year increases in customers. Explain why a linear model is not suitable.", 2, ["Increases 0.3, 0.36, 0.432, 0.5184 (1)", "They are not constant so the data is not linear (1)"], "D", "Increases not constant"),
    P("Show that", "Show that the numbers of customers form a pattern with a constant ratio.", 2, ["1.8 ÷ 1.5 = 1.2 and 2.16 ÷ 1.8 = 1.2 (1)", "2.592 ÷ 2.16 = 1.2 and 3.1104 ÷ 2.592 = 1.2 (1)"], "D", "Ratio 1.2"),
    P("Write down", "Write down a model of the form N = a × b^t.", 1, ["N = 1.5 × 1.2^t"], "D", "N = 1.5 × 1.2^t"),
    P("Calculate", "Use the model to predict the number of customers when t = 8.", 2, ["1.5 × 1.2⁸ (1)", f"{y8:.2f} million (1)"], "D", f"{y8:.2f} million"),
    P("Determine", "Find the first whole year in which the model predicts more than 10 million customers.", 3, [f"t = {t10-1}: {1.5*1.2**(t10-1):.2f} (1)", f"t = {t10}: {1.5*1.2**t10:.2f} (1)", f"t = {t10} (1)"], "D", f"t = {t10}"),
    P("Compare", "A linear model passes through (0, 1.5) and (4, 3.1104). Find its prediction at t = 8 and compare it with the exponential prediction.", 3, [f"Gradient {(yv[4]-1.5)/4:.4f} (1)", f"Linear t = 8: {lin(8):.2f} million (1)", f"Exponential is higher by {y8-lin(8):.2f} million (1)"], "C", f"{lin(8):.2f} million"),
    P("Evaluate", f"The model predicts more than 12 million customers in year {t12}. Evaluate this prediction and suggest what kind of model might be better.", 3, ["Cannot exceed the population (1)", "Growth must slow down as the market is full (1)", "Suggest a model that levels off, e.g. a curve with an upper limit (1)"], "C", "Exponential unrealistic long-term"),
    P("Calculate", "State the percentage growth per year and calculate the overall percentage increase over 3 years.", 2, ["20% (1)", "1.2³ = 1.728 so 72.8% (1)"], "D", "20%; 72.8%"),
   ])

# ---------- Q34 raffle (HARD) ----------
pbb = 8/20*7/19; prr = 12/20*11/19; pd_ = 2*12/20*8/19; ev = 10*pbb; fair = 3/pbb
PP(S, D, "Statistics and probability", "HARD", global_context=GC_FD, calc=True,
   context="At a charity fair a bag contains 12 red and 8 blue tokens. A player pays $3 to draw two tokens at random, without replacement. The player wins $10 if both tokens are blue, otherwise wins nothing. The organisers hope to raise money for a school library.",
   parts=[
    P("Calculate", "Find the probability that both tokens are red.", 2, ["12/20 × 11/19 (1)", f"{prr:.3f} (= 33/95) (1)"], "D", f"{prr:.3f}"),
    P("Calculate", "Find the probability that the two tokens are different colours.", 3, ["12/20 × 8/19 (1)", "Doubled for two orders (1)", f"{pd_:.3f} (= 48/95) (1)"], "D", f"{pd_:.3f}"),
    P("Calculate", "Find the probability that at least one token is blue.", 2, [f"1 − {prr:.3f} (1)", f"{1-prr:.3f} (1)"], "D", f"{1-prr:.3f}"),
    P("Calculate", "Find the probability that both tokens are blue and hence calculate the player's expected winnings per game (before paying $3).", 3, [f"8/20 × 7/19 = {pbb:.4f} (1)", f"Expected winnings 10 × {pbb:.4f} (1)", f"${ev:.2f} (1)"], "D", f"${ev:.2f}"),
    P("Calculate", "The game is played 200 times. Estimate the organisers' profit.", 2, [f"Profit per game 3 − {ev:.3f} = {3-ev:.3f} (1)", f"{200*(3-ev):.0f} dollars (accept $305) (1)"], "D", f"${200*(3-ev):.0f}"),
    P("Evaluate", "A visitor says the game is unfair. Is the game fair to the players? Justify your answer using your calculations, and comment on whether the organisers' aim justifies it.", 2, ["Not fair: expected winnings $1.47 are less than the $3 cost (1)", "Comment on fundraising purpose; players know the risk (1)"], "C", "Not fair"),
    P("Determine", "Find the prize that would make the game exactly fair for players.", 3, ["Fair when prize × 0.1474 = 3 (1)", f"3 ÷ {pbb:.4f} (1)", f"${fair:.2f} (1)"], "D", f"${fair:.2f}"),
   ])

# ---------- Q35 silo (HARD) ----------
Vs = math.pi*9*8+2/3*math.pi*27; mass_s = Vs*0.75; fill_m = mass_s*0.85
Sa = 2*math.pi*3*8+2*math.pi*9; litres = Sa/9; tins35 = math.ceil(litres/5)
tfill = Vs/40; trucks = math.ceil(mass_s/24)
PP(S, D, "Geometry and trigonometry", "HARD", global_context=GC_FD, calc=True,
   context="A farming cooperative builds a grain silo to store harvests safely. The silo is a cylinder of radius 3 m and height 8 m with a hemisphere of radius 3 m on top. The grain has a density of 0.75 tonnes per m³. The outside (curved cylinder and hemisphere, not the base) is painted, with 1 litre of paint covering 9 m². Paint is sold in 5-litre tins at $62.50 each. Volume of a sphere = 4/3 πr³; surface area of a sphere = 4πr².",
   parts=[
    P("Calculate", "Calculate the total volume of the silo in m³.", 4, ["Cylinder π × 3² × 8 = 72π (1)", "Hemisphere ½ × 4/3 × π × 27 = 18π (1)", "90π (1)", f"{Vs:.1f} m³ (1)"], "D", f"{Vs:.1f} m³"),
    P("Calculate", "Calculate the mass of grain in tonnes when the silo is full.", 2, ["0.75 × 282.7 (1)", f"{mass_s:.1f} tonnes (1)"], "D", f"{mass_s:.1f} t"),
    P("Calculate", "The silo is filled to 85% of its capacity. Find the mass of grain stored.", 1, [f"{fill_m:.1f} tonnes"], "D", f"{fill_m:.1f} t"),
    P("Calculate", "Calculate the area to be painted.", 3, ["Curved cylinder 2π × 3 × 8 = 48π (1)", "Hemisphere ½ × 4π × 9 = 18π (1)", f"{Sa:.1f} m² (1)"], "D", f"{Sa:.1f} m²"),
    P("Calculate", "Find the number of tins of paint to buy and their cost.", 3, [f"{Sa:.1f} ÷ 9 = {litres:.2f} litres (1)", f"{tins35} tins (1)", f"${tins35*62.5:.2f} (1)"], "D", f"{tins35} tins, ${tins35*62.5:.2f}"),
    P("Calculate", "A conveyor fills the silo at 40 m³ per hour. Calculate the time to fill it completely, in hours and minutes.", 2, [f"{Vs:.1f} ÷ 40 = {tfill:.2f} hours (1)", f"{int(tfill)} h {round((tfill-int(tfill))*60)} min (1)"], "D", f"{int(tfill)} h {round((tfill-int(tfill))*60)} min"),
    P("Calculate", "A truck carries 24 tonnes. Find the number of truck loads needed to fill the silo from the harvest.", 2, [f"{mass_s:.1f} ÷ 24 = {mass_s/24:.2f} (1)", f"{trucks} trucks (1)"], "D", f"{trucks}"),
    P("Comment", "Comment on why the real amount of grain stored may be less than the calculation suggests.", 2, ["Grain does not fill the whole volume / gaps, dome space, discharge cone (1)", "Packing density may vary with moisture (1)"], "C", "Unused space"),
   ])

# ---------- Q36 train vs flight (HARD) ----------
v_tr = 640/3.8; v_fl = 640/(70/60); tr_door = 228+25; fl_door = 70+150+40
co_tr = 640*41/1000; co_fl = 640*255/1000; red = (co_fl-co_tr)/co_fl*100
PP(S, D, "Number", "HARD", global_context=GC_GS, calc=True,
   context="Two cities are 640 km apart. A train leaves the central station at 08:15 and arrives at 12:03. A flight between the cities takes 70 minutes in the air. A traveller needs 25 minutes to reach the train station, but 150 minutes at the airport before the flight and 40 minutes to reach the destination city centre from the airport. Train emissions are 41 g of CO₂ per passenger per km and flight emissions are 255 g. The train ticket costs $58 and the flight $49 plus $12 for transport to the airport.",
   parts=[
    P("Calculate", "Find the train journey time and its average speed in km/h.", 3, ["3 h 48 min = 3.8 h (1)", "640 ÷ 3.8 (1)", f"{v_tr:.1f} km/h (1)"], "D", f"3 h 48 min; {v_tr:.1f} km/h"),
    P("Calculate", "Calculate the plane's average speed in the air.", 2, ["70 min = 1.1667 h (1)", f"{v_fl:.0f} km/h (1)"], "D", f"{v_fl:.0f} km/h"),
    P("Compare", "Calculate the total door-to-door time for each option in minutes, and state which is quicker and by how many minutes.", 3, [f"Train 228 + 25 = {tr_door} min (1)", f"Flight 70 + 150 + 40 = {fl_door} min (1)", f"Train quicker by {fl_door-tr_door} minutes... check sign" if False else (f"Train is quicker by {fl_door-tr_door} min" if tr_door < fl_door else f"Flight is quicker by {tr_door-fl_door} min") + " (1)"], "D", f"train {tr_door}, flight {fl_door}"),
    P("Calculate", "Calculate the CO₂ emissions per passenger for each journey in kilograms.", 3, [f"Train 640 × 41 = 26 240 g (1)", f"Flight 640 × 255 = 163 200 g (1)", f"{co_tr:.2f} kg and {co_fl:.1f} kg (1)"], "D", f"{co_tr:.2f} kg; {co_fl:.1f} kg"),
    P("Calculate", "Calculate the percentage reduction in emissions by taking the train instead of the plane.", 2, [f"({co_fl:.1f} − {co_tr:.2f}) ÷ {co_fl:.1f} (1)", f"{red:.1f}% (1)"], "D", f"{red:.1f}%"),
    P("Recommend", "Compare the total costs and recommend a travel option for (i) a traveller who values time and (ii) a traveller who values the environment. Justify each recommendation.", 3, ["Train $58, flight $61 (1)", "Train recommended for the environment (84% less CO₂) and for cost (1)", "Time: difference is very small so train is also best for time-conscious travellers (1)"], "C", "Train"),
    P("Comment", "Comment on one assumption in these calculations that may not hold in practice.", 2, ["Delays / waiting times differ / flight check-in time may vary (1)", "Effect on the comparison (1)"], "C", "Delay assumptions"),
   ])

write("pp-standard-mathematics-d.json")
