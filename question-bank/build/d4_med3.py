from d4_common import *

# M10 geometric connections
u=lambda n:1800*1.08**(n-1); Sn=lambda n:1800*(1.08**n-1)/0.08
n15=next(n for n in range(1,50) if Sn(n)>15000)
Q("Sequences and series","MEDIUM",FD,
"A water charity installs household tap connections in a rural district of Malawi. In year 1 it installs 1 800 connections. Because of increasing funding, the number installed each year is 8% more than in the previous year. The district has 15 000 households without a tap.",
[P("Calculate","Calculate the number of connections installed in year 2 and in year 3, correct to the nearest whole number.",2,[f"Year 2: 1 944 (1)",f"Year 3: {u(3):.0f} (1)"],"D",f"1944; {u(3):.0f}"),
 P("Write","Write down the common ratio and an expression for the number installed in year n.",2,["r = 1.08 (1)","uₙ = 1 800 × 1.08ⁿ⁻¹ (1)"],"D","1.08; 1800 × 1.08^(n−1)"),
 P("Calculate","Calculate the number installed in year 8, correct to the nearest whole number.",2,["1 800 × 1.08⁷ (1)",f"{u(8):.0f} (1)"],"D",f"{u(8):.0f}"),
 P("Calculate","Show that the total number of connections installed in the first 6 years is about 13 200, to 3 significant figures.",3,["Sₙ = a(rⁿ − 1)/(r − 1) (1)","1 800 × (1.08⁶ − 1) ÷ 0.08 (1)",f"{Sn(6):.0f} ≈ 13 200 (1)"],"D",f"{Sn(6):.0f}"),
 P("Calculate","Find the first year in which the cumulative total reaches 15 000 connections.",3,[f"S{n15-1} = {Sn(n15-1):.0f} (1)",f"S{n15} = {Sn(n15):.0f} (1)",f"Year {n15} (1)"],"D",f"Year {n15}"),
 P("Justify","A donor says, \"After year 6 the charity will have given taps to 88% of households, so the project can stop.\" Justify whether stopping is fair to the remaining households.",3,[f"{Sn(6)/15000*100:.0f}% of 15 000 (1)",f"About {15000-Sn(6):.0f} households remain without a tap (1)","Justified judgement, e.g. these may be the hardest-to-reach/poorest, so the project should continue (1)"],"C","Continue")])

# M11 rearranging
Cc=lambda c,n:c/n
Q("Algebra","MEDIUM",GS,
"The carbon emission per passenger for each kilometre, E grams, is given by E = c ÷ n, where c is the vehicle's emission in grams per kilometre and n is the number of passengers on board. A city bus produces c = 1 100 g per kilometre. A petrol car produces c = 180 g per kilometre. (Illustrative figures.)",
[P("Calculate","Calculate E for a car carrying 1.5 passengers on average.",2,["180 ÷ 1.5 (1)","120 g per passenger-km (1)"],"D","120 g"),
 P("Rearrange","Rearrange E = c ÷ n to make n the subject.",1,["n = c ÷ E (1)"],"D","n = c/E"),
 P("Calculate","Find the number of passengers a bus needs for its emission per passenger to equal that of the car in part (a).",2,["n = 1 100 ÷ 120 (1)","9.17, so at least 10 passengers (1)"],"D","10"),
 P("Calculate","A bus carries 35 passengers on a 14 km journey. Calculate the total emission of the bus for the journey in kilograms, and the saving compared with the same 35 people travelling in cars with 1.5 passengers each (to 3 s.f.).",4,["Bus total = 1 100 × 14 = 15.4 kg (1)","Cars needed: 35 ÷ 1.5 = 23.3, so 24 cars (1)","24 × 180 × 14 = 60.48 kg (1)","Saving 45.1 kg (1)"],"D","45.1 kg"),
 P("Solve","The city plans to bring the bus emission per passenger to below 20 g. Find the minimum number of passengers per bus.",3,["1 100 ÷ n < 20 (1)","n > 55 (1)","56 passengers (1)"],"D","56"),
 P("Justify","A bus holds at most 80 passengers. Justify whether the goal in part (e) is realistic on a route where buses are on average 40% full.",3,["40% of 80 = 32 passengers (1)","E = 1 100 ÷ 32 = 34.4 g, above 20 g (1)","Not realistic without raising occupancy to at least 56 (70% full) (1)"],"C","Not realistic")])

# M12 travel time boxplots
R=(12,25,40,62,95); U=(5,10,18,30,55)
iqrR=R[3]-R[1]; iqrU=U[3]-U[1]; fenceR=R[3]+1.5*iqrR; fenceU=U[3]+1.5*iqrU
Q("Statistics and probability","MEDIUM",FD,
"A study of access to secondary education records the one-way travel time to school, in minutes, of students in a rural region and in a city.\nFive-number summary (minutes) | Minimum | Lower quartile | Median | Upper quartile | Maximum\nRural region | 12 | 25 | 40 | 62 | 95\nCity | 5 | 10 | 18 | 30 | 55\nA travel time over 60 minutes is described by the education ministry as a barrier to attendance.",
[P("Calculate","Calculate the range and interquartile range for the rural region.",3,["Range 95 − 12 = 83 (1)","IQR 62 − 25 (1)",f"{iqrR} minutes (1)"],"D","83; 37"),
 P("Calculate","Calculate the interquartile range for the city, and compare the two spreads.",3,[f"IQR {iqrU} (1)",f"Rural IQR {iqrR} is about twice the city IQR {iqrU} (1)","Rural travel times vary much more (1)"],"C","IQR 20; rural more spread"),
 P("Show that","Show that the maximum rural time of 95 minutes is not an outlier by the rule 'above Q3 + 1.5 × IQR'.",3,[f"Q3 + 1.5 × IQR = 62 + 1.5 × {iqrR} (1)",f"= {fenceR:g} (1)",f"95 < {fenceR:g}, so not an outlier (1)"],"D",f"{fenceR:g}"),
 P("Compare","Compare the median travel times of the two groups.",2,["Rural median 40 is more than double the city median 18 (1)","Typical rural student travels 22 minutes longer each way (1)"],"C","22 minutes longer"),
 P("Comment","Estimate the proportion of rural students facing the barrier and comment on this value.",3,["Q3 = 62, so a little more than 25% travel over 60 minutes (1)","Roughly a quarter (1)","Linked comment, e.g. a significant fraction of rural students may be disadvantaged (1)"],"C","About 25%"),
 P("Justify","Justify one action the ministry could take to improve access for rural students, referring to the data.",2,["A suitable action, e.g. school buses or new schools (1)","Linked to reducing times above 60 minutes (1)"],"C","Action")])

# M13 scholarship inequalities
Q("Algebra","MEDIUM",FD,
"A foundation has 48 000 US dollars to give scholarships in a region where many girls leave school early. A primary scholarship costs 400 USD and a secondary scholarship costs 800 USD. Let x be the number of primary scholarships and y be the number of secondary scholarships. The foundation must give at least 20 secondary scholarships, and it wants at least as many primary scholarships as secondary ones.",
[P("Write","Write inequalities for the three conditions: the budget, the minimum secondary scholarships, and primary at least equal to secondary.",3,["400x + 800y ≤ 48 000, i.e. x + 2y ≤ 120 (1)","y ≥ 20 (1)","x ≥ y (1)"],"D","x + 2y ≤ 120; y ≥ 20; x ≥ y"),
 P("Determine","Determine which of these combinations meet all three conditions: A (x = 60, y = 30)  B (x = 70, y = 25)  C (x = 90, y = 20)  D (x = 50, y = 35). Justify.",3,["A: 60 + 60 = 120 ≤ 120 and 30 ≥ 20, 60 ≥ 30: valid (1)","B: 70 + 50 = 120 valid; C: 90 + 40 = 130 > 120 invalid; D: 50 + 70 = 120 valid (1)","Combinations A, B and D all valid; C breaks the budget (1)"],"D","A, B, D valid; C invalid"),
 P("Calculate","Solve x + 2y = 120 and x = y simultaneously.",2,["3y = 120 (1)","x = y = 40 (1)"],"D","x = y = 40"),
 P("Calculate","Find the greatest total number of scholarships that can be given and the values of x and y that give it.",3,["Maximise x + y; use y = 20 (1)","x + 40 = 120, x = 80 (1)","Total 100 (80 primary, 20 secondary) (1)"],"D","100"),
 P("Calculate","Find the greatest number of secondary scholarships possible.",2,["Uses x = y = 40 (1)","40 secondary scholarships (1)"],"D","40"),
 P("Justify","The foundation's aim is to keep girls in school until age 18. Justify which combination from parts (d) and (e) it should choose.",3,["Compares 100 scholarships (80 + 20) with 80 (40 + 40) (1)","Secondary scholarships target the age at which students leave (1)","A supported choice (accept either with a reason) (1)"],"C","Reasoned choice")])
