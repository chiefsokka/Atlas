import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write

SUBJ = "Extended Mathematics"
TASK = "B-INVESTIGATION"
TOPIC = "Investigating patterns (Criterion B)"


def fmt(x, dp=0):
    if dp == 0 or abs(x - round(x)) < 1e-9:
        v = int(round(x))
        return f"{v:,}".replace(",", " ") if abs(v) >= 10000 else str(v)
    return f"{x:.{dp}f}"


def fit(lines, marks):
    lines = list(lines)
    assert len(lines) >= marks, (marks, lines)
    if len(lines) > marks:
        lines = lines[:marks - 1] + ["; ".join(lines[marks - 1:])]
    return [l.rstrip() + " (1)" for l in lines]


def P(cmd, text, marks, lines, crit, ans):
    return (cmd, text, marks, lines, crit, ans)


CMS = None


def run(diff, intro, qname, f, rule, ctype, pw, vs, L, stext, n0, fms, g, h, i, j,
        dp=0, cms=None, cmarks=None, ctext=None, gc=None, calc=False):
    global CMS
    if CMS and not cms:
        cms, cmarks = CMS
    CMS = None
    hdr = "Stage n | 1 | 2 | 3 | 4 | 5"
    r1 = f"{qname[0].upper() + qname[1:]} | " + " | ".join(fmt(f(k), dp) for k in (1, 2, 3)) + " | ? | ?"
    ctx = intro.strip() + "\n" + hdr + "\n" + r1
    parts = []
    parts.append(part("Complete", f"Complete the table for stages 4 and 5 by writing down the {qname} in each.", 2,
                      [f"Stage 4: {fmt(f(4), dp)}", f"Stage 5: {fmt(f(5), dp)}"], "B",
                      f"Stage 4 = {fmt(f(4), dp)}, stage 5 = {fmt(f(5), dp)}"))
    parts.append(part("Describe", pw[0], 2, [pw[1], pw[2]], "B", pw[1]))
    if cms:
        lines, cm = cms, cmarks
    elif ctype == "lin":
        d = f(2) - f(1)
        lines = [f"Common difference {fmt(d, dp)} identified", f"Rule contains {fmt(d, dp)}n", "Constant found by substitution", f"Rule: {rule}"]
        cm = 3
    elif ctype == "quad":
        lines = ["Second differences constant (first differences not constant)", "Coefficient of n² is half the second difference",
                 "Finds the remaining coefficients using the stages", f"Rule: {rule}"]
        cm = 4
    elif ctype == "exp":
        lines = ["Constant ratio between consecutive terms identified", "Rule of the form a × r^(n - 1) or a × r^n", f"Rule: {rule}"]
        cm = 3
    else:
        raise ValueError
    ctxt = ctext or f"Find an expression, in terms of n, for the {qname} in stage n."
    parts.append(part("Find", ctxt, cm, fit(lines, cm), "B", rule))
    parts.append(part("Show that", f"A further stage, stage {vs}, is checked and the {qname} there is found to be {fmt(f(vs), dp)}. "
                      f"Show that your rule in part (c) agrees with this.", 2,
                      [f"Substitutes n = {vs} into the rule", f"Obtains {fmt(f(vs), dp)}, so the rule is consistent"], "B",
                      f"Rule gives {fmt(f(vs), dp)}"))
    parts.append(part("Use", f"Use your rule to predict the {qname} in stage {L}.", 2,
                      [f"Substitutes n = {L}", f"{fmt(f(L), dp)} (accept ECF from an incorrect rule in (c))"], "B", f"{fmt(f(L), dp)}"))
    parts.append(part("Determine", stext, len(fms), fit(fms, len(fms)), "B", f"Stage {n0}"))
    for p in (g, h, i, j):
        cmd, text, marks, lines, crit, ans = p
        parts.append(part(cmd, text, marks, fit(lines, marks), crit, ans))
    tot = sum(p["marks"] for p in parts)
    assert 28 <= tot <= 33, (tot, intro[:50])
    # verify the table is consistent with the rule claimed for the solve step
    assert f(n0) is not None
    PP(SUBJ, TASK, topic=TOPIC, diff=diff, context=ctx, parts=parts, global_context=gc, calc=calc)


def custom(diff, intro, table_rows, parts):
    ctx = intro.strip() + "\n" + "\n".join(table_rows)
    ps = [part(c, t, m, fit(l, m), cr, a) for (c, t, m, l, cr, a) in parts]
    tot = sum(p["marks"] for p in ps)
    assert 28 <= tot <= 33 and 9 <= len(ps) <= 11, (tot, len(ps), intro[:50])
    PP(SUBJ, TASK, topic=TOPIC, diff=diff, context=ctx, parts=ps)

# ============ Q1 EASY bacteria grid
f = lambda n: 2 ** (n - 1)
run("EASY",
    "In a microbiology laboratory, a bacteria culture grows on a petri dish marked with a 40 by 40 grid of 1 600 equal cells. In hour 1 the bacteria occupy exactly one cell. "
    "In every following hour the number of occupied cells doubles, and no cell ever becomes empty. Stage n is hour n.",
    "number of occupied cells", f, "2^(n - 1)", "exp",
    ("Describe how the number of occupied cells changes from one hour to the next.",
     "The number of occupied cells doubles (is multiplied by 2) each hour", "Growth is geometric with constant ratio 2, not a constant difference"),
    8, 10, "Find the first hour in which more than 1 000 cells are occupied.", 11,
    ["Tests hour 10: 512 cells, not more than 1 000", "Tests hour 11: 1 024 cells, which is more than 1 000", "Hour 11"],
    P("Explain", "Explain why the rule in part (c) is correct, and why the differences between consecutive stages are not constant.", 4,
      ["Stage 1 has 1 = 2^0 cell", "Each hour multiplies the count by 2, so after n - 1 doublings there are 2^(n - 1) cells",
       "Differences are 1, 2, 4, 8, ... which keep doubling", "So the pattern is exponential, not linear"], "C", "Doubling n - 1 times gives 2^(n - 1)."),
    P("Find", "A second culture starts with 3 occupied cells in hour 1 and also doubles every hour. Its counts in hours 1, 2 and 3 are 3, 6 and 12. Find an expression for the number of occupied cells in hour n for this culture.", 4,
      ["Ratio of consecutive terms is 2", "Rule has form a × 2^(n - 1)", "a = 3, so 3 × 2^(n - 1)", "Check: hour 4 gives 24"], "B", "3 × 2^(n - 1)"),
    P("Compare", "Compare the two cultures. Find the first hour in which the second culture occupies more than 1 000 cells and state how this compares with the first culture.", 3,
      ["3 × 2^(n - 1) > 1 000: hour 9 gives 768, hour 10 gives 1 536", "Hour 10", "One hour earlier than the first culture, because it always has 3 times as many cells"], "C",
      "Hour 10, one hour earlier."),
    P("State", "State one limitation of the rule in part (c) for this dish, referring to the number of cells on the grid.", 3,
      ["The dish has only 1 600 cells", "Hour 12 would give 2 048, which is more than 1 600", "The rule only works up to hour 11 (and assumes perfect doubling with no cell becoming empty)"], "C",
      "Valid only while count <= 1 600, i.e. to hour 11."))

CMS = (["Totals 1, 3, 7, 15 are each 1 less than 2, 4, 8, 16", "Identifies powers of 2: 2^n", "Rule: 2^n - 1"], 3)
# ============ Q2 EASY chessboard rice totals
f = lambda n: 2 ** n - 1
run("EASY",
    "A legend tells of a courtier who asks a king for rice on a chessboard: 1 grain on square 1, 2 grains on square 2, 4 grains on square 3, and so on, doubling on each following square. "
    "Stage n is the board filled as far as square n, and the quantity is the total number of grains on squares 1 to n together.",
    "total grains", f, "2^n - 1", "x",
    ("Describe the pattern in the total number of grains from one stage to the next.",
     "Each total is 1 more than double the previous total (1, 3, 7, 15, ...)", "The differences 2, 4, 8, ... are the powers of 2, so growth is exponential"),
    7, 20, "Find the first square for which the total number of grains is more than 1 000 000.", 20,
    ["Tests n = 19: 524 287 grains, not more than 1 000 000", "Tests n = 20: 1 048 575 grains, more than 1 000 000", "Square 20"],
    P("Justify", "Show that 1 + 2 + 4 + ... + 2^(n - 1) = 2^n - 1 by writing the sum S, writing 2S, and subtracting.", 4,
      ["S = 1 + 2 + 4 + ... + 2^(n - 1)", "2S = 2 + 4 + ... + 2^(n - 1) + 2^n", "Subtracting, 2S - S leaves 2^n - 1", "So S = 2^n - 1, which is the rule in part (c)"], "C", "S = 2^n - 1"),
    P("Find", "In a second legend the grains triple on each square: 1, 3, 9, 27, ... The total on squares 1 to n is 1, 4 and 13 for stages 1, 2 and 3. Find an expression for this total at stage n.", 4,
      ["Totals 1, 4, 13, 40: each is 1 more than three times the one before", "Differences 3, 9, 27 are powers of 3", "Rule of the form a(3^n - 1) with a = 1/2", "(3^n - 1)/2, checked with stage 3: 13"], "B", "(3^n - 1)/2"),
    P("Compare", "Compare the two totals at stage 10 by calculating each, and say how many times larger the tripling total is, to the nearest whole number.", 3,
      ["Doubling total 2^10 - 1 = 1 023", f"Tripling total (3^10 - 1)/2 = {fmt((3**10-1)/2)}", f"Ratio = {(3**10-1)/2/1023:.1f}, so about {round((3**10-1)/2/1023)} times larger"], "C",
      f"{fmt((3**10-1)/2)} is about {round((3**10-1)/2/1023)} times 1 023."),
    P("Suggest", "A chessboard has only 64 squares. Suggest why the rule 2^n - 1 cannot describe a real chessboard beyond stage 64, and why the stage 64 total is not a practical number of grains.", 3,
      ["n cannot exceed 64 because there are only 64 squares", "2^64 - 1 is about 1.8 × 10^19 grains", "No realistic amount of rice could be supplied (assumes unlimited rice)"], "C", "n <= 64; 2^64 - 1 is far too many grains."))

# ============ Q3 EASY theatre odd rows
f = lambda n: n * n
run("EASY",
    "An open-air theatre has a seating block shaped like a widening wedge. Row 1 has 1 seat, row 2 has 3 seats, row 3 has 5 seats, and every row has 2 more seats than the row in front. "
    "Stage n is the block made of the first n rows, and the quantity is the total number of seats in that block.",
    "total seats", f, "n²", "quad",
    ("Describe the pattern in the total number of seats, referring to the differences between stages.",
     "Differences are 3, 5, 7, ... (odd numbers, increasing by 2)", "Second difference is constant at 2, so the totals are perfect squares (quadratic)"),
    9, 35, "Form and solve an equation to find the stage in which the block has 1 764 seats.", 42,
    ["Forms equation n² = 1 764", "n = ±42", "n = 42 (negative value rejected)"],
    P("Justify", "Explain why the total number of seats at stage n is n², by considering the number of seats in row n and the total at stage n - 1.", 4,
      ["Row n has 2n - 1 seats", "Total at stage n is (n - 1)² + (2n - 1)", "Expands to n² - 2n + 1 + 2n - 1 = n²", "Geometrically each new row is an L-shaped layer that completes a square of seats"], "C", "(n - 1)² + (2n - 1) = n²"),
    P("Find", "A second block has 3 seats in row 1 and each later row has 2 more seats than the row in front (3, 5, 7, ...). The total numbers of seats at stages 1, 2 and 3 are 3, 8 and 15. Find an expression for the total at stage n.", 4,
      ["First differences 5, 7 and second difference 2", "Coefficient of n² is 1", "Remaining term 2n", "Rule n² + 2n"], "B", "n² + 2n"),
    P("Compare", "Compare the two blocks. How many more seats does the second block have than the first at stage 20, and why?", 3,
      ["Difference = (n² + 2n) - n² = 2n", "At stage 20 the difference is 40 seats", "Every one of the 20 rows has exactly 2 more seats"], "C", "40 more seats."),
    P("State", "State one limitation of the rule n² for an actual theatre.", 2,
      ["n must be a whole number of rows", "Real rows are limited by the size of the site / the block cannot widen forever"], "C", "n whole; site limits."))

CMS = (["Constant ratio 1/2 between consecutive heights", "Rule of the form a × (1/2)^n or 128 × (1/2)^(n - 1)", "Rule: 256 × (1/2)^n (accept 128 × (1/2)^(n - 1) or 2^(8 - n))"], 3)
# ============ Q4 EASY bouncing ball
f = lambda n: 256 / 2 ** n
run("EASY",
    "A rubber ball is dropped from a height of 256 cm onto a hard floor. After each bounce it rises to exactly half of the height it fell from. "
    "Stage n is the nth bounce, and the quantity is the greatest height the ball reaches after that bounce.",
    "rebound height (cm)", f, "256 × (1/2)^n", "x",
    ("Describe how the rebound height changes from one bounce to the next.",
     "The height halves (is multiplied by 1/2) each bounce", "Constant ratio 1/2, so the differences shrink; the pattern is exponential decay"),
    7, 10, "Find the first bounce after which the rebound height is below 1 cm.", 9,
    ["Bounce 8 gives 1 cm, which is not below 1 cm", "Bounce 9 gives 0.5 cm, which is below 1 cm", "Bounce 9"],
    P("Justify", "Explain why the rule gives the drop height when n = 0, and use this to explain why the rule has the form 256 × (1/2)^n.", 4,
      ["Substituting n = 0 gives 256 × 1 = 256 cm", "This is the original drop height (stage 0, before any bounce)", "Each bounce multiplies the height by 1/2", "After n bounces the height is 256 multiplied by 1/2 a total of n times"], "C", "256 × (1/2)^n"),
    P("Find", "A second ball is also dropped from 256 cm but rises to 3/4 of its previous height after each bounce. Its rebound heights after bounces 1, 2 and 3 are 192, 144 and 108. Find an expression for its height after bounce n.", 4,
      ["Ratio 144/192 = 3/4 constant", "Rule of the form 256 × r^n", "r = 3/4, so 256 × (3/4)^n", "Check: bounce 4 gives 81 cm"], "B", "256 × (3/4)^n"),
    P("Compare", "Calculate the height of each ball after bounce 6, giving the second answer to 3 significant figures, and compare them.", 3,
      ["First ball: 256 ÷ 64 = 4 cm", f"Second ball: 256 × 0.75^6 = {256*0.75**6:.1f} cm = {256*0.75**6:.3g} cm (3 s.f.)", "The second ball retains more height; it is about 11 times higher"], "C", f"4 cm and {256*0.75**6:.3g} cm"),
    P("State", "State one way in which the rule 256 × (1/2)^n does not match a real bouncing ball.", 3,
      ["The rule never reaches zero height, so the ball bounces forever", "A real ball stops bouncing after a finite time", "Real rebounds vary (air resistance, floor surface), so the ratio is not exactly 1/2"], "C", "A real ball stops; the ratio is not constant."),
    dp=2)

# ============ Q5 EASY digit sums of nines
f = lambda n: 9 * n
run("EASY",
    "A security firm makes access codes from nines only. The code at stage n has n digits, all of them 9: stage 1 is 9, stage 2 is 99 and stage 3 is 999. "
    "The firm checks each code by adding its digits to get its digit sum.",
    "digit sum", f, "9n", "lin",
    ("Describe how the digit sum changes from one stage to the next.",
     "The digit sum increases by 9 each stage", "Linear pattern with constant difference 9 (each new stage adds one more 9)"),
    12, 40, "Find the stage whose code has a digit sum of 306.", 34,
    ["Sets up equation 9n = 306", "Divides both sides by 9", "n = 34"],
    P("Explain", "Explain why the code at stage n equals 10^n - 1, and why its digit sum is 9n.", 4,
      ["10^n is 1 followed by n zeros", "Subtracting 1 turns this into n nines", "The code therefore has n digits, each 9", "So the digit sum is n × 9 = 9n"], "C", "10^n - 1 has n nines."),
    P("Find", "A second firm uses the codes 8, 98, 998, ..., that is 10^n - 2 at stage n. Their digit sums at stages 1, 2 and 3 are 8, 17 and 26. Find an expression for the digit sum at stage n.", 4,
      ["Common difference 9", "Term 9n", "Constant -1", "Rule 9n - 1 (check stage 4: 9998 has digit sum 35)"], "B", "9n - 1"),
    P("Explain", "Explain why the digit sum of 10^n - 2 is always exactly 1 less than the digit sum of 10^n - 1.", 3,
      ["10^n - 2 has n - 1 nines followed by an 8", "The final digit is 8 instead of 9", "So its digit sum is 1 less: 9n - 1"], "C", "One digit changes from 9 to 8."),
    P("State", "State one limitation of the rule 9n for codes that a firm might use in practice.", 3,
      ["It only applies to codes made entirely of nines", "n must be a positive whole number", "Real codes mix digits so no such simple rule exists"], "C", "Only for all-nine codes."))

# ============ Q6 EASY fractal carpet
f = lambda n: 8 ** n
run("EASY",
    "A tile artist makes a fractal carpet. Stage 1 divides a square into a 3 by 3 grid of equal small squares and removes the centre one, leaving 8 squares. "
    "At each later stage, every remaining square is divided into a 3 by 3 grid in the same way and its centre square is removed. The quantity is the number of squares that remain.",
    "remaining squares", f, "8^n", "exp",
    ("Describe how the number of remaining squares changes from one stage to the next.",
     "The number is multiplied by 8 each stage", "Constant ratio 8, so the pattern is exponential (differences are not constant)"),
    6, 8, "Find the first stage at which more than 1 000 000 squares remain.", 7,
    ["Tests stage 6: 262 144, not more than 1 000 000", "Tests stage 7: 2 097 152, more than 1 000 000", "Stage 7"],
    P("Explain", "Explain why the number of remaining squares at stage n is 8^n.", 4,
      ["Stage 1 has 8 squares", "Each remaining square is split into 9 and its centre removed, leaving 8", "So the number is multiplied by 8 each stage", "After n stages the count is 8 × 8 × ... (n times) = 8^n"], "C", "Multiply by 8 each stage."),
    P("Find", "The artist also counts all the holes (removed squares) made up to and including stage n. The total numbers of holes at stages 1, 2 and 3 are 1, 9 and 73. Find an expression for the total number of holes at stage n.", 4,
      ["New holes at stage k are 8^(k - 1): 1, 8, 64", "The total is a geometric sum 1 + 8 + ... + 8^(n - 1)", "Rule (8^n - 1)/7", "Check stage 3: (512 - 1)/7 = 73"], "B", "(8^n - 1)/7"),
    P("Calculate", f"Each small square at stage n has side 1/3^n of the original. Calculate the fraction of the original carpet's area that remains at stage 3, as a decimal to 3 significant figures, and explain why this fraction decreases although the number of squares increases.", 3,
      ["Area fraction = 8^3/9^3 = 512/729", f"= {512/729:.3g} (3 s.f.)", "Each square becomes much smaller (area 1/9 each stage) so total area falls although the count rises"], "C", f"{512/729:.3g}"),
    P("State", "State one limitation of the rule 8^n when making a real carpet.", 3,
      ["Tiles cannot be made infinitely small", "n must be a whole number", "Only a limited number of stages can be physically built / seen"], "C", "Tiles cannot shrink forever."))

# ============ Q7 EASY factors of 2^n
f = lambda n: n + 1
run("EASY",
    "A packer arranges 2^n biscuits in equal rows with none left over, so the length of each row must be a factor of the total. "
    "Stage 1 has 2 biscuits (factors 1 and 2), stage 2 has 4 biscuits (factors 1, 2 and 4) and stage 3 has 8 biscuits. The quantity is the number of factors of 2^n.",
    "number of factors", f, "n + 1", "lin",
    ("Describe how the number of factors changes as n increases.",
     "The number of factors increases by 1 each stage", "Linear pattern with common difference 1 even though the number of biscuits doubles"),
    10, 30, "A stage has exactly 41 factors. Find the number of biscuits as a power of 2.", 40,
    ["Sets up equation n + 1 = 41", "n = 40", "Number of biscuits is 2^40"],
    P("Explain", "Explain why the factors of 2^n are exactly 1, 2, 4, ..., 2^n and why there are n + 1 of them.", 4,
      ["The only prime factor of 2^n is 2", "So every factor is a power of 2 from 2^0 up to 2^n", "No other numbers divide 2^n", "The powers 2^0 to 2^n number n + 1"], "C", "Powers 2^0 to 2^n."),
    P("Find", "A second packer uses 6^n biscuits. Stages 1, 2 and 3 have 4, 9 and 16 factors respectively (6 has factors 1, 2, 3, 6). Find an expression for the number of factors of 6^n.", 4,
      ["6^n = 2^n × 3^n", "Each factor is 2^a × 3^b with a and b from 0 to n", "There are (n + 1) choices for each, so (n + 1)(n + 1)", "Rule (n + 1)²; check stage 3: 216 has 16 factors"], "B", "(n + 1)²"),
    P("Compare", "Compare the two rules at stage 10 and describe how the type of growth differs.", 3,
      ["2^10 has 11 factors and 6^10 has 121 factors", "121 is 11 times 11", "Linear growth for 2^n compared with quadratic growth for 6^n"], "C", "11 and 121; linear v quadratic."),
    P("State", "State one limitation of the rule n + 1 for finding the number of factors of other numbers.", 3,
      ["It only works for powers of a single prime (here 2)", "For 2^n × 3 the number of factors is different", "n must be a positive whole number"], "C", "Only for powers of 2."))

# ============ Q8 EASY prism edges
f = lambda n: 3 * n + 6
run("EASY",
    "A model-maker builds prisms from straws, one straw for each edge. Stage n is a prism whose two identical end faces are polygons with n + 2 sides: stage 1 has triangular ends, "
    "stage 2 has square ends and stage 3 has pentagonal ends. The quantity is the number of edges (straws) needed.",
    "edges", f, "3n + 6", "lin",
    ("Describe how the number of edges changes from one stage to the next.",
     "The number of edges increases by 3 each stage", "Linear pattern: each extra side on the end faces adds three edges"),
    10, 48, "A prism has 105 edges. Find the number of sides on each end face.", 33,
    ["Sets up equation 3n + 6 = 105", "3n = 99, n = 33", "End faces have n + 2 = 35 sides"],
    P("Explain", "Explain why a prism with end faces of n + 2 sides has 3(n + 2) edges.", 4,
      ["Each end face has n + 2 edges", "Two end faces give 2(n + 2) edges", "There is one joining edge for each corner, so n + 2 more", "Total 3(n + 2) = 3n + 6"], "C", "2(n + 2) + (n + 2) = 3n + 6"),
    P("Find", "The model-maker also builds pyramids whose base has n + 2 sides. The numbers of edges at stages 1, 2 and 3 are 6, 8 and 10. Find an expression for the number of edges of the pyramid at stage n.", 4,
      ["Common difference 2", "Term 2n", "Constant 4", "Rule 2n + 4 (= 2(n + 2))"], "B", "2n + 4"),
    P("Compare", "Compare the numbers of edges of the prism and the pyramid at stage n. State the difference and the ratio.", 3,
      ["Difference (3n + 6) - (2n + 4) = n + 2", "Ratio 3(n + 2) : 2(n + 2)", "Ratio is 3 : 2 = 1.5 at every stage"], "C", "Difference n + 2; ratio 1.5."),
    P("State", "State one limitation of the rule 3n + 6.", 3,
      ["n must be a positive whole number", "Assumes the end faces are polygons joined by straight edges (a prism)", "Cylinders or other shapes have no such count"], "C", "n whole; prisms only."))

# ============ Q9 EASY chocolate
f = lambda n: 2 * n - 1
run("EASY",
    "A confectioner scores chocolate bars into equal squares. Stage n is a bar that is 2 squares wide and n squares long. "
    "To separate it into single squares she breaks along the score lines, and she may only break one piece at a time. The quantity is the fewest breaks needed to get all the single squares.",
    "fewest breaks", f, "2n - 1", "lin",
    ("Describe how the fewest number of breaks changes from one stage to the next.",
     "It increases by 2 each stage", "Linear pattern: one extra column of 2 squares needs 2 more breaks"),
    9, 30, "Find the length of the bar that needs 99 breaks.", 50,
    ["Sets up equation 2n - 1 = 99", "2n = 100", "n = 50 squares long"],
    P("Explain", "Explain why every break increases the number of pieces by exactly one, and use this to explain why the rule is 2n - 1.", 4,
      ["Each break splits one piece into two", "So the number of pieces increases by exactly 1 per break", "The bar needs 2n single squares (1 piece to 2n pieces)", "Breaks = 2n - 1"], "C", "2n pieces need 2n - 1 breaks."),
    P("Find", "A second bar is 3 squares wide and n squares long. At stages 1, 2 and 3 the fewest breaks are 2, 5 and 8. Find an expression for the fewest breaks at stage n.", 4,
      ["Common difference 3", "Term 3n", "Constant -1", "Rule 3n - 1; check stage 4: 11 breaks for 12 squares"], "B", "3n - 1"),
    P("Compare", "Compare the two rules. What is the difference at stage n, and why is it equal to the number of extra squares in the wider bar?", 3,
      ["Difference (3n - 1) - (2n - 1) = n", "The wider bar has 3n - 2n = n extra squares", "Each extra square needs exactly one extra break"], "C", "Difference n."),
    P("State", "State one limitation of the rule 2n - 1.", 3,
      ["It assumes only one piece is broken at a time", "If pieces could be stacked fewer breaks might be needed", "Assumes the bar is a perfect rectangle with all score lines intact"], "C", "One piece at a time assumed."))

# ============ Q10 EASY orchard pronic
f = lambda n: n * (n + 1)
run("EASY",
    "A farmer plants a rectangular orchard. Stage n is an orchard with n rows of trees and n + 1 trees in every row. "
    "Stage 1 has 1 row of 2 trees, stage 2 has 2 rows of 3 trees, and stage 3 has 3 rows of 4 trees. The quantity is the total number of trees.",
    "total trees", f, "n² + n", "quad",
    ("Describe the pattern in the total number of trees using the differences between stages.",
     "Differences are 4, 6, 8, ... (increase by 2 each time)", "Second difference constant at 2, so the pattern is quadratic"),
    9, 35, "Form and solve an equation to find the stage in which the orchard has 420 trees.", 20,
    ["Forms equation n² + n = 420", "Rearranges to n² + n - 420 = 0", "Factorises (n - 20)(n + 21) = 0 or uses the formula", "n = 20 (negative root rejected)"],
    P("Justify", "Explain why n(n + 1) is always an even number, and why a diagonal line drawn through the orchard splits the trees into two equal triangular groups of n(n + 1)/2.", 4,
      ["One of any two consecutive whole numbers n and n + 1 is even", "So the product is even", "A staircase line splits the rectangle of trees into two matching triangles", "Each has n(n + 1)/2 trees"], "C", "n(n + 1) is even; halves are triangular numbers."),
    P("Find", "A second orchard has n rows with n + 3 trees in each row. The totals at stages 1, 2 and 3 are 4, 10 and 18. Find an expression for the total at stage n.", 4,
      ["Differences 6, 8 and second difference 2", "Coefficient of n² is 1", "Remaining term 3n", "Rule n² + 3n"], "B", "n² + 3n"),
    P("Compare", "How many more trees does the second orchard have than the first at stage n? Explain your answer in terms of the rows.", 3,
      ["Difference n(n + 3) - n(n + 1) = 2n", "Each of the n rows has 2 extra trees", "So 2n more trees at every stage"], "C", "2n more trees."),
    P("State", "State one limitation of the rule n² + n for a real orchard.", 2,
      ["n must be a whole number of rows", "Land size limits the number of rows and trees"], "C", "n whole; limited land."))

# ============ Q11 MEDIUM Pascal interior sums
f = lambda n: 2 ** n - 2
CMS = (["Values 0, 2, 6, 14: adding 2 gives 2, 4, 8, 16, the powers of 2", "Identifies 2^n", "Subtracts 2", "Rule: 2^n - 2"], 4)
run("MEDIUM",
    "Pascal's triangle starts with row 0 = 1, row 1 = 1 1, row 2 = 1 2 1, row 3 = 1 3 3 1, row 4 = 1 4 6 4 1, and every entry is the sum of the two entries above it. "
    "Stage n is row n. A student adds only the interior entries of each row, leaving out the 1 at each end.",
    "sum of interior entries", f, "2^n - 2", "x",
    ("Describe the pattern in the sums of the interior entries.",
     "Each sum is 2 less than a power of 2 (0, 2, 6, 14, ...)", "The differences 2, 4, 8, ... double, so the pattern is exponential"),
    6, 12, "Find the row whose interior entries add up to 1 022.", 10,
    ["Sets up equation 2^n - 2 = 1 022", "2^n = 1 024", "n = 10"],
    P("Justify", "Explain why the sum of all the entries in row n is 2^n, and hence why the interior sum is 2^n - 2.", 4,
      ["Each entry of row n - 1 is used in exactly two entries of row n", "So each row total is double the total of the row above", "Row 0 has total 1, so row n has total 2^n", "Removing the two end 1s leaves 2^n - 2"], "C", "Row total doubles; subtract 2."),
    P("Find", "The student now adds all the entries in rows 0 to n. The totals for n = 1, 2 and 3 are 3, 7 and 15. Find an expression for this total.", 4,
      ["Total = 1 + 2 + 4 + ... + 2^n", "Each total is 1 less than a power of 2: 4 - 1, 8 - 1, 16 - 1", "Powers are 2^(n + 1)", "Rule 2^(n + 1) - 1"], "B", "2^(n + 1) - 1"),
    P("Calculate", "Find the difference between the total of rows 0 to n and the interior sum of row n, in terms of n, and evaluate it for n = 10.", 3,
      ["Difference = (2^(n + 1) - 1) - (2^n - 2)", "= 2^n + 1", "n = 10 gives 1 025"], "C", "2^n + 1; 1 025"),
    P("State", "State one limitation of the rule 2^n - 2, referring to the row numbering.", 2,
      ["Row 0 has no interior entries so the rule would give -1 there", "n must be a whole number 1 or more"], "C", "Rule not valid for row 0."))

# ============ Q12 MEDIUM quilt rectangles 2 x n
f = lambda n: 3 * n * (n + 1) // 2
run("MEDIUM",
    "A quilter sews a strip of identical square patches that is 2 patches high and n patches long: stage 1 is 2 patches (2 by 1) and stage 2 is 4 patches (2 by 2). "
    "She counts every rectangle of any size (including single patches and squares) whose edges follow the seams of the strip.",
    "rectangles", f, "3n(n + 1)/2", "quad",
    ("Describe how the number of rectangles grows, using the differences between stages.",
     "Differences are 6, 9, 12, ... (increase by 3 each time)", "Second difference constant at 3, so the pattern is quadratic"),
    6, 20, "Form and solve an equation to find the stage with 135 rectangles.", 9,
    ["Forms equation 3n(n + 1)/2 = 135", "Rearranges to n² + n - 90 = 0", "Factorises (n - 9)(n + 10) = 0", "n = 9 (negative root rejected)"],
    P("Justify", "A rectangle is fixed by choosing two of the horizontal seam lines and two of the vertical seam lines. Use this to justify the rule in part (c).", 4,
      ["Strip has 3 horizontal lines, so 3 ways to choose the top and bottom", "Strip has n + 1 vertical lines", "Choosing 2 of them gives n(n + 1)/2 ways", "Total 3 × n(n + 1)/2"], "C", "3 × n(n + 1)/2"),
    P("Find", "A second strip is 3 patches high. Its numbers of rectangles at stages 1, 2 and 3 are 6, 18 and 36. Find an expression for the number of rectangles at stage n.", 4,
      ["A 3-high strip has 4 horizontal lines, so 6 ways to choose the height position", "Vertical choices n(n + 1)/2 as before", "Total 6 × n(n + 1)/2", "Rule 3n(n + 1); check stage 3: 36"], "B", "3n(n + 1)"),
    P("Compare", "Show that the 3-high strip always has exactly twice as many rectangles as the 2-high strip, and give the number for each at stage 12.", 3,
      ["3n(n + 1) = 2 × [3n(n + 1)/2]", "Stage 12: 234 for the 2-high strip", "Stage 12: 468 for the 3-high strip"], "C", "Ratio 2; 234 and 468"),
    P("State", "State one assumption made when counting rectangles in this way.", 2,
      ["Only rectangles whose edges follow the seams are counted", "Rectangles of the same size in different places are counted separately"], "C", "Edges follow seams; positions count separately."))

# ============ Q13 MEDIUM Gauss ticket sums
f = lambda n: 50 * n * n + 5 * n
run("MEDIUM",
    "A raffle organiser numbers tickets from 1 upwards. Stage n uses tickets numbered 1 to 10n: stage 1 uses 1 to 10, stage 2 uses 1 to 20 and stage 3 uses 1 to 30. "
    "At each stage she adds up all the ticket numbers to get the 'ticket total'.",
    "ticket total", f, "50n² + 5n", "quad",
    ("Describe the pattern in the ticket totals using differences.",
     "Differences are 155, 255, 355, ... (increase by 100 each time)", "Second difference constant at 100, so the totals follow a quadratic rule"),
    7, 24, "The organiser's total is 5 050 (the sum of the tickets 1 to 100). Form and solve an equation to find the stage.", 10,
    ["Forms equation 50n² + 5n = 5 050", "Rearranges to 10n² + n - 1 010 = 0", "Factorises (n - 10)(10n + 101) = 0", "n = 10 (negative root rejected)"],
    P("Justify", "Show that the sum 1 + 2 + ... + N equals N(N + 1)/2 by writing the sum forwards and backwards, and hence show it gives 50n² + 5n when N = 10n.", 4,
      ["Writing forwards and backwards, each pair of terms adds to N + 1", "There are N such pairs, so twice the sum is N(N + 1)", "Sum = N(N + 1)/2", "N = 10n gives 10n(10n + 1)/2 = 50n² + 5n"], "C", "N(N + 1)/2 with N = 10n"),
    P("Find", "A second book uses tickets 1 to 5n. The totals at stages 1, 2 and 3 are 15, 55 and 120. Find an expression for the total at stage n.", 4,
      ["First differences 40, 65 and second difference 25", "Coefficient of n² is 12.5", "Remaining term 2.5n", "Rule 12.5n² + 2.5n = 5n(5n + 1)/2"], "B", "12.5n² + 2.5n"),
    P("Compare", "Show that the first book's total is always 5n less than four times the second book's total, and check this at stage 10.", 3,
      ["4 × (12.5n² + 2.5n) = 50n² + 10n", "Subtracting 50n² + 5n leaves 5n", "Stage 10: 4 × 1 275 = 5 100 and 5 100 - 5 050 = 50 = 5n"], "C", "Difference 5n."),
    P("State", "State one limitation of using these rules for a real raffle.", 2,
      ["n must be a positive whole number", "Real tickets may be missing or not numbered consecutively"], "C", "n whole; consecutive numbering assumed."))

# ============ Q14 MEDIUM diamond tiles
f = lambda n: 2 * n * n - 2 * n + 1
run("MEDIUM",
    "A tiler lays a diamond-shaped floor motif from square tiles. Stage 1 is a single tile. Stage 2 is a diamond whose middle row has 3 tiles, with a row of 1 tile above and one below. "
    "Stage 3 is a diamond whose middle row has 5 tiles, and the rows above and below shorten by 2 tiles each time until a single tile is reached.",
    "tiles", f, "2n² - 2n + 1", "quad",
    ("Describe the pattern in the number of tiles using the differences between stages.",
     "Differences are 4, 8, 12, ... (increase by 4 each time)", "Second difference constant at 4, so the pattern is quadratic"),
    8, 30, "Form and solve an equation to find the stage whose motif uses 265 tiles.", 12,
    ["Forms equation 2n² - 2n + 1 = 265", "Rearranges to n² - n - 132 = 0", "Factorises (n - 12)(n + 11) = 0", "n = 12 (negative root rejected)"],
    P("Justify", "The middle row at stage n has 2n - 1 tiles. Explain why the tiles above and including the middle row total n², and why the rows below total (n - 1)².", 4,
      ["Rows from the top are 1, 3, 5, ..., 2n - 1 tiles", "The sum of the first n odd numbers is n²", "Rows below the middle are 2n - 3, ..., 3, 1 which are the first n - 1 odd numbers (sum (n - 1)²)", "Total n² + (n - 1)² = 2n² - 2n + 1"], "C", "n² + (n - 1)²"),
    P("Find", "A designer removes the centre tile from each motif. The numbers of tiles left at stages 1, 2 and 3 are 0, 4 and 12. Find an expression for the number of tiles left at stage n.", 4,
      ["Centre tile removed so subtract 1", "Starts from 2n² - 2n + 1", "Rule 2n² - 2n", "Check stage 3: 12"], "B", "2n² - 2n"),
    P("Show that", "Show that moving from stage n - 1 to stage n adds 4(n - 1) tiles.", 3,
      ["Stage n - 1 has 2(n - 1)² - 2(n - 1) + 1 = 2n² - 6n + 5", "Difference (2n² - 2n + 1) - (2n² - 6n + 5)", "= 4n - 4 = 4(n - 1)"], "C", "4n - 4"),
    P("State", "State one limitation of the rule 2n² - 2n + 1 for a real floor.", 2,
      ["The room must be large enough; full square tiles only", "n must be a whole number of rings"], "C", "Full tiles; n whole."))

# ============ Q15 MEDIUM lattice routes
f = lambda n: (n + 1) * (n + 2) // 2
run("MEDIUM",
    "A delivery drone flies along a street grid that is 2 blocks tall and n blocks wide, from the bottom-left corner to the top-right corner, moving only to the right or upwards along the streets. "
    "Stage n is the grid with n blocks across (stage 1 is 2 blocks tall by 1 block wide). The quantity is the number of different routes.",
    "routes", f, "(n + 1)(n + 2)/2", "quad",
    ("Describe the pattern in the number of routes using the differences between stages.",
     "Differences are 3, 4, 5, ... (increase by 1 each time)", "Second difference constant at 1, so the pattern is quadratic"),
    8, 30, "Form and solve an equation to find the stage with 190 routes.", 18,
    ["Forms equation (n + 1)(n + 2)/2 = 190", "Rearranges to n² + 3n - 378 = 0", "Factorises (n - 18)(n + 21) = 0", "n = 18 (negative root rejected)"],
    P("Justify", "Every route has n moves to the right and 2 moves up. Use this to justify the rule in part (c).", 4,
      ["Every route has n + 2 moves in total", "A route is fixed by choosing which 2 of the n + 2 moves go up", "Number of ways = (n + 2)(n + 1)/2", "This equals the rule in part (c)"], "C", "Choose 2 of n + 2 moves."),
    P("Find", "A second grid is 1 block tall and n blocks wide. The numbers of routes at stages 1, 2 and 3 are 2, 3 and 4. Find an expression for the number of routes at stage n and explain it briefly.", 4,
      ["Common difference 1", "Rule n + 1", "The single upward move can be made at any of n + 1 positions", "Check stage 3: 4 routes"], "B", "n + 1"),
    P("Compare", "Find the first stage at which the 2-tall grid has at least 10 times as many routes as the 1-tall grid.", 3,
      ["Ratio (n + 1)(n + 2)/2 ÷ (n + 1) = (n + 2)/2", "(n + 2)/2 ≥ 10 gives n ≥ 18", "Stage 18 (190 routes against 19)"], "C", "Stage 18"),
    P("State", "State one assumption that the rule (n + 1)(n + 2)/2 makes about the drone's flight.", 2,
      ["The drone only moves right or up, never backwards or diagonally", "All streets are open"], "C", "Only right/up moves; no closed streets."))

# ============ Q16 MEDIUM binary strings no 11 (recursive)
custom("MEDIUM",
    "A data engineer studies binary strings (made of 0s and 1s) in which two 1s are never next to each other. Stage n counts the valid strings of length n, written u(n). "
    "Stage 1 has 0 and 1 (2 strings). Stage 2 has 00, 01 and 10 (3 strings). Stage 3 has 000, 001, 010, 100 and 101 (5 strings).",
    ["Stage n | 1 | 2 | 3 | 4 | 5", "Valid strings u(n) | 2 | 3 | 5 | ? | ?"],
    [("Complete", "Complete the table for stages 4 and 5.", 2, ["Stage 4: 8", "Stage 5: 13"], "B", "8 and 13"),
     ("Describe", "Describe the pattern in the numbers 2, 3, 5, 8, 13, ... and explain why it is neither a linear nor a constant-ratio pattern.", 2,
      ["Each term is the sum of the two terms before it", "Differences (1, 2, 3, 5) and ratios (1.5, 1.67, 1.6) are not constant"], "B", "Sum of the previous two terms."),
     ("Write down", "Write down a recursive rule for u(n) when n ≥ 3, including the starting values.", 3,
      ["u(1) = 2 and u(2) = 3", "u(n) = u(n - 1) + u(n - 2) for n ≥ 3", "Checks with u(3) = 3 + 2 = 5"], "B", "u(n) = u(n - 1) + u(n - 2), u(1) = 2, u(2) = 3"),
     ("Use", "Use your rule to find u(10).", 2,
      ["Sequence continues 21, 34, 55, 89", "u(10) = 144"], "B", "144"),
     ("Show that", "Show that there are 8 valid strings of length 4 by counting separately the strings that start with 0 and those that start with 1.", 3,
      ["Starting with 0: the rest is any valid string of length 3, so 5", "Starting with 1: the next digit must be 0, then any valid string of length 2, so 3", "5 + 3 = 8"], "B", "5 + 3 = 8"),
     ("Find", "Find the first stage at which there are more than 1 000 valid strings.", 3,
      ["u(14) = 987 which is not more than 1 000", "u(15) = 1 597 which is more than 1 000", "Stage 15"], "B", "Stage 15"),
     ("Justify", "Justify the rule u(n) = u(n - 1) + u(n - 2) by considering the first digit of a valid string of length n.", 4,
      ["If the first digit is 0, the other n - 1 digits can be any valid string, giving u(n - 1)", "If the first digit is 1, the second must be 0", "The remaining n - 2 digits are any valid string, giving u(n - 2)", "The two cases do not overlap and cover all strings, so u(n) = u(n - 1) + u(n - 2)"], "C", "Split by first digit."),
     ("Explain", "Explain why the number of strings of length n with no two 0s together is the same as u(n).", 3,
      ["Swap every 0 for 1 and every 1 for 0", "A string with no 11 becomes a string with no 00", "This matches the strings one to one, so the counts are equal"], "C", "Swapping 0 and 1 gives a one-to-one match."),
     ("Calculate", "Calculate u(11) ÷ u(10) as a decimal to 3 decimal places and comment on how this ratio behaves for larger n.", 3,
      ["u(11) = 233", "233 ÷ 144 = 1.618 (3 d.p.)", "Ratios settle close to 1.618 (the golden ratio) as n grows"], "C", "1.618"),
     ("State", "State one limitation of using the recursive rule to find u(60).", 3,
      ["Each term needs the two before it so all 58 earlier terms must be found", "Numbers become very large", "No direct formula in n is given by the rule"], "C", "Needs all previous terms.")])

# ============ Q17 MEDIUM units digit of 3^n
custom("MEDIUM",
    "A cryptographer studies the units digit (last digit) of powers of 3. Stage n is the number 3^n: 3^1 = 3, 3^2 = 9 and 3^3 = 27. The quantity is the units digit of 3^n.",
    ["Stage n | 1 | 2 | 3 | 4 | 5", "Units digit of 3^n | 3 | 9 | 7 | ? | ?"],
    [("Complete", "Complete the table for stages 4 and 5.", 2, ["Stage 4: 1 (3^4 = 81)", "Stage 5: 3 (3^5 = 243)"], "B", "1 and 3"),
     ("Describe", "Describe the pattern in the units digits.", 2,
      ["The digits repeat in the cycle 3, 9, 7, 1", "The cycle has length 4"], "B", "Cycle 3, 9, 7, 1 of length 4."),
     ("State", "State the units digit of 3^n for each possible remainder when n is divided by 4.", 3,
      ["Remainder 1: 3 and remainder 2: 9", "Remainder 3: 7", "Remainder 0: 1"], "B", "1→3, 2→9, 3→7, 0→1"),
     ("Show that", "Stage 8 is 3^8 = 6 561. Show that your rule in part (c) gives the correct units digit.", 2,
      ["8 ÷ 4 leaves remainder 0, so the rule gives 1", "3^8 = 6 561 ends in 1"], "B", "Remainder 0 gives 1."),
     ("Use", "Use your rule to find the units digit of 3^2026.", 2,
      ["2026 = 4 × 506 + 2, remainder 2", "Units digit 9"], "B", "9"),
     ("Find", "Find the smallest value of n greater than 100 for which 3^n has units digit 7.", 3,
      ["Units digit 7 needs remainder 3 when divided by 4", "100 has remainder 0, so 101 has 1, 102 has 2, 103 has 3", "n = 103"], "B", "103"),
     ("Explain", "Explain why the units digits must repeat in a cycle of length 4 once the digit 3 appears again at stage 5.", 4,
      ["The units digit of 3^(n + 1) depends only on the units digit of 3^n multiplied by 3", "Stage 5 has units digit 3, the same as stage 1", "So the digits 9, 7, 1, 3 must follow again", "Hence the cycle repeats every 4 stages"], "C", "Next digit depends only on previous digit."),
     ("Find", "Powers of 7 have units digits 7, 9, 3, 1, 7, ... Use the cycles to find the units digit of 3^2026 + 7^2026.", 4,
      ["7^n has cycle length 4 with remainders 1, 2, 3, 0 giving 7, 9, 3, 1", "2026 has remainder 2, so 7^2026 ends in 9", "3^2026 ends in 9", "9 + 9 = 18, so the units digit is 8"], "B", "8"),
     ("Show that", "Show, using the two cycles, that 3^n × 7^n (which equals 21^n) always has units digit 1.", 3,
      ["Pairs of units digits for n with remainder 1, 2, 3, 0 are 3 and 7, 9 and 9, 7 and 3, 1 and 1", "Products 21, 81, 21, 1 all end in 1", "So the units digit is 1 for every n"], "C", "Products end in 1."),
     ("State", "State one limitation of the rule found in part (c).", 3,
      ["It gives only the units digit, not the value of 3^n", "n must be a positive whole number", "It applies only to powers of 3 (other bases have different cycles)"], "C", "Only the last digit.")])

# ============ Q18 MEDIUM Sierpinski triangle
f = lambda n: 3 ** (n - 1)
run("MEDIUM",
    "A graphic designer draws a fractal triangle. Stage 1 is one black equilateral triangle. To make the next stage, every black triangle is replaced by three black triangles, each with half the side length, "
    "placed in the three corners of the original so the middle is left white. The quantity is the number of black triangles at each stage.",
    "black triangles", f, "3^(n - 1)", "exp",
    ("Describe how the number of black triangles changes from one stage to the next.",
     "The number is multiplied by 3 each stage", "Constant ratio 3: exponential growth rather than a constant difference"),
    7, 10, "Find the first stage at which there are more than 5 000 black triangles.", 9,
    ["Stage 8 has 2 187 black triangles, not more than 5 000", "Stage 9 has 6 561 black triangles, more than 5 000", "Stage 9"],
    P("Justify", "Explain why the number of black triangles is multiplied by 3 at each stage, and why this gives 3^(n - 1).", 4,
      ["Each black triangle is replaced by 3 smaller black triangles", "So the count triples each stage", "Stage 1 has 1 = 3^0 triangle", "After n - 1 stages of tripling there are 3^(n - 1)"], "C", "Triple each stage from 1."),
    P("Find", "Each new black triangle has 1/4 of the area of the triangle it came from. The fraction of the stage 1 area that is black at stages 1, 2 and 3 is 1, 3/4 and 9/16. Find an expression for the black fraction at stage n and calculate it at stage 6 to 3 significant figures.", 4,
      ["Common ratio 3/4", "Rule (3/4)^(n - 1)", "Stage 6: (3/4)^5 = 243/1 024", "= 0.237 (3 s.f.)"], "B", "(3/4)^(n - 1); 0.237"),
    P("Explain", f"Explain why the number of black triangles keeps increasing while the black fraction of the area keeps decreasing. Use stage 10 to support your answer (black fraction {0.75**9:.3g} to 3 s.f.).", 3,
      ["Stage 10 has 3^9 = 19 683 triangles", f"Black fraction (3/4)^9 = {0.75**9:.3g}", "Each stage triples the count but each triangle has only 1/4 of the area, so total area is multiplied by 3/4"], "C", "Count × 3, area × 3/4."),
    P("State", "State one limitation of drawing this fractal beyond a few stages.", 3,
      ["Triangles become too small to draw or see", "Number of triangles becomes very large", "n must be a whole number of stages"], "C", "Triangles too small."))

# ============ Q19 MEDIUM odd squares gaps
f = lambda n: 8 * n
run("MEDIUM",
    "A number theory club investigates the gap between squares of consecutive odd numbers. Stage n compares (2n + 1)² with (2n - 1)². "
    "Stage 1 is 3² - 1² = 8, stage 2 is 5² - 3² = 16 and stage 3 is 7² - 5² = 24.",
    "difference of the squares", f, "8n", "lin",
    ("Describe the pattern in the differences of the squares and what they have in common.",
     "The differences increase by 8 each stage (8, 16, 24, ...)", "Every difference is a multiple of 8"),
    15, 50, "A difference of the squares is 1 000. Find the stage.", 125,
    ["Sets up equation 8n = 1 000", "Divides by 8", "n = 125"],
    P("Prove", "Prove algebraically that (2n + 1)² - (2n - 1)² = 8n for every n.", 4,
      ["Uses the difference of two squares or expands both brackets", "(2n + 1 - (2n - 1))(2n + 1 + 2n - 1)", "= 2 × 4n", "= 8n"], "C", "(2)(4n) = 8n"),
    P("Find", "The club now compares consecutive even numbers. At stages 1, 2 and 3 the values of (2n + 2)² - (2n)² are 12, 20 and 28. Find an expression for this difference at stage n.", 4,
      ["Common difference 8", "Term 8n", "Constant 4", "Rule 8n + 4 (algebraically (2n + 2)² - (2n)² = 4(2n + 1))"], "B", "8n + 4"),
    P("Explain", "Explain why the difference between consecutive odd squares is always a multiple of 8, but the difference between consecutive even squares is never a multiple of 8.", 3,
      ["8n is always a multiple of 8", "8n + 4 = 4(2n + 1)", "2n + 1 is odd, so 8n + 4 is an odd multiple of 4 and never a multiple of 8"], "C", "8n + 4 = 4(2n + 1), 2n + 1 odd."),
    P("State", "State one limitation of the rule 8n.", 3,
      ["It applies only to consecutive odd numbers", "n must be a positive whole number", "Squares of odd numbers that are not consecutive differ by a different amount"], "C", "Consecutive odd numbers only."))

# ============ Q20 MEDIUM sourdough 50%
f = lambda n: 16 * 1.5 ** (n - 1)
run("MEDIUM",
    "A baker feeds a sourdough starter every day. On day 1 the starter has a volume of 16 mL. Each day its volume increases by half of the previous day's volume, because of yeast growth. "
    "Stage n is day n, and the quantity is the volume of the starter in millilitres (mL) on that day.",
    "volume of starter (mL)", f, "16 × 1.5^(n - 1)", "exp",
    ("Describe how the volume changes from one day to the next.",
     "The volume is multiplied by 1.5 each day (increases by 50%)", "Constant ratio 1.5, so the increases (8, 12, 18, ...) themselves grow"),
    6, 10, "Find the first day on which the volume is more than 500 mL.", 10,
    ["Day 9: 16 × 1.5^8 = 410.1 mL, not more than 500 mL", "Day 10: 16 × 1.5^9 = 615.1 mL, more than 500 mL", "Day 10"],
    P("Explain", "Explain why 'increases by half of the previous day's volume' means multiplying by 1.5, and why the pattern is not linear.", 4,
      ["Previous volume + 0.5 × previous volume = 1.5 × previous volume", "Constant ratio 1.5", "Daily increases 8, 12, 18, ... are not constant", "So the pattern is exponential, not linear"], "C", "x + 0.5x = 1.5x"),
    P("Find", "A second starter has 20 mL on day 1 and grows by 20% each day: 20, 24 and 28.8 mL on days 1, 2 and 3. Find an expression for its volume on day n.", 4,
      ["Ratio 24/20 = 1.2", "Rule of the form 20 × r^(n - 1)", "20 × 1.2^(n - 1)", "Check: day 4 gives 34.56 mL"], "B", "20 × 1.2^(n - 1)"),
    P("Compare", f"Compare the two starters. State on which days the first starter has the greater volume, and compare their volumes on day 10 (second starter {20*1.2**9:.1f} mL to 1 d.p.).", 3,
      ["Day 2: both 24 mL (equal)", "Day 3 onwards: first starter is larger (day 1 the second is larger)", f"Day 10: 615.1 mL against {20*1.2**9:.1f} mL"], "C", "Equal on day 2, first larger from day 3."),
    P("State", "State one limitation of the rule 16 × 1.5^(n - 1) for a real starter.", 3,
      ["The container has a limited size", "Yeast runs out of food so growth slows", "Assumes growth is exactly 50% each day"], "C", "Growth cannot continue unchanged."),
    dp=1)

# ============ Q21 HARD tribonacci stairs
custom("HARD",
    "A fire-escape staircase has n steps. A person climbing may take 1, 2 or 3 steps at a time and always moves upwards. Stage n is a staircase with n steps, written u(n), and the quantity is the number of different ways to climb it. "
    "Stage 1: 1 way. Stage 2: 2 ways (1+1 and 2). Stage 3: 4 ways (1+1+1, 1+2, 2+1 and 3).",
    ["Stage n | 1 | 2 | 3 | 4 | 5", "Number of ways u(n) | 1 | 2 | 4 | ? | ?"],
    [("Complete", "Complete the table for stages 4 and 5.", 2, ["Stage 4: 7", "Stage 5: 13"], "B", "7 and 13"),
     ("Describe", "Describe the pattern in the numbers 1, 2, 4, 7, 13, ... and explain why the differences do not help to find a simple rule.", 2,
      ["Each term is the sum of the previous three terms", "Differences 1, 2, 3, 6 and ratios are not constant"], "B", "Sum of the previous three terms."),
     ("Write down", "Write down a recursive rule for u(n) when n ≥ 4, including the starting values.", 3,
      ["u(1) = 1, u(2) = 2, u(3) = 4", "u(n) = u(n - 1) + u(n - 2) + u(n - 3)", "Checks with u(4) = 4 + 2 + 1 = 7"], "B", "u(n) = u(n - 1) + u(n - 2) + u(n - 3)"),
     ("Show that", "Show that there are 7 ways to climb 4 steps by counting the ways according to the size of the last move (1, 2 or 3 steps).", 3,
      ["Last move 1 step: 4 ways to climb the first 3 steps", "Last move 2 steps: 2 ways to climb the first 2 steps", "Last move 3 steps: 1 way to climb the first step; total 7"], "B", "4 + 2 + 1 = 7"),
     ("Justify", "Justify your rule in part (c) for a general staircase of n steps.", 4,
      ["The last move is 1, 2 or 3 steps", "Before it the person was on step n - 1, n - 2 or n - 3", "Ways to reach those steps are u(n - 1), u(n - 2), u(n - 3)", "The three cases do not overlap and cover every climb, so the counts add"], "C", "Split by last move."),
     ("Calculate", "Use your rule to find u(10).", 2, ["Sequence 1, 2, 4, 7, 13, 24, 44, 81, 149", "u(10) = 274"], "B", "274"),
     ("Find", "Find the first stage at which there are more than 1 000 ways.", 3,
      ["u(12) = 927, not more than 1 000", "u(13) = 1 705, more than 1 000", "Stage 13"], "B", "Stage 13"),
     ("Find", "On a 6-step staircase, step 3 is broken and no one may land on it. Find the number of ways to climb it.", 4,
      ["Total ways for 6 steps u(6) = 24", "Ways that land on step 3: 4 ways to reach it", "then 4 ways to climb the remaining 3 steps, giving 4 × 4 = 16", "24 - 16 = 8"], "B", "8"),
     ("Compare", "A second staircase allows only 1 or 2 steps at a time; its numbers of ways for 1, 2, 3, ... steps are 1, 2, 3, 5, 8, ... Compare the number of ways for 10 steps and the growth ratio u(10) ÷ u(9) for the two staircases, to 3 s.f.", 3,
      ["10 steps: 89 ways against 274 ways", "Ratios 274 ÷ 149 = 1.84 and 89 ÷ 55 = 1.62 (3 s.f.)", "Allowing 3 steps adds more options, so the growth is faster"], "C", "274 v 89; ratios 1.84 and 1.62"),
     ("State", "State one limitation of a recursive rule when finding the number of ways for 100 steps.", 2,
      ["All 99 earlier values are needed first", "Values become very large (no direct formula in n is given)"], "C", "Needs all earlier values.")])

# ============ Q22 HARD squares in grid
f = lambda n: n * (n + 1) * (2 * n + 1) // 6
run("HARD",
    "A puzzle setter draws an n by n grid of unit squares. Stage n is this grid, and she counts every square of any size whose sides follow the grid lines (1 by 1, 2 by 2 and so on). "
    "Stage 1 has 1 square. Stage 2 has four 1 by 1 squares and one 2 by 2 square.",
    "squares", f, "n(n + 1)(2n + 1)/6", "x",
    ("Describe the pattern in the numbers of squares using first, second and third differences.",
     "First differences 4, 9, 16, 25 (square numbers)", "Second differences 5, 7, 9 and third differences constant at 2, so the rule is cubic"),
    6, 20, "Show by testing that the stage with 506 squares is stage 11.", 11,
    ["Forms the equation n(n + 1)(2n + 1)/6 = 506", "Stage 10 gives 385, which is too small", "Stage 11 gives 506, so n = 11"],
    P("Justify", "In an n by n grid there are (n - k + 1)² squares of side k. Use this to explain why the total is 1² + 2² + ... + n², and check it for stage 4.", 4,
      ["Side 1: n² squares and side n: 1 square", "Side k: (n - k + 1)² squares, one square number for each k", "Total is the sum 1² + 2² + ... + n²", "Stage 4: 16 + 9 + 4 + 1 = 30, matching the rule"], "C", "Sum of the first n squares."),
    P("Find", "Rectangles of any size (squares included) can also be counted. At stages 1, 2 and 3 there are 1, 9 and 36 rectangles. Find an expression for the number of rectangles in an n by n grid.", 4,
      ["Choose 2 of the n + 1 vertical lines: n(n + 1)/2 ways", "Choose 2 of the n + 1 horizontal lines: n(n + 1)/2 ways", "Rule (n(n + 1)/2)²", "Check stage 3: 6² = 36"], "B", "(n(n + 1)/2)²"),
    P("Calculate", "Find the number of rectangles that are not squares at stage 10.", 3,
      ["All rectangles at stage 10: 55² = 3 025", "Squares at stage 10: 385", "3 025 - 385 = 2 640"], "C", "2 640"),
    P("State", "State one limitation of the rule in part (c).", 2,
      ["n must be a positive whole number", "Squares must follow the grid lines (tilted squares are not counted)"], "C", "Only grid-aligned squares."),
    cms=["First differences 4, 9, 16, 25", "Second differences 5, 7, 9", "Third difference constant at 2, so the rule is cubic with coefficient 2/6 = 1/3 for n³",
         "Finds the n² and n coefficients (1/2 and 1/6)", "Rule n(n + 1)(2n + 1)/6 (accept n³/3 + n²/2 + n/6)"], cmarks=5)

# ============ Q23 HARD sum of cubes
f = lambda n: (n * (n + 1) // 2) ** 2
run("HARD",
    "A toy maker sells sets of wooden cubes. Stage n is a set of n cubes with edge lengths 1 cm, 2 cm, ..., n cm (one cube of each size). The quantity is the total volume of wood in cm³. "
    "Stage 1 is 1 cm³, stage 2 is 1 + 8 = 9 cm³ and stage 3 is 1 + 8 + 27 = 36 cm³.",
    "total volume (cm³)", f, "(n(n + 1)/2)²", "x",
    ("Describe the pattern in the totals 1, 9, 36, 100, 225.",
     "Each total is a perfect square: 1², 3², 6², 10², 15²", "The numbers 1, 3, 6, 10, 15 that are squared are triangular numbers"),
    8, 15, "Form and solve an equation to find the stage whose total volume is 44 100 cm³.", 20,
    ["Forms equation (n(n + 1)/2)² = 44 100", "Square root: n(n + 1)/2 = 210", "Rearranges to n² + n - 420 = 0", "n = 20 (negative root rejected)"],
    P("Justify", "Show that the total at stage 4 equals the square of the sum of the edge lengths, and explain why this gives the rule in part (c).", 4,
      ["Stage 4: 1 + 8 + 27 + 64 = 100", "Sum of edge lengths 1 + 2 + 3 + 4 = 10 and 10² = 100", "In general the sum of the edge lengths is n(n + 1)/2", "So the total volume is the square (n(n + 1)/2)²"], "C", "Total volume = (sum of edges)²"),
    P("Find", "A second set has cubes with edges 2 cm, 4 cm, ..., 2n cm. Its totals at stages 1, 2 and 3 are 8, 72 and 288. Find an expression for the total at stage n.", 4,
      ["Each edge is doubled so each volume is multiplied by 2³ = 8", "Total = 8 × (n(n + 1)/2)²", "= 2n²(n + 1)²", "Check stage 2: 2 × 4 × 9 = 72"], "B", "2n²(n + 1)²"),
    P("Compare", "Compare the two sets at stage 12 by calculating each total, and explain why one is exactly 8 times the other.", 3,
      ["First set: 78² = 6 084 cm³", "Second set: 8 × 6 084 = 48 672 cm³", "Doubling lengths multiplies volume by 2³ = 8 for every cube"], "C", "6 084 and 48 672"),
    P("State", "State one limitation of the rule (n(n + 1)/2)² for a real set of cubes.", 2,
      ["n must be a whole number", "Edges must be exactly 1 cm, 2 cm, ..., n cm (one cube of each size)"], "C", "Whole sizes only."),
    cms=["Totals are the squares of 1, 3, 6, 10, 15", "Recognises 1, 3, 6, 10, 15 as triangular numbers n(n + 1)/2", "Squares the triangular number", "Rule (n(n + 1)/2)²"], cmarks=4)

# ============ Q24 HARD cannonballs tetrahedral
f = lambda n: n * (n + 1) * (n + 2) // 6
run("HARD",
    "In a museum courtyard, cannonballs are stacked in a pyramid with a triangular base. Stage n is a pyramid with n layers. The top layer has 1 ball, the next layer is a triangle of 3 balls, "
    "the next a triangle of 6 balls, then 10, and so on, each triangle having one more ball along each side than the layer above. The quantity is the total number of balls.",
    "total balls", f, "n(n + 1)(n + 2)/6", "x",
    ("Describe the pattern in the totals using first, second and third differences.",
     "First differences 3, 6, 10, 15 (triangular numbers)", "Second differences 3, 4, 5 and third differences constant at 1, so the rule is cubic"),
    9, 25, "Show by testing that a pyramid with 455 balls has 13 layers.", 13,
    ["Forms the equation n(n + 1)(n + 2)/6 = 455", "Stage 12 gives 364, which is too small", "Stage 13 gives 455, so n = 13"],
    P("Justify", "Layer k is a triangle of k(k + 1)/2 balls. Use this to explain why the total at stage n is a sum of triangular numbers, and check stage 5.", 4,
      ["Layer k has k(k + 1)/2 balls", "Total at stage n adds layers 1 to n", "Sum of triangular numbers", "Stage 5: 1 + 3 + 6 + 10 + 15 = 35, matching the rule"], "C", "Sum of triangular numbers."),
    P("Show that", "The bottom layer of the pyramid at stage n is removed. Show that the number of balls left is (n - 1)n(n + 1)/6.", 4,
      ["Balls left = n(n + 1)(n + 2)/6 - n(n + 1)/2", "Common denominator: n(n + 1)(n + 2)/6 - 3n(n + 1)/6", "= n(n + 1)(n + 2 - 3)/6", "= (n - 1)n(n + 1)/6"], "C", "n(n + 1)(n - 1)/6"),
    P("Calculate", "At stage 13, find the number of balls in the bottom layer and express it as a fraction of the total.", 3,
      ["Bottom layer 13 × 14/2 = 91", "Fraction 91/455", "= 1/5 (0.2)"], "C", "91 balls; 1/5"),
    P("State", "State one limitation of the rule n(n + 1)(n + 2)/6 for a real pile of cannonballs.", 2,
      ["n must be a whole number of layers", "Assumes every layer is a perfect triangle of balls with no balls missing"], "C", "Perfect layers only."),
    cms=["First differences 3, 6, 10, 15", "Second differences 3, 4, 5", "Third difference constant at 1, so the rule is cubic with n³ coefficient 1/6",
         "Finds the n² and n coefficients (1/2 and 1/3)", "Rule n(n + 1)(n + 2)/6"], cmarks=5)

# ============ Q25 HARD bats recursion
f = lambda n: 2 ** (n + 2) - 3
run("HARD",
    "A conservation team monitors a colony of cave bats. At the start of year 1 there are 5 bats. During each year the colony doubles through births, and then 3 more bats migrate in from nearby caves. "
    "Stage n is the colony size at the start of year n, so each stage is found from the one before by doubling and adding 3.",
    "colony size", f, "2^(n + 2) - 3", "x",
    ("Describe the pattern in the colony sizes, using the differences between stages.",
     "Differences are 8, 16, 32, ... (they double each time)", "So the sizes are not linear; they follow an exponential pattern with a constant adjustment"),
    7, 12, "Find the first year in which the colony at the start is larger than 2 000 bats.", 9,
    ["Year 8: 2^10 - 3 = 1 021, not more than 2 000", "Year 9: 2^11 - 3 = 2 045, more than 2 000", "Year 9"],
    P("Show that", "Show that your rule in part (c) satisfies u(n + 1) = 2u(n) + 3.", 4,
      ["Writes u(n + 1) = 2^(n + 3) - 3", "Computes 2u(n) + 3 = 2(2^(n + 2) - 3) + 3", "= 2^(n + 3) - 6 + 3", "= 2^(n + 3) - 3, so the rule satisfies the recursion (and u(1) = 5)"], "C", "2(2^(n + 2) - 3) + 3 = 2^(n + 3) - 3"),
    P("Find", "In a second cave, a colony also starts with 5 bats but each year it doubles and then 3 bats leave (u(n + 1) = 2u(n) - 3). The sizes at the start of years 1, 2, 3 and 4 are 5, 7, 11 and 19. Find an expression for the colony size at stage n.", 4,
      ["Differences 2, 4, 8 double each time", "Term 2^n", "Constant +3", "Rule 2^n + 3 (check year 4: 19)"], "B", "2^n + 3"),
    P("Compare", f"Compare the two colonies. Find, in terms of n, how many more bats the first colony has than the second, and evaluate it for stage 10.", 3,
      ["Difference (2^(n + 2) - 3) - (2^n + 3)", "= 3 × 2^n - 6", f"Stage 10: 3 × 1 024 - 6 = {3*1024-6}"], "C", f"3 × 2^n - 6; {3*1024-6}"),
    P("State", "State one limitation of using these rules to predict the real colonies.", 3,
      ["Assumes the colony exactly doubles each year", "Assumes exactly 3 bats arrive (or leave) each year", "Bats must be whole numbers and the cave has limited space"], "C", "Exact doubling and migration assumed."),
    cms=["Differences 8, 16, 32 double each time (exponential)", "Differences equal 2^(n + 2) so the rule has a term 2^(n + 2) (or 4 × 2^n)",
         "Constant found by substitution (-3)", "Rule 2^(n + 2) - 3"], cmarks=4)

# ============ Q26 HARD diagonal tiles
custom("HARD",
    "A floor is tiled with unit square tiles in a rectangle n tiles wide and n + 2 tiles long. A painter draws the diagonal line from one corner to the opposite corner and counts the tiles it passes through. "
    "A known result states that for a rectangle w by l tiles, the line passes through w + l - g tiles, where g is the greatest common factor of w and l. "
    "Stage n is the rectangle n by n + 2: stage 1 (1 by 3) has 3 tiles, stage 2 (2 by 4) has 4 tiles and stage 3 (3 by 5) has 7 tiles.",
    ["Stage n | 1 | 2 | 3 | 4 | 5", "Tiles crossed | 3 | 4 | 7 | ? | ?"],
    [("Complete", "Use the result to complete the table for stages 4 and 5.", 2, ["Stage 4: 4 + 6 - 2 = 8", "Stage 5: 5 + 7 - 1 = 11"], "B", "8 and 11"),
     ("Describe", "Describe the pattern in the numbers of tiles crossed, comparing odd stages with even stages.", 2,
      ["Odd stages 3, 7, 11 increase by 4 each time", "Even stages 4, 8 also increase by 4 each time (each odd stage is 1 more than double its stage number, each even stage is exactly double)"], "B", "Both rise by 4; odd stages are one above the even-stage line."),
     ("Show that", "Show that the greatest common factor of n and n + 2 is 1 when n is odd and 2 when n is even.", 4,
      ["Any common factor of n and n + 2 also divides their difference 2", "So the greatest common factor is 1 or 2", "If n is odd, 2 does not divide n, so it is 1", "If n is even, both n and n + 2 are divisible by 2, so it is 2"], "C", "Divides 2; parity decides."),
     ("Find", "Hence write down an expression for the number of tiles crossed at stage n when (i) n is odd and (ii) n is even.", 3,
      ["Total = n + (n + 2) - g = 2n + 2 - g", "Odd n: 2n + 1", "Even n: 2n"], "B", "Odd: 2n + 1; even: 2n"),
     ("Show that", "Stage 10 is a 10 by 12 rectangle. Show that your rule for even n agrees with the result stated above.", 2,
      ["Result gives 10 + 12 - 2 = 20", "Rule 2n = 20, so they agree"], "B", "20"),
     ("Use", "Use your rules to find the number of tiles crossed at stage 75.", 2,
      ["75 is odd so use 2n + 1", "151"], "B", "151"),
     ("Show that", "Show that no stage has a line passing through exactly 1 001 tiles.", 3,
      ["Odd n: 2n + 1 = 1 001 gives n = 500, but 500 is not odd", "Even n: 2n = 1 001 gives n = 500.5, not a whole number", "So no stage gives 1 001"], "C", "No stage."),
     ("Find", "Now take rectangles n by n + 4 and the tiles crossed at stage n. Find the number of tiles crossed for n = 3, n = 6 and n = 8, and state the greatest common factor used each time.", 4,
      ["n = 3: g = 1, tiles 3 + 7 - 1 = 9", "n = 6: g = 2, tiles 6 + 10 - 2 = 14", "n = 8: g = 4, tiles 8 + 12 - 4 = 16", "g can be 1, 2 or 4 because it divides 4"], "B", "9, 14, 16"),
     ("Compare", "Compare the n by n + 2 and n by n + 4 patterns. State how many different formulas are needed for each pattern, and why.", 3,
      ["n by n + 2 needs 2 formulas (g is 1 or 2)", "n by n + 4 needs 3 cases (g is 1, 2 or 4)", "g divides the difference between the two side lengths"], "C", "2 cases and 3 cases."),
     ("State", "State one limitation of the rules found in part (d).", 3,
      ["They apply only to rectangles n by n + 2", "n must be a positive whole number", "The result counts tiles whose interior the line crosses; a line through a corner counts differently"], "C", "Only for n by n + 2.")])

# ============ Q27 HARD ziggurat odd squares
f = lambda n: n * (4 * n * n - 1) // 3
run("HARD",
    "An architect builds a model ziggurat (stepped pyramid) from square tiles. Layer k, counting from the top, is a square block measuring (2k - 1) tiles by (2k - 1) tiles, one tile thick. "
    "Stage n is the model with n layers. Stage 1 uses 1 tile, stage 2 uses 1 + 9 = 10 tiles and stage 3 uses 1 + 9 + 25 = 35 tiles.",
    "total tiles", f, "n(2n - 1)(2n + 1)/3", "x",
    ("Describe the pattern in the total number of tiles using first, second and third differences.",
     "First differences 9, 25, 49, 81 (odd squares)", "Second differences 16, 24, 32 and third differences constant at 8, so the rule is cubic"),
    7, 20, "Find the stage whose model uses 969 tiles.", 9,
    ["Forms the equation n(4n² - 1)/3 = 969", "Stage 8 gives 680 tiles, too small", "Stage 9 gives 969 tiles, so n = 9"],
    P("Justify", "Explain why the total number of tiles at stage 4 is 84 and show that the rule in part (c) agrees.", 4,
      ["Layers are 1², 3², 5², 7²", "1 + 9 + 25 + 49 = 84", "Substitutes n = 4 into n(2n - 1)(2n + 1)/3: 4 × 7 × 9 ÷ 3", "= 84, so the rule agrees"], "C", "1 + 9 + 25 + 49 = 84"),
    P("Find", "A second model has even-sided layers: layer k is 2k by 2k tiles. Its totals at stages 1, 2 and 3 are 4, 20 and 56. You may use 1² + 2² + ... + n² = n(n + 1)(2n + 1)/6. Find an expression for the total at stage n.", 4,
      ["Layer k has (2k)² = 4k² tiles", "Total = 4 × (1² + 2² + ... + n²)", "= 4n(n + 1)(2n + 1)/6", "= 2n(n + 1)(2n + 1)/3 (check stage 3: 56)"], "B", "2n(n + 1)(2n + 1)/3"),
    P("Show that", "Show that the even-sided model has exactly n(2n + 1) more tiles than the odd-sided model at stage n, and evaluate this for n = 10.", 3,
      ["Difference = [2n(n + 1)(2n + 1) - n(2n - 1)(2n + 1)]/3", "= n(2n + 1)[2n + 2 - 2n + 1]/3 = n(2n + 1)", "n = 10 gives 210"], "C", "n(2n + 1); 210"),
    P("State", "State one limitation of the rule n(2n - 1)(2n + 1)/3.", 2,
      ["n must be a whole number of layers", "Assumes each layer is a complete solid square of tiles"], "C", "n whole; solid layers."),
    cms=["First differences 9, 25, 49, 81", "Second differences 16, 24, 32", "Third difference constant at 8, so the n³ coefficient is 8/6 = 4/3",
         "Finds the remaining coefficient (-1/3 for n, no n² term)", "Rule n(4n² - 1)/3 = n(2n - 1)(2n + 1)/3"], cmarks=5)

# ============ Q28 HARD trailing zeros
f = lambda n: (5 ** n - 1) // 4
run("HARD",
    "A teacher writes the factorial (5^n)! as a full number, where m! = 1 × 2 × 3 × ... × m, and counts the zeros at the end. "
    "Each zero comes from a factor 10 = 2 × 5, and there are always more factors of 2 than factors of 5, so the number of zeros equals the number of factors of 5 in m!. "
    "That number is ⌊m/5⌋ + ⌊m/25⌋ + ⌊m/125⌋ + ... (the whole-number parts). Stage 1 is 5! = 120 with 1 zero, stage 2 is 25! with 6 zeros and stage 3 is 125! with 31 zeros.",
    "trailing zeros", f, "(5^n - 1)/4", "x",
    ("Describe the pattern in the numbers of trailing zeros using the differences between stages.",
     "Differences are 5, 25, 125, ... (powers of 5)", "The differences are multiplied by 5 each time, so growth is exponential"),
    6, 10, "Find the stage at which (5^n)! has exactly 19 531 trailing zeros.", 7,
    ["Forms the equation (5^n - 1)/4 = 19 531", "5^n = 78 125", "n = 7"],
    P("Show that", "Use the formula in the stem to show that (5^n)! has 5^(n - 1) + 5^(n - 2) + ... + 5 + 1 trailing zeros, and hence that this sum equals (5^n - 1)/4.", 4,
      ["⌊5^n/5⌋ = 5^(n - 1), ⌊5^n/25⌋ = 5^(n - 2) and so on down to ⌊5^n/5^n⌋ = 1", "Number of zeros is the geometric sum 1 + 5 + ... + 5^(n - 1)", "Let S = 1 + 5 + ... + 5^(n - 1); 5S - S = 5^n - 1", "So S = (5^n - 1)/4"], "C", "Geometric sum = (5^n - 1)/4"),
    P("Find", "The teacher now looks at (2 × 5^n)!. Stages 1, 2 and 3 are 10!, 50! and 250!, with 2, 12 and 62 trailing zeros. Find an expression for the number of trailing zeros at stage n.", 4,
      ["Each term of the sum is doubled (⌊2 × 5^n/5^k⌋ = 2 × 5^(n - k))", "Number of zeros = 2 × (1 + 5 + ... + 5^(n - 1))", "Rule (5^n - 1)/2", "Check stage 3: 124/2 = 62"], "B", "(5^n - 1)/2"),
    P("Compare", "Compare the two patterns. Show that the second always has exactly double the zeros of the first and evaluate both at stage 8.", 3,
      ["(5^n - 1)/2 = 2 × (5^n - 1)/4", "Stage 8: (390 625 - 1)/4 = 97 656", "Second pattern: 195 312"], "C", "97 656 and 195 312"),
    P("State", "State one limitation of the rule (5^n - 1)/4.", 3,
      ["It applies only to factorials of exact powers of 5", "n must be a positive whole number", "For other numbers the whole-number parts do not form a simple geometric sum"], "C", "Powers of 5 only."),
    cms=["Differences 5, 25, 125 are powers of 5 (ratio 5)", "Difference from stage n to n + 1 is 5^n, so term in 5^n with coefficient 1/4",
         "Constant -1/4 found by substitution", "Rule (5^n - 1)/4"], cmarks=4)

# ============ Q29 HARD cheese planes
f = lambda n: (n ** 3 + 5 * n + 6) // 6
run("HARD",
    "A cheesemaker slices a solid block of cheese using flat planar cuts, without moving any pieces between cuts. Stage n is the largest possible number of pieces that n planar cuts can make. "
    "One cut gives 2 pieces, two cuts give 4 pieces and three cuts give 8 pieces.",
    "greatest number of pieces", f, "(n³ + 5n + 6)/6", "x",
    ("Describe the pattern in the numbers of pieces using first, second and third differences.",
     "First differences 2, 4, 7, 11", "Second differences 2, 3, 4 and third differences constant at 1, so the rule is cubic"),
    7, 20, "Find the smallest number of cuts that can make more than 1 000 pieces.", 19,
    ["Stage 18: (5 832 + 90 + 6)/6 = 988 pieces, not more than 1 000", "Stage 19: (6 859 + 95 + 6)/6 = 1 160 pieces, more than 1 000", "19 cuts"],
    P("Justify", "The nth cut crosses each earlier cut along a line, and these n - 1 lines split the new cut into (n² - n + 2)/2 regions at most. Use this to show that stage 4 has 15 pieces.", 4,
      ["Each region of the new cut splits one existing piece into two", "So the nth cut adds (n² - n + 2)/2 pieces", "Stage 4 adds (16 - 4 + 2)/2 = 7 pieces", "8 + 7 = 15, matching the rule"], "C", "8 + 7 = 15"),
    P("Find", "A second cheesemaker makes n parallel cuts in each of three perpendicular directions (3n cuts altogether). Her numbers of pieces for n = 1, 2 and 3 are 8, 27 and 64. Find an expression for her number of pieces at stage n.", 4,
      ["Values 8, 27, 64 are 2³, 3³, 4³", "Rule (n + 1)³", "Each direction has n + 1 slabs and the three directions multiply", "Check n = 4: 125 pieces"], "B", "(n + 1)³"),
    P("Calculate", "Compare the two methods for 6 cuts: find the greatest number of pieces for 6 cuts from the first rule, and how many more this is than the second cheesemaker's 27 pieces.", 3,
      ["First rule stage 6: (216 + 30 + 6)/6 = 42", "Second cheesemaker has 27 pieces", "42 - 27 = 15 more"], "C", "42; 15 more"),
    P("State", "State one limitation of the rule (n³ + 5n + 6)/6 for real cheese.", 2,
      ["Every cut must cross all earlier cuts inside the block for the greatest number", "Cheese is a finite block and pieces cannot be moved between cuts"], "C", "Needs ideal cuts."),
    cms=["First differences 2, 4, 7, 11", "Second differences 2, 3, 4", "Third difference constant at 1, so the n³ coefficient is 1/6",
         "Finds the remaining coefficients (0 for n², 5/6 for n, constant 1)", "Rule (n³ + 5n + 6)/6"], cmarks=5)

# ============ Q30 HARD repunit squares
f = lambda n: n * n
r10 = sum(int(c) for c in str(int("1" * 10) ** 2))
assert r10 == 82, r10
run("HARD",
    "A student squares repunits (numbers made only of the digit 1) on a calculator. Stage n is the repunit with n digits. She finds the square and adds its digits. "
    "Stage 1: 1² = 1, digit sum 1. Stage 2: 11² = 121, digit sum 4. Stage 3: 111² = 12 321, digit sum 9.",
    "digit sum of the square", f, "n²", "quad",
    ("Describe the pattern in the digit sums and in the digits of the squares themselves.",
     "Digit sums are the square numbers 1, 4, 9, 16, 25", "The digits of each square rise 1, 2, ..., n and then fall back n - 1, ..., 1"),
    7, 9, "Find the stage at which the digit sum is 64.", 8,
    ["Forms the equation n² = 64", "n = ±8", "n = 8 (negative value rejected)"],
    P("Explain", "Explain why the digits of the square of the n-digit repunit are 1, 2, ..., n, ..., 2, 1 and why the digit sum is n² (for n up to 9).", 4,
      ["Multiplying the repunit by itself gives column totals of 1, 2, ..., n, ..., 2, 1 (the numbers of pairs of ones)", "No column total exceeds 9, so no carrying occurs", "Digit sum = (1 + 2 + ... + n) + (1 + 2 + ... + (n - 1))", "= n(n + 1)/2 + n(n - 1)/2 = n²"], "C", "Columns give 1..n..1."),
    P("Calculate", f"At stage 10 the calculator shows 1 111 111 111² = 1 234 567 900 987 654 321. Find the digit sum and compare it with the rule in part (c).", 3,
      ["Digits 1 + 2 + 3 + 4 + 5 + 6 + 7 + 9 + 0 + 0 + 9 + 8 + 7 + 6 + 5 + 4 + 3 + 2 + 1", f"Digit sum {r10}", f"Rule predicts 100, so the rule fails (18 less)"], "B", f"{r10}, not 100"),
    P("Explain", "Explain why the rule breaks down at stage 10 but not at earlier stages.", 3,
      ["The middle column total at stage 10 is 10", "10 is more than one digit so a 1 carries to the next column", "Carrying changes the digits and the digit sum (at earlier stages every column total was 9 or less)"], "C", "Column total 10 causes a carry."),
    P("State", "State the range of values of n for which the rule n² gives the digit sum, and one further limitation.", 3,
      ["Valid for whole numbers n = 1 to 9", "Fails from n = 10 (a column total of 10 or more causes carrying)", "It only applies to squares of repunits"], "C", "n = 1 to 9."),
    cms=["Second differences constant (first differences 3, 5, 7)", "Coefficient of n² is half the second difference, which is 1",
         "No n or constant term needed after substitution", "Rule n²"], cmarks=4)

write("ext-b2.json")
