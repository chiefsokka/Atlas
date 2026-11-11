import math
from fractions import Fraction as F
from common import *
S = "Standard Mathematics"
r = math.radians

# Number
add(S, "Number", "Factors, multiples and primes", "EASY", 4, "(a) Write 84 as a product of prime factors. (b) Find the highest common factor of 84 and 60. (c) Find the lowest common multiple of 12 and 18.",
    ["(a) BP1 (1): 2² × 3 × 7", "(b) BP1 (1): 12", "(c) BP1 (1): 36", "BP2 (1): method (factor tree/list) shown"], "(a) 2²×3×7  (b) 12  (c) 36", command=["Write", "Find"], criterion="A")
add(S, "Number", "Number sets", "EASY", 3, "From the list 5, −3, 0.25, √7, 22/7, √16, state (a) the integers (b) the irrational numbers (c) the natural numbers.",
    ["(a) BP1 (1): 5, −3, √16 (=4)", "(b) BP1 (1): √7", "(c) BP1 (1): 5, √16"], "(a) 5, −3, √16  (b) √7  (c) 5, √16", command=["State"], criterion="A")
add(S, "Number", "Fractions of amounts", "MEDIUM", 3, "Ali spends 2/5 of his money on a book and 1/3 of the remainder on lunch. He has $18 left. How much money did he start with?",
    ["BP1 (1): after book he has 3/5", "BP2 (1): after lunch 3/5 × 2/3 = 2/5 of total", "BP3 (1): 18 ÷ 2 × 5 = $45"], "$45", command=["Calculate"], criterion="D")
add(S, "Number", "Reverse percentages", "HARD", 4, "After a 20% discount a jacket costs $68. Find the original price.",
    ["BP1 (1): 68 = 80% of original", "BP2 (1): 68 ÷ 0.8", "BP3 (1): $85", "BP4 (1): not 68 × 1.2 (= 81.60)"], "$85", command=["Find"], criterion="D")
add(S, "Number", "Speed, distance, time", "MEDIUM", 4, "A train travels 180 km at 90 km/h and then 120 km at 60 km/h. Find (a) the total time (b) the average speed for the whole journey.",
    ["(a) BP1 (1): 180/90 = 2 h", "BP2 (1): 120/60 = 2 h; total 4 h", "(b) BP1 (1): 300 ÷ 4", "BP2 (1): 75 km/h"], "(a) 4 h  (b) 75 km/h", command=["Find"], criterion="D")
add(S, "Number", "Density", "MEDIUM", 3, "A metal block of volume 250 cm³ has a mass of 1.95 kg. Find its density in g/cm³.",
    ["BP1 (1): mass = 1950 g", "BP2 (1): 1950 ÷ 250", "BP3 (1): 7.8 g/cm³"], "7.8 g/cm³", command=["Find"], criterion="D")
add(S, "Number", "Scale and maps", "MEDIUM", 3, "A map has scale 1 : 50 000. Two towns are 6.4 cm apart on the map. Find the real distance in km.",
    ["BP1 (1): 6.4 × 50 000 = 320 000 cm", "BP2 (1): ÷ 100 000", "BP3 (1): 3.2 km"], "3.2 km", command=["Find"], criterion="D")
add(S, "Number", "Exponential growth", "HARD", 4, "A population of 500 bacteria doubles every 3 hours. Find the number after 12 hours and write the formula for the number after t hours.",
    ["BP1 (1): 12/3 = 4 doublings", "BP2 (1): 500 × 2⁴ = 8000", "BP3 (1): N = 500 × 2^(t/3)", "BP4 (1): formula and answer consistent"], "8000; N = 500 × 2^(t/3)", command=["Find", "Write"], criterion="D")

# Algebra
add(S, "Algebra", "Substitution", "EASY", 3, "Given a = 3, b = −2, evaluate (a) 2a + 5b (b) a² − b² (c) (a − b)/ab.",
    ["(a) BP1 (1): 6 − 10 = −4", "(b) BP1 (1): 9 − 4 = 5", "(c) BP1 (1): 5/(−6) = −5/6"], "(a) −4  (b) 5  (c) −5/6", command=["Evaluate"], criterion="A")
add(S, "Algebra", "Expanding", "MEDIUM", 3, "Expand and simplify (2x − 3)(x + 5) − x(x − 1).",
    ["BP1 (1): 2x² + 10x − 3x − 15", "BP2 (1): 2x² + 7x − 15 − x² + x", "BP3 (1): x² + 8x − 15"], "x² + 8x − 15", command=["Expand"], criterion="A")
add(S, "Algebra", "Factorising", "MEDIUM", 3, "Factorise fully (a) x² + 7x + 12 (b) 3x² − 12 (c) 2x² + 7x + 3.",
    ["(a) BP1 (1): (x + 3)(x + 4)", "(b) BP1 (1): 3(x − 2)(x + 2)", "(c) BP1 (1): (2x + 1)(x + 3)"], "see mark scheme", command=["Factorise"], criterion="A")
add(S, "Algebra", "Algebraic fractions", "HARD", 4, "Simplify (a) (x² − 9)/(x + 3) (b) 2/x + 3/(x + 1), writing as a single fraction.",
    ["(a) BP1 (1): (x − 3)(x + 3)/(x + 3) = x − 3", "(b) BP1 (1): common denominator x(x + 1)", "BP2 (1): (2(x + 1) + 3x)/(x(x + 1))", "BP3 (1): (5x + 2)/(x(x + 1))"], "(a) x − 3  (b) (5x+2)/(x(x+1))", command=["Simplify"], criterion="A")
add(S, "Algebra", "Linear inequalities", "HARD", 4, "Find all integer values of x that satisfy −3 ≤ 2x + 1 < 9.",
    ["BP1 (1): −4 ≤ 2x < 8", "BP2 (1): −2 ≤ x < 4", "BP3 (1): −2, −1, 0, 1, 2, 3", "BP4 (1): 4 not included"], "−2, −1, 0, 1, 2, 3", command=["Find"], criterion="A")
add(S, "Algebra", "Quadratic graphs", "MEDIUM", 4, "Complete the table for y = x² − 2x − 3 for x = −2, −1, 0, 1, 2, 3, 4 and use it to state the roots of x² − 2x − 3 = 0.",
    ["BP1 (1): y values 5, 0, −3, −4, −3, 0, 5", "BP2 (1): smooth parabola", "BP3 (1): roots where y = 0", "BP4 (1): x = −1 and x = 3"], "x = −1, x = 3", command=["Complete", "State"], criterion="A")
add(S, "Algebra", "Graphs: intersection", "HARD", 4, "On the same axes the lines y = x + 1 and y = 7 − 2x are drawn. Find the coordinates of their intersection algebraically.",
    ["BP1 (1): x + 1 = 7 − 2x", "BP2 (1): 3x = 6, x = 2", "BP3 (1): y = 3", "BP4 (1): (2, 3)"], "(2, 3)", command=["Find"], criterion="A")
add(S, "Algebra", "Direct proportion", "MEDIUM", 3, "y is directly proportional to x. When x = 6, y = 15. Find y when x = 10.",
    ["BP1 (1): y = kx, k = 2.5", "BP2 (1): y = 2.5x", "BP3 (1): 25"], "25", command=["Find"], criterion="A")
add(S, "Algebra", "Sequences", "MEDIUM", 3, "The first four terms of a sequence are 2, 5, 8, 11. A student says 100 is in the sequence. Is the student correct?",
    ["BP1 (1): nth term 3n − 1", "BP2 (1): 3n − 1 = 100 → n = 33.67", "BP3 (1): not an integer so 100 is not a term"], "No", command=["Determine"], criterion="C")

# Geometry
add(S, "Geometry and trigonometry", "Circles", "EASY", 3, "A circle has radius 7 cm. Find its circumference and area, in terms of π.",
    ["BP1 (1): 14π cm", "BP2 (1): 49π cm²", "BP3 (1): correct units"], "14π cm; 49π cm²", command=["Find"], criterion="A")
add(S, "Geometry and trigonometry", "Compound shapes", "MEDIUM", 4, "A shape is made from a rectangle 10 cm by 6 cm with a semicircle of diameter 6 cm on one of the 6 cm sides. Find the total area, to 3 s.f.",
    ["BP1 (1): rectangle 60", "BP2 (1): semicircle ½π×3² = 14.137", "BP3 (1): total 74.137", f"BP4 (1): {fmt(60+4.5*math.pi, sf=3)} cm²"], f"{fmt(60+4.5*math.pi, sf=3)} cm²", calc=True, command=["Find"], criterion="A")
add(S, "Geometry and trigonometry", "Prisms", "MEDIUM", 4, "A triangular prism has a right-angled triangle cross-section with sides 3 cm, 4 cm and 5 cm and length 10 cm. Find its volume and total surface area.",
    ["BP1 (1): triangle area 6", "BP2 (1): volume 60 cm³", "BP3 (1): rectangles 30 + 40 + 50 = 120", "BP4 (1): total 120 + 12 = 132 cm²"], "60 cm³; 132 cm²", command=["Find"], criterion="A")
add(S, "Geometry and trigonometry", "Angles in parallel lines", "EASY", 3, "Lines AB and CD are parallel and cut by a transversal. One angle is 68°. State the size of (a) the corresponding angle (b) the alternate angle (c) the co-interior angle.",
    ["(a) BP1 (1): 68°", "(b) BP1 (1): 68°", "(c) BP1 (1): 112°"], "68°, 68°, 112°", command=["State"], criterion="A")
add(S, "Geometry and trigonometry", "Bearings", "MEDIUM", 4, "A walker goes 8 km north then 6 km east. Find (a) the distance from the start (b) the bearing from the start, to the nearest degree.",
    ["(a) BP1 (1): √(64 + 36) = 10 km", "(b) BP1 (1): tan⁻¹(6/8)", f"BP2 (1): {fmt(math.degrees(math.atan(6/8)), dp=0)}°", "BP3 (1): bearing 037°"], "(a) 10 km  (b) 037°", calc=True, command=["Find"], criterion="A")
add(S, "Geometry and trigonometry", "Loci", "MEDIUM", 3, "A goat is tied by a 4 m rope to a corner post of a fenced rectangular field. Describe the region the goat can reach and calculate its area if the corner is a right angle.",
    ["BP1 (1): quarter circle of radius 4 m", "BP2 (1): ¼ × π × 4²", f"BP3 (1): {fmt(4*math.pi, dp=1)} m²"], f"{fmt(4*math.pi, dp=1)} m²", command=["Describe", "Calculate"], criterion="D")
add(S, "Geometry and trigonometry", "Trigonometric graphs", "HARD", 4, "State the maximum value, minimum value and period of y = 2cos x and solve 2cos x = 1 for 0° ≤ x ≤ 360°.",
    ["BP1 (1): max 2, min −2, period 360°", "BP2 (1): cos x = 0.5", "BP3 (1): x = 60°", "BP4 (1): x = 300°"], "60° and 300°", command=["State", "Solve"], criterion="A")
add(S, "Geometry and trigonometry", "Pythagoras in 3D", "HARD", 4, "A box measures 6 cm by 8 cm by 24 cm. Find the length of the longest rod that fits inside.",
    ["BP1 (1): √(6² + 8²) = 10", "BP2 (1): √(10² + 24²)", "BP3 (1): 26 cm", "BP4 (1): 3D diagonal recognised"], "26 cm", command=["Find"], criterion="A")

# Statistics
add(S, "Statistics and probability", "Cumulative frequency", "MEDIUM", 4, "Cumulative frequencies of heights of 40 plants: ≤10 cm: 4, ≤20 cm: 14, ≤30 cm: 30, ≤40 cm: 40. Estimate the median height and the number of plants taller than 25 cm.",
    ["BP1 (1): 20th value", "BP2 (1): 20 + (6/16)×10 ≈ 23.75 cm", "BP3 (1): at 25 cm ≈ 14 + 8 = 22", "BP4 (1): 40 − 22 = 18"], "median ≈ 23.8 cm; ≈ 18 plants", command=["Estimate"], criterion="A")
add(S, "Statistics and probability", "Relative frequency", "MEDIUM", 3, "A biased coin is tossed 200 times and lands heads 124 times. Estimate P(heads) and the number of heads expected in 500 tosses.",
    ["BP1 (1): 124/200 = 0.62", "BP2 (1): 500 × 0.62", "BP3 (1): 310"], "0.62; 310", command=["Estimate"], criterion="A")
add(S, "Statistics and probability", "Venn diagrams", "MEDIUM", 4, "In a group of 40 students, 22 study French (F), 18 study Spanish (S) and 6 study neither. Find (a) the number who study both (b) P(F only).",
    ["(a) BP1 (1): 34 study at least one", "BP2 (1): 22 + 18 − 34 = 6", "(b) BP1 (1): F only = 16", "BP2 (1): 16/40 = 2/5"], "(a) 6  (b) 2/5", command=["Find"], criterion="A")
add(S, "Statistics and probability", "Sampling and bias", "HARD", 4, "A company says '9 out of 10 customers prefer our drink' after asking 10 people outside its own shop. Evaluate the reliability of this claim.",
    ["BP1 (1): sample size too small", "BP2 (1): biased location (customers of the shop)", "BP3 (1): not random/representative", "BP4 (1): conclusion or improvement suggested"], "unreliable", command=["Evaluate"], criterion="D")
add(S, "Statistics and probability", "Tree diagrams", "HARD", 4, "A box has 4 red and 6 blue balls. Two balls are drawn without replacement. Find the probability that they are the same colour.",
    ["BP1 (1): 4/10 × 3/9 = 12/90", "BP2 (1): 6/10 × 5/9 = 30/90", "BP3 (1): sum 42/90", "BP4 (1): 7/15"], "7/15", command=["Find"], criterion="A")
add(S, "Statistics and probability", "Standard deviation concept", "HARD", 3, "Two classes have the same mean score 60. Class A has range 10 and Class B has range 45. Compare the performance of the classes.",
    ["BP1 (1): same average", "BP2 (1): A is more consistent", "BP3 (1): B more spread, so some very high/low scores"], "see mark scheme", command=["Compare"], criterion="D")
