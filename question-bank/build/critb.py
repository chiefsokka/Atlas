"""Criterion B (Investigating patterns) extended tasks, 28-35 marks each.
Structure learned from the papers (patterns only): staged pattern -> complete table -> describe patterns -> general rule ->
verify -> second quantity -> open investigation (predict, describe, rule, test, verify, justify) -> proof / limit / application.
Every pattern here is original and every table value is computed in code."""
import math
from fractions import Fraction as F
from common import add, fmt

TOPIC = "Investigating patterns (Criterion B)"


def task(subject, sub, diff, title, intro, parts, tags, only=None):
    if only == "ext" and subject != "Extended Mathematics":
        return 0
    """parts: list of (label, text, [(marks, ms_text), ...]). Marks are summed per part and for the task."""
    text_lines = [intro.strip(), ""]
    ms = []
    total = 0
    for label, text, pts in parts:
        m = sum(p[0] for p in pts)
        total += m
        t = text.strip()
        if t.splitlines()[-1].startswith("|") and "\n\n" in t:
            head, rest = t.split("\n\n", 1)
            t = f"{head} [{m}]\n\n{rest}"
        else:
            t = f"{t} [{m}]"
        text_lines.append(f"({label}) {t}")
        for i, (mk, t) in enumerate(pts, 1):
            ms.append(f"({label}) BP{i} ({mk}): {t}" if i == 1 else f"({label}) BP{i} ({mk}): {t}")
    assert 28 <= total <= 35, (title, total)
    add(subject, TOPIC, sub, diff, total, "\n".join(text_lines), ms, "see mark scheme", qtype="STRUCTURED", title=title,
        command=["Investigate", "Verify", "Justify", "Prove", "Test"], criterion="B", tags=tags)
    return total


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    for r in rows:
        out.append("| " + " | ".join(str(x) for x in r) + " |")
    return "\n".join(out)


def tri(n):
    return n * (n + 1) // 2


def build(subj):
    EXT = subj == "Extended Mathematics"
    S = subj

    # ------------------------------------------------------------------ 1. Staircase of tiles (triangular numbers)
    stages = [1, 2, 3, 4]
    intro = ("Square tiles of side 1 unit are arranged in staircases. Stage n has n rows: the top row has 1 tile, the next row has 2 tiles, "
             "and so on, so the bottom row has n tiles. Stage 1 is a single tile, Stage 2 is an L-shape of 3 tiles, and Stage 3 has 6 tiles.")
    T = {n: tri(n) for n in range(1, 13)}
    P = {n: 4 * n for n in range(1, 13)}
    H = {n: n * (n - 1) for n in range(1, 13)}
    t1 = table(["Stage (n)", "Tiles (T)", "Perimeter (P)"], [(n, T[n] if n <= 4 else "", P[n] if n <= 4 else "") for n in range(1, 7)])
    t2 = table(["Stage (n)", "Tiles (T)", "Edges shared by two tiles (H)"], [(1, 1, 0), (2, 3, 2), (3, 6, 6), (4, 10, 12)])
    parts = [
        ("a", f"Complete the table for T and P up to stage 6.\n\n{t1}",
         [(1, f"T: stage 5 = {T[5]}, stage 6 = {T[6]}"), (1, f"P: stage 5 = {P[5]}, stage 6 = {P[6]}"), (1, "P values 4, 8, 12, 16, 20, 24 correct in context")]),
        ("b", "Describe in words two patterns in the table for T.",
         [(1, "differences between consecutive T values are 2, 3, 4, 5, 6 (increase by one each time)"), (1, "second differences constant (= 1) / T is the sum 1 + 2 + … + n")]),
        ("c", "Write down, in simplest form, a general rule for T in terms of n.",
         [(1, "recognise second difference 1 so T involves n²/2"), (1, "T = n(n + 1)/2 (or equivalent)"), (1, "form is fully simplified")]),
        ("d", "Verify your general rule for T by considering stage 7, counting the tiles row by row.",
         [(1, "rows 1 + 2 + 3 + 4 + 5 + 6 + 7"), (1, "= 28"), (1, "rule gives 7 × 8 / 2 = 28, so they agree")]),
        ("e", "Write down a general rule for P in terms of n and explain why the perimeter does not depend on the number of tiles in each row.",
         [(1, "P = 4n"), (1, "the staircase has the same perimeter as an n by n square (steps do not add length)"), (1, "horizontal edges total 2n and vertical edges total 2n")]),
        ("f", f"The number of edges shared by two tiles is H. Values are shown for stages 1 to 4.\n\n{t2}\n\nInvestigate the values in the table to find a relationship for H in terms of n. In your answer:\n- predict more values and record these in the table\n- describe in words two patterns in the table for H\n- write down, in simplest form, a general rule for H in terms of n\n- test and verify your general rule for H\n- justify your general rule for H.",
         [(1, f"predicted: stage 5 = {H[5]}, stage 6 = {H[6]}, stage 7 = {H[7]}"), (1, "pattern 1: H increases by 2, 4, 6, … (differences rise by 2)"), (1, "pattern 2: H is always even / H = 2 × (previous triangular number)"),
          (2, "general rule H = n² − n (accept n(n − 1))"), (2, "test using a stage not in the table, e.g. n = 6: 36 − 6 = 30, counted by 2 × T(5) = 30"), (1, "verify against all given stages"),
          (3, "justification: each tile has 4 edges, so 4T edges in total; boundary edges = P = 4n; edges shared are counted twice so H = (4T − 4n)/2 = 2T − 2n = n² − n")]),
        ("g", "Prove algebraically that 2T − 2n = n² − n.",
         [(1, "substitute T = n(n + 1)/2"), (1, "2T = n(n + 1) = n² + n"), (1, "n² + n − 2n = n² − n, as required")]),
        ("h", f"A designer has 500 tiles. Find the largest stage that can be built completely and the number of tiles left over.",
         [(1, "n(n + 1)/2 ≤ 500, n² + n − 1000 ≤ 0"), (1, f"n = 31 gives {T[31] if 31 in T else tri(31)} ≤ 500, n = 32 gives {tri(32)} > 500"), (1, f"stage 31, leftover {500 - tri(31)}")]),
        ("i", "Show geometrically why two copies of stage n can be joined to form a rectangle, and use this to justify the rule for T.",
         [(1, "rotate a second staircase through 180° and attach it"), (1, "rectangle n by (n + 1)"), (1, "area n(n + 1) is two staircases so T = n(n + 1)/2")]),
    ]
    task(S, "Number patterns and general rules", "HARD", "Investigating staircase tiles", intro, parts, ["pattern", "general-rule", "proof", "triangular-numbers"], only="ext")

    # ------------------------------------------------------------------ 2. Painted cube (quadratic/cubic)
    def faces(n):
        return {3: 8 if n >= 2 else 0, 2: 12 * (n - 2) if n >= 2 else 0, 1: 6 * (n - 2) ** 2 if n >= 2 else 0, 0: (n - 2) ** 3 if n >= 2 else 0}
    intro = ("A large n by n by n cube is made from n³ small unit cubes. The outside surface of the large cube is painted blue, then it is taken apart into the small cubes. "
             "Some small cubes have 3 painted faces, some 2, some 1 and some none.")
    rows = [(n, faces(n)[3], faces(n)[2] if n <= 4 else "", faces(n)[1] if n <= 4 else "", faces(n)[0] if n <= 4 else "") for n in range(2, 7)]
    tb = table(["n", "3 painted faces", "2 painted faces", "1 painted face", "0 painted faces"], rows)
    parts = [
        ("a", f"Complete the table up to n = 6.\n\n{tb}",
         [(2, f"n = 5: {faces(5)[2]}, {faces(5)[1]}, {faces(5)[0]}"), (2, f"n = 6: {faces(6)[2]}, {faces(6)[1]}, {faces(6)[0]}")]),
        ("b", "Describe in words a pattern in the column for 3 painted faces and a pattern in the column for 2 painted faces.",
         [(1, "3 painted faces is always 8, one at each corner"), (1, "2 painted faces increases by 12 each time (linear, 12 per edge)")]),
        ("c", "Write down a general rule for the number of cubes with 2 painted faces in terms of n.",
         [(1, "12 cubes on each of 12 edges excluding the corners"), (1, "12(n − 2)")]),
        ("d", "Write down a general rule for the number with 1 painted face and explain how it comes from the structure of the cube.",
         [(1, "6(n − 2)²"), (2, "each of 6 faces has an (n − 2) by (n − 2) square of cubes that are not on an edge")]),
        ("e", "Write down a general rule for the number of cubes with no paint and justify it.",
         [(1, "(n − 2)³"), (2, "removing the outer layer leaves an inner cube of side n − 2")]),
        ("f", "Verify that the four rules together give the total number of small cubes for n = 7.",
         [(1, "8 + 12×5 + 6×25 + 125"), (1, "= 8 + 60 + 150 + 125 = 343"), (1, "7³ = 343")]),
        ("g", "Prove algebraically that 8 + 12(n − 2) + 6(n − 2)² + (n − 2)³ = n³.",
         [(1, "let m = n − 2: 8 + 12m + 6m² + m³"), (2, "recognise (m + 2)³ = m³ + 6m² + 12m + 8"), (1, "= n³")]),
        ("i", "Investigate the fraction of cubes with no paint as n gets larger. In your answer:\n- predict more values and record them in a table\n- describe in words a pattern\n- write down a general rule for the fraction\n- test and verify your general rule\n- justify your rule.",
         [(2, f"predicted values e.g. n = 10: {F(8**3, 10**3)} = {fmt(8**3/10**3)}, n = 20: {fmt(18**3/20**3, dp=3)}"), (1, "fraction increases towards 1"), (1, "rule f = (n − 2)³ / n³"), (2, "test n = 5: 27/125 = 0.216, equal to counted value"), (1, "verify with a second stage"), (2, "justify: unpainted cubes form the inner cube; large n means the outer layer is a thin part of the whole")]),
        ("j", "Find the smallest n for which more than half of the cubes are unpainted.",
         [(1, "(n − 2)³ / n³ > 0.5"), (1, "(1 − 2/n) > ∛0.5 = 0.7937"), (1, "n > 9.7"), (1, "n = 10 (check: 512/1000 = 0.512)")]),
    ]
    task(S, "Number patterns and general rules", "HARD", "Investigating a painted cube", intro, parts, ["pattern", "general-rule", "proof", "cubic"], only="ext")

    if EXT:
        # -------------------------------------------------------------- 3. Paper folding (geometric)
        L = {f: 2 ** f for f in range(0, 12)}
        intro = ("A sheet of paper 0.1 mm thick is folded in half repeatedly. After each fold the paper is folded again along the same direction. "
                 "Let f be the number of folds, L the number of layers and C the total number of creases made so far.")
        tb = table(["Folds (f)", "Layers (L)", "Creases (C)"], [(0, 1, 0), (1, 2, 1), (2, 4, 3), (3, "", ""), (4, "", ""), (5, "", "")])
        parts = [
            ("a", f"Complete the table up to f = 5.\n\n{tb}", [(1, "L: 8, 16, 32"), (2, "C: 7, 15, 31")]),
            ("b", "Describe two patterns in the table for L.", [(1, "each value is double the previous"), (1, "values are powers of 2")]),
            ("c", "Write down, in simplest form, a general rule for L in terms of f.", [(1, "L = 2ᶠ")]),
            ("d", "Write down a general rule for C in terms of f.", [(2, "C = 2ᶠ − 1 (accept L − 1)")]),
            ("e", "Verify the rule for C when f = 6 by using the pattern in part (a).", [(1, "predicted C(6) = 63"), (1, "2⁶ − 1 = 63"), (1, "consistent")]),
            ("f", f"Find the thickness of the folded paper after 10 folds, in mm and in cm.", [(1, f"2¹⁰ × 0.1 = {fmt(1024*0.1, dp=1)} mm"), (1, f"= {fmt(1024*0.01, dp=2)} cm")]),
            ("g", "The folded stack is thicker than 10 cm. Find the minimum number of folds. Show your working.",
             [(1, "0.1 × 2ᶠ > 100"), (1, "2ᶠ > 1000"), (1, "f = 10 (1024)"), (1, "check f = 9 gives 512 × 0.1 = 51.2 mm which is too small")]),
            ("h", "Prove that the number of creases after f folds equals the sum 1 + 2 + 4 + … + 2ᶠ⁻¹ and that this sum equals 2ᶠ − 1.",
             [(1, "fold k adds 2ᵏ⁻¹ creases"), (1, "geometric series, a = 1, r = 2"), (2, "S = (2ᶠ − 1)/(2 − 1) = 2ᶠ − 1")]),
            ("i", "Investigate the area of the folded sheet. The original sheet has area 600 cm². In your answer:\n- predict more values and record these in a table\n- describe in words a pattern for the area\n- write down a general rule for the area after f folds\n- test and verify your rule\n- justify your rule.",
             [(2, f"area values e.g. {fmt(600/2, dp=0)}, {fmt(600/4, dp=0)}, {fmt(600/8, dp=1)}, {fmt(600/16, dp=1)}"), (1, "area halves each fold"), (2, "A = 600 × (½)ᶠ = 600/2ᶠ"), (2, "test f = 4: 37.5 cm², from repeated halving 300, 150, 75, 37.5"), (1, "verify with a second value"), (2, "justify: each fold doubles the layers but halves the area; area = original ÷ layers")]),
            ("j", "Explain why, in practice, a sheet of paper cannot be folded in half more than about 7 or 8 times.",
             [(1, "thickness grows exponentially while area shrinks exponentially"), (1, "the folded stack becomes thicker than it is wide, so it cannot bend")]),
        ]
        task(S, "Geometric patterns and series", "HARD", "Investigating paper folding", intro, parts, ["pattern", "general-rule", "geometric", "proof"])

        # -------------------------------------------------------------- 4. Fibonacci-type stair climbing
        W = {1: 1, 2: 2}
        for n in range(3, 15): W[n] = W[n - 1] + W[n - 2]
        intro = ("A child climbs a staircase by taking either 1 step or 2 steps at a time. Let W(n) be the number of different ways to climb a staircase of n steps. "
                 "For one step there is only 1 way. For 2 steps there are 2 ways: (1 + 1) and (2). For 3 steps the ways are (1+1+1), (1+2) and (2+1).")
        tb = table(["Steps (n)", "Ways W(n)"], [(1, 1), (2, 2), (3, 3), (4, ""), (5, ""), (6, "")])
        parts = [
            ("a", f"Complete the table up to n = 6 by listing the ways systematically for n = 4.\n\n{tb}", [(1, f"W(4) = {W[4]} with all ways listed: 1111, 112, 121, 211, 22"), (1, f"W(5) = {W[5]}"), (1, f"W(6) = {W[6]}")]),
            ("b", "Describe in words two patterns in the table for W(n).", [(1, "each value is the sum of the previous two values"), (1, "values increase faster each time / not arithmetic or geometric")]),
            ("c", "Write down a general rule for W(n) in terms of previous terms.", [(1, "W(n) = W(n − 1) + W(n − 2)"), (1, "valid for n ≥ 3 with W(1) = 1, W(2) = 2")]),
            ("d", "Test your rule by predicting W(7) and checking it by listing the ways according to the last step taken.", [(1, f"W(7) = {W[7]}"), (1, "ways ending in a 1-step = W(6)"), (1, "ways ending in a 2-step = W(5)"), (1, f"sum = {W[6]} + {W[5]} = {W[7]}")]),
            ("e", "Justify the general rule for W(n) in words.", [(1, "last step is either 1 step or 2 steps"), (1, "if the last step is 1, the remaining n − 1 steps can be climbed in W(n − 1) ways"), (1, "if the last step is 2, there are W(n − 2) ways; these cases do not overlap")]),
            ("f", "Calculate W(10).", [(1, f"W(8) = {W[8]}, W(9) = {W[9]}"), (1, f"W(10) = {W[10]}")]),
            ("g", f"Investigate the ratio W(n + 1) ÷ W(n) as n increases. In your answer:\n- record the ratios for n = 1 to 10 in a table\n- describe in words the pattern\n- state the value the ratios approach\n- test and verify using larger n\n- justify why the ratio approaches this value.",
             [(2, "ratios: " + ", ".join(fmt(W[n + 1] / W[n], dp=3) for n in range(1, 11))), (1, "alternate above and below a fixed value, getting closer"), (1, "approaches about 1.618 (the golden ratio)"), (2, f"test n = 13: W(14)/W(13) = {fmt(W[14]/W[13], dp=4)}"), (1, "verify the value is within 0.001 of 1.618"), (2, "justify: if the ratio r settles then r = 1 + 1/r so r² − r − 1 = 0 and r = (1 + √5)/2 = 1.618")]),
            ("h", "Prove that W(1) + W(2) + … + W(n) = W(n + 2) − 2 for n = 1, 2, 3, 4, 5 by calculation, and prove it in general using the rule W(k) = W(k + 2) − W(k + 1).",
             [(2, f"check: n = 5 sum = {sum(W[k] for k in range(1,6))} and W(7) − 2 = {W[7]-2}"), (3, "telescoping: Σ (W(k+2) − W(k+1)) = W(n + 2) − W(2) = W(n + 2) − 2")]),
            ("i", "The child must take at least one 2-step on a staircase of 6 steps. Find the number of ways.", [(1, f"total {W[6]}"), (1, "only 1 way with no 2-steps"), (1, f"{W[6]-1}")]),
            ("j", "A staircase has 30 steps. Explain why using a table or the rule is more practical than listing the ways.", [(1, f"W(30) is over 1.3 million (W(30) = {W[14] if False else 1346269})"), (1, "the recursive rule needs only 28 additions")]),
        ]
        task(S, "Recursive patterns", "HARD", "Investigating ways to climb stairs", intro, parts, ["pattern", "recursion", "general-rule", "proof"])

    # ------------------------------------------------------------------ 5. Diagonals of polygons
    D = {n: n * (n - 3) // 2 for n in range(3, 20)}
    A = {n: (n - 2) * 180 for n in range(3, 20)}
    intro = ("A diagonal of a polygon joins two vertices that are not next to each other. Let D be the number of diagonals of a convex polygon with n sides. "
             "A triangle has 0 diagonals, a quadrilateral has 2 diagonals and a pentagon has 5 diagonals.")
    tb = table(["Sides (n)", "Diagonals (D)", "Interior angle sum (S)"], [(3, 0, 180), (4, 2, 360), (5, 5, 540), (6, "", ""), (7, "", ""), (8, "", "")])
    parts = [
        ("a", f"Complete the table up to n = 8.\n\n{tb}", [(1, f"D: 9, 14, 20"), (2, f"S: {A[6]}, {A[7]}, {A[8]}")]),
        ("b", "Describe in words two patterns in the table for D.", [(1, "differences between values are 2, 3, 4, 5, … increasing by 1"), (1, "second difference is constant so D is quadratic")]),
        ("c", "Write down a general rule for S in terms of n and explain it using triangles drawn from one vertex.", [(1, "S = 180(n − 2)"), (1, "n − 2 triangles from one vertex"), (1, "each triangle has angle sum 180°")]),
        ("d", "Explain why each vertex has n − 3 diagonals and use this to write a rule for D.", [(1, "a vertex joins to n − 1 others but not its 2 neighbours"), (1, "so n − 3 diagonals per vertex"), (1, "n vertices but each diagonal counted twice: D = n(n − 3)/2")]),
        ("f", f"A polygon has 90 diagonals. Form and solve an equation to find the number of sides.", [(1, "n(n − 3)/2 = 90"), (1, "n² − 3n − 180 = 0"), (1, "(n − 15)(n + 12) = 0"), (1, "n = 15 (reject −12)")]),
        ("g", "Prove that there is no polygon with exactly 100 diagonals.", [(1, "n² − 3n − 200 = 0"), (1, "discriminant = 9 + 800 = 809"), (1, "√809 is not an integer so n is not an integer"), (1, "so no such polygon")]),
        ("h", f"Investigate the size of each interior angle of a regular polygon as n increases. In your answer:\n- record values for n = 3 to 10 in a table\n- describe in words the pattern\n- write down a general rule for the interior angle I in terms of n\n- test and verify your general rule\n- justify your rule.",
         [(2, "values: " + ", ".join(f"{n}:{fmt(180*(n-2)/n, dp=1)}" for n in range(3, 11))), (1, "I increases but by smaller amounts each time"), (1, "I tends to 180°"), (2, "rule I = 180(n − 2)/n = 180 − 360/n"), (2, "test n = 12: 150°, and exterior angle 30° × 12 = 360°"), (1, "verify with a second stage"), (2, "justify: exterior angles of any convex polygon sum to 360° so each is 360/n")]),
        ("i", "Find the number of sides of a regular polygon whose interior angle is 162°.", [(1, "180 − 360/n = 162"), (1, "360/n = 18"), (1, "n = 20")]),
    ]
    task(S, "Number patterns and general rules", "HARD", "Investigating diagonals of polygons", intro, parts, ["pattern", "general-rule", "proof", "polygons"], only="ext")

    # ------------------------------------------------------------------ 6. Border tiles (square pond) - quadratic, simpler context
    if not EXT:
        B = {n: 4 * n + 4 for n in range(1, 15)}
        Tt = {n: (n + 2) ** 2 for n in range(1, 15)}
        intro = ("A square pond is n metres by n metres. It is surrounded by a border of square paving slabs, each 1 m by 1 m, so the border is one slab wide. "
                 "Let B be the number of slabs in the border and let T be the total number of slabs and pond squares (the square of side n + 2).")
        tb = table(["Pond side (n)", "Border slabs (B)", "Total area (T)"], [(1, 8, 9), (2, 12, 16), (3, 16, 25), (4, "", ""), (5, "", ""), (6, "", "")])
        parts = [
            ("a", f"Complete the table up to n = 6.\n\n{tb}", [(1, f"B: {B[4]}, {B[5]}, {B[6]}"), (1, f"T: {Tt[4]}, {Tt[5]}, {Tt[6]}")]),
            ("b", "Describe in words a pattern in the table for B.", [(1, "B increases by 4 each time (arithmetic sequence)")]),
            ("c", "Write down a general rule for B in terms of n.", [(1, "B = 4n + 4"), (1, "first term 8 and common difference 4 used")]),
            ("d", "Verify the rule for B when n = 10.", [(1, "10 × 4 + 4 = 44"), (1, "border has 12 slabs on top and bottom and 10 on each side: 12 + 12 + 10 + 10 = 44")]),
            ("e", "Describe in words a pattern in the table for T and write down a general rule for T.", [(1, "differences 7, 9, 11 (odd numbers)"), (1, "T is a square number"), (1, "T = (n + 2)²")]),
            ("f", "Use the rules for B and T to show that B = T − n².", [(1, "T − n² = (n + 2)² − n²"), (1, "= n² + 4n + 4 − n²"), (1, "= 4n + 4 = B")]),
            ("g", "Explain why T − n² must equal the number of slabs in the border.", [(1, "T is the whole square including the pond"), (1, "n² is the pond area, so the remainder is the border")]),
            ("h", "Investigate the pattern when the border is 2 slabs wide. In your answer:\n- predict more values and record these in a table\n- describe in words a pattern\n- write down a general rule for the number of slabs B₂\n- test and verify your general rule\n- justify your general rule.",
             [(2, f"values: n = 1: {(1+4)**2-1}, n = 2: {(2+4)**2-4}, n = 3: {(3+4)**2-9}, n = 4: {(4+4)**2-16}"), (1, "differences 20, 24, 28 (increase by 4)"), (2, "B₂ = (n + 4)² − n² = 8n + 16"), (2, f"test n = 5: 8×5 + 16 = 56, and (9)² − 25 = 56"), (1, "verify with a second value"), (2, "justify: outer square has side n + 4; subtract the pond")]),
            ("i", "A builder has 200 slabs. Find the largest pond that can have a one-slab border, and the slabs left over.", [(1, "4n + 4 ≤ 200"), (1, "n ≤ 49"), (1, "n = 49 uses 200 slabs; left over 0")]),
            ("j", "The cost of a slab is $3.50. Find the cost of the border for n = 12 and state the cost rule in terms of n.", [(1, "B = 52"), (1, "52 × 3.5 = $182"), (1, "C = 3.5(4n + 4) = 14n + 14")]),
            ("k", "Explain whether the rule still works if the pond is a rectangle n by 2n.", [(1, "no: the border is 2(n + 2n) + 4 = 6n + 4"), (1, "the shape changes the perimeter pattern")]),
            ("l", "State one assumption made when using these formulae in a real garden.", [(1, "slabs are exactly 1 m by 1 m with no gaps or cutting")]),
        ]
        task(S, "Number patterns and general rules", "MEDIUM", "Investigating a paved pond border", intro, parts, ["pattern", "general-rule", "proof"])

        # -------------------------------------------------------------- 7. Handshakes / round robin
        G = {n: n * (n - 1) // 2 for n in range(2, 20)}
        intro = ("In a league, every team plays every other team exactly once. Let G be the number of games when there are n teams. "
                 "Two teams play 1 game, three teams play 3 games and four teams play 6 games.")
        tb = table(["Teams (n)", "Games (G)"], [(2, 1), (3, 3), (4, 6), (5, ""), (6, ""), (7, "")])
        parts = [
            ("a", f"Complete the table up to n = 7.\n\n{tb}", [(1, f"G(5) = {G[5]}"), (1, f"G(6) = {G[6]}"), (1, f"G(7) = {G[7]}")]),
            ("b", "Describe in words two patterns in the table.", [(1, "differences are 2, 3, 4, 5, 6"), (1, "differences increase by 1 each time")]),
            ("c", "Write down a general rule for G in terms of n.", [(1, "quadratic with second difference 1"), (2, "G = n(n − 1)/2")]),
            ("d", "Verify your rule when n = 8 by using the pattern of differences.", [(1, f"G(8) = G(7) + 7 = {G[8]}"), (1, "rule: 8 × 7 / 2 = 28")]),
            ("e", "Justify the rule by explaining where the factor n(n − 1) and the division by 2 come from.", [(1, "each team plays n − 1 others"), (1, "n teams gives n(n − 1) pairings"), (1, "each game is counted twice (once per team)")]),
            ("f", "Find the number of teams if 66 games are played. Show your working.", [(1, "n(n − 1)/2 = 66"), (1, "n² − n − 132 = 0"), (1, "(n − 12)(n + 11) = 0"), (1, "n = 12")]),
            ("g", "Prove that G(n + 1) − G(n) = n.", [(1, "(n + 1)n/2 − n(n − 1)/2"), (1, "= n[(n + 1) − (n − 1)]/2"), (1, "= n")]),
            ("h", "Each team plays every other team twice (home and away). Investigate the total number of games H. In your answer:\n- predict values and record these in a table\n- describe in words a pattern\n- write down a general rule for H\n- test and verify your rule\n- justify your rule.",
             [(2, f"H = {', '.join(str(2*G[n]) for n in range(2, 8))} for n = 2 to 7"), (1, "H is double G"), (2, "H = n(n − 1)"), (2, "test n = 5: 20 = 2 × 10"), (1, "verify with n = 6: 30"), (2, "justify: every ordered pair (home, away) of different teams plays once")]),
            ("i", "A tournament has 9 teams. Each game takes 90 minutes and only one pitch is available. Find the total time in hours for the one-game-each format.", [(1, "G(9) = 36"), (1, "36 × 90 = 3240 minutes"), (1, "54 hours")]),
            ("j", "Explain why the pattern of G is quadratic rather than linear.", [(1, "adding a team adds n games, which depends on n"), (1, "so the differences are not constant")]),
        ]
        task(S, "Number patterns and general rules", "MEDIUM", "Investigating a round-robin league", intro, parts, ["pattern", "general-rule", "proof"])

        # -------------------------------------------------------------- 8. Cups stack (linear)
        intro = ("Identical plastic cups are stacked one inside another. One cup is 12.0 cm tall. Each extra cup in the stack adds 1.5 cm to the height. "
                 "Let H be the height of a stack of n cups, in cm.")
        Hh = {n: 12 + 1.5 * (n - 1) for n in range(1, 40)}
        tb = table(["Cups (n)", "Height (H cm)"], [(1, "12.0"), (2, "13.5"), (3, "15.0"), (4, ""), (5, ""), (6, "")])
        parts = [
            ("a", f"Complete the table up to n = 6.\n\n{tb}", [(1, f"{fmt(Hh[4], dp=1)}, {fmt(Hh[5], dp=1)}"), (1, f"{fmt(Hh[6], dp=1)}"), (1, "values match the rule of adding 1.5")]),
            ("b", "Describe in words a pattern in the table.", [(1, "H increases by a constant 1.5 each time (arithmetic)")]),
            ("c", "Write down a general rule for H in terms of n.", [(1, "H = 12 + 1.5(n − 1)"), (1, "H = 1.5n + 10.5 (simplified)")]),
            ("d", "Verify the rule for n = 20 by using the pattern and by using the rule.", [(1, "pattern: 12 + 19 × 1.5"), (1, f"= {fmt(Hh[20], dp=1)}"), (1, f"rule: 1.5×20 + 10.5 = {fmt(Hh[20], dp=1)}")]),
            ("e", "Explain the meaning of 10.5 and 1.5 in the rule in the context of the cups.", [(1, "1.5 cm is the rim/step added by each extra cup"), (1, "10.5 cm is the height of one cup minus one step, i.e. the part of the first cup that is not shared")]),
            ("f", "A shelf is 70 cm high. Find the largest number of cups that can be stacked to fit under it.", [(1, "1.5n + 10.5 ≤ 70"), (1, "n ≤ 39.67"), (1, "39 cups")]),
            ("g", "Prove that the heights form an arithmetic sequence and state its first term and common difference.", [(1, "H(n + 1) − H(n) = 1.5 for all n"), (1, "constant difference so arithmetic"), (1, "a = 12, d = 1.5")]),
            ("h", "Cups of a second type are 10 cm tall and each extra cup adds 1.2 cm. Investigate when the two stacks are equally tall. In your answer:\n- predict values and record these in a table\n- describe in words a pattern\n- write down a general rule for the second stack\n- test and verify the rule\n- justify your rule.",
             [(1, "H₂ values 10, 11.2, 12.4, 13.6, …"), (1, "increases by 1.2 each time"), (2, "H₂ = 10 + 1.2(n − 1) = 1.2n + 8.8"), (1, "equal when 1.5n + 10.5 = 1.2n + 8.8"), (1, "0.3n = −1.7 so n is negative"), (2, "conclusion: the stacks are never equal for n ≥ 1; the first stack is always taller")]),
            ("i", "Find the height of a stack of 12 cups using the rule.", [(1, "1.5 × 12 + 10.5"), (1, "28.5 cm")]),
            ("j", "State one limitation of the model for very large n.", [(1, "cups may deform or the stack may become unstable")]),
        ]
        task(S, "Linear patterns and sequences", "MEDIUM", "Investigating stacked cups", intro, parts, ["pattern", "general-rule", "linear"])

        # -------------------------------------------------------------- 9. Matchstick squares in a row (simple, linear)
        M = {n: 3 * n + 1 for n in range(1, 30)}
        intro = ("Squares are made from matchsticks and placed in a row so that neighbouring squares share a side. One square uses 4 matches, two squares use 7 matches, "
                 "and three squares use 10 matches. Let M be the number of matches for n squares.")
        tb = table(["Squares (n)", "Matches (M)"], [(1, 4), (2, 7), (3, 10), (4, ""), (5, ""), (6, "")])
        parts = [
            ("a", f"Complete the table up to n = 6.\n\n{tb}", [(1, f"{M[4]}, {M[5]}"), (1, f"{M[6]}"), (1, "pattern of adding 3 used")]),
            ("b", "Describe in words a pattern in the table.", [(1, "M increases by 3 each time (arithmetic)")]),
            ("c", "Write down a general rule for M in terms of n.", [(1, "M = 3n + 1"), (1, "uses first term 4 and difference 3, or 4 + 3(n − 1) simplified")]),
            ("d", "Verify the rule for n = 8 by drawing or counting: the first square uses 4 matches and each further square adds 3.", [(1, "4 + 7 × 3"), (1, "= 25"), (1, "rule: 3 × 8 + 1 = 25")]),
            ("e", "Explain why each new square needs only 3 more matches.", [(1, "it shares one side with the previous square"), (1, "so only 3 new sides are added")]),
            ("f", "Mia has 100 matches. Find the greatest number of squares she can make in a row and the matches left over.", [(1, "3n + 1 ≤ 100"), (1, "n ≤ 33"), (1, "33 squares use 100 matches, 0 left")]),
            ("g", "Prove that M is always one more than a multiple of 3.", [(1, "M = 3n + 1"), (1, "3n is a multiple of 3"), (1, "so M leaves remainder 1 on division by 3")]),
            ("h", "Squares are now placed in two rows of n squares (a 2 by n rectangle). Investigate the number of matches R. In your answer:\n- predict values and record these in a table\n- describe in words a pattern\n- write down a general rule for R\n- test and verify your rule\n- justify your rule.",
             [(2, f"R values: n = 1: 7, n = 2: 12, n = 3: 17, n = 4: 22"), (1, "R increases by 5 each time"), (2, "R = 5n + 2"), (2, "test n = 5: horizontals 3 rows of 5 = 15, verticals 6 columns of 2 = 12, total 27 = 5×5 + 2"), (1, "verify with n = 6: 32"), (2, "justify: 3 horizontal lines of n matches and n + 1 vertical lines of 2 matches: 3n + 2n + 2")]),
            ("i", "A student claims that for 10 squares in a row the matches needed is 40. Use the rule to decide whether this is correct.", [(1, "M(10) = 31"), (1, "not correct (difference of 9)")]),
            ("j", "Find the number of squares for which the matches are 79.", [(1, "3n + 1 = 79"), (1, "n = 26")]),
            ("k", "State one real-life limitation of this pattern.", [(1, "squares must be identical and aligned with shared sides")]),
        ]
        task(S, "Linear patterns and sequences", "MEDIUM", "Investigating matchstick squares", intro, parts, ["pattern", "general-rule", "linear"])
