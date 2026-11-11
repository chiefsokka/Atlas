import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write
from fractions import Fraction as Fr
import numpy as np, math
T = "Statistics and probability"; S = "Extended Mathematics"
def q(**k): return PP(S, "A-SET", topic=T, diff=k.pop("diff"), **k)

# H1 Bayes
pd, se, fp = 0.02, 0.95, 0.08
pp = pd*se+(1-pd)*fp; pdp = pd*se/pp
q(diff="HARD", sub="Conditional probability",
  context="A banana plantation in Ecuador screens plants for a fungal disease. 2% of plants have the disease. The test is positive for 95% of diseased plants and, incorrectly, for 8% of healthy plants.",
  parts=[
   part("Calculate", "Find the probability that a randomly chosen plant has the disease and tests positive.", 1, ["0.02 × 0.95 = 0.019"], "A", "0.019"),
   part("Calculate", "Show that the probability that a plant tests positive is 0.0974.", 2, ["0.98 × 0.08 = 0.0784 (1)", "0.019 + 0.0784 = 0.0974 (1)"], "A", "0.0974"),
   part("Calculate", "A plant tests positive. Find the probability that it has the disease, to 3 significant figures.", 2, ["0.019/0.0974 (1)", f"{pdp:.3f} (accept 0.195) (1)"], "A", f"{pdp:.3f}"),
   part("Explain", "Explain why most plants that test positive are healthy even though the test is quite accurate.", 2, ["Healthy plants are 98% of all plants, so the 8% false positives are many (1)", "0.0784 of plants are false positives compared with 0.019 true positives (1)"], "C", "false positives outnumber true"),
   part("Estimate", "A grower tests 5000 plants. Estimate how many test positive and how many of those are diseased.", 2, [f"5000 × 0.0974 = {5000*pp:.0f} (1)", f"5000 × 0.019 = {5000*0.019:.0f} (1)"], "A", f"{5000*pp:.0f}; {5000*0.019:.0f}"),
  ])

# H2 three-set Venn
q(diff="HARD", sub="Venn diagrams",
  context="A survey of 100 tourists in Kyoto asked which they visited: temples (T), gardens (G) or museums (M). Results: n(T) = 39, n(G) = 40, n(M) = 29, n(T ∩ G) = 15, n(T ∩ M) = 10, n(G ∩ M) = 13, n(T ∩ G ∩ M) = 6.",
  parts=[
   part("Find", "Find the number of tourists in each of the three regions that are in exactly two of the sets (T and G only, T and M only, G and M only).", 3, ["T and G only = 15 − 6 = 9 (1)", "T and M only = 10 − 6 = 4 (1)", "G and M only = 13 − 6 = 7 (1)"], "A", "9, 4, 7"),
   part("Find", "Find the number in T only, G only and M only.", 3, ["T only = 39 − (9 + 4 + 6) = 20 (1)", "G only = 40 − (9 + 7 + 6) = 18 (1)", "M only = 29 − (4 + 7 + 6) = 12 (1)"], "A", "20, 18, 12"),
   part("Find", "Show that 24 tourists visited none of the three.", 1, ["100 − (20 + 18 + 12 + 9 + 4 + 7 + 6) = 100 − 76 = 24"], "A", "24"),
   part("Calculate", "Find the probability that a tourist chosen at random visited exactly two types of site.", 2, ["9 + 4 + 7 = 20 (1)", "20/100 = 0.2 (1)"], "A", "0.2"),
   part("Calculate", "A tourist did not visit gardens. Find the probability that this tourist visited temples.", 2, ["n(G′) = 60 (1)", "T and not G = 20 + 4 = 24 so 24/60 = 0.4 (1)"], "A", "0.4"),
  ])

# H3 histogram unequal
fq = [30, 54, 72, 24]; wid = [10, 10, 20, 40]; mid = [5, 15, 30, 60]
fd = [a/b for a, b in zip(fq, wid)]
mean = sum(a*b for a, b in zip(fq, mid))/180; med = 20+(90-84)/72*20
q(diff="HARD", sub="Histograms", calc=True,
  context="A language-learning app records how long, t minutes, 180 users spent on it on one day.\nTime | 0 < t ≤ 10 | 10 < t ≤ 20 | 20 < t ≤ 40 | 40 < t ≤ 80\nFrequency | 30 | 54 | 72 | 24",
  parts=[
   part("Calculate", "Calculate the frequency density of each class.", 2, ["3 and 5.4 (1)", "3.6 and 0.6 (1)"], "A", "3, 5.4, 3.6, 0.6"),
   part("Estimate", "Estimate the mean time using class midpoints.", 3, ["Midpoints 5, 15, 30, 60 (1)", f"Σfx = {sum(a*b for a,b in zip(fq,mid))} (1)", f"÷ 180 ≈ {mean:.1f} minutes (1)"], "A", f"{mean:.1f}"),
   part("Estimate", "Estimate the median time by interpolation.", 2, ["90th value is in 20 < t ≤ 40 (cumulative 84 before it) (1)", f"20 + (6/72) × 20 ≈ {med:.1f} minutes (1)"], "A", f"{med:.1f}"),
   part("Estimate", "Estimate the probability that a user spent more than 30 minutes.", 2, ["Half of 72 = 36 plus 24 = 60 (1)", "60/180 = 1/3 (1)"], "A", "1/3"),
   part("Explain", "The mean is larger than the median. Explain what this tells you about the distribution.", 2, ["The distribution is positively skewed (1)", "a few users with long times pull the mean upward (1)"], "C", "positive skew"),
  ])

# H4 SD transformations
q(diff="HARD", sub="Standard deviation",
  context="Apprentices at a watchmaker in Neuchâtel have weekly pay with mean 420 francs and standard deviation 36 francs. Management considers two options. Option P: raise everyone's pay by 5%. Option Q: give everyone a flat 20 francs more.",
  parts=[
   part("Calculate", "State the new mean and standard deviation under Option P.", 2, ["Mean 420 × 1.05 = 441 (1)", "SD 36 × 1.05 = 37.8 (1)"], "A", "441, 37.8"),
   part("Calculate", "State the new mean and standard deviation under Option Q.", 2, ["Mean 440 (1)", "SD 36 unchanged (1)"], "A", "440, 36"),
   part("Select", "Select the option that keeps pay more equal between apprentices.  A: Option P   B: Option Q   C: both equally.  Justify.", 2, ["Selects B (1)", "SD is 36 under Q but 37.8 under P, so pay is less spread under Q (1)"], "C", "B"),
   part("Calculate", "An apprentice earns 492 francs under the original pay. Show that this is 2 standard deviations above the mean.", 2, ["492 − 420 = 72 (1)", "72/36 = 2 (1)"], "A", "2"),
  ])

# H5 algebraic probability
q(diff="HARD", sub="Probability without replacement",
  context="A glassmaker on Murano has a box of x red beads and 5 blue beads. Two beads are taken at random without replacement. The probability that both are red is 3/11.",
  parts=[
   part("Show", "Show that 4x² − 19x − 30 = 0.", 3, ["P(both red) = x/(x + 5) × (x − 1)/(x + 4) (1)", "x(x − 1)/((x + 5)(x + 4)) = 3/11 so 11x² − 11x = 3x² + 27x + 60 (1)", "8x² − 38x − 60 = 0, divide by 2 to get 4x² − 19x − 30 = 0 (1)"], "A", "shown"),
   part("Solve", "Hence find the number of red beads. Reject any invalid solution.", 2, ["(4x + 5)(x − 6) = 0, so x = 6 or x = −1.25 (1)", "x must be a positive integer so x = 6 (1)"], "A", "6"),
   part("Calculate", "Find the probability that the two beads are different colours.", 2, ["2 × 6/11 × 5/10 (1)", "6/11 (1)"], "A", "6/11"),
  ])

# H6 regression coral
x = list(range(1, 9)); y = [6, 11, 15, 20, 26, 29, 35, 38]
m, c = np.polyfit(x, y, 1); m, c = round(m, 2), round(c, 2)
res5 = 26-(m*5+c)
m2, c2 = np.polyfit(x+[9], y+[60], 1)
q(diff="HARD", sub="Regression", calc=True,
  context="Marine biologists at Heron Island measure the diameter y (cm) of a coral colony at ages x = 1 to 8 years.\nx | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8\ny | 6 | 11 | 15 | 20 | 26 | 29 | 35 | 38",
  parts=[
   part("Calculate", "Use the regression function of a calculator to find the line y = mx + c, giving m and c to 2 decimal places.", 2, [f"m = {m} (1)", f"c = {c} (1)"], "A", f"y = {m}x + {c}"),
   part("Calculate", "Find the residual (actual minus predicted) for the colony aged 5 years.", 2, [f"Predicted = {m}×5 + {c} = {m*5+c:.2f} (1)", f"Residual = 26 − {m*5+c:.2f} = {res5:.2f} cm (1)"], "A", f"{res5:.2f}"),
   part("Interpret", "Explain what a positive residual means for this colony.", 1, ["The colony is larger than the model predicts"], "C", "larger than predicted"),
   part("Select", f"A colony aged 9 years with diameter 60 cm is added. The new gradient is {m2:.2f}.  Select the best interpretation.  A: the point is an outlier that raises the gradient from {m} to {m2:.2f}   B: the point lowers the gradient   C: the point has no effect.  Justify.", 2, ["Selects A (1)", f"The point lies far above the old line ({m*9+c:.1f} predicted), pulling the gradient up (1)"], "C", "A"),
  ])

# H7 reaction times
cum = [8, 32, 60, 76, 80]
q1 = 0.3+(20-8)/24*0.1; med = 0.4+(40-32)/28*0.1; q3 = 0.5
fence = q3+1.5*(q3-q1); at06 = 60+0.5*16
q(diff="HARD", sub="Cumulative frequency", calc=True,
  context="A flight-simulator centre in Toulouse records the reaction time t (seconds) of 80 trainee pilots.\nTime | 0.2 < t ≤ 0.3 | 0.3 < t ≤ 0.4 | 0.4 < t ≤ 0.5 | 0.5 < t ≤ 0.7 | 0.7 < t ≤ 1.0\nFrequency | 8 | 24 | 28 | 16 | 4",
  parts=[
   part("Estimate", "Estimate the lower quartile, median and upper quartile by interpolation.", 3, [f"Q1 (20th value) = 0.3 + (12/24) × 0.1 = {q1:.2f} (1)", f"Median (40th value) = 0.4 + (8/28) × 0.1 ≈ {med:.2f} (1)", "Q3 (60th value) = 0.5 (1)"], "A", f"{q1:.2f}, {med:.2f}, 0.5"),
   part("Calculate", "Calculate the interquartile range and the upper limit for outliers (Q3 + 1.5 × IQR).", 2, [f"IQR = 0.5 − {q1:.2f} = {q3-q1:.2f} (1)", f"Upper limit = 0.5 + 1.5 × {q3-q1:.2f} = {fence:.3f} (1)"], "A", f"{q3-q1:.2f}; {fence:.3f}"),
   part("Estimate", "Estimate the percentage of pilots with a reaction time above 0.6 seconds.", 2, [f"Cumulative frequency at 0.6 ≈ {at06:.0f} (1)", f"{80-at06:.0f}/80 = {(80-at06)/80*100:.0f}% (1)"], "A", "15%"),
   part("Explain", "The slowest pilot took 0.95 seconds. State whether this is an outlier and justify.", 2, [f"Upper limit ≈ {fence:.2f} (1)", "0.95 > limit so it is an outlier (1)"], "C", "yes"),
   part("Select", "The centre claims 'three quarters of pilots react within 0.5 seconds'.  Select the correct statement.  A: the claim is correct because Q3 = 0.5   B: the claim is false because the median is 0.43   C: the claim cannot be assessed.  Justify.", 2, ["Selects A (1)", "60 of 80 pilots, which is 75%, have t ≤ 0.5 (1)"], "C", "A"),
  ])

# H8 best of three
q(diff="HARD", sub="Combined events",
  context="In an esports league in Seoul, a match is won by the first player to win two sets (best of three). Player K wins each set independently with probability 0.6.",
  parts=[
   part("List", "List all the possible sequences of set results (W = K wins, L = K loses) in which the match ends.", 2, ["WW, WLW, LWW (1)", "LL, LWL, WLL (1)"], "A", "six sequences"),
   part("Calculate", "Find the probability that K wins the match 2–0.", 1, ["0.6 × 0.6 = 0.36"], "A", "0.36"),
   part("Calculate", "Show that the probability that K wins the match is 0.648.", 3, ["P(WLW) = 0.6 × 0.4 × 0.6 = 0.144 (1)", "P(LWW) = 0.144 (1)", "0.36 + 0.144 + 0.144 = 0.648 (1)"], "A", "0.648"),
   part("Calculate", "Find the probability that the match goes to a third set.", 2, ["2 × 0.6 × 0.4 (1)", "0.48 (1)"], "A", "0.48"),
   part("Calculate", "Given that the match goes to a third set, find the probability that K wins the match.", 2, ["0.288/0.48 (1)", "0.6 (1)"], "A", "0.6"),
  ])

# H9 conditional confusion
q(diff="HARD", sub="Two-way tables",
  context="A cable car in La Paz sold 400 tickets in a day.\nTicket | Resident | Tourist\nStandard | 120 | 60\nPremium | 20 | 80\nGroup | 40 | 80",
  parts=[
   part("Find", "Find the probability that a ticket chosen at random was bought by a tourist.", 1, ["220/400 = 0.55"], "A", "0.55"),
   part("Find", "Find the probability that a ticket is Premium, given that it was bought by a tourist.", 2, ["80/220 (1)", "4/11 (1)"], "A", "4/11"),
   part("Find", "Find the probability that a ticket was bought by a tourist, given that it is Premium.", 2, ["80/100 (1)", "0.8 (1)"], "A", "0.8"),
   part("Explain", "Explain why the answers to (b) and (c) are different.", 2, ["They use different totals: all tourists (220) in (b) and all Premium tickets (100) in (c) (1)", "P(A | B) is generally not equal to P(B | A) (1)"], "C", "different denominators"),
   part("Select", "Select the correct conclusion about ticket type and residency.  A: independent because both groups buy Premium tickets   B: not independent because P(Premium | tourist) ≠ P(Premium)   C: independent because there are more tourists.  Justify.", 2, ["Selects B (1)", "P(Premium) = 100/400 = 0.25 but P(Premium | tourist) = 4/11 ≈ 0.364 (1)"], "C", "B"),
  ])

# H10 stratified weighted mean
q(diff="HARD", sub="Sampling",
  context="A university in Dhaka has three campuses with 600, 300 and 100 students. A sample of 100 students is chosen using stratified sampling. The sample mean daily time online is 3.2 hours (campus 1), 4.1 hours (campus 2) and 5.0 hours (campus 3).",
  parts=[
   part("Calculate", "Find the number of students sampled from each campus.", 2, ["100/1000 of each campus (1)", "60, 30, 10 (1)"], "A", "60, 30, 10"),
   part("Calculate", "Estimate the mean daily time online for all 1000 students.", 3, ["(60 × 3.2 + 30 × 4.1 + 10 × 5.0)/100 (1)", "= (192 + 123 + 50)/100 (1)", "= 3.65 hours (1)"], "A", "3.65"),
   part("Explain", "A student finds (3.2 + 4.1 + 5.0)/3 = 4.1 hours. Explain why this is not a good estimate.", 2, ["It treats each campus as equally important (1)", "but campus 1 has most of the students, so weights must be used (1)"], "C", "needs weighting"),
   part("Select", "Select the sampling issue that most affects the survey.  A: the sample is too large   B: students may under- or over-report their own time online   C: the sample is stratified.  Justify.", 2, ["Selects B (1)", "Self-reported data may be inaccurate, which creates measurement bias (1)"], "C", "B"),
  ])

# H11 data from conditions
q(diff="HARD", sub="Averages and spread",
  context="A hiker on the Camino de Santiago records her steps, in thousands, on five days. All the values are whole numbers. The smallest value is 4, the range is 9, the median is 7, the mean is 8 and the mode is 7.",
  parts=[
   part("Find", "Write down the largest value.", 1, ["4 + 9 = 13"], "A", "13"),
   part("Show", "Let the second and fourth values (in order) be a and b. Show that a + b = 16.", 2, ["Total = 5 × 8 = 40 (1)", "40 − (4 + 7 + 13) = 16 (1)"], "A", "a + b = 16"),
   part("Find", "Find all five values.", 3, ["Mode 7 means 7 occurs twice, so a = 7 (since a ≤ median and b ≥ median) (1)", "b = 16 − 7 = 9 (1)", "4, 7, 7, 9, 13 (1)"], "A", "4, 7, 7, 9, 13"),
   part("Calculate", "On three more days the mean is 10. Find the mean of all eight days.", 2, ["(40 + 30)/8 (1)", "8.75 (1)"], "A", "8.75"),
  ])

# H12 with vs without replacement
w = Fr(25+9+4, 100); wo = Fr(20+6+2, 90)
q(diff="HARD", sub="Probability without replacement",
  context="At a Diwali stall in Jaipur a bag holds 5 red, 3 green and 2 gold lanterns. A child picks two lanterns at random.",
  parts=[
   part("Calculate", "Find the probability that both lanterns are the same colour if the first is returned before the second is picked.", 3, ["(5/10)² + (3/10)² + (2/10)² (1)", "0.25 + 0.09 + 0.04 (1)", "0.38 (1)"], "A", "0.38"),
   part("Calculate", "Find the probability that both are the same colour if the first is not returned.", 3, ["5/10 × 4/9 + 3/10 × 2/9 + 2/10 × 1/9 (1)", "(20 + 6 + 2)/90 (1)", f"{wo} ≈ {float(wo):.3f} (1)"], "A", f"{wo}"),
   part("Explain", "Explain why the probability in (b) is smaller than in (a).", 1, ["Removing a lantern lowers the chance of matching colours because fewer of that colour remain"], "C", "no replacement"),
   part("Calculate", "Without replacement, given that both lanterns are the same colour, find the probability that both are red.", 2, ["20/90 ÷ 28/90 (1)", "5/7 (1)"], "A", "5/7"),
  ])

# H13 Venn algebra
q(diff="HARD", sub="Venn diagrams",
  context="A literacy programme in Lagos has 50 tutors. Let Y be those who speak Yoruba and I those who speak Igbo. x tutors speak both. The number speaking Yoruba only is 2x, the number speaking Igbo only is x + 6, and 8 tutors speak neither.",
  parts=[
   part("Show", "Form and solve an equation to find x.", 2, ["2x + x + (x + 6) + 8 = 50, so 4x + 14 = 50 (1)", "x = 9 (1)"], "A", "x = 9"),
   part("Find", "Find the number of tutors who speak Igbo only and Yoruba only.", 2, ["Igbo only = 15 (1)", "Yoruba only = 18 (1)"], "A", "15, 18"),
   part("Calculate", "Find P(Y | I), the probability that a tutor speaks Yoruba given that they speak Igbo.", 2, ["n(I) = 9 + 15 = 24 (1)", "9/24 = 3/8 (1)"], "A", "3/8"),
   part("Calculate", "A tutor does not speak Yoruba. Find the probability that this tutor speaks Igbo.", 2, ["n(Y′) = 15 + 8 = 23 (1)", "15/23 (1)"], "A", "15/23"),
   part("Select", "Select the notation for 'speaks Igbo only'.  A: I ∩ Y′   B: I ∪ Y′   C: I′ ∩ Y.  Justify.", 2, ["Selects A (1)", "Igbo and not Yoruba (1)"], "C", "A"),
  ])

# H14 misleading chart
q(diff="HARD", sub="Misleading graphs",
  context="A Jakarta electronics newsletter shows a bar chart of quarterly sales (thousands of units): Alpha phone 500 and Beta phone 520. The vertical axis starts at 480 instead of 0.",
  parts=[
   part("Calculate", "Calculate the percentage by which Beta's sales exceed Alpha's.", 2, ["(520 − 500)/500 (1)", "4% (1)"], "A", "4%"),
   part("Calculate", "On the chart, the bars start from 480. Calculate how many times taller Beta's bar appears than Alpha's.", 2, ["Heights 20 and 40 (1)", "2 times (1)"], "A", "2 times"),
   part("Explain", "Explain why the chart is misleading.", 2, ["The truncated axis makes a 4% difference look like a 100% difference (1)", "Reader compares bar lengths, which then do not match the real proportions (1)"], "C", "truncated axis"),
   part("Suggest", "Suggest one change that would make the chart fair.", 1, ["Start the vertical axis at 0 (accept: label the axis break clearly)"], "C", "axis from 0"),
   part("Select", "Select the best summary.  A: Beta outsold Alpha by double   B: Beta outsold Alpha by 4%   C: Alpha outsold Beta.  Justify.", 2, ["Selects B (1)", "520 compared with 500 is 20 more units, which is 4% of 500 (1)"], "C", "B"),
  ])

# H15 dice logs
q(diff="HARD", sub="Probability rules", calc=True,
  context="In a Ludo league in Karachi, a player needs to roll a 6 to bring a token out. A fair six-sided die is rolled repeatedly and the rolls are independent.",
  parts=[
   part("Calculate", "Find the probability of at least one 6 in 4 rolls, to 3 significant figures.", 2, ["1 − (5/6)⁴ (1)", f"{1-(5/6)**4:.3f} (1)"], "A", f"{1-(5/6)**4:.3f}"),
   part("Show", "Show that the probability of at least one 6 in n rolls is greater than 0.95 when (5/6)ⁿ < 0.05.", 1, ["1 − (5/6)ⁿ > 0.95 rearranged gives (5/6)ⁿ < 0.05"], "A", "shown"),
   part("Find", "Find the smallest whole number n for which this is true.", 3, ["Trial or logs: n > ln 0.05/ln(5/6) ≈ 16.43 (1)", f"n = 16 gives {(5/6)**16:.4f} which is not below 0.05 (1)", f"n = 17 gives {(5/6)**17:.4f}, so n = 17 (1)"], "A", "17"),
   part("Explain", "Explain why the calculation depends on the rolls being independent.", 1, ["Probabilities are multiplied, which is only valid if one roll does not affect another"], "C", "multiplication rule"),
  ])
