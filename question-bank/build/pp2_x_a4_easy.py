import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write
from fractions import Fraction as Fr
import statistics as st
T = "Statistics and probability"
S = "Extended Mathematics"
def q(**k):
    return PP(S, "A-SET", topic=T, diff=k.pop("diff"), **k)

# E1 Venn
F, B, both, U = 22, 18, 7, 40
onlyF, onlyB = F-both, B-both
neither = U-(onlyF+both+onlyB)
q(diff="EASY", sub="Venn diagrams",
  context=f"A coastal rescue base on the Isle of Skye has {U} volunteers. {F} are trained in first aid (F), {B} are trained in boat handling (B) and {both} volunteers are trained in both.",
  parts=[
   part("Complete", "Complete the Venn diagram by stating how many volunteers are in each region: F only, B only, and neither F nor B.", 3,
        [f"F only = {onlyF} (1)", f"B only = {onlyB} (1)", f"Neither = {neither} (1)"], "A", f"F only {onlyF}, B only {onlyB}, neither {neither}"),
   part("Select", "Select the set notation for 'trained in first aid but not in boat handling'.  A: F ∩ B   B: F ∩ B′   C: F′ ∩ B   D: F ∪ B′.  Justify your choice.", 2,
        ["Selects B (1)", "F ∩ B′ means in F and in the complement of B, so first aid only (1)"], "C", "B: F ∩ B′"),
   part("Find", "A volunteer is chosen at random. Find the probability that the volunteer has neither qualification.", 1, [f"{neither}/{U} = {Fr(neither,U)} (1)"], "A", f"{neither}/{U}"),
   part("Calculate", "A boat-trained volunteer is chosen at random. Find the probability that this volunteer is also trained in first aid.", 2,
        [f"Denominator n(B) = {B} (1)", f"{both}/{B} (1)"], "A", f"{both}/{B}"),
  ])

# E2 two-way
ca, cc, fa, fc = 54, 21, 27, 18
tot = ca+cc+fa+fc
q(diff="EASY", sub="Two-way tables",
  context=f"A ferry crossing to Bruny Island, Tasmania, carried {tot} passengers. The table shows how they travelled.\nPassenger type | By car | On foot | Total\nAdult | {ca} | {fa} | ?\nChild | ? | {fc} | 39\nTotal | 75 | ? | {tot}",
  parts=[
   part("Complete", "Complete the three missing values in the table.", 3, [f"Adults total = {ca+fa} (1)", f"Children by car = {cc} (1)", f"Total on foot = {fa+fc} (1)"], "A", f"{ca+fa}, {cc}, {fa+fc}"),
   part("Find", "A passenger is chosen at random. Find the probability that the passenger is a child.", 2, [f"39/{tot} (1)", f"= {Fr(39,tot)} (1)"], "A", f"{Fr(39,tot)}"),
   part("Calculate", "An adult is chosen at random. Find the probability that this adult travelled on foot.", 2, [f"{fa}/{ca+fa} (1)", f"= {Fr(fa,ca+fa)} (1)"], "A", f"{Fr(fa,ca+fa)}"),
   part("Select", f"Select the statement that the table supports.  A: Most adults travelled on foot.  B: Equal numbers of adults and children travelled on foot.  C: More than half of the children travelled by car.  Justify your choice with a calculation.", 2,
        ["Selects C (1)", f"{cc}/39 = {cc/39:.3f} which is more than 0.5 (1)"], "C", "C"),
  ])

# E3 averages
d = [12, 7, 15, 9, 40, 9, 14, 11, 9]
s = sorted(d); mean = sum(d)/len(d)
assert st.median(d) == 11 and mean == 14 and max(d)-min(d) == 33
q(diff="EASY", sub="Averages and spread",
  context="A ski resort in Zermatt records the waiting time, in minutes, at one lift on nine days: 12, 7, 15, 9, 40, 9, 14, 11, 9.",
  parts=[
   part("State", "Write down the mode and the range.", 2, ["Mode = 9 (1)", "Range = 40 − 7 = 33 (1)"], "A", "mode 9, range 33"),
   part("Calculate", "Calculate the mean waiting time.", 2, ["Sum = 126 (1)", "126 ÷ 9 = 14 minutes (1)"], "A", "14 minutes"),
   part("Select", "Select the best average to describe a typical waiting time.  A: mean   B: median   C: mode.  Justify your choice.", 2,
        ["Selects B, median = 11 minutes (1)", "The 40-minute day is an extreme value that pulls the mean up, the median is not affected (1)"], "C", "B median 11"),
   part("Calculate", "On the tenth day the waiting time is x minutes and the mean of all ten days becomes 13 minutes. Find x.", 2,
        ["Total of ten days = 130 (1)", "x = 130 − 126 = 4 (1)"], "A", "x = 4"),
  ])

# E4 tree
q(diff="EASY", sub="Tree diagrams",
  context="A cardamom nursery in Kerala plants seeds in pairs. Each seed independently has a probability of 0.8 of germinating. A tree diagram has two stages (first seed, second seed), each branch labelled G (germinates) or N (does not).",
  parts=[
   part("Complete", "State the probabilities on all the branches of the tree diagram.", 2, ["First stage: G 0.8, N 0.2 (1)", "Second stage for each branch: G 0.8, N 0.2 (1)"], "A", "0.8 and 0.2 on every pair of branches"),
   part("Calculate", "Find the probability that both seeds germinate.", 2, ["0.8 × 0.8 (1)", "0.64 (1)"], "A", "0.64"),
   part("Calculate", "Find the probability that exactly one seed germinates.", 2, ["0.8 × 0.2 + 0.2 × 0.8 (1)", "0.32 (1)"], "A", "0.32"),
   part("Select", "Select the calculation for 'at least one seed germinates'.  A: 0.8 + 0.8   B: 1 − 0.2 × 0.2   C: 0.8 × 0.2   D: 1 − 0.8 × 0.8.  Justify your choice.", 2,
        ["Selects B (1)", "At least one = 1 − P(neither) = 1 − 0.04 = 0.96 (1)"], "C", "B, 0.96"),
  ])

# E5 scatter
import numpy as np
x = [18, 21, 24, 27, 29, 31, 33, 35]; y = [42, 55, 61, 80, 84, 97, 104, 121]
m, c = np.polyfit(x, y, 1)
m, c = round(m, 1), round(c, 1)
p30 = m*30+c; p10 = m*10+c
q(diff="EASY", sub="Scatter graphs", calc=True,
  context="A beach kiosk in Fremantle records the midday temperature (T, °C) and the number of ice creams sold (N) on eight days.\nT | 18 | 21 | 24 | 27 | 29 | 31 | 33 | 35\nN | 42 | 55 | 61 | 80 | 84 | 97 | 104 | 121\nThe line of best fit for N against T is N = "+f"{m}T − {abs(c)}" + ".",
  parts=[
   part("Describe", "Describe the correlation between T and N.", 1, ["Strong positive correlation: as temperature rises, sales rise"], "A", "strong positive"),
   part("Interpret", f"State what the gradient {m} means in this context.", 1, [f"About {m} more ice creams are sold for each 1 °C increase in temperature"], "A", f"{m} extra ice creams per °C"),
   part("Estimate", "Use the line to estimate the sales on a day when T = 30.", 2, [f"N = {m} × 30 − {abs(c)} (1)", f"≈ {p30:.0f} (accept {p30:.1f}) (1)"], "A", f"{p30:.0f}"),
   part("Explain", "A student uses the line to predict sales at T = 10. Explain why this prediction is not reliable.", 2,
        ["10 °C is outside the range of the data (18 to 35) so this is extrapolation (1)", f"The line gives {p10:.0f}, which may not follow the trend, and the relationship may not stay linear (1)"], "C", "extrapolation"),
  ])

# E6 sampling
sizes = [9000, 6000, 5400, 3600]; N = sum(sizes); n = 400
alloc = [round(n*s_/N) for s_ in sizes]; assert sum(alloc) == n and N == 24000
q(diff="EASY", sub="Sampling",
  context=f"The city council of Ghent wants to know whether its {N:,} residents support a new protected cycle lane. It will survey {n} residents. The residents live in four districts with populations {sizes[0]:,}, {sizes[1]:,}, {sizes[2]:,} and {sizes[3]:,}.",
  parts=[
   part("Select", "Select the best way to choose the sample.  A: ask the first 400 people leaving a cycle shop   B: choose 400 residents at random from the population register   C: ask for volunteers on the council website.  Justify your choice.", 2,
        ["Selects B (1)", "Every resident has an equal chance of selection so the sample is unbiased and representative (1)"], "C", "B"),
   part("Explain", "Explain one way in which option A would give a biased result.", 2,
        ["People outside a cycle shop are more likely to be cyclists (1)", "who are more likely to support cycle lanes, so the sample does not represent all residents (1)"], "C", "cyclists over-represented"),
   part("Calculate", "The council uses a stratified sample by district. Calculate how many residents are sampled from each district.", 3,
        [f"{n}/{N} × district population (1)", f"{alloc[0]} and {alloc[1]} (1)", f"{alloc[2]} and {alloc[3]} (1)"], "A", ", ".join(map(str, alloc))),
   part("Estimate", f"In the final sample, 88 of the {n} residents support the lane. Estimate how many of the {N:,} residents support it.", 2,
        [f"88/{n} = 0.22 (1)", f"0.22 × {N} = {int(0.22*N):,} (1)"], "A", f"{int(0.22*N):,}"),
  ])

# E7 frequency mean
g = [22, 24, 26, 28, 30]; f = [3, 5, 6, 4, 2]
mean = sum(a*b for a, b in zip(g, f))/sum(f)
q(diff="EASY", sub="Frequency tables",
  context="A handball team in Gdansk played 20 matches. The table shows the number of goals it scored.\nGoals | 22 | 24 | 26 | 28 | 30\nFrequency | 3 | 5 | ? | 4 | 2",
  parts=[
   part("Find", "Find the missing frequency.", 1, ["20 − (3 + 5 + 4 + 2) = 6"], "A", "6"),
   part("Calculate", "Calculate the mean number of goals per match.", 3, ["Sum of goals × frequency = 66 + 120 + 156 + 112 + 60 (1)", "= 514 (1)", f"514 ÷ 20 = {mean} (1)"], "A", f"{mean}"),
   part("Find", "Find the median number of goals.", 2, ["Median is between the 10th and 11th values (1)", "Cumulative frequencies 3, 8, 14 so both are 26; median = 26 (1)"], "A", "26"),
   part("Find", "Find the probability that a match chosen at random has at least 28 goals.", 1, ["6/20 = 0.3"], "A", "0.3"),
  ])

# E8 relative frequency
fr = {1: 28, 2: 31, 3: 30, 4: 27, 5: 32, 6: 52}; assert sum(fr.values()) == 200
q(diff="EASY", sub="Relative frequency",
  context="A board-game designer in Kraków rolls a new six-sided die 200 times.\nFace | 1 | 2 | 3 | 4 | 5 | 6\nFrequency | 28 | 31 | 30 | 27 | 32 | 52",
  parts=[
   part("Calculate", "Calculate the relative frequency of rolling a 6.", 1, ["52/200 = 0.26"], "A", "0.26"),
   part("Calculate", "The die is rolled 500 more times. Estimate the number of 6s, using the relative frequency from the first 200 rolls.", 2, ["0.26 × 500 (1)", "130 (1)"], "A", "130"),
   part("Select", "Select the best conclusion.  A: the die is definitely biased   B: the die may favour 6, and more rolls are needed to be more confident   C: the die is fair because every face appeared.  Justify your choice.", 2,
        ["Selects B (1)", "0.26 is well above 1/6 ≈ 0.167 but 200 rolls is a limited sample, so the evidence is suggestive, not proof (1)"], "C", "B"),
   part("Find", "For a fair die find the expected number of 6s in 200 rolls, to the nearest whole number.", 1, ["200 × 1/6 ≈ 33"], "A", "33"),
  ])

# E9 box plot
d = [2, 3, 3, 4, 5, 6, 7, 8, 9, 12, 25]
q(diff="EASY", sub="Box plots",
  context="A bus route in Tbilisi has these delays, in minutes, on eleven mornings: 2, 3, 3, 4, 5, 6, 7, 8, 9, 12, 25. An outlier is a value more than 1.5 × IQR above the upper quartile or below the lower quartile.",
  parts=[
   part("State", "Write down the median, lower quartile (Q1) and upper quartile (Q3).", 3, ["Median = 6 (1)", "Q1 = 3 (1)", "Q3 = 9 (1)"], "A", "6, 3, 9"),
   part("Calculate", "Calculate the interquartile range.", 1, ["9 − 3 = 6"], "A", "6"),
   part("Show", "Show that the delay of 25 minutes is an outlier.", 2, ["Upper limit = 9 + 1.5 × 6 = 18 (1)", "25 > 18 so it is an outlier (1)"], "C", "limit 18"),
   part("Select", "Select the true statement.  A: half of the delays are between 3 and 9 minutes   B: a quarter of the delays are less than 3   C: the range is 6.  Justify your choice.", 2,
        ["Selects A (1)", "Q1 to Q3 contains the middle 50% of the data (1)"], "C", "A"),
  ])

# E10 spinners
import itertools
pairs = list(itertools.product([1, 2, 3], [1, 2, 3, 4]))
ev = sum((a+b) % 2 == 0 for a, b in pairs); ge6 = sum(a+b >= 6 for a, b in pairs); pr = sum(a*b == 6 for a, b in pairs)
assert (ev, ge6, pr) == (6, 3, 2)
q(diff="EASY", sub="Combined events",
  context="At a fairground stall in Blackpool, a player spins spinner X (numbered 1, 2, 3) and spinner Y (numbered 1, 2, 3, 4). All numbers on each spinner are equally likely. The player's score is the sum of the two numbers.",
  parts=[
   part("Complete", "Write down how many outcomes there are in the sample space, and list the outcomes that give a score of 5.", 2, ["12 outcomes (1)", "(1,4), (2,3), (3,2) (1)"], "A", "12; three outcomes"),
   part("Find", "Find the probability that the score is even.", 2, ["6 outcomes (1)", "6/12 = 1/2 (1)"], "A", "1/2"),
   part("Find", "Find the probability that the score is at least 6.", 2, ["(2,4), (3,3), (3,4) (1)", "3/12 = 1/4 (1)"], "A", "1/4"),
   part("Select", "A prize needs the two numbers to multiply to 6.  Select the probability.  A: 1/12   B: 1/6   C: 1/4.  Justify.", 2, ["Selects B (1)", "(2,3) and (3,2) give 6 so 2/12 = 1/6 (1)"], "C", "B"),
  ])

# E11 histogram equal width
cls = ["140–149", "150–159", "160–169", "170–179", "180–189"]; mid = [144.5, 154.5, 164.5, 174.5, 184.5]; fq = [4, 9, 15, 8, 4]
meanh = sum(a*b for a, b in zip(mid, fq))/sum(fq)
q(diff="EASY", sub="Histograms", calc=True,
  context="A Brazilian youth volleyball coach in Curitiba measures the heights (cm) of 40 players. The histogram has equal class widths of 10 cm and bar heights (frequencies) of 4, 9, 15, 8 and 4 for the classes 140–149, 150–159, 160–169, 170–179 and 180–189.",
  parts=[
   part("State", "State the modal class and the number of players shorter than 160 cm.", 2, ["Modal class 160–169 (1)", "4 + 9 = 13 (1)"], "A", "160–169; 13"),
   part("Find", "In which class is the median height?", 1, ["20th and 21st values: 4 + 9 = 13, 13 + 15 = 28 so 160–169"], "A", "160–169"),
   part("Estimate", "Estimate the mean height using the class midpoints.", 3, ["Midpoints 144.5, 154.5, 164.5, 174.5, 184.5 (1)", f"Σfx = {sum(a*b for a,b in zip(mid,fq))} (1)", f"÷ 40 = {meanh:.1f} cm (1)"], "A", f"{meanh:.1f} cm"),
   part("Explain", "Explain why the answer to part (c) is only an estimate.", 1, ["Exact heights within each class are unknown, so midpoints are assumed"], "C", "midpoints assumed"),
  ])

# E12 cumulative table
tm = ["30 < t ≤ 40", "40 < t ≤ 50", "50 < t ≤ 60", "60 < t ≤ 70", "70 < t ≤ 80"]; fq = [6, 18, 28, 20, 8]
cf = list(np.cumsum(fq)); assert cf[-1] == 80
q(diff="EASY", sub="Cumulative frequency",
  context="The 80 runners in a fun run in Reykjavik had these finishing times t (minutes).\nTime | 30 < t ≤ 40 | 40 < t ≤ 50 | 50 < t ≤ 60 | 60 < t ≤ 70 | 70 < t ≤ 80\nFrequency | 6 | 18 | 28 | 20 | 8",
  parts=[
   part("Complete", "Complete the cumulative frequency for the upper class boundaries 40, 50, 60, 70 and 80.", 2, [f"{cf[0]}, {cf[1]}, {cf[2]} (1)", f"{cf[3]}, {cf[4]} (1)"], "A", ", ".join(map(str, cf))),
   part("State", "In which class does the median lie?", 1, ["40th/41st runners: cumulative 24 then 52, so 50 < t ≤ 60"], "A", "50 < t ≤ 60"),
   part("Calculate", "How many runners took more than 60 minutes? Write this as a percentage of all runners.", 2, ["20 + 8 = 28 (1)", "28/80 = 35% (1)"], "A", "28; 35%"),
   part("Select", "A graph of cumulative frequency against time is drawn. Select the correct set of points to plot.  A: (40, 6), (50, 18), (60, 28)   B: (40, 6), (50, 24), (60, 52)   C: (30, 6), (40, 24), (50, 52).  Justify your choice.", 2,
        ["Selects B (1)", "Cumulative frequencies are plotted against the upper class boundary (1)"], "C", "B"),
  ])

# E13 pie chart
nairobi = {"Walk": 45, "Matatu": 36, "School bus": 27, "Cycle": 12}; tot = sum(nairobi.values()); assert tot == 120
ang = {k: v*360//tot for k, v in nairobi.items()}
q(diff="EASY", sub="Pie charts",
  context="A survey of 120 students at a school in Nairobi asked how they travel to school. Results: walk 45, matatu 36, school bus 27, cycle 12. A pie chart is drawn.",
  parts=[
   part("Calculate", "Calculate the angle for walk and for school bus.", 2, ["45/120 × 360 = 135° (1)", "27/120 × 360 = 81° (1)"], "A", "135°, 81°"),
   part("Calculate", "Show that the angle for cycle is 36° and find the angle for matatu.", 2, ["12/120 × 360 = 36° (1)", "36/120 × 360 = 108° (1)"], "A", "108°"),
   part("Find", "A student is chosen at random. Find the probability that the student does not walk.", 1, ["75/120 = 5/8"], "A", "5/8"),
   part("Select", "Select the statement supported by the pie chart.  A: more students take a school bus than walk   B: motorised transport (matatu and school bus) is used by more than half of students   C: exactly one student in ten cycles.  Justify your choice.", 2,
        ["Selects B (1)", "Matatu + school bus = 63, and 63/120 > 1/2 (1)"], "C", "B"),
  ])

# E14 stem and leaf
ages = [14, 17, 19, 21, 22, 22, 25, 26, 28, 31, 33, 33, 33, 38, 45]
assert st.median(ages) == 26 and st.mode(ages) == 33
q(diff="EASY", sub="Stem-and-leaf diagrams",
  context="The ages of 15 players at a Baku chess club are shown in a stem-and-leaf diagram (key: 1 | 4 means 14 years).\n1 | 4 7 9\n2 | 1 2 2 5 6 8\n3 | 1 3 3 3 8\n4 | 5",
  parts=[
   part("State", "Write down the mode and the range of the ages.", 2, ["Mode = 33 (1)", "Range = 45 − 14 = 31 (1)"], "A", "33; 31"),
   part("Find", "Find the median age.", 1, ["8th value = 26"], "A", "26"),
   part("Find", "Find the probability that a player chosen at random is under 25.", 2, ["Six players under 25 (14, 17, 19, 21, 22, 22) (1)", "6/15 = 2/5 (1)"], "A", "2/5"),
   part("Explain", "Give one advantage of a stem-and-leaf diagram compared with a grouped frequency table for this data.", 1, ["It keeps every original value, so mode, median and range can be found exactly"], "C", "keeps the raw data"),
  ])

# E15 mutually exclusive
q(diff="EASY", sub="Probability rules",
  context="At a camel-fair lucky dip in Pushkar, a ticket is drawn at random from a drum. The probability it is red is 0.3, blue is 0.45 and the rest are yellow or green. Yellow is twice as likely as green.",
  parts=[
   part("Find", "Find the probability that a ticket is red or blue.", 2, ["Events are mutually exclusive so add (1)", "0.3 + 0.45 = 0.75 (1)"], "A", "0.75"),
   part("Calculate", "Find the probability that a ticket is green.", 3, ["Yellow + green = 1 − 0.75 = 0.25 (1)", "3 × P(green) = 0.25 (1)", "P(green) = 1/12 ≈ 0.083 (1)"], "A", "1/12"),
   part("Estimate", "There are 240 tickets in the drum. Find the number of blue tickets.", 2, ["0.45 × 240 (1)", "108 (1)"], "A", "108"),
   part("Select", "Select the true statement.  A: P(red) + P(blue) + P(yellow) = 1   B: P(not red) = 0.7   C: P(red and blue) = 0.75.  Justify.", 2, ["Selects B (1)", "P(not red) = 1 − 0.3 = 0.7 (1)"], "C", "B"),
  ])
