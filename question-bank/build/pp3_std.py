import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write
S = "Standard Mathematics"

# 1 Number
PP(S, "A-SET", "Number", "EASY",
   "A marine biologist tags a humpback whale. The tag stores 1.2 × 10^5 location readings each day and the study lasts 45 days. Each reading uses 24 bytes of memory.",
   [part("Calculate", "Calculate the total number of readings stored in 45 days. Give your answer in standard form.", 2, ["1.2 × 10^5 × 45 (1)", "5.4 × 10^6 (1)"], "A", "5.4 × 10^6"),
    part("Calculate", "Find the total memory used, in bytes. Give your answer in standard form.", 2, ["5.4 × 10^6 × 24 (1)", "1.296 × 10^8 bytes (1)"], "A", "1.296 × 10^8 bytes"),
    part("Calculate", "The tag has 2.0 × 10^8 bytes of memory. Find the percentage of memory still free, to 1 decimal place.", 3, ["Free = 2.0 × 10^8 − 1.296 × 10^8 = 7.04 × 10^7 (1)", "7.04 × 10^7 ÷ 2.0 × 10^8 × 100 (1)", "35.2% (1)"], "A", "35.2%")],
   sub="Standard form and percentages", calc=True)

# 2 Algebra
x = 19; tot = 8 * x + 15 * (x + 3)
PP(S, "A-SET", "Algebra", "EASY",
   f"A school robotics club buys x sensors at $8 each and 3 more motors than sensors at $15 each. The total bill is ${tot}.",
   [part("Write down", "Write an equation in x for the total bill.", 2, ["Number of motors is x + 3 (1)", f"8x + 15(x + 3) = {tot} (1)"], "A", f"8x + 15(x + 3) = {tot}"),
    part("Solve", "Solve your equation to find the number of sensors bought.", 3, ["Expands to 8x + 15x + 45 (1)", f"23x = {tot-45} (1)", "x = 19 (1)"], "A", "19 sensors"),
    part("Calculate", "Find how much the club spent on motors.", 1, ["22 × 15 = $330 (1)"], "A", "$330")],
   sub="Forming and solving linear equations")

# 3 Geometry: Pythagoras and area of a ramp
PP(S, "A-SET", "Geometry and trigonometry", "MEDIUM",
   "A skate park ramp is a right-angled triangular prism. The triangular face has a horizontal base of 4.8 m and a vertical height of 1.4 m. The ramp is 3.5 m wide.",
   [part("Calculate", "Calculate the length of the sloping surface of the ramp, to 3 significant figures.", 3, ["Pythagoras: l² = 4.8² + 1.4² (1)", "l² = 25 (1)", "l = 5.00 m (1)"], "A", "5.00 m"),
    part("Calculate", "Calculate the angle the slope makes with the ground, to 1 decimal place.", 2, ["tan θ = 1.4 ÷ 4.8 (1)", "θ = 16.3° (1)"], "A", "16.3°"),
    part("Calculate", "Find the volume of the ramp.", 2, ["Area of triangle = ½ × 4.8 × 1.4 = 3.36 (1)", "3.36 × 3.5 = 11.76 m³ (1)"], "A", "11.76 m³"),
    part("Calculate", "The sloping surface is painted. Find the area painted, in m².", 2, ["5.0 × 3.5 (1)", "17.5 m² (1)"], "A", "17.5 m²")],
   sub="Pythagoras, trigonometry and prisms", calc=True)

# 4 Statistics: mean, median, range
data = [12, 15, 15, 18, 20, 22, 25, 25, 25, 31]
mean = sum(data) / len(data); assert mean == 20.8
PP(S, "A-SET", "Statistics and probability", "EASY",
   "A café records how many minutes ten customers wait for their order: 12, 15, 15, 18, 20, 22, 25, 25, 25, 31.",
   [part("Calculate", "Calculate the mean waiting time.", 2, ["Sum = 208 (1)", "208 ÷ 10 = 20.8 minutes (1)"], "A", "20.8 minutes"),
    part("Find", "Find the median and the mode.", 2, ["Median = (20 + 22) ÷ 2 = 21 (1)", "Mode = 25 (1)"], "A", "median 21, mode 25"),
    part("Find", "Find the range.", 1, ["31 − 12 = 19 (1)"], "A", "19"),
    part("Select", "The café promises that a typical customer waits less than 22 minutes. Select the average (mean, median or mode) that supports this claim, and justify your choice using your values.", 3, ["Selects the median (21) or mean (20.8) (1)", "Compares the value with 22 (1)", "Notes the mode 25 would not support the promise (1)"], "C", "median 21 or mean 20.8 (below 22)")],
   sub="Averages and range")

# 5 Functions: linear model
PP(S, "A-SET", "Functions and graphs", "MEDIUM",
   "A taxi company in Dhaka charges a fixed fee of $2.50 plus $0.65 for every kilometre. Another company charges $0.95 per kilometre with no fixed fee.",
   [part("Write down", "Write a formula for the cost C of a journey of d kilometres with the first company.", 1, ["C = 2.5 + 0.65d (1)"], "A", "C = 2.5 + 0.65d"),
    part("Calculate", "Find the cost of a 12 km journey with each company.", 2, ["2.5 + 0.65 × 12 = $10.30 (1)", "0.95 × 12 = $11.40 (1)"], "A", "$10.30 and $11.40"),
    part("Solve", "Find the distance at which both companies charge the same amount.", 3, ["2.5 + 0.65d = 0.95d (1)", "2.5 = 0.3d (1)", "d = 8.33 km (1)"], "A", "8.33 km"),
    part("Justify", "Aisha usually travels 15 km. Justify which company she should choose.", 2, ["First: 2.5 + 0.65 × 15 = 12.25; second: 14.25 (1)", "First company is cheaper by $2.00 (1)"], "C", "First company, $12.25 versus $14.25")],
   sub="Linear models and break-even", calc=True)

# 6 Probability
PP(S, "A-SET", "Statistics and probability", "MEDIUM",
   "At a school fair, a spinner has 10 equal sectors: 4 red, 3 blue, 2 green and 1 gold. A player spins it twice, and the spins are independent.",
   [part("Write down", "Write down the probability that one spin lands on gold.", 1, ["1/10 (1)"], "A", "1/10"),
    part("Calculate", "Calculate the probability that both spins are red.", 2, ["4/10 × 4/10 (1)", "16/100 = 4/25 (1)"], "A", "4/25"),
    part("Calculate", "Calculate the probability that the two spins land on different colours.", 3, ["P(same) = 0.16 + 0.09 + 0.04 + 0.01 (1)", "= 0.30 (1)", "P(different) = 0.70 (1)"], "A", "0.7"),
    part("Calculate", "A player wins $5 for each gold spin. Find the expected number of golds in 50 spins, and the expected winnings.", 2, ["50 × 0.1 = 5 golds (1)", "5 × $5 = $25 (1)"], "A", "5 golds; $25")],
   sub="Independent events")

# 7 Sequences
PP(S, "A-SET", "Sequences and series", "HARD",
   "A runner trains for a 10 km charity race. In week 1 she runs 2.0 km in total. Each week she runs 0.75 km more than the week before.",
   [part("Find", "Find her total distance in week 5.", 2, ["u_n = 2 + 0.75(n − 1) (1)", "u_5 = 5.0 km (1)"], "A", "5.0 km"),
    part("Write down", "Write an expression for her distance in week n.", 1, ["u_n = 1.25 + 0.75n (1)"], "A", "u_n = 1.25 + 0.75n"),
    part("Calculate", "Find the first week in which she runs at least 10 km.", 3, ["1.25 + 0.75n ≥ 10 (1)", "n ≥ 11.67 (1)", "Week 12 (1)"], "A", "Week 12"),
    part("Calculate", "Find the total distance she runs in weeks 1 to 12.", 3, ["u_12 = 10.25 (1)", "S = 12/2 (2 + 10.25) (1)", "73.5 km (1)"], "A", "73.5 km")],
   sub="Arithmetic sequences")

# 8 Geometry: circles
PP(S, "A-SET", "Geometry and trigonometry", "EASY",
   "A circular pond in a school garden has a diameter of 6.4 m. A path 1 m wide runs around the outside of the pond.",
   [part("Calculate", "Calculate the area of the pond, to 3 significant figures.", 2, ["r = 3.2, A = π × 3.2² (1)", "32.2 m² (1)"], "A", "32.2 m²"),
    part("Calculate", "Calculate the circumference of the pond, to 3 significant figures.", 2, ["π × 6.4 (1)", "20.1 m (1)"], "A", "20.1 m"),
    part("Calculate", "Calculate the area of the path, to 3 significant figures.", 3, ["Outer r = 4.2 (1)", "π × 4.2² − π × 3.2² (1)", "23.3 m² (1)"], "A", "23.3 m²")],
   sub="Circles", calc=True)

# 9 Algebra: inequalities and substitution
PP(S, "A-SET", "Algebra", "MEDIUM",
   "A food truck sells wraps for $6 each. Its daily running cost is $90 plus $2.50 for every wrap made. Let n be the number of wraps sold in a day.",
   [part("Write down", "Write an expression for the daily profit, in dollars.", 2, ["Income 6n (1)", "Profit = 6n − (90 + 2.5n) = 3.5n − 90 (1)"], "A", "3.5n − 90"),
    part("Solve", "Solve 3.5n − 90 > 0 and interpret your answer.", 3, ["n > 25.7 (1)", "At least 26 wraps (1)", "Needed to make a profit (1)"], "A", "n > 25.7, so at least 26 wraps"),
    part("Calculate", "Find the profit on a day when 80 wraps are sold.", 2, ["3.5 × 80 − 90 (1)", "$190 (1)"], "A", "$190")],
   sub="Expressions and inequalities")

# 10 Number ratio and proportion
PP(S, "A-SET", "Number", "MEDIUM",
   "A bakery makes a dough using flour, water and yeast in the ratio 20 : 13 : 1. One batch uses 3.4 kg of dough in total.",
   [part("Calculate", "Find the mass of flour in one batch, in kg.", 2, ["34 parts in total (1)", "20/34 × 3.4 = 2 kg (1)"], "A", "2 kg"),
    part("Calculate", "Find the mass of yeast in one batch, in grams.", 2, ["1/34 × 3400 (1)", "100 g (1)"], "A", "100 g"),
    part("Calculate", "The bakery has 25 kg of flour. Find the greatest number of whole batches it can make.", 2, ["25 ÷ 2 = 12.5 (1)", "12 batches (1)"], "A", "12 batches"),
    part("Calculate", "Flour costs $1.20 per kg. Find the flour cost of 12 batches.", 2, ["12 × 2 × 1.20 (1)", "$28.80 (1)"], "A", "$28.80")],
   sub="Ratio and proportion")
write("std-a-set-extra.json")
