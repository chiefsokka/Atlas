import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write
from fractions import Fraction as Fr
import statistics as st
import numpy as np
T = "Statistics and probability"; S = "Extended Mathematics"
def q(**k): return PP(S, "A-SET", topic=T, diff=k.pop("diff"), **k)

# M1 Venn independence
N, M, L, b = 80, 48, 35, 20
om, ol, ne = M-b, L-b, N-(M+L-b)
pm, pl = M/N, L/N
q(diff="MEDIUM", sub="Venn diagrams",
  context=f"At a farmers' market in Chiang Mai, {N} customers were asked what they bought. {M} bought mango (M), {L} bought lychee (L) and {b} bought both.",
  parts=[
   part("Complete", "Find the number of customers in each region: M only, L only and neither.", 3, [f"M only = {om} (1)", f"L only = {ol} (1)", f"Neither = {ne} (1)"], "A", f"{om}, {ol}, {ne}"),
   part("Find", "Find P(L | M), the probability that a customer bought lychee given that they bought mango.", 2, [f"{b}/{M} (1)", f"= {Fr(b,M)} (1)"], "A", f"{Fr(b,M)}"),
   part("Select", f"Events M and L are independent if P(M ∩ L) = P(M) × P(L). Select the correct conclusion.  A: independent, because both probabilities are positive   B: independent, because P(M) × P(L) = {b/N}   C: not independent, because P(M) × P(L) ≠ P(M ∩ L).  Justify with calculations.", 3,
        ["Selects C (1)", f"P(M) × P(L) = {pm} × {pl} = {pm*pl:.4f} (1)", f"P(M ∩ L) = {b/N} which is not equal (1)"], "C", "C"),
  ])

# M2 pies without replacement
p2 = Fr(4,10)*Fr(3,9); p1 = 2*Fr(4,10)*Fr(6,9); pa = 1-Fr(6,10)*Fr(5,9)
q(diff="MEDIUM", sub="Probability without replacement",
  context="A stall at the Strasbourg Christmas market has a tray of 10 identical-looking pies: 4 contain almond and 6 do not. Two pies are chosen at random, one after the other, without replacement.",
  parts=[
   part("Calculate", "Show that the probability that both pies contain almond is 2/15.", 2, ["4/10 × 3/9 (1)", "12/90 = 2/15 (1)"], "A", "2/15"),
   part("Calculate", "Find the probability that exactly one of the two pies contains almond.", 3, ["Almond then not: 4/10 × 6/9 (1)", "Not then almond: 6/10 × 4/9, so total 48/90 (1)", f"= {p1} (1)"], "A", f"{p1}"),
   part("Select", "Select the expression for 'at least one pie contains almond'.  A: 4/10 + 3/9   B: 1 − 6/10 × 5/9   C: 1 − 6/10 × 6/10.  Justify your choice.", 2, ["Selects B (1)", f"The second choice depends on the first (no replacement), so P(neither) = 6/10 × 5/9; answer {pa} (1)"], "C", f"B = {pa}"),
   part("Explain", "Explain why the probability of the second pie being almond depends on the first pie chosen.", 1, ["Removing a pie changes the number of pies and the number of almond pies in the tray"], "C", "no replacement"),
  ])

# M3 cumulative interpolation
cf = [10, 40, 78, 94, 100]
med = 6+(50-40)/38*2; q1 = 4+(25-10)/30*2; q3 = 6+(75-40)/38*2; at9 = 78+(9-8)/2*16
q(diff="MEDIUM", sub="Cumulative frequency", calc=True,
  context="A company in Shenzhen tests the battery life t (hours) of 100 electric-scooter batteries.\nBattery life | 2 < t ≤ 4 | 4 < t ≤ 6 | 6 < t ≤ 8 | 8 < t ≤ 10 | 10 < t ≤ 12\nFrequency | 10 | 30 | 38 | 16 | 6",
  parts=[
   part("Complete", "Write the cumulative frequencies for t ≤ 4, 6, 8, 10 and 12.", 2, ["10, 40 (1)", "78, 94, 100 (1)"], "A", "10, 40, 78, 94, 100"),
   part("Estimate", "Estimate the median battery life using linear interpolation within the class containing the 50th value.", 2, ["Median in 6 < t ≤ 8 class: 6 + (10/38) × 2 (1)", f"≈ {med:.1f} hours (1)"], "A", f"{med:.1f} h"),
   part("Estimate", "Estimate the interquartile range.", 3, [f"Q1 = 4 + (15/30) × 2 = {q1:.1f} (1)", f"Q3 = 6 + (35/38) × 2 ≈ {q3:.2f} (1)", f"IQR ≈ {q3-q1:.1f} hours (accept 2.8 to 2.9) (1)"], "A", f"{q3-q1:.1f} h"),
   part("Estimate", "A batch is acceptable if at most 15% of batteries last more than 9 hours. Is this batch acceptable? Justify.", 2, [f"Cumulative frequency at 9 hours ≈ {at9:.0f}, so about {100-at9:.0f}% last more than 9 hours (1)", "14% ≤ 15% so the batch is acceptable (1)"], "C", "Yes, about 14%"),
  ])

# M4 histogram unequal widths
q(diff="MEDIUM", sub="Histograms",
  context="A planetarium in Brasília records the ages of visitors on one day and draws a histogram with frequency density on the vertical axis.\nAge a (years) | 0 < a ≤ 10 | 10 < a ≤ 20 | 20 < a ≤ 40 | 40 < a ≤ 70\nFrequency | 20 | 40 | 56 | ?\nThe bar for 40 < a ≤ 70 has height (frequency density) 0.8.",
  parts=[
   part("Calculate", "Calculate the frequency density for each of the first three classes.", 3, ["20/10 = 2 (1)", "40/10 = 4 (1)", "56/20 = 2.8 (1)"], "A", "2, 4, 2.8"),
   part("Calculate", "Find the frequency of the class 40 < a ≤ 70.", 2, ["Frequency = density × class width = 0.8 × 30 (1)", "24 (1)"], "A", "24"),
   part("Estimate", "Estimate how many visitors were aged 15 or under.", 2, ["20 + 5 × 4 (1)", "40 (1)"], "A", "40"),
   part("Select", "Select the reason the vertical axis is frequency density.  A: bars must be the same colour   B: classes have different widths, so area (not height) represents frequency   C: the total frequency is unknown.  Justify.", 2, ["Selects B (1)", "Height alone would exaggerate wide classes, so frequency = density × width (1)"], "C", "B"),
  ])

# M5 grouped mean
mids = [5, 15, 25, 35, 50]; f = [8, 22, 25, 10, 5]
mean = sum(a*b for a, b in zip(mids, f))/sum(f)
q(diff="MEDIUM", sub="Grouped data", calc=True,
  context="A drone-delivery start-up in Kigali records the delivery times t (minutes) for 70 parcels.\nTime | 0 < t ≤ 10 | 10 < t ≤ 20 | 20 < t ≤ 30 | 30 < t ≤ 40 | 40 < t ≤ 60\nFrequency | 8 | 22 | 25 | 10 | 5",
  parts=[
   part("Estimate", "Estimate the mean delivery time.", 3, ["Midpoints 5, 15, 25, 35, 50 (1)", f"Σfx = {sum(a*b for a,b in zip(mids,f))} (1)", f"÷ 70 ≈ {mean:.1f} minutes (1)"], "A", f"{mean:.1f}"),
   part("Find", "A parcel is chosen at random. Find the probability that it took 20 minutes or less.", 2, ["30/70 (1)", "3/7 (1)"], "A", "3/7"),
   part("Explain", "The company claims 'at least 90% of parcels arrive within 40 minutes'. Decide whether the data support the claim and justify.", 2, ["65/70 = 92.9% (1)", "92.9% ≥ 90% so the claim is supported (1)"], "C", "supported, 92.9%"),
   part("Explain", "Explain why the class 40 < t ≤ 60 is less suitable than the other classes for finding the modal class by frequency alone.", 2, ["It is twice as wide as the other classes (1)", "so frequency density (5/20 = 0.25) should be compared instead of frequency (1)"], "C", "unequal width"),
  ])

# M6 regression heart rate
x = [2, 4, 5, 7, 8, 10, 12, 14]; y = [78, 76, 74, 71, 70, 66, 64, 60]
m, c = np.polyfit(x, y, 1); m, c = round(m, 2), round(c, 1)
p9 = m*9+c; p30 = m*30+c
q(diff="MEDIUM", sub="Regression", calc=True,
  context=f"A health study in Dunedin compares the daily steps x (thousands) and resting heart rate y (beats per minute) of eight adults.\nx | 2 | 4 | 5 | 7 | 8 | 10 | 12 | 14\ny | 78 | 76 | 74 | 71 | 70 | 66 | 64 | 60\nThe line of best fit is y = {c} − {abs(m)}x.",
  parts=[
   part("Interpret", f"Interpret the gradient {m} in context.", 1, [f"Each extra 1000 steps is associated with a fall of about {abs(m)} beats per minute"], "A", f"−{abs(m)} bpm per 1000 steps"),
   part("Interpret", f"Interpret the y-intercept {c} and comment on whether it is meaningful.", 2, [f"Predicted resting rate for a person with 0 steps is {c} bpm (1)", "x = 0 is outside the data range (2 to 14), so it is an extrapolation and only roughly meaningful (1)"], "C", f"{c} bpm"),
   part("Estimate", "Predict the resting heart rate for someone taking 9000 steps (x = 9).", 2, [f"y = {c} − {abs(m)} × 9 (1)", f"≈ {p9:.0f} bpm (1)"], "A", f"{p9:.0f} bpm"),
   part("Explain", "The line predicts a negative or impossibly low rate for large x. Show the prediction for x = 30 and explain what it shows about the model.", 2, [f"y = {c} − {abs(m)} × 30 = {p30:.0f} bpm (1)", "Too low to be realistic, so the linear model only applies within or near the data range (1)"], "C", f"{p30:.0f}, unrealistic"),
   part("Select", "A newspaper writes 'walking more lowers your heart rate'. Select the best comment.  A: correct, correlation proves cause   B: the data show association only; other factors, such as fitness, may explain it   C: incorrect because the correlation is positive.  Justify.", 2, ["Selects B (1)", "Correlation does not prove causation; a third variable could affect both (1)"], "C", "B"),
  ])

# M7 tree Bergen
pl = 0.3*0.4+0.7*0.1
q(diff="MEDIUM", sub="Tree diagrams",
  context="A commuter ferry in Bergen runs in rain or dry weather. The probability of rain on a given day is 0.3. If it rains, the ferry is late with probability 0.4. If it is dry, the ferry is late with probability 0.1.",
  parts=[
   part("Complete", "Complete a tree diagram by stating the probabilities on the second-stage branches.", 2, ["Rain branch: late 0.4, not late 0.6 (1)", "Dry branch: late 0.1, not late 0.9 (1)"], "A", "0.4/0.6 and 0.1/0.9"),
   part("Calculate", "Find the probability that it rains and the ferry is late.", 1, ["0.3 × 0.4 = 0.12"], "A", "0.12"),
   part("Calculate", "Find the probability that the ferry is late.", 2, ["0.12 + 0.7 × 0.1 (1)", f"{pl:.2f} (1)"], "A", "0.19"),
   part("Calculate", "The ferry is late. Find the probability that it was raining.", 3, ["Conditional probability P(rain | late) (1)", "0.12/0.19 (1)", f"12/19 ≈ {12/19:.3f} (1)"], "C", f"12/19 = {12/19:.3f}"),
  ])

# M8 two-way factory
q(diff="MEDIUM", sub="Two-way tables",
  context="A factory in Shenzhen makes phone screens on three lines. Line A makes 500 screens with a 2% defect rate, line B makes 300 with a 3% defect rate and line C makes 200 with a 5% defect rate.",
  parts=[
   part("Complete", "Complete a two-way table showing defective and non-defective screens for each line.", 3, ["A: 10 defective, 490 good (1)", "B: 9 defective, 291 good (1)", "C: 10 defective, 190 good (1)"], "A", "10, 9, 10 defective"),
   part("Find", "A screen is chosen at random from the 1000 made. Find the probability it is defective.", 1, ["29/1000"], "A", "0.029"),
   part("Find", "A defective screen is chosen. Find the probability it came from line C.", 2, ["10/29 (1)", f"≈ {10/29:.3f} (1)"], "A", "10/29"),
   part("Select", "Select the true statement.  A: more than a third of defective screens come from line C   B: line A has the highest defect rate   C: line B has more defective screens than line A.  Justify your choice.", 2, ["Selects A (1)", "10/29 ≈ 0.345 > 1/3 (1)"], "C", "A"),
  ])

# M9 compare box plots
q(diff="MEDIUM", sub="Box plots",
  context="Journey times (minutes) on two Lisbon tram lines are summarised.\nLine | Minimum | Q1 | Median | Q3 | Maximum\n28 | 8 | 14 | 17 | 21 | 30\n15 | 5 | 10 | 18 | 27 | 40",
  parts=[
   part("Calculate", "Find the interquartile range for each line.", 2, ["Line 28: 21 − 14 = 7 (1)", "Line 15: 27 − 10 = 17 (1)"], "A", "7 and 17"),
   part("State", "State which line has the higher median and by how much.", 1, ["Line 15 by 1 minute"], "A", "Line 15, 1 min"),
   part("Select", "Select the line a commuter who values a predictable journey should choose.  A: Line 28   B: Line 15.  Justify using the data.", 2, ["Selects A (1)", "Its IQR (7) and range (22) are much smaller than 17 and 35, so times vary less (1)"], "C", "A"),
   part("Explain", "On Line 15, 25% of journeys take longer than 27 minutes. Explain how the box plot shows this and what it suggests about the longest journeys.", 2, ["27 is Q3 so a quarter of journeys lie above it (1)", "The upper whisker is long (27 to 40), so some journeys are much slower (1)"], "C", "Q3 = 27"),
  ])

# M10 standard deviation
A = [7, 8, 9, 9, 10, 9]; B = [6, 10, 7, 10, 9, 10]
sa, sb = st.pstdev(A), st.pstdev(B)
assert sum(A) == sum(B) == 52
q(diff="MEDIUM", sub="Standard deviation", calc=True,
  context=f"Two archers at a club in Bhutan each shoot six arrows. Archer A scores 7, 8, 9, 9, 10, 9. Archer B scores 6, 10, 7, 10, 9, 10. Archer B's standard deviation is {sb:.2f}.",
  parts=[
   part("Calculate", "Show that both archers have the same mean score and find it to 2 decimal places.", 2, ["Both totals 52 (1)", "52 ÷ 6 = 8.67 (1)"], "A", "8.67"),
   part("Calculate", "Use a calculator to find the standard deviation of Archer A's scores to 2 decimal places.", 1, [f"{sa:.2f}"], "A", f"{sa:.2f}"),
   part("Explain", "Explain which archer is more consistent.", 2, [f"Archer A has the smaller standard deviation ({sa:.2f} < {sb:.2f}) (1)", "so A's scores are closer to the mean, more consistent (1)"], "C", "A"),
   part("Predict", "Each of Archer A's scores is increased by 1 because the target is moved closer. State the new mean and standard deviation.", 2, [f"Mean increases to {52/6+1:.2f} (1)", f"Standard deviation stays {sa:.2f} because the spread is unchanged (1)"], "A", "mean +1, SD unchanged"),
  ])

# M11 expected value
q(diff="MEDIUM", sub="Expected value",
  context="A fairground game in Copenhagen costs 5 coins to play. The wheel pays 20 coins with probability 0.1, 5 coins with probability 0.3 and nothing otherwise.",
  parts=[
   part("Find", "Find the probability that the wheel pays nothing.", 1, ["1 − 0.1 − 0.3 = 0.6"], "A", "0.6"),
   part("Calculate", "Calculate the expected prize, in coins, for one play.", 2, ["20 × 0.1 + 5 × 0.3 (1)", "3.5 coins (1)"], "A", "3.5"),
   part("Calculate", "The stall owner expects 400 plays in a day. Estimate the owner's profit in coins.", 2, ["Profit per play = 5 − 3.5 = 1.5 (1)", "400 × 1.5 = 600 coins (1)"], "A", "600 coins"),
   part("Calculate", "The top prize is changed so that the game is fair (expected prize equals cost). Find the new top prize.", 2, ["0.1x + 1.5 = 5 (1)", "x = 35 coins (1)"], "A", "35 coins"),
  ])

# M12 union
q(diff="MEDIUM", sub="Probability rules",
  context="In a survey in Seoul, a person is chosen at random. A is the event 'streams music' with P(A) = 0.55. B is the event 'streams video' with P(B) = 0.4. P(A ∩ B) = 0.25.",
  parts=[
   part("Calculate", "Find P(A ∪ B).", 2, ["0.55 + 0.4 − 0.25 (1)", "0.7 (1)"], "A", "0.7"),
   part("Select", "Select the notation for 'streams neither'.  A: A′ ∪ B′   B: (A ∪ B)′   C: A′ ∩ B.  Justify and find its probability.", 3, ["Selects B (1)", "Not in the union of A and B (1)", "1 − 0.7 = 0.3 (1)"], "C", "B, 0.3"),
   part("Calculate", "Find P(A | B).", 2, ["0.25/0.4 (1)", "0.625 (1)"], "A", "0.625"),
   part("Explain", "Explain why A and B are not mutually exclusive.", 1, ["P(A ∩ B) = 0.25 ≠ 0, so some people do both"], "C", "overlap"),
  ])

# M13 capture recapture
q(diff="MEDIUM", sub="Sampling",
  context="Biologists in a Norwegian fjord catch 80 salmon, tag them and release them. A week later they catch 60 salmon, of which 12 are tagged.",
  parts=[
   part("Estimate", "Estimate the number of salmon in the fjord using the capture-recapture method.", 3, ["Proportion tagged in second sample = 12/60 = 0.2 (1)", "80/N = 0.2 (1)", "N = 400 (1)"], "A", "400"),
   part("State", "State two assumptions made in this method.", 2, ["The population stays constant (no births, deaths or migration) (1)", "Tagged fish mix randomly and tags are not lost, and capture is random (1)"], "C", "constant population; random mixing"),
   part("Explain", "Some tags fall off before the second catch. Explain whether the estimate in (a) becomes too high or too low.", 2, ["Fewer tagged fish are found in the second sample (1)", "so the tagged proportion is too small and the estimate is too high (1)"], "C", "too high"),
  ])

# M14 percentiles
med = 5+(100-50)/70*5; p90 = 15+(180-170)/30*15; at12 = 120+2/5*50; at20 = 170+5/15*30
q(diff="MEDIUM", sub="Cumulative frequency", calc=True,
  context="A railway in Pune recorded the delay d (minutes) of 200 trains.\nDelay | 0 < d ≤ 5 | 5 < d ≤ 10 | 10 < d ≤ 15 | 15 < d ≤ 30\nFrequency | 50 | 70 | 50 | 30",
  parts=[
   part("Estimate", "Estimate the median delay by linear interpolation.", 2, ["100th value is in 5 < d ≤ 10: 5 + (50/70) × 5 (1)", f"≈ {med:.1f} minutes (1)"], "A", f"{med:.1f}"),
   part("Estimate", "Estimate the 90th percentile of the delays.", 2, ["180th value in 15 < d ≤ 30: 15 + (10/30) × 15 (1)", f"= {p90:.0f} minutes (1)"], "A", f"{p90:.0f}"),
   part("Estimate", "Estimate the percentage of trains delayed by more than 12 minutes.", 2, [f"Cumulative frequency at 12 = 120 + 0.4 × 50 = {at12:.0f} (1)", f"{200-at12:.0f}/200 = {(200-at12)/2:.0f}% (1)"], "A", "30%"),
   part("Explain", "The railway promises that 95% of trains are delayed by at most 20 minutes. Evaluate whether the data supports this.", 2, [f"Cumulative frequency at 20 ≈ {at20:.0f}, which is {at20/2:.0f}% (1)", "90% < 95% so the promise is not met (1)"], "C", "not met, about 90%"),
  ])

# M15 penalties
q(diff="MEDIUM", sub="Combined events",
  context="A youth academy in Accra practises penalty kicks. Each kicker scores with probability 0.7, independently. Three kickers each take one penalty.",
  parts=[
   part("Calculate", "Find the probability that all three score.", 2, ["0.7³ (1)", "0.343 (1)"], "A", "0.343"),
   part("Calculate", "Find the probability that exactly two score.", 3, ["Three arrangements (1)", "3 × 0.7 × 0.7 × 0.3 (1)", "0.441 (1)"], "A", "0.441"),
   part("Select", "Select the calculation for 'at least one scores'.  A: 1 − 0.3³   B: 3 × 0.7   C: 0.7³.  Justify and evaluate.", 2, ["Selects A (1)", "1 − 0.027 = 0.973 (1)"], "C", "A, 0.973"),
   part("Calculate", "A kicker's scoring probability rises to 0.8. Find the new probability that all three score.", 1, ["0.512"], "A", "0.512"),
  ])
