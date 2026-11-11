from common import *
from fractions import Fraction as F
S = "Extended Mathematics"
T = "Statistics and probability"

data = [4, 7, 7, 9, 12, 15, 15, 15, 18, 24]
mean = sum(data) / len(data)
add(S, T, "Averages and spread", "EASY", 4,
    f"The number of goals scored by a school team in 10 matches was:\n{', '.join(map(str, data))}\n(a) Find the mean. [1]\n(b) Find the median. [1]\n(c) Write down the mode. [1]\n(d) Find the range. [1]",
    [f"(a) BP1 (1): {fmt(mean)}", "(b) BP1 (1): (12 + 15) ÷ 2 = 13.5", "(c) BP1 (1): 15", "(d) BP1 (1): 24 − 4 = 20"],
    f"(a) {fmt(mean)}  (b) 13.5  (c) 15  (d) 20", command=["Find", "Write down"], criterion="A")
add(S, T, "Averages and spread", "MEDIUM", 4,
    "The mean mass of 12 boxes is 8.5 kg. A 13th box of mass 10.2 kg is added.\n(a) Find the total mass of the original 12 boxes. [1]\n(b) Find the mean mass of all 13 boxes, to 2 decimal places. [3]",
    ["(a) BP1 (1): 12 × 8.5 = 102 kg", "(b) BP1 (1): 102 + 10.2 = 112.2", "BP2 (1): 112.2 ÷ 13", f"BP3 (1): {fmt(112.2/13, dp=2)} kg"],
    f"(a) 102 kg  (b) {fmt(112.2/13, dp=2)} kg", calc=True, command=["Find"], criterion="A")
add(S, T, "Averages and spread", "MEDIUM", 5,
    "The table shows the times (t minutes) taken by 40 students to complete a puzzle.\n\n| Time | 0 < t ≤ 10 | 10 < t ≤ 20 | 20 < t ≤ 30 | 30 < t ≤ 40 |\n|---|---|---|---|---|\n| Frequency | 6 | 14 | 12 | 8 |\n\n(a) Write down the modal class. [1]\n(b) Calculate an estimate of the mean time. [3]\n(c) Explain why your answer to (b) is an estimate. [1]",
    ["(a) BP1 (1): 10 < t ≤ 20", f"(b) BP1 (1): midpoints 5, 15, 25, 35", f"BP2 (1): (5×6 + 15×14 + 25×12 + 35×8) = {5*6+15*14+25*12+35*8}", f"BP3 (1): ÷ 40 = {fmt((5*6+15*14+25*12+35*8)/40)} minutes",
     "(c) BP1 (1): exact values are not known; midpoints are used for each class"],
    f"(a) 10 < t ≤ 20  (b) {fmt((5*6+15*14+25*12+35*8)/40)} min", command=["Write down", "Calculate", "Explain"], criterion="A")
add(S, T, "Cumulative frequency and box plots", "HARD", 6,
    "A cumulative frequency graph shows the heights of 80 plants. The lower quartile is read at the 20th value (22 cm), the median at the 40th value (30 cm) and the upper quartile at the 60th value (41 cm).\n(a) State the interquartile range. [2]\n(b) A plant is an outlier if it is more than 1.5 × IQR above the upper quartile. Find the height above which a plant is an outlier. [2]\n(c) The tallest plant is 58 cm. Determine whether it is an outlier. [2]",
    ["(a) BP1 (1): 41 − 22", "BP2 (1): 19 cm", "(b) BP1 (1): 41 + 1.5 × 19", "BP2 (1): 69.5 cm", "(c) BP1 (1): 58 < 69.5", "BP2 (1): so it is not an outlier"],
    "(a) 19 cm  (b) 69.5 cm  (c) not an outlier", command=["State", "Find", "Determine"], criterion="D")
add(S, T, "Scatter graphs and correlation", "MEDIUM", 4,
    "A scatter graph compares the hours of revision (x) with the test score (y) for 15 students. The line of best fit passes through (2, 35) and (8, 71).\n(a) Describe the correlation. [1]\n(b) Find the gradient of the line of best fit. [1]\n(c) Use the line to estimate the score for a student who revises for 5 hours. [2]",
    ["(a) BP1 (1): positive (strong) correlation", "(b) BP1 (1): (71 − 35)/(8 − 2) = 6", "(c) BP1 (1): y = 35 + 6(5 − 2)", "BP2 (1): 53"],
    "(a) positive  (b) 6  (c) 53", command=["Describe", "Find", "Estimate"], criterion="D")
add(S, T, "Probability", "EASY", 3,
    "A bag contains 5 red, 3 blue and 2 green counters. One counter is chosen at random.\nFind the probability that it is (a) blue, (b) not red, (c) yellow.",
    ["(a) BP1 (1): 3/10", "(b) BP1 (1): 5/10 = 1/2", "(c) BP1 (1): 0"], "(a) 3/10  (b) 1/2  (c) 0", command=["Find"], criterion="A")
p = F(5, 10) * F(4, 9)
add(S, T, "Probability", "MEDIUM", 5,
    "A bag contains 5 red, 3 blue and 2 green counters. Two counters are taken at random without replacement.\n(a) Find the probability that both are red. [2]\n(b) Find the probability that they are different colours. [3]",
    [f"(a) BP1 (1): 5/10 × 4/9", f"BP2 (1): {p} = 2/9", f"(b) BP1 (1): P(same) = 5/10×4/9 + 3/10×2/9 + 2/10×1/9 = {F(20+6+2,90)}", "BP2 (1): 1 − 28/90", f"BP3 (1): {1-F(28,90)} = 31/45"],
    f"(a) 2/9  (b) 31/45", command=["Find"], criterion="A")
add(S, T, "Venn diagrams and conditional probability", "HARD", 6,
    "In a class of 30 students, 18 play football (F), 12 play tennis (T) and 7 play both. \n(a) Draw or describe the Venn diagram, giving the number in each region. [2]\n(b) Find P(F ∪ T). [1]\n(c) Find P(F | T). [2]\n(d) Determine whether F and T are independent. [1]",
    ["(a) BP1 (1): F only 11, both 7, T only 5", "BP2 (1): neither 30 − 23 = 7", "(b) BP1 (1): 23/30", "(c) BP1 (1): 7/12", "BP2 (1): or P(F ∩ T)/P(T) = (7/30)/(12/30)",
     "(d) BP1 (1): P(F)×P(T) = 0.6×0.4 = 0.24 ≠ 7/30 = 0.233…, so not independent"],
    "(b) 23/30  (c) 7/12  (d) not independent", command=["Find", "Determine"], criterion="A")
add(S, T, "Probability", "HARD", 6,
    "The probability that a bus is late on any day is 0.15, independently each day.\n(a) Find the probability that it is late on exactly one of two days. [2]\n(b) Find the probability that it is late at least once in five days, to 3 significant figures. [2]\n(c) A commuter says: \"It is late 0.15 of the time so it will be late once in every 7 days.\" Comment on this claim. [2]",
    ["(a) BP1 (1): 2 × 0.15 × 0.85", "BP2 (1): 0.255", "(b) BP1 (1): 1 − 0.85⁵", f"BP2 (1): {fmt(1-0.85**5, sf=3)}", "(c) BP1 (1): 0.15 is a long-run probability, not a guarantee for each week", "BP2 (1): the number of late days in a week varies randomly (about 1.05 expected)"],
    f"(a) 0.255  (b) {fmt(1-0.85**5, sf=3)}", calc=True, command=["Find", "Comment"], criterion="D")
