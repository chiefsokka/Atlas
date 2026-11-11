import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write

SUBJ = "Extended Mathematics"
TASK = "B-INVESTIGATION"
TOPIC_IP = "Investigating patterns (Criterion B)"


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


def first_n(cond, start=1):
    n = start
    while not cond(n):
        n += 1
        assert n < 10000
    return n


def P(cmd, text, marks, lines, crit, ans):
    return (cmd, text, marks, lines, crit, ans)


def run(topic, diff, intro, qname, f, rule, ctype, pw, vs, L, skind, stext, n0, g, h, i, j,
        dp=0, ctext=None, cms=None, cmarks=None, fms=None, gc=None, calc=False, fcmd="Determine", lcmd="Use"):
    hdr = "Stage n | 1 | 2 | 3 | 4 | 5"
    r1 = f"{qname[0].upper() + qname[1:]} | " + " | ".join(fmt(f(k), dp) for k in (1, 2, 3)) + " | ? | ?"
    ctx = intro.strip() + "\n" + hdr + "\n" + r1
    parts = []
    parts.append(part("Complete", f"Complete the table for stages 4 and 5 by writing down the {qname} in each.", 2,
                      [f"Stage 4: {fmt(f(4), dp)}", f"Stage 5: {fmt(f(5), dp)}"], "B",
                      f"Stage 4 = {fmt(f(4), dp)}, stage 5 = {fmt(f(5), dp)}"))
    parts.append(part("Describe", pw[0], 2, [pw[1], pw[2]], "B", pw[1]))
    if ctype == "lin":
        d = f(2) - f(1)
        c0 = f(1) - d
        lines = [f"Common difference {fmt(d, dp)} identified", f"Rule contains {fmt(d, dp)}n (term in n)",
                 f"Constant found by substitution ({fmt(c0, dp)})", f"Rule: {rule}"]
        cm = 3
    elif ctype == "quad":
        lines = ["Second differences constant (first differences not constant)", "Coefficient of n² is half the second difference",
                 "Finds remaining coefficients using the stages", f"Rule: {rule}"]
        cm = 4
    elif ctype == "exp":
        lines = ["Constant ratio between consecutive terms identified", "Rule of the form a × r^(n-1) or a × r^n",
                 "Correct value of a", f"Rule: {rule}"]
        cm = 3
    else:
        raise ValueError
    if cms:
        lines = cms
    cm = cmarks or cm
    ctxt = ctext or f"Find an expression, in terms of n, for the {qname} in stage n."
    parts.append(part("Find", ctxt, cm, fit(lines, cm), "B", rule))
    parts.append(part("Show that", f"A further stage, stage {vs}, is checked and the {qname} there is found to be {fmt(f(vs), dp)}. "
                      f"Show that your rule in part (c) agrees with this count.", 2,
                      [f"Substitutes n = {vs} into the rule", f"Obtains {fmt(f(vs), dp)}, so the rule is consistent"], "B",
                      f"Rule gives {fmt(f(vs), dp)}"))
    parts.append(part(lcmd, f"Use your rule to predict the {qname} in stage {L}.", 2,
                      [f"Substitutes n = {L}", f"{fmt(f(L), dp)} (accept ECF from an incorrect rule in (c))"], "B", f"{fmt(f(L), dp)}"))
    if skind == "lin":
        fl = [f"Sets up equation: {rule} = {fmt(f(n0), dp)}", "Rearranges correctly", f"n = {n0}"]
        fmk = 3
    elif skind == "quad":
        fl = [f"Equation: rule = {fmt(f(n0), dp)}", "Rearranges to a quadratic equal to zero", "Factorises or uses the formula correctly",
              f"n = {n0} (negative root rejected)"]
        fmk = 4
    else:
        fl = ["Sets up an equation or inequality for the stated condition", f"Tests stage {n0 - 1}: value {fmt(f(n0 - 1), dp)}",
              f"Tests stage {n0}: value {fmt(f(n0), dp)}, so n = {n0}"]
        fmk = 3
    if fms:
        fl = fms
        fmk = len(fms) if len(fms) <= 5 else 5
    parts.append(part(fcmd, stext, fmk, fit(fl, fmk), "B", f"Stage {n0}"))
    for p in (g, h, i, j):
        cmd, text, marks, lines, crit, ans = p
        parts.append(part(cmd, text, marks, fit(lines, marks), crit, ans))
    tot = sum(p["marks"] for p in parts)
    assert 28 <= tot <= 33, (tot, intro[:50])
    PP(SUBJ, TASK, topic=topic, diff=diff, context=ctx, parts=parts, global_context=gc, calc=calc)


# ================================================================ Q1 EASY matchstick streets
f = lambda n: 5 * n + 1
n0 = 25
run(TOPIC_IP, "EASY",
    "Lina builds toy streets from matchsticks. Stage n is a row of n identical houses. Each house is a square with a triangular roof made of two matchsticks on top, "
    "and neighbouring houses share the wall between them. Stage 1 is one house (a square plus a roof). Stage 2 is two houses side by side sharing one wall.",
    "matchsticks", f, "5n + 1", "lin",
    ("Describe how the number of matchsticks changes from one stage to the next.",
     "Number of matchsticks increases by 5 each stage", "Recognises constant (linear) growth, e.g. each new house adds five matchsticks"),
    6, 40, "lin", f"Lina has exactly {f(n0)} matchsticks. Find the number of houses in the longest street she can build using all of them.", n0,
    P("Justify", "Explain, by considering what is added when one more house is attached, why your rule in part (c) is correct.", 4,
      ["First house needs 6 matchsticks", "Each extra house adds a floor, a ceiling and a side wall (the shared wall is already there)", "...and two roof sticks, so 5 more matchsticks",
       "Total = 6 + 5(n - 1) = 5n + 1"], "C", "6 + 5(n - 1) = 5n + 1"),
    P("Find", "Lina now builds blocks without roofs. Stage n is a 2 by n grid of squares (two rows of n squares). Stage 1 uses 7 matchsticks, stage 2 uses 12 and stage 3 uses 17. "
      "Find an expression for the number of matchsticks in stage n of this new pattern.", 5,
      ["Common difference 5 identified", "Term 5n", "Constant found by substitution", "Rule 5n + 2", "Checks with stage 3: 17"], "B", "5n + 2"),
    P("Compare", "Compare the rules 5n + 1 and 5n + 2. Explain why the gradient is the same but the constants differ.", 3,
      ["Both patterns add 5 matchsticks for each extra column", "Gradient is 5 in both", "Constants differ because the starting shapes differ (7 and 6 matchsticks at stage 1)"], "C",
      "Each extra column adds 5 in both; starting shapes differ."),
    P("State", "State one limitation of the rule 5n + 1 for describing real streets of matchsticks.", 2,
      ["n must be a positive whole number (cannot have part of a house)", "Assumes identical houses sharing walls with no gaps"], "C",
      "n a whole number >= 1; identical houses assumed."))

# ================================================================ Q2 EASY pool border
f = lambda n: 4 * n + 4
n0 = 20
run("Algebra", "EASY",
    "A hotel has square plunge pools. Stage n is a pool measuring n metres by n metres, surrounded by a one-metre-wide border laid with 1 m by 1 m paving slabs. "
    "Stage 1 is a 1 m by 1 m pool with 8 slabs around it. The slabs touch the pool and meet at the corners.",
    "slabs in the border", f, "4n + 4", "lin",
    ("Describe how the number of border slabs changes as the side of the pool increases by 1 metre.",
     "The number of border slabs goes up by 4 each time", "Linear pattern with constant difference 4 (one extra slab along each side)"),
    7, 50, "lin", f"A pool needs {f(n0)} slabs in its border. Find the side length of this pool.", n0,
    P("Show that", "Show that the number of slabs in the border of stage n can be written as (n + 2)² - n². Hence show that this simplifies to your rule in part (c).", 4,
      ["Outer square has side n + 2 slabs, so (n + 2)² slabs altogether", "Inner pool is n² slab-sized squares", "Border = (n + 2)² - n²", "Expands: n² + 4n + 4 - n² = 4n + 4"], "C",
      "(n+2)² - n² = 4n + 4"),
    P("Find", "Another hotel uses a border two metres wide, made of 1 m by 1 m slabs, around the same n by n pool. Stage 1 now needs 24 slabs, stage 2 needs 32 and stage 3 needs 40. "
      "Find an expression for the number of slabs in stage n of this pattern.", 4,
      ["Common difference 8", "Term 8n", "Constant 16", "Rule 8n + 16"], "B", "8n + 16"),
    P("Justify", "A manager claims that a two-metre border always needs exactly double the slabs of a one-metre border. Is this correct? Use both rules to justify your answer.", 3,
      ["Double of 4n + 4 is 8n + 8", "The two-metre rule is 8n + 16, which is 8 more", "Claim is incorrect (the extra slabs are in the corners)"], "C",
      "Not correct: 2(4n + 4) = 8n + 8 differs from 8n + 16 by 8."),
    P("State", "State one assumption made when using the rule 4n + 4 to order slabs for a pool.", 3,
      ["n is a whole number of metres", "Slabs are exactly 1 m by 1 m", "No cutting or wastage is allowed for"], "C",
      "n whole; exact square slabs; no wastage."))

# ================================================================ Q3 EASY hexagon chain perimeter
f = lambda n: 8 * n + 4
n0 = 25
run(TOPIC_IP, "EASY",
    "A designer makes bee-themed brooches. Stage n is a straight chain of n regular hexagons, each with side length 2 cm. Neighbouring hexagons are joined along one whole edge, "
    "so the brooch is a single row. The designer wants to know the length of the outline (the perimeter) of each brooch.",
    "perimeter (cm)", f, "8n + 4", "lin",
    ("Describe the pattern in the perimeters of the chains.",
     "Perimeter increases by 8 cm for each extra hexagon", "Linear growth: constant difference 8, starting from 12 cm for one hexagon"),
    8, 60, "lin", f"A brooch has a perimeter of {f(n0)} cm. How many hexagons does it contain?", n0,
    P("Justify", "Explain why each extra hexagon adds 8 cm to the perimeter, by considering the sides of the new hexagon on the outside and the sides that become hidden.", 4,
      ["A new hexagon has 6 sides of 2 cm", "One of its sides is joined to the chain and hidden", "One side of the old chain end is also hidden", "Net gain 6 - 2 = 4 sides of 2 cm, which is 8 cm"], "C",
      "Adds 6 sides, hides 2: net 4 sides = 8 cm."),
    P("Find", "The designer also makes chains of regular pentagons with side length 2 cm, joined edge to edge in a row. Stage 1 has perimeter 10 cm, stage 2 has 16 cm and stage 3 has 22 cm. "
      "Find an expression for the perimeter of stage n of the pentagon chain.", 5,
      ["Common difference 6", "Term 6n", "Constant 4", "Rule 6n + 4", "Checks with stage 3: 22"], "B", "6n + 4"),
    P("Comment", "Compare the two rules. For which stages does the pentagon chain have the shorter perimeter? Give a reason for your answer.", 3,
      ["Hexagon gradient 8 is greater than pentagon gradient 6", "8n + 4 is greater than 6n + 4 for all n > 0", "Pentagon chain is shorter at every stage; the gap 2n grows"], "C",
      "Shorter for every n; difference is 2n cm."),
    P("State", "State one limitation of using the rule 8n + 4 for a chain that is bent into a curve instead of a straight row.", 2,
      ["Hexagons would no longer meet along full edges in a straight line", "The perimeter would change, so the rule no longer holds"], "C",
      "Rule only works for a straight chain joined along whole edges."))

# ================================================================ Q4 MEDIUM handshakes
f = lambda n: n * (n + 1) // 2
n0 = 14
run("Sequences and series", "MEDIUM",
    "At a chess club, stage n is a meeting of n + 1 members. Before play begins, every pair of members shakes hands exactly once. Stage 1 is two members, stage 2 is three members and stage 3 is four members.",
    "handshakes", f, "n(n + 1)/2", "quad",
    ("Describe the pattern in the numbers of handshakes using the differences between consecutive stages.",
     "Differences are 2, 3, 4, 5, ... (increase by 1 each time)", "Second difference constant (1), so growth is quadratic, not linear"),
    6, 40, "quad", f"Form and solve an equation to find the stage in which there are {f(n0)} handshakes.", n0,
    P("Justify", "Explain why the number of handshakes at stage n is n(n + 1)/2, referring to the number of members and the number of people each member greets.", 3,
      ["There are n + 1 members", "Each shakes hands with n others, giving n(n + 1) counts", "Each handshake is counted twice, so divide by 2"], "C", "(n + 1) × n ÷ 2"),
    P("Find", "At a rival club every pair of members plays two games, one with each colour. For stages 1, 2 and 3 the numbers of games are 2, 6 and 12. Find a rule for the number of games in stage n.", 4,
      ["Games are double the number of pairs", "Rule 2 × n(n + 1)/2", "Simplifies to n(n + 1) (accept n² + n)", "Checks with stage 3: 12"], "B", "n(n + 1)"),
    P("Comment", "Compare the two rules, and hence find the number of games played at the rival club in the stage where the chess club has 105 handshakes.", 3,
      ["Games are always double the handshakes", "105 handshakes corresponds to stage 14", "Games = 14 × 15 = 210"], "C", "210 games"),
    P("State", "State one limitation of the handshake rule when applied to a real meeting.", 3,
      ["Assumes everyone shakes hands with every other member", "Assumes each pair shakes hands exactly once", "Assumes n is a positive whole number"], "C",
      "All pairs shake once; n whole."))

# ================================================================ Q5 MEDIUM diagonals
f = lambda n: (n + 2) * (n - 1) // 2
n0 = 12
run("Sequences and series", "MEDIUM",
    "A surveyor studies straight lines joining corners of regular polygon plots. A diagonal joins two corners that are not next to each other. Stage n is a regular polygon with n + 2 sides: "
    "stage 1 is a triangle, stage 2 a square and stage 3 a pentagon.",
    "diagonals", f, "(n + 2)(n - 1)/2", "quad",
    ("State the pattern in the differences between the numbers of diagonals in consecutive stages.",
     "Differences are 2, 3, 4, ... (increase by 1 each stage)", "Second difference constant at 1, so the rule is quadratic"),
    6, 48, "quad", f"Form and solve an equation to find the stage whose polygon has {f(n0)} diagonals.", n0,
    P("Justify", "Show how the rule (n + 2)(n - 1)/2 comes from the fact that each corner joins to n - 1 other corners by a diagonal.", 4,
      ["Polygon has n + 2 corners", "From each corner there are n + 2 - 3 = n - 1 diagonals (not to itself or its two neighbours)", "Total (n + 2)(n - 1) counts each diagonal twice", "Divide by 2"], "C",
      "(n + 2)(n - 1)/2"),
    P("Find", "The surveyor now counts every straight segment joining two corners, including the sides. Stages 1, 2 and 3 have 3, 6 and 10 segments. Find a rule for the total number of segments in stage n.", 4,
      ["Number of sides is n + 2", "Total = diagonals + sides = (n + 2)(n - 1)/2 + (n + 2)", "Simplifies to (n + 2)(n + 1)/2", "Verifies with stage 3: 10"], "B", "(n + 2)(n + 1)/2"),
    P("Explain", "Explain why the difference between the total number of segments and the number of diagonals is always n + 2.", 3,
      ["Total segments minus diagonals leaves the sides", "The polygon at stage n has n + 2 sides", "So the difference is n + 2 at every stage"], "C",
      "The difference is the number of sides, n + 2."),
    P("State", "State a limitation of the rule for diagonals.", 3,
      ["Valid only for whole n >= 1 (polygons with at least 3 sides)", "Assumes a convex polygon so every diagonal lies inside", "Counts straight diagonals only"], "C",
      "n whole >= 1; convex polygon assumed."))

# ================================================================ Q6 EASY staircase patio
f = lambda n: 8 * n
n0 = 19
run(TOPIC_IP, "EASY",
    "A garden designer builds staircase-shaped patios from square slabs of side 2 cm in a scale model. Stage n has n rows: the top row has 1 slab, the next row 2 slabs, and so on down to n slabs "
    "in the bottom row. Rows are left-aligned with no gaps. The designer first measures the perimeter of each patio.",
    "perimeter (cm)", f, "8n", "lin",
    ("State what happens to the perimeter when a new bottom row is added.",
     "Perimeter increases by 8 cm each stage", "Perimeter is proportional to the stage number (constant increase)"),
    5, 60, "lin", f"A model patio has perimeter {f(n0)} cm. Which stage is it?", n0,
    P("Justify", "Explain why the staircase has the same perimeter as an n by n square of 2 cm slabs. Hence show that your rule is correct.", 4,
      ["Horizontal edges of the staircase add up to the top and bottom of an n by n square (n slab-lengths each)", "Vertical edges add up to n slab-lengths on each side",
       "So 4n slab sides altogether", "Each side is 2 cm, so perimeter = 8n cm"], "C", "4n sides of 2 cm = 8n cm"),
    P("Find", "The designer also records the area of each patio in cm². Stage 1 has area 4 cm², stage 2 has 12 cm² and stage 3 has 24 cm². Find a rule for the area of stage n.", 5,
      ["Numbers of slabs 1, 3, 6 are triangular numbers (second difference constant)", "Slabs = n(n + 1)/2", "Area = 4 × n(n + 1)/2", "Simplifies to 2n(n + 1) (accept 2n² + 2n)", "Checks with stage 3 gives 24"], "B", "2n² + 2n"),
    P("Compare", "Compare the perimeter rule and the area rule. For which stages is the numerical value of the area greater than the numerical value of the perimeter?", 3,
      ["Sets up 2n(n + 1) > 8n", "Solves n + 1 > 4, so n > 3", "Equal at stage 3 (24 and 24); area greater from stage 4 onwards"], "C",
      "From stage 4 onwards (equal at stage 3)."),
    P("State", "State one reason the model rules may not match a real patio.", 2,
      ["Real slabs may have gaps or different sizes", "Rules apply only to whole numbers of rows of identical slabs"], "C", "Gaps and non-identical slabs; n whole."))

# ================================================================ Q7 HARD shaded triangles
f = lambda n: 3 ** (n - 1)
n0 = 8
area = lambda n: 64 * 0.75 ** (n - 1)
na = first_n(lambda n: area(n) < 5)
run("Functions and graphs", "HARD",
    "An artist makes a triangle design. Stage 1 is a shaded equilateral triangle of area 64 cm². To make stage 2 she joins the midpoints of its sides and un-shades the central triangle, "
    "leaving three shaded triangles. To make every later stage she repeats this on each shaded triangle.",
    "shaded triangles", f, "3^(n - 1)", "exp",
    ("Describe how the number of shaded triangles changes from one stage to the next.",
     "Number is multiplied by 3 each stage", "Exponential growth: geometric sequence with ratio 3 starting at 1"),
    6, 12, "t", f"Find the stage that has {f(n0)} shaded triangles.", n0,
    P("Justify", "Use what happens to a single shaded triangle to explain why the number of shaded triangles is multiplied by 3 at each stage, and why this gives the rule in part (c).", 4,
      ["Each shaded triangle is divided into 4 equal triangles by joining the midpoints", "The central one is un-shaded so 3 remain shaded", "Every shaded triangle is replaced by 3, so the total is multiplied by 3", "Starting from 1 triangle, n - 1 multiplications by 3 give 3^(n - 1)"], "C",
      "Each shaded triangle gives 3 shaded triangles."),
    P("Find", "At each new stage every shaded triangle has one quarter of the area of those in the previous stage. Find an expression for the total shaded area in cm² in stage n, "
      f"and hence the first stage in which the shaded area is less than 5 cm².", 5,
      ["Area of one shaded triangle at stage n is 64 × (1/4)^(n - 1)", "Total area = 3^(n - 1) × 64 × (1/4)^(n - 1)", "Simplifies to 64 × (3/4)^(n - 1)",
       f"Tests stage {na - 1}: {area(na - 1):.2f} cm², not less than 5", f"Stage {na}: {area(na):.2f} cm² < 5, so n = {na}"], "B",
      f"64(3/4)^(n - 1); stage {na}"),
    P("Explain", "Explain why the number of shaded triangles keeps increasing while the shaded area keeps decreasing. Refer to both rules.", 3,
      ["Number rule has ratio 3, which is greater than 1, so it grows", "Area rule has ratio 3/4, which is less than 1, so it shrinks", "Each triangle is 1/4 of the old area but there are 3 of them, so total area is 3/4 of the previous stage"], "C",
      "Ratio 3 versus ratio 3/4."),
    P("State", "State one limitation of the area model when it is applied to the real artwork.", 2,
      ["The area never reaches zero mathematically but triangles become too small to draw", "Rule assumes perfectly drawn midpoints and equal triangles"], "C",
      "Triangles become too small to draw; idealised geometry."))

# ================================================================ Q8 HARD cube pyramid
f = lambda n: n * (n + 1) * (2 * n + 1) // 6
n0 = 10
run("Algebra", "HARD",
    "A shop displays oranges as a square-based pyramid, represented here by cubes. Stage n has n layers: the top layer is 1 cube, the layer below is a 2 by 2 square of cubes, the next is 3 by 3, "
    "and so on until the bottom layer is n by n. Stages 1, 2 and 3 use 1, 5 and 14 cubes.",
    "cubes in the pyramid", f, "n(n + 1)(2n + 1)/6", "quad",
    ("Describe the pattern in the differences between the numbers of cubes in consecutive stages.",
     "Differences are 4, 9, 16, 25, ...", "Differences are the square numbers (the layer added), so the rule is not quadratic (second differences are not constant)"),
    6, 20, "t", f"Use trial and improvement to find the stage which has {f(n0)} cubes.", n0,
    P("Show that", "Show that the rule n(n + 1)(2n + 1)/6 satisfies f(n) - f(n - 1) = n², where f(n) is the number of cubes in stage n. Explain why this difference must equal n².", 5,
      ["Stage n adds a bottom layer of n by n cubes, so the difference is n²", "f(n) - f(n - 1) = n(n + 1)(2n + 1)/6 - (n - 1)n(2n - 1)/6", "Takes out the common factor n/6: n[(2n² + 3n + 1) - (2n² - 3n + 1)]/6",
       "= n × 6n/6", "= n²"], "C", "Difference = n²"),
    P("Find", "A second display has rectangular layers: the top layer is 1 by 2, the next is 2 by 3, then 3 by 4, and so on, with n layers at stage n. Show that the number of cubes at stage n equals the pyramid rule plus n(n + 1)/2, "
      "and that this simplifies to n(n + 1)(n + 2)/3.", 5,
      ["Layer k has k(k + 1) = k² + k cubes", "Total = sum of k² + sum of k", "= n(n + 1)(2n + 1)/6 + n(n + 1)/2", "Common factor n(n + 1)[(2n + 1) + 3]/6", "= n(n + 1)(2n + 4)/6 = n(n + 1)(n + 2)/3"], "B",
      "n(n + 1)(n + 2)/3"),
    P("Evaluate", "Find the ratio (cubes for rectangular display) : (cubes for square-based display) at stage 20, correct to 2 decimal places. Comment on what happens to this ratio as n becomes very large.", 3,
      [f"Stage 20: rectangular {20*21*22//3}, square {f(20)}", f"Ratio = {20*21*22/3/f(20):.2f}", "For large n both rules behave like n³/3, so the ratio tends to 1 (the extra n(n + 1)/2 becomes negligible)"], "C",
      f"{20*21*22/3/f(20):.2f}; tends to 1"),
    P("State", "State one limitation of both rules for a real fruit display.", 2,
      ["n must be a whole number of layers", "Real oranges are spheres so they do not stack as exact cubes"], "C", "n whole; spheres are not cubes."),
    cmarks=4, cms=["Writes f(n) = n(n + 1)(an + b)/6", "Uses stage 1: 2(a + b)/6 = 1, so a + b = 3", "Uses stage 2: 6(2a + b)/6 = 5, so 2a + b = 5", "a = 2, b = 1, so rule n(n + 1)(2n + 1)/6"],
    ctext="The rule has the form f(n) = n(n + 1)(an + b)/6. Use stages 1 and 2 to find a and b, and hence write the rule for stage n.")

# ================================================================ Q9 MEDIUM number grid blocks
f = lambda n: 44 * n - 18
n0 = 8
run("Algebra", "MEDIUM",
    "A teacher prints the numbers 1 to 100 in a grid with 10 rows and 10 columns: row 1 is 1 to 10, row 2 is 11 to 20, and so on. Stage n is a 2 by 2 block of four numbers whose top-left corner "
    "is the number in row n and column n (the diagonal). Stage 1 is 1, 2, 11, 12.",
    "sum of the four numbers", f, "44n - 18", "lin",
    ("Describe how the sum of the four numbers changes from one stage to the next.",
     "The sum increases by 44 each stage", "Linear pattern, constant difference 44 (the block moves 11 places along the diagonal)"),
    6, 9, "lin", f"The sum of the four numbers in one block is {f(n0)}. Find the stage of this block.", n0,
    P("Show that", "Let the top-left number of a block be a. Show that the sum of its four numbers is 4a + 22. Hence show that a = 11n - 10 for the diagonal at stage n, and that the sum is 44n - 18.", 4,
      ["Other numbers are a + 1, a + 10 and a + 11", "Sum = 4a + 22", "Diagonal numbers go 1, 12, 23, ... so a = 11n - 10", "4(11n - 10) + 22 = 44n - 18"], "C", "4a + 22 = 44n - 18"),
    P("Find", "A 3 by 3 block is taken instead, with the same top-left corner at row n, column n. Stages 1, 2 and 3 have sums 108, 207 and 306. Find a rule for the sum at stage n, in terms of n.", 5,
      ["Common difference 99", "Term 99n", "Constant 9", "Rule 99n + 9", "Algebraic check: sum = 9a + 99, so 9(11n - 10) + 99 = 99n + 9"], "B", "99n + 9"),
    P("Explain", "Explain why the gradient is 44 for the 2 by 2 block and 99 for the 3 by 3 block. Hence find the difference between the 3 by 3 and 2 by 2 sums at stage 7.", 3,
      ["Each stage moves every number up by 11", "Gradient = number of cells × 11: 4 × 11 = 44 and 9 × 11 = 99", f"Difference = (99×7+9) - (44×7-18) = 702 - 290 = {702-290}"], "C", f"{702-290}"),
    P("State", "State the largest stage for which each rule can be used on this grid. Give a reason.", 2,
      ["2 by 2 block: stage 9 (needs row n + 1 and column n + 1 inside the 10 by 10 grid)", "3 by 3 block: stage 8 (n + 2 must be at most 10)"], "C", "Stage 9 and stage 8."))

# ================================================================ Q10 MEDIUM pizza cuts
f = lambda n: (n * n + n + 2) // 2
n0 = 12
run("Sequences and series", "MEDIUM",
    "A chef cuts a large circular flatbread with straight cuts from edge to edge. Stage n is the largest number of pieces that can be made using n cuts, if every cut crosses all the earlier cuts "
    "and no three cuts meet at one point. One cut makes 2 pieces, two cuts make 4 pieces, three cuts make 7 pieces.",
    "pieces", f, "(n² + n + 2)/2", "quad",
    ("State what is added to the number of pieces each time another cut is made.",
     "The increase is 2, 3, 4, 5, ... : the nth cut adds n pieces", "Second difference is constant at 1, which signals a quadratic rule"),
    6, 30, "quad", f"Form and solve an equation to find the number of cuts that gives {f(n0)} pieces.", n0,
    P("Justify", "The nth cut crosses the n - 1 earlier cuts. Explain why this means it adds n pieces, and show that this leads to 1 + n(n + 1)/2 pieces.", 4,
      ["The nth cut crosses n - 1 earlier cuts, so it is split into n sections", "Each section divides one existing piece into two, so n new pieces", "Pieces = 1 + (1 + 2 + ... + n)", "= 1 + n(n + 1)/2"], "C", "1 + n(n + 1)/2"),
    P("Find", "Another chef makes all the cuts parallel to one another. One cut makes 2 pieces, two cuts make 3 pieces and three cuts make 4 pieces. Find a rule for the number of pieces with n parallel cuts, "
      f"and the number of parallel cuts needed for {f(n0)} pieces.", 4,
      ["Common difference 1", "Rule n + 1", f"n + 1 = {f(n0)}", f"{f(n0) - 1} cuts"], "B", f"n + 1; {f(n0) - 1} cuts"),
    P("Determine", "Determine the number of cuts at which the first rule gives exactly 10 more pieces than the parallel-cut rule.", 3,
      ["Forms equation (n² + n + 2)/2 - (n + 1) = 10", "Simplifies to n² - n - 20 = 0", "Solves: n = 5 (reject -4)"], "C", "n = 5"),
    P("State", "State two conditions that must hold for the first rule to give the maximum number of pieces.", 2,
      ["No two cuts are parallel (each crosses all earlier cuts)", "No three cuts pass through the same point"], "C", "No parallel cuts; no three cuts concurrent."))

# ================================================================ Q11 EASY switches
f = lambda n: 2 ** n
n0 = 10
run("Functions and graphs", "EASY",
    "An engineer designs a control panel with n identical two-position switches (on or off). Stage n is a panel with n switches, and the quantity of interest is the number of different settings of the whole panel. "
    "With one switch there are 2 settings; with two switches there are 4 settings.",
    "different settings", f, "2^n", "exp",
    ("Describe how the number of settings changes when one more switch is added to the panel.",
     "The number of settings doubles each time", "Exponential growth: geometric sequence with ratio 2"),
    7, 20, "t", f"The panel has {f(n0)} different settings. How many switches does it have?", n0,
    P("Justify", "Explain why adding one more switch doubles the number of settings, and why this gives the rule 2^n.", 4,
      ["Every existing setting can be combined with the new switch being on", "...or the new switch being off", "So settings double: ×2 each stage", "Starting from 2 settings at n = 1, n - 1 doublings give 2 × 2^(n-1) = 2^n"], "C", "Each switch doubles the settings."),
    P("Find", "A different panel uses three-position switches (off, low, high). Stage 1 has 3 settings, stage 2 has 9 settings and stage 3 has 27 settings. Find a rule for the number of settings of stage n, "
      "and find the smallest number of switches for which the panel has more than 1 000 000 settings.", 5,
      ["Ratio 3", "Rule 3^n", "Tests n = 12: 531 441 (not enough)", "Tests n = 13: 1 594 323 (more than 1 000 000)", "13 switches"], "B", "3^n; 13 switches"),
    P("Compare", "Find the smallest number of two-position switches that give more than 1 000 000 settings. Hence compare the two panel types.", 3,
      ["2^19 = 524 288 (not enough)", "2^20 = 1 048 576, so 20 switches", "Three-position panel needs 7 fewer switches (13 against 20)"], "C", "20 switches, 7 more than the three-position panel."),
    P("State", "State one limitation of the rule 2^n for a real control panel.", 2,
      ["n must be a whole number of switches", "Some combinations may be unsafe or linked (not all settings are allowed)"], "C", "n whole; not all settings may be usable."))

# ================================================================ Q12 MEDIUM Hanoi
f = lambda n: 2 ** n - 1
n0 = 12
run("Sequences and series", "MEDIUM",
    "In a puzzle, discs of different sizes sit on a peg, largest at the bottom. Only one disc may be moved at a time, and a larger disc may never sit on a smaller disc. Stage n is the puzzle with n discs, "
    "and the quantity measured is the least number of moves needed to transfer the whole pile to another peg. Stage 1 needs 1 move, stage 2 needs 3 moves and stage 3 needs 7 moves.",
    "least number of moves", f, "2^n - 1", "exp",
    ("State the pattern in the numbers of moves, and the pattern in their differences.",
     "Differences are 2, 4, 8, ... (they double)", "Each number is one less than a power of 2 (or: each term is double the previous term plus 1)"),
    6, 25, "t", f"A puzzle needs {f(n0):,} moves. How many discs does it have?".replace(",", ""), n0,
    P("Show that", "To move n discs, the top n - 1 discs are moved to a spare peg, then the largest disc is moved, then the n - 1 discs are moved on top of it. Show that this gives m(n) = 2m(n - 1) + 1, "
      "and show that 2^n - 1 satisfies this relationship.", 4,
      ["Moving n - 1 discs takes m(n - 1) moves, twice", "One extra move for the largest disc, so m(n) = 2m(n - 1) + 1", "Substitutes 2(2^(n-1) - 1) + 1", "= 2^n - 2 + 1 = 2^n - 1"], "C", "2(2^(n-1) - 1) + 1 = 2^n - 1"),
    P("Find", "A game moves one disc every 2 seconds. Stages 1, 2 and 3 take 2 s, 6 s and 14 s. Find a rule for the time T seconds taken at stage n, and the greatest number of discs that can be completed within one hour.", 5,
      ["T = 2 × (2^n - 1)", "= 2^(n+1) - 2", "Stage 10: 2046 s, within 3600 s", "Stage 11: 4094 s, more than 3600 s", "10 discs"], "B", "T = 2^(n+1) - 2; 10 discs"),
    P("Calculate", "Calculate the time in days, to 1 decimal place, to complete the puzzle with 20 discs at 2 seconds per move.", 3,
      [f"T = 2 × (2^20 - 1) = {2*(2**20-1)} s", "Divides by 86 400 s in a day", f"{2*(2**20-1)/86400:.1f} days"], "C", f"{2*(2**20-1)/86400:.1f} days"),
    P("State", "State one limitation of using the time rule for a person playing the puzzle.", 2,
      ["Assumes a constant 2 seconds per move with no pauses or errors", "A person could not carry on non-stop for that many days"], "C", "Constant speed and no breaks assumed."), calc=True,
    cms=["Differences 2, 4, 8 double each time (ratio of terms not constant)", "Compares with powers of 2: 2, 4, 8, 16, 32", "Each term is 1 less than a power of 2", "Rule 2^n - 1"], cmarks=3)

# ================================================================ Q13 HARD Koch snowflake
f = lambda n: 81 * (4 / 3) ** (n - 1)
n0 = first_n(lambda n: f(n) > 1000)
run("Functions and graphs", "HARD",
    "A student draws a snowflake curve. Stage 1 is an equilateral triangle with side 27 cm. To get the next stage, the middle third of every side is replaced by two segments, each the same length as that middle third, "
    "forming a point. This is repeated on every segment of every stage. The quantity measured is the total perimeter in cm.",
    "perimeter (cm)", f, "81 × (4/3)^(n - 1)", "exp",
    ("Describe how the perimeter changes from one stage to the next.",
     "Perimeter is multiplied by 4/3 each stage (increases by one third)", "Exponential growth: geometric sequence with ratio 4/3 starting at 81 cm"),
    6, 15, "t", "Find the first stage at which the perimeter is greater than 1000 cm.", n0,
    P("Justify", "Explain why the perimeter is multiplied by 4/3 at each stage.", 4,
      ["Each segment is divided into three equal parts", "The middle part is replaced by two parts of the same length", "So 4 parts of one-third the length replace each segment", "Length of each segment becomes 4/3 of before, so the perimeter is multiplied by 4/3"], "C", "4 thirds replace 3 thirds."),
    P("Find", "Let S(n) be the number of segments in stage n. S(1) = 3, S(2) = 12 and S(3) = 48. Find a rule for S(n) and for the length of one segment in cm at stage n, and show that their product gives the perimeter rule.", 5,
      ["Ratio 4 for the number of segments", "S(n) = 3 × 4^(n - 1)", "Segment length 27 × (1/3)^(n - 1)", "Product 3 × 4^(n - 1) × 27 × (1/3)^(n - 1)", "= 81 × (4/3)^(n - 1)"], "B", "S = 3 × 4^(n - 1); length = 27 × (1/3)^(n - 1)"),
    P("Calculate", "Find the number of segments, the length of one segment (to 3 decimal places) and the perimeter (to 1 decimal place) at stage 6, and show that they are consistent.", 3,
      [f"Segments = {3*4**5}", f"Length = 27/3^5 = {27/3**5:.3f} cm", f"Perimeter = {3*4**5*27/3**5:.1f} cm which equals the rule value {f(6):.1f}"], "C", f"{3*4**5} segments; {27/3**5:.3f} cm; {f(6):.1f} cm"),
    P("Comment", "Comment on the long-term behaviour of the perimeter, and state one limitation of the model for a real drawing.", 2,
      ["Perimeter grows without limit although the shape stays within a bounded region", "Pencil lines have thickness so very short segments cannot be drawn"], "C", "Unbounded perimeter in a bounded region; line thickness limits drawing."),
    dp=1, calc=True)

# ================================================================ Q14 HARD centred hexagons of dots
f = lambda n: 3 * n * n - 3 * n + 1
n0 = 11
run("Algebra", "HARD",
    "A pattern is built from dots arranged in hexagons around a single centre dot. Stage n is a hexagon with n dots along each side, including the centre dot. Stage 1 is the centre dot alone, "
    "stage 2 adds a ring of 6 dots to make 7 dots, and stage 3 adds a further ring of 12 dots to make 19 dots.",
    "dots", f, "3n² - 3n + 1", "quad",
    ("Describe how the number of dots added in each new ring changes from stage to stage.",
     "Rings add 6, 12, 18, ... dots (increase by 6 each time)", "Second difference constant at 6, so the rule is quadratic"),
    6, 30, "quad", f"Form and solve an equation to find the stage that has {f(n0)} dots.", n0,
    P("Justify", "Use the number of dots in each ring to show that the number of dots at stage n is 1 + 3n(n - 1).", 4,
      ["Ring k (k >= 2) has 6(k - 1) dots", "Dots = 1 + 6(1 + 2 + ... + (n - 1))", "Uses sum of first (n - 1) integers = n(n - 1)/2", "= 1 + 3n(n - 1) = 3n² - 3n + 1"], "C", "1 + 3n(n - 1)"),
    P("Find", "Stages 2, 3 and 4 have 6, 12 and 18 dots on their outer edge. Find a rule for the number of dots on the outer edge of stage n, and state the values of n for which the rule is valid.", 4,
      ["Common difference 6", "Rule 6n - 6 = 6(n - 1)", "Stage 5 check gives 24", "Valid for n >= 2 (stage 1 is a single dot, where the rule gives 0)"], "B", "6(n - 1) for n >= 2"),
    P("Compare", "Calculate the percentage of dots on the outer edge at stage 5 and at stage 20, each to 1 decimal place, and comment on the trend.", 3,
      [f"Stage 5: 24/{f(5)} = {24/f(5)*100:.1f}%", f"Stage 20: {6*19}/{f(20)} = {6*19/f(20)*100:.1f}%", "Percentage decreases because the outer ring grows linearly while the total grows quadratically"], "C",
      f"{24/f(5)*100:.1f}% and {6*19/f(20)*100:.1f}%; decreasing"),
    P("State", "State one limitation of these rules.", 2,
      ["n must be a whole number >= 1", "The outer-edge rule fails at stage 1"], "C", "n whole; outer-edge rule not valid at n = 1."), calc=True)

# ================================================================ Q15 MEDIUM depreciation
f = lambda n: 24000 * 0.85 ** n
n0 = first_n(lambda n: f(n) < 8000)
bike = lambda n: 5000 * 1.06 ** n
nb = first_n(lambda n: bike(n) > f(n))
hc = first_n(lambda n: f(n) < 12000)
hb = first_n(lambda n: bike(n) > 10000)
run("Number", "MEDIUM",
    "A delivery company buys a new van for 24 000 USD. Its value falls by 15% of its value at the start of each year. Stage n is the end of year n. "
    "The quantity is the value of the van in USD, rounded to the nearest dollar. After year 1 it is worth 20 400 USD, after year 2 it is worth 17 340 USD and after year 3 it is worth 14 739 USD.",
    "value of the van (USD)", f, "24 000 × 0.85^n", "exp",
    ("Describe how the value changes from one year to the next.",
     "The value is multiplied by 0.85 each year", "Exponential decay: constant percentage (15%) decrease, not a constant amount"),
    6, 15, "t", "Find the first year in which the value of the van is below 8000 USD.", n0,
    P("Explain", "A manager says: 'The van loses 15% of 24 000 USD, which is 3600 USD, every year.' Explain why this is incorrect, using values from the table in your answer.", 4,
      ["Each year the loss is 15% of the current value, not of the original", "Year 1 value 24 000 × 0.85 = 20 400", "Year 2 value 20 400 × 0.85 = 17 340 (loss 3060, not 3600)", "Repeated multiplication gives 24 000 × 0.85^n; manager's method gives 16 800 after 2 years, which is wrong"], "C",
      "Loss is a percentage of the current value; the amount falls each year."),
    P("Find", "A collector's motorbike is worth 5000 USD at the start and its value rises by 6% each year. Stages 1, 2 and 3 are 5300, 5618 and 5955 USD. Find a rule for its value after n years, "
      "and the first year in which the motorbike is worth more than the van.", 5,
      ["Ratio 1.06", "Rule 5000 × 1.06^n", f"Year {nb - 1}: van {f(nb - 1):.0f}, bike {bike(nb - 1):.0f} (bike not greater)", f"Year {nb}: van {f(nb):.0f}, bike {bike(nb):.0f}", f"Year {nb}"], "B",
      f"5000 × 1.06^n; year {nb}"),
    P("Compare", "Find the first year in which the van is worth less than half its original value, and the first year in which the motorbike is worth more than double its original value. Compare the two answers.", 3,
      [f"Van: year {hc} ({f(hc):.0f} USD; year {hc-1} is {f(hc-1):.0f} USD)", f"Motorbike: year {hb}", f"Falling at 15% takes {hb - hc} fewer years to halve than rising at 6% takes to double (a larger rate changes the value faster)"], "C",
      f"Van year {hc}; motorbike year {hb}"),
    P("State", "State one limitation of using these rules to predict real values.", 2,
      ["Constant percentage rate unlikely in reality (mileage, condition, market change)", "Rules give values only at the end of whole years"], "C", "Rates are not constant in real life."), calc=True)

# ================================================================ Q16 MEDIUM savings plan
f = lambda n: 5 * n * n + 45 * n
n0 = 20
f2 = lambda n: 7.5 * n * n + 32.5 * n
run("Sequences and series", "MEDIUM",
    "Imran saves money every week. In week 1 he saves 50 dollars, and each week he saves 10 dollars more than the week before. Stage n is the end of week n, and the quantity is his total savings in dollars. "
    "After week 1 he has 50 dollars, after week 2 he has 110 dollars and after week 3 he has 180 dollars.",
    "total savings (dollars)", f, "5n² + 45n", "quad",
    ("Describe the pattern in the amounts saved each week and in the total.",
     "Weekly deposits rise by 10 dollars (50, 60, 70, ...)", "Totals have first differences 60, 70, ... and a constant second difference of 10, so the total is quadratic"),
    6, 52, "quad", f"Form and solve an equation to find the week in which his total reaches {f(n0)} dollars.", n0,
    P("Show that", "The deposit in week k is 50 + 10(k - 1). Use the formula for the sum of an arithmetic series, S = n/2 × (2a + (n - 1)d), to show that the total after n weeks is 5n² + 45n.", 4,
      ["a = 50 and d = 10", "S = n/2 × (2 × 50 + (n - 1) × 10)", "= n/2 × (90 + 10n)", "= 45n + 5n²"], "C", "5n² + 45n"),
    P("Find", "Imran's sister begins with 40 dollars and increases her deposit by 15 dollars each week. Her totals are 40, 95 and 165 dollars after weeks 1, 2 and 3. Find a rule for her total after n weeks.", 4,
      ["Second difference 15, so coefficient of n² is 7.5", "Uses stage values to find the n term: 32.5n", "Constant 0 (check with n = 1)", "Rule 7.5n² + 32.5n (or n/2 × (80 + 15(n - 1)))"], "B", "7.5n² + 32.5n"),
    P("Determine", "Determine the weeks in which his sister has saved more than Imran. Show your working.", 3,
      ["Sets 7.5n² + 32.5n > 5n² + 45n", "Simplifies 2.5n² > 12.5n, so n > 5", "Equal at week 5 (350 dollars each), sister ahead from week 6"], "C", "From week 6 onwards."),
    P("State", "State one limitation of using these rules over a long period of time.", 2,
      ["Deposits cannot keep rising indefinitely (income is limited)", "n is a whole number of weeks"], "C", "Weekly deposits cannot rise forever."), calc=True)

# ================================================================ Q17 EASY coin triangles
f = lambda n: 3 * n
n0 = 49
run(TOPIC_IP, "EASY",
    "A jeweller arranges coins in hollow triangular frames. Stage n is an equilateral triangle with n + 1 coins along each side, with coins only on the edges (nothing inside). "
    "Stage 1 has a coin at each of the 3 corners. Stage 2 has coins at the 3 corners and at the middle of each side.",
    "coins in the frame", f, "3n", "lin",
    ("Describe how the number of coins changes from one stage to the next.",
     "Number of coins increases by 3 each stage", "Describes the pattern as multiples of 3 (one extra coin on each side)"),
    8, 120, "lin", f"A frame has {f(n0)} coins. Find the number of coins along one side of this frame.", n0,
    P("Justify", "Explain why the number of coins in stage n is 3(n + 1) - 3. Hence show that this simplifies to your rule in part (c).", 4,
      ["Each side has n + 1 coins", "Three sides give 3(n + 1) coins", "The 3 corner coins are counted twice, so subtract 3", "3n + 3 - 3 = 3n"], "C", "3(n + 1) - 3 = 3n"),
    P("Find", f"The jeweller also makes hollow square frames with n + 1 coins along each side. Stage 1 has 4 coins, stage 2 has 8 coins and stage 3 has 12 coins. Find a rule for the number of coins in stage n of the square frame, "
      f"and the number of coins in the square frame whose side has the same number of coins as the triangular frame in part (f).", 5,
      ["Common difference 4", "Rule 4n", "Checks with stage 3: 12", f"Substitutes n = {n0}", f"{4*n0} coins"], "B", f"4n; {4*n0} coins"),
    P("Explain", "Explain why the square frame always has exactly n more coins than the triangular frame at the same stage.", 3,
      ["Difference is 4n - 3n = n", "A square has one more side than a triangle", "Each side contributes n new coins not shared with a corner"], "C", "Difference is n: one extra side adds n coins."),
    P("State", "State one limitation of the rule 3n for a real coin frame.", 2,
      ["n must be a positive whole number", "Assumes coins are all the same size and exactly evenly spaced"], "C", "n whole; equal coins evenly spaced."))

# ================================================================ Q18 EASY plus signs
f = lambda n: 4 * n + 1
n0 = 40
run(TOPIC_IP, "EASY",
    "A florist lays square tiles in a plus-sign shape for a garden display. Stage n has one central tile and four straight arms, each arm n tiles long, pointing up, down, left and right. "
    "Stage 1 uses 5 tiles. Each tile costs 2.50 dollars.",
    "tiles", f, "4n + 1", "lin",
    ("Describe how the number of tiles changes from one stage to the next.",
     "Number of tiles increases by 4 each stage", "Linear: constant difference 4, one extra tile on each arm"),
    7, 60, "lin", f"A plus-sign uses {f(n0)} tiles. How long is each arm?", n0,
    P("Justify", "Explain, using the structure of the shape, why the number of tiles in stage n is 4n + 1.", 4,
      ["Shape has one central tile", "Four arms", "Each arm has n tiles", "Total 1 + 4 × n = 4n + 1"], "C", "1 + 4n"),
    P("Find", "A thicker plus-sign has a 2 by 2 block of tiles at the centre and four arms, each arm being 2 tiles wide and n tiles long. Stage 1 uses 12 tiles, stage 2 uses 20 tiles and stage 3 uses 28 tiles. Find a rule for the number of tiles at stage n.", 5,
      ["Common difference 8", "Term 8n", "Constant 4", "Rule 8n + 4", "Checks with stage 3: 28"], "B", "8n + 4"),
    P("Calculate", "Find the total cost of the thin plus-sign at stage 15 and how much more the thick plus-sign costs at the same stage.", 3,
      [f"Thin: 4 × 15 + 1 = {4*15+1} tiles, cost {61*2.5:.2f} dollars", f"Thick: 8 × 15 + 4 = {8*15+4} tiles, cost {124*2.5:.2f} dollars", f"Difference = {124*2.5-61*2.5:.2f} dollars"], "C",
      f"{61*2.5:.2f}, {124*2.5:.2f}, difference {124*2.5-61*2.5:.2f} dollars"),
    P("Justify", "Nadia says: 'The thick plus-sign always uses exactly double the tiles of the thin one.' Use the two rules to justify whether she is correct.", 2,
      ["Double of 4n + 1 is 8n + 2", "Thick rule is 8n + 4, which is 2 more, so she is not correct"], "C", "Not correct: always 2 more than double."))

# ================================================================ Q19 EASY polygon angle sum
f = lambda n: 180 * n
n0 = 14
run("Geometry and trigonometry", "EASY",
    "A teacher investigates the angles inside polygons. Stage n is a convex polygon with n + 2 sides: stage 1 is a triangle, stage 2 a quadrilateral and stage 3 a pentagon. "
    "The quantity measured is the sum of all the interior angles, in degrees.",
    "angle sum (degrees)", f, "180n", "lin",
    ("Describe how the angle sum changes from one stage to the next.",
     "Angle sum increases by 180 degrees each stage", "Linear pattern: each new side adds one more triangle's worth (180 degrees)"),
    7, 98, "lin", f"A polygon has an interior angle sum of {f(n0)} degrees. How many sides does it have?", n0,
    P("Justify", "Explain, by splitting a polygon into triangles from one corner, why the angle sum is 180n degrees at stage n.", 4,
      ["Draw diagonals from one corner", "A polygon with n + 2 sides is split into n triangles", "Each triangle has angle sum 180 degrees", "Total 180n degrees"], "C", "n triangles of 180 degrees."),
    P("Show that", "A regular polygon at stage n has all interior angles equal. Show that each interior angle is 180n/(n + 2) degrees, and find the stage of the regular polygon whose interior angle is 150 degrees.", 5,
      ["There are n + 2 equal angles", "Each angle = 180n/(n + 2)", "Sets 180n/(n + 2) = 150", "180n = 150n + 300, so 30n = 300", "n = 10 (a 12-sided polygon)"], "B", "n = 10"),
    P("Comment", "Calculate each interior angle of the regular polygon at stage 98 and comment on how the angle behaves as n becomes very large, compared with the angle sum.", 3,
      [f"180 × 98/100 = {180*98/100:.1f} degrees", "Each angle gets closer to 180 degrees but never reaches it", "The angle sum increases without limit"], "C", f"{180*98/100:.1f} degrees"),
    P("State", "State one condition needed for the rule 180n to be valid.", 2,
      ["The polygon is simple (its sides do not cross)", "n is a whole number, n >= 1 (at least 3 sides)"], "C", "Simple polygon; n whole."), calc=True)

# ================================================================ Q20 EASY paper folding
f = lambda n: 0.1 * 2 ** n
n0 = first_n(lambda n: f(n) > 100)
f3 = lambda n: 0.1 * 3 ** n
n3 = first_n(lambda n: f3(n) > 100)
run("Functions and graphs", "EASY",
    "A sheet of paper is 0.1 mm thick. Stage n is the stack after folding the sheet in half n times, pressing it flat each time. After 1 fold there are 2 layers. "
    "The quantity measured is the total thickness of the folded stack in millimetres.",
    "thickness (mm)", f, "0.1 × 2^n", "exp",
    ("Describe how the thickness of the stack changes with each fold.",
     "Thickness doubles at each fold", "Exponential growth: ratio 2, starting from 0.2 mm after one fold"),
    6, 20, "t", "Find the least number of folds needed for the stack to be thicker than 10 centimetres.", n0,
    P("Justify", "Explain why each fold doubles the thickness, and why the thickness after n folds is 0.1 × 2^n mm.", 4,
      ["Folding puts every layer on top of a copy of itself", "So the number of layers doubles each fold", "After n folds there are 2^n layers", "Each layer is 0.1 mm thick, so thickness 0.1 × 2^n"], "C", "2^n layers of 0.1 mm."),
    P("Find", "A thinner sheet is folded in thirds like a leaflet, so each fold triples the number of layers. After 1, 2 and 3 folds the thickness is 0.3 mm, 0.9 mm and 2.7 mm. Find a rule for the thickness after n folds of this sheet, "
      "and the least number of folds for it to be thicker than 10 cm.", 5,
      ["Ratio 3", "Rule 0.1 × 3^n", f"Stage {n3 - 1}: {f3(n3 - 1):.1f} mm (not enough)", f"Stage {n3}: {f3(n3):.1f} mm (more than 100 mm)", f"{n3} folds"], "B", f"0.1 × 3^n; {n3} folds"),
    P("Compare", "After 6 folds, find how many times thicker the folded-in-thirds stack is than the folded-in-half stack. Give your answer to 1 decimal place.", 3,
      [f"Thirds: 0.1 × 3^6 = {f3(6):.1f} mm", f"Halves: 0.1 × 2^6 = {f(6):.1f} mm", f"Ratio = {f3(6)/f(6):.1f}"], "C", f"{f3(6)/f(6):.1f} times"),
    P("State", "State one reason why the rule 0.1 × 2^n cannot be used for a very large number of folds with a real sheet of paper.", 2,
      ["The paper cannot physically be folded many times (size shrinks while thickness grows)", "Thickness of real folds is not exactly additive (curved edges)"], "C", "Real paper cannot be folded that many times."),
    dp=1, calc=True)

# ================================================================ Q21 MEDIUM tank
f = lambda n: 80 * 0.75 ** n
lin = lambda n: 80 - 8 * n
n0 = first_n(lambda n: f(n) < 5)
nl = first_n(lambda n: lin(n) < f(n))
run("Number", "MEDIUM",
    "A water tank holds 80 litres at the start. At the end of every hour, a quarter of the water in the tank at that moment is pumped out. Stage n is the end of hour n, and the quantity is the volume "
    "of water left in litres, to 2 decimal places. After hour 1 there are 60 litres, after hour 2 there are 45 litres and after hour 3 there are 33.75 litres.",
    "volume of water (litres)", f, "80 × 0.75^n", "exp",
    ("Describe how the volume changes from one hour to the next.",
     "Volume is multiplied by 0.75 each hour", "Exponential decay: the amount removed falls each hour (25% of the current volume)"),
    6, 20, "t", "Find the first hour at the end of which there is less than 5 litres in the tank.", n0,
    P("Explain", "Explain why the volume after n hours is 80 × 0.75^n and not 80 - 20n.", 4,
      ["Each hour 25% is removed, leaving 75% of the current volume", "So the volume is multiplied by 0.75 each hour", "Amount removed gets smaller as the volume falls", "80 - 20n would remove the same 20 litres every hour"], "C", "Multiplying by 0.75 each hour."),
    P("Find", f"A second tank starts with 80 litres and has 8 litres pumped out each hour. After hours 1, 2 and 3 it holds 72, 64 and 56 litres. Find a rule for its volume, and the first hour at the end of which the second tank holds less water than the first.", 5,
      ["Common difference -8", "Rule 80 - 8n", f"Hour {nl - 1}: {lin(nl - 1)} litres against {f(nl - 1):.2f} litres (second still holds more)", f"Hour {nl}: {lin(nl)} litres against {f(nl):.2f} litres", f"Hour {nl}"], "B",
      f"80 - 8n; hour {nl}"),
    P("Compare", "Explain why the first tank never empties but the second tank does. State the hour in which the second tank empties and the volume left in the first tank then.", 3,
      ["First tank loses a fraction of what remains, so some water always remains", "Second tank loses a fixed 8 litres, so empty when 80 - 8n = 0", f"Hour {80//8}: first tank holds {f(10):.2f} litres"], "C", f"Hour 10; {f(10):.2f} litres"),
    P("State", "State one limitation of the rule 80 - 8n.", 2,
      ["It gives negative volumes for n > 10", "Valid only for 0 <= n <= 10 (whole hours)"], "C", "Valid only until the tank is empty (n <= 10)."),
    dp=2, calc=True)

# ================================================================ Q22 HARD consecutive integer rows
f = lambda n: n * (n * n + 1) // 2
n0 = 13
run("Algebra", "HARD",
    "Whole numbers are written in rows of increasing length: row 1 is 1; row 2 is 2, 3; row 3 is 4, 5, 6; row 4 is 7, 8, 9, 10; and so on, with each new row starting after the last number of the previous row and having one more number. "
    "Stage n is row n and the quantity measured is the sum of the numbers in that row.",
    "row sum", f, "n(n² + 1)/2", "quad",
    ("State what you notice about the differences between consecutive row sums.",
     "Differences are 4, 10, 19, 31, ... (not constant)", "Second differences 6, 9, 12 are not constant either, so the rule is more than quadratic (third difference constant: cubic)"),
    6, 30, "t", f"Find, by trial and improvement, the row whose numbers have a sum of {f(n0)}.", n0,
    P("Show that", "The first number in row n is (n² - n + 2)/2 and the last is n(n + 1)/2. Use the sum of an arithmetic series (number of terms × (first + last)/2) to show that the row sum is n(n² + 1)/2.", 4,
      ["Row n has n numbers", "Sum = n × (first + last)/2", "First + last = (n² - n + 2 + n² + n)/2 = (2n² + 2)/2 = n² + 1", "Sum = n(n² + 1)/2"], "C", "n(n² + 1)/2"),
    P("Show that", "A second triangle uses consecutive odd numbers: row 1 is 1; row 2 is 3, 5; row 3 is 7, 9, 11; row 4 is 13, 15, 17, 19. Show that the sum of row n is n³.", 5,
      ["Row sums 1, 8, 27, 64 suggest cube numbers", "First odd number in row n is n² - n + 1", "Last odd number is n² + n - 1", "Sum = n × (first + last)/2 = n × (2n²)/2", "= n³"], "B", "n³"),
    P("Show that", "Show that the two row sums are equal at stage 1 only.", 3,
      ["Sets n(n² + 1)/2 = n³", "Simplifies to n² + 1 = 2n² so n² = 1", "n = 1 (n = -1 rejected); for n >= 2 the odd-number row is greater"], "C", "Only at stage 1."),
    P("State", "State one limitation of the rule n(n² + 1)/2.", 2,
      ["Valid only for whole n >= 1", "Rule needs rows in the exact arrangement described (consecutive integers starting at 1)"], "C", "n whole >= 1; specific arrangement."),
    ctext="The rule has the form S = n(n² + k)/2. Use stage 1 to find k, and then check your rule using stage 4, where the row is 7, 8, 9, 10.",
    cmarks=4, cms=["Substitutes n = 1: 1(1 + k)/2 = 1", "1 + k = 2, so k = 1", "Rule S = n(n² + 1)/2", "Stage 4: 4 × 17/2 = 34 = 7 + 8 + 9 + 10 (verified)"])

# ================================================================ Q23 HARD number spiral
corner = lambda n: [(2 * n + 1) ** 2 - 2 * n * j for j in range(4)]
f = lambda n: sum(corner(n))
assert [f(1), f(2), f(3)] == [24, 76, 160] and f(6) == 169 + 157 + 145 + 133
assert all(f(n) == 16 * n * n + 4 * n + 4 for n in range(1, 20))
n0 = 12
run("Algebra", "HARD",
    "The counting numbers are written in a square spiral: 1 is in the centre square, 2 is to its right, and the numbers wind outwards anticlockwise. Ring n is the n-th square ring around the centre. "
    "Ring 1 has corner numbers 3, 5, 7, 9; ring 2 has corner numbers 13, 17, 21, 25; ring 3 has corner numbers 31, 37, 43, 49. Stage n is ring n and the quantity is the sum of the four corner numbers of the ring.",
    "sum of the four corners", f, "16n² + 4n + 4", "quad",
    ("State the pattern in the differences between the corner sums of consecutive rings.",
     "Differences are 52, 84, 116, ... (increase by 32 each time)", "Second difference is constant at 32, so the rule is quadratic"),
    6, 50, "quad", f"Form and solve an equation to find the ring whose four corner numbers add up to {f(n0)}.", n0,
    P("Justify", "The largest corner of ring n is (2n + 1)², and the other three corners are 2n, 4n and 6n smaller. Use this to show that the corner sum is 16n² + 4n + 4.", 4,
      ["Corners are (2n + 1)², (2n + 1)² - 2n, (2n + 1)² - 4n, (2n + 1)² - 6n", "Sum = 4(2n + 1)² - 12n", "4(4n² + 4n + 1) - 12n", "= 16n² + 4n + 4"], "C", "4(2n+1)² - 12n = 16n² + 4n + 4"),
    P("Show that", "Consider the largest corner of ring n and the corner diagonally opposite it. These are (2n + 1)² and (2n + 1)² - 4n. Show that their sum is 8n² + 4n + 2, and that for rings 1, 2 and 3 it is 14, 42 and 86.", 5,
      ["Sum = 2(2n + 1)² - 4n", "= 2(4n² + 4n + 1) - 4n", "= 8n² + 8n + 2 - 4n = 8n² + 4n + 2", "Ring 1: 9 + 5 = 14", "Rings 2 and 3: 25 + 17 = 42 and 49 + 37 = 86"], "B", "8n² + 4n + 2"),
    P("Hence", "Hence find a rule for the sum of the other two corners of ring n, and check it using ring 2.", 3,
      ["Other pair = total - first pair", "(16n² + 4n + 4) - (8n² + 4n + 2) = 8n² + 2", "Ring 2: 13 + 21 = 34 = 8 × 4 + 2"], "C", "8n² + 2"),
    P("State", "State one limitation of the rules. Refer to the direction in which the spiral is written.", 2,
      ["n must be a whole number >= 1", "A spiral written clockwise or starting elsewhere would place different numbers on the corners, so the rules are only for this spiral"], "C", "Rules apply to this spiral only; n whole."))

# ================================================================ Q24 HARD staircase climbing (Fibonacci-like)
W = {0: 1, 1: 1}
for k in range(2, 30):
    W[k] = W[k - 1] + W[k - 2]
w = lambda n: W[n]
V = {0: 1, 1: 1, 2: 1}
for k in range(3, 30):
    V[k] = V[k - 1] + V[k - 3]
v = lambda n: V[n]     # v(1)=1, v(2)=1, v(3)=2
assert [w(i) for i in range(1, 7)] == [1, 2, 3, 5, 8, 13] and [v(i) for i in range(1, 8)] == [1, 1, 2, 3, 4, 6, 9]
n0 = first_n(lambda n: w(n) > 1000)
run(TOPIC_IP, "HARD",
    "A child climbs a staircase and may go up either 1 step or 2 steps at a time. Stage n is a staircase with n steps, and the quantity is the number of different ways of climbing to the top. "
    "One step: 1 way. Two steps: 2 ways (1 then 1, or 2). Three steps: 3 ways (1,1,1 or 1,2 or 2,1).",
    "ways of climbing", w, "w(n) = w(n - 1) + w(n - 2)", "lin",
    ("Describe the pattern in the numbers of ways.",
     "Each number is the sum of the previous two (1, 2, 3, 5, 8, ...)", "Growth is faster than linear; the differences are the earlier terms of the same sequence"),
    6, 10, "t", "Find the smallest number of steps for which there are more than 1000 ways of climbing.", n0,
    P("Justify", "Explain why the number of ways to climb n steps is the sum of the numbers of ways to climb n - 1 steps and n - 2 steps.", 4,
      ["The last move is either 1 step or 2 steps", "If the last move is 1 step, the earlier part is a climb of n - 1 steps: w(n - 1) ways", "If the last move is 2 steps, the earlier part is a climb of n - 2 steps: w(n - 2) ways", "These cases do not overlap, so add: w(n) = w(n - 1) + w(n - 2)"], "C", "Last move is 1 or 2 steps."),
    P("Find", "Another child moves up either 1 step or 3 steps at a time. For 1, 2 and 3 steps there are 1, 1 and 2 ways. Explain why the rule for n >= 4 is v(n) = v(n - 1) + v(n - 3), and use it to find the number of ways for stages 4, 5, 6 and 7.", 5,
      ["Last move is 1 step (leaves n - 1 steps) or 3 steps (leaves n - 3 steps)", "v(4) = v(3) + v(1) = 3", "v(5) = v(4) + v(2) = 4", "v(6) = v(5) + v(3) = 6", "v(7) = v(6) + v(4) = 9"], "B", "3, 4, 6, 9"),
    P("Compare", f"Find the number of ways for a staircase of 10 steps for each child, and comment on the difference.", 3,
      [f"First child: {w(10)} ways", f"Second child: {v(10)} ways (continuing 13, 19, 28)", "First child has about three times as many ways because 2-step moves allow more combinations than 3-step moves"], "C", f"{w(10)} and {v(10)}"),
    P("State", "State one limitation of using the rule w(n) = w(n - 1) + w(n - 2).", 2,
      ["It needs all the earlier terms, so it is slow for large n", "Gives no direct value for a given n (not a formula in n)"], "C", "Needs earlier terms; not a direct formula."),
    ctext="Write down a rule that links the number of ways at stage n to the numbers of ways at earlier stages.", cms=["Identifies that each term depends on previous two", "w(n) = w(n - 1) + w(n - 2)", "Valid for n >= 3 (using stages 1 and 2 as starting values)"], cmarks=3)

# ================================================================ Q25 HARD photo frames
f = lambda n: 4 * n * n + 20 * n
n0 = 7
run("Algebra", "HARD",
    "A framer makes wooden borders around a rectangular photograph that measures 6 cm by 4 cm. Stage n is a border that is n cm wide all the way round the photograph. "
    "The quantity measured is the area of the border in cm². Stage 1 has a border area of 24 cm².",
    "border area (cm²)", f, "4n² + 20n", "quad",
    ("State what you notice about the differences between consecutive border areas.",
     "Differences are 32, 40, 48, ... (increase by 8)", "Second difference constant at 8, so the pattern is quadratic"),
    6, 15, "quad", f"A border has an area of {f(n0)} cm². Form and solve an equation to find its width.", n0,
    P("Show that", "The outer rectangle has dimensions (6 + 2n) cm by (4 + 2n) cm. Use this to show that the border area is 4n² + 20n.", 4,
      ["Outer area = (6 + 2n)(4 + 2n)", "Expands to 24 + 20n + 4n²", "Photograph area is 24 cm²", "Border = 4n² + 20n"], "C", "(6 + 2n)(4 + 2n) - 24 = 4n² + 20n"),
    P("Find", "The framer also frames a square photograph of side 10 cm. The border areas for stages 1, 2 and 3 are 44, 96 and 156 cm². Find a rule for the border area at stage n.", 4,
      ["Second difference 8, so the coefficient of n² is 4", "Finds the coefficient of n: 40", "Constant 0 (check with stage 1)", "Rule 4n² + 40n"], "B", "4n² + 40n"),
    P("Explain", "Find the difference between the two border area rules. Explain why this difference depends on the perimeter of the photograph.", 3,
      ["(4n² + 40n) - (4n² + 20n) = 20n", "Border area = 4n² + n × perimeter of the photograph", "Perimeters are 40 cm and 20 cm, so the difference is n × 20"], "C", "20n"),
    P("State", "State one limitation of the border area rules.", 2,
      ["n must be positive (not necessarily whole, but measured in cm)", "Assumes square corners on the frame (no mitres or curved corners)"], "C", "Square corners assumed; n > 0."))

# ================================================================ Q26 HARD painted cube
f = lambda n: 6 * n * n
n0 = 15
run("Geometry and trigonometry", "HARD",
    "A large wooden cube is made from small unit cubes glued together, then painted on its outside faces and taken apart again. Stage n is a large cube with edge n + 2 unit cubes. "
    "The quantity measured is the number of small cubes with exactly one painted face. Stage 1 is a 3 by 3 by 3 cube with 6 such cubes.",
    "small cubes with exactly one painted face", f, "6n²", "quad",
    ("Describe the pattern in the differences between the numbers of cubes with exactly one painted face.",
     "Differences are 18, 30, 42, ... (increase by 12)", "Second difference constant at 12, so rule is quadratic"),
    6, 48, "quad", f"Form and solve an equation to find the stage with {f(n0)} cubes that have exactly one painted face.", n0,
    P("Justify", "Explain, by considering one face of the large cube, why the number of cubes with exactly one painted face is 6n².", 4,
      ["Each face is an (n + 2) by (n + 2) square of small faces", "The outer ring of cubes (edges and corners) has more than one painted face", "The middle part of each face is n by n cubes with one painted face", "Six faces give 6 × n² = 6n²"], "C", "6 faces of n by n cubes."),
    P("Find", "Cuboids are also painted. Stage n is a cuboid measuring 3 by 3 by (n + 2) unit cubes. Stages 1, 2 and 3 have 6, 10 and 14 cubes with exactly one painted face. Find a rule, and explain it using the two square ends and the four long faces.", 5,
      ["Common difference 4", "Rule 4n + 2", "Two square ends have 1 such cube each: 2", "Four long faces have n such cubes each: 4n", "Total 4n + 2 confirms the rule"], "B", "4n + 2"),
    P("Determine", "Show that the cube and the cuboid have the same number of cubes with exactly one painted face only at stage 1, and state which is greater for n > 1.", 3,
      ["Sets 6n² = 4n + 2", "3n² - 2n - 1 = 0, so (3n + 1)(n - 1) = 0", "n = 1 only (n = -1/3 rejected); cube is greater for n > 1"], "C", "Equal only at n = 1; cube greater after that."),
    P("State", "State one limitation of the rule 6n² for real painted cubes.", 2,
      ["n must be a whole number", "Assumes each small cube is painted on all outer faces and glue/gaps have no effect"], "C", "n whole; ideal painting."))

# ================================================================ Q27 MEDIUM window rectangles
f = lambda n: 3 * n * (n + 1) // 2
n0 = 9
run("Algebra", "MEDIUM",
    "A glazier makes windows with equal square panes in 2 rows. Stage n is a window with n columns of panes (2 by n panes). The quantity is the total number of rectangles of any size whose sides lie along the frame lines, "
    "for example a single pane, two panes side by side, or the whole window. Stage 1 has 3 rectangles.",
    "rectangles", f, "3n(n + 1)/2", "quad",
    ("Describe how the number of rectangles changes from one stage to the next.",
     "Differences are 6, 9, 12, ... (increase by 3 each time)", "Second difference constant at 3, so the rule is quadratic"),
    6, 40, "quad", f"Form and solve an equation to find the stage with {f(n0)} rectangles.", n0,
    P("Justify", "A rectangle is fixed by choosing two horizontal lines and two vertical lines. Use this to explain why the number of rectangles is 3n(n + 1)/2.", 4,
      ["There are 3 horizontal lines, giving 3 ways to choose 2", "There are n + 1 vertical lines, giving (n + 1)n/2 ways to choose 2", "Multiply the choices: 3 × n(n + 1)/2", "= 3n(n + 1)/2"], "C", "3 × n(n + 1)/2"),
    P("Find", "A second window has 3 rows of panes. Stages 1, 2 and 3 have 6, 18 and 36 rectangles. Find a rule for the number of rectangles at stage n and explain how it arises.", 4,
      ["Rule 3n(n + 1) (accept 3n² + 3n)", "4 horizontal lines give 6 ways to choose 2", "6 × n(n + 1)/2 = 3n(n + 1)", "Checks with stage 3: 36"], "B", "3n(n + 1)"),
    P("Explain", "Show that the 3-row window always has exactly twice as many rectangles as the 2-row window, and explain why.", 3,
      ["3n(n + 1) ÷ [3n(n + 1)/2] = 2", "Both share the same n(n + 1)/2 vertical choices", "Horizontal choices are 6 against 3, which is double"], "C", "Always double."),
    P("State", "State one limitation of the rules for real windows.", 2,
      ["n must be a positive whole number of columns", "Assumes all panes are the same size and every frame line is counted"], "C", "n whole; equal panes."))

# ================================================================ Q28 MEDIUM mosaic rings
f = lambda n: (2 * n + 1) ** 2
n0 = 10
run("Algebra", "MEDIUM",
    "A tiler makes a square mosaic. Stage n has one central tile surrounded by n square rings of tiles; ring k is the layer of tiles that touches ring k - 1, so ring 1 has 8 tiles. "
    "Stage 1 has 9 tiles in total, stage 2 has 25 tiles and stage 3 has 49 tiles.",
    "tiles in total", f, "(2n + 1)²", "quad",
    ("Describe how the number of tiles in each new ring changes, and how this affects the totals.",
     "New rings have 8, 16, 24, ... tiles (increase by 8)", "Second difference of the totals is 8, so the total is quadratic (a square number)"),
    6, 60, "quad", f"A mosaic has {f(n0)} tiles in total. Form and solve an equation to find its stage.", n0,
    P("Justify", "Explain why ring k has 8k tiles and use this to show that the total number of tiles at stage n is (2n + 1)².", 4,
      ["Ring k completes a square of side 2k + 1, so (2k + 1)² - (2k - 1)² = 8k tiles", "Total = 1 + 8(1 + 2 + ... + n)", "= 1 + 4n(n + 1)", "= 4n² + 4n + 1 = (2n + 1)²"], "C", "1 + 4n(n + 1) = (2n + 1)²"),
    P("Find", "A second mosaic starts with a central 2 by 2 block (4 tiles) instead of a single tile, with rings added around it. Stages 1, 2 and 3 have 16, 36 and 64 tiles. Find a rule for the total at stage n.", 4,
      ["Second difference 8, so 4n²", "Finds the n term 8n and constant 4", "Rule 4n² + 8n + 4 = (2n + 2)²", "Checks with stage 3: 64"], "B", "(2n + 2)²"),
    P("Show that", "Show that, at the same stage, the second mosaic has 4n + 3 more tiles than the first.", 3,
      ["(2n + 2)² - (2n + 1)²", "= (2n + 2 - 2n - 1)(2n + 2 + 2n + 1)", "= 1 × (4n + 3) = 4n + 3"], "C", "4n + 3"),
    P("State", "State one limitation of the rule (2n + 1)².", 2,
      ["n must be a whole number >= 1", "Assumes tiles are identical squares with no gaps or cut tiles"], "C", "n whole; no cut tiles."))

# ================================================================ Q29 EASY cups
f = lambda n: 1.5 * n + 10.5
run(TOPIC_IP, "EASY",
    "A cafe stacks identical paper cups inside one another. One cup is 12 cm tall. Each extra cup sits inside the stack and raises its height by only 1.5 cm (the height of the rim). "
    "Stage n is a stack of n cups and the quantity is the height of the stack in centimetres. A single cup is 12 cm tall, two cups are 13.5 cm tall and three cups are 15 cm tall.",
    "height of the stack (cm)", f, "1.5n + 10.5", "lin",
    ("Describe how the height of the stack changes as cups are added.",
     "Height increases by 1.5 cm for each extra cup", "Linear pattern with a constant difference of 1.5 cm"),
    8, 30, "lin", "A shelf has 40 cm of space. Find the greatest number of cups in a stack that fits under the shelf.", 19,
    P("Justify", "Explain why the height of a stack of n cups is 12 + 1.5(n - 1), and show that this equals your rule in part (c).", 4,
      ["The first cup is 12 cm tall", "Each of the other n - 1 cups adds 1.5 cm", "Height = 12 + 1.5(n - 1)", "= 12 + 1.5n - 1.5 = 1.5n + 10.5"], "C", "12 + 1.5(n - 1) = 1.5n + 10.5"),
    P("Find", "A taller mug is 9 cm high and each extra mug adds 2 cm. Stacks of 1, 2 and 3 mugs are 9 cm, 11 cm and 13 cm high. Find a rule for the height of a stack of n mugs, and the number of cups and mugs at which the stacks are the same height.", 5,
      ["Common difference 2", "Rule 2n + 7", "Sets 1.5n + 10.5 = 2n + 7", "n = 7", "Both 21 cm"], "B", "2n + 7; n = 7 (21 cm)"),
    P("Comment", "State which stack is taller for n > 7, and explain why using the rules.", 3,
      ["Mug stack is taller for n > 7", "Gradient 2 is greater than gradient 1.5", "The mug stack gains more height with each added item"], "C", "Mugs, because gradient 2 > 1.5."),
    P("State", "State one limitation of the rule 1.5n + 10.5 for a real stack of cups.", 2,
      ["n must be a whole number >= 1", "Very tall stacks may get stuck or lean, and cups may not nest exactly the same each time"], "C", "n whole; real stacks not perfectly uniform."),
    dp=1, fcmd="Find", cmarks=3,
    fms=["Sets up the inequality 1.5n + 10.5 <= 40", "Solves n <= 19.67", "Greatest whole number is n = 19", "Checks: 19 cups are 39 cm; 20 cups are 40.5 cm, too tall"])

# ================================================================ Q30 HARD Cantor line
f = lambda n: 243 * (2 / 3) ** n
n0 = first_n(lambda n: f(n) < 10)
run("Functions and graphs", "HARD",
    "A mathematician draws a line 243 cm long. Stage 1 removes the middle third of the line, leaving two segments. Each later stage removes the middle third of every segment left by the previous stage. "
    "The quantity measured is the total length in cm of all the segments that remain. Stage 1 has two segments with total length 162 cm.",
    "total length remaining (cm)", f, "243 × (2/3)^n", "exp",
    ("Describe how the total length changes from one stage to the next.",
     "Total length is multiplied by 2/3 each stage", "Exponential decay: geometric sequence with ratio 2/3 (one third is lost each time)"),
    6, 12, "t", "Find the first stage at which the total length remaining is less than 10 cm.", n0,
    P("Justify", "Explain why the total length is multiplied by 2/3 at each stage.", 4,
      ["Each segment is divided into three equal parts", "The middle third is removed", "Two thirds of each segment remain", "So the total of all segments is 2/3 of the previous total"], "C", "Two thirds of each segment remain."),
    P("Find", "Let N(n) be the number of segments and L(n) the length of each segment in cm. N(1) = 2, N(2) = 4 and N(3) = 8; L(1) = 81, L(2) = 27 and L(3) = 9. Find rules for N(n) and L(n), and show that N(n) × L(n) equals the total-length rule.", 5,
      ["N(n) = 2^n (doubling)", "L(n) = 243/3^n", "Product = 2^n × 243/3^n", "= 243 × (2/3)^n", "Matches the total-length rule"], "B", "N = 2^n; L = 243/3^n"),
    P("Calculate", "Find the stage at which every segment is exactly 1 cm long, and verify that the total length agrees with the rule from part (c).", 3,
      ["243/3^n = 1, so 3^n = 243 and n = 5", f"Segments: 2^5 = 32, so the total is 32 cm", f"Rule gives 243 × (2/3)^5 = {f(5):.0f} cm, which agrees"], "C", "Stage 5; 32 cm"),
    P("Comment", "Comment on what happens to the number of segments and the total length as n becomes very large, and state one limitation for a drawn line.", 2,
      ["Number of segments grows without limit while total length tends to zero (never reaching 0)", "Segments become too small to draw with a real pencil"], "C", "Segments increase, length tends to 0."),
    dp=2, calc=True)

write("pp-extended-mathematics-b.json")
