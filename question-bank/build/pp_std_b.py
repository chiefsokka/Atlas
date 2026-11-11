import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from pp_common import PP, part, write

TOPIC = "Investigating patterns (Criterion B)"
NAMES = ["Rafael", "Amina", "Kenji", "Priya", "Tomas", "Leila", "Chidi", "Sofia", "Wei", "Hana", "Marcus", "Zara", "Ivan", "Noor", "Elena",
         "Arjun", "Mei", "Callum", "Fatima", "Diego", "Anika", "Joon", "Bruno", "Salma", "Owen", "Yara", "Pavel", "Lina", "Samir", "Tess"]

def co(f):
    f0, f1, f2 = Fr(f(Fr(0))), Fr(f(Fr(1))), Fr(f(Fr(2)))
    a = (f2 - 2 * f1 + f0) / 2
    b = f1 - f0 - a
    return a, b, f0

def num(x):
    x = Fr(x)
    return str(x.numerator) if x.denominator == 1 else f"({x.numerator}/{x.denominator})"

def poly(f, sym="n"):
    a, b, c = co(f)
    s = ""
    for k, t in ((a, sym + "²"), (b, sym), (c, "")):
        if k == 0: continue
        mag = abs(k)
        body = (t if (mag == 1 and t) else num(mag) + t)
        s += (" − " if k < 0 else " + ") + body if s else ("−" if k < 0 else "") + body
    return s or "0"

def val(f, n):
    v = Fr(f(Fr(n)))
    assert v.denominator == 1, (n, v)
    return int(v)

def ordinal_desc(f):
    a, b, c = co(f)
    v = [val(f, n) for n in range(1, 7)]
    d = [v[i + 1] - v[i] for i in range(5)]
    if a == 0:
        return f"The value increases by {d[0]} at every stage (constant first difference {d[0]}).", f"increases by {d[0]} each stage"
    sd = d[1] - d[0]
    return (f"The first differences are {d[0]}, {d[1]}, {d[2]}, {d[3]} and increase by {sd} each time (constant second difference {sd}), so the pattern is quadratic.",
            f"differences {d[0]}, {d[1]}, {d[2]}, ... increase by {sd} each time")

# (id) ctx, sym, unit, f, g, ext, why_q, why_a, lim_a, k, N, m, ruleF, ruleG, diff
D = []
def add(**kw): D.append(kw)

add(diff="EASY", sym="M", unit="matchsticks",
    ctx="Dimitri builds a row of squares from matchsticks. Stage 1 is one square made from 4 matchsticks. For stage 2 he adds a second square beside the first, sharing one matchstick side, and so on. Stage n is a row of n squares in a line. Let M be the number of matchsticks in stage n.",
    f=lambda n: 3*n+1, g=lambda n: 4*n+1,
    ext="Dimitri now joins regular pentagons side to side in a row in the same way. Stage 1 is one pentagon (5 matchsticks), stage 2 has 9 matchsticks and stage 3 has 13. Let P be the number of matchsticks in stage n.", gsym="P",
    why_q="Explain, by thinking about how each new square is added, why the rule contains the number 3 multiplying n.",
    why_a="Each new square shares one side with the previous square, so it needs only 3 new matchsticks (top, bottom and one side); the extra 1 is the matchstick on the left side of the first square.",
    lim_a="The rule works only for whole numbers of squares (n a positive integer); a very long row of matchsticks would also be physically unstable, so the rule cannot be trusted for huge n.",
    k=6, N=40, m=33, gw="pentagons")
add(diff="EASY", sym="T", unit="items (posts and rails)",
    ctx="Ngozi builds a boundary fence from identical panels. Each panel has 4 horizontal rails, and a post stands at each end of a panel, so neighbouring panels share a post. Stage 1 is a single panel with 2 posts and 4 rails. Stage n is a fence of n panels. Let T be the total number of posts and rails needed for stage n.",
    f=lambda n: 5*n+1, g=lambda n: 6*n+1,
    ext="Her neighbour adds a third post at the middle of every panel (also keeping 4 rails per panel). Stage 1 needs 7 items, stage 2 needs 13 and stage 3 needs 19. Let S be the total number of posts and rails for stage n.", gsym="S",
    why_q="Explain why the rule for T has a constant term of +1.",
    why_a="Each panel adds 1 new post and 4 rails (5 items), but the very first panel needs a post at both ends, so there is one extra starting post: n panels need n + 1 posts.",
    lim_a="The rule assumes a straight fence with identical panels; a corner or a gate, or a last panel cut to a shorter length, would break the pattern.",
    k=8, N=60, m=45, gw="posts")
add(diff="EASY", sym="S", unit="people seated",
    ctx="A café pushes rectangular tables together end to end to make one long table. A single table seats 2 people along each long side and 1 person at each end. When tables are joined, the end seats at the joins are lost. Stage 1 seats 6 people, stage 2 seats 10 and stage 3 seats 14. Let S be the number of people seated at stage n (n tables).",
    f=lambda n: 4*n+2, g=lambda n: 6*n+2,
    ext="The café buys wider tables that seat 3 people along each long side and still 1 at each end. Stage 1 seats 8 people, stage 2 seats 14 and stage 3 seats 20. Let W be the number seated at stage n.", gsym="W",
    why_q="Use the layout of the tables to explain the meaning of the 4 and the 2 in the rule for S.",
    why_a="Each table adds 2 + 2 = 4 seats along its long sides (the 4); the 2 is the two end seats at the far ends of the whole long table, which are never lost.",
    lim_a="A real room has limited length, so there is a largest n that fits; also very long tables may not be practical for serving.",
    k=7, N=25, m=24, gw="wider tables")
add(diff="EASY", sym="B", unit="slabs",
    ctx="A rectangular lawn is 2 m wide and n m long. It is surrounded by a path one slab wide made of square 1 m by 1 m slabs, including the four corners. Stage 1 has a lawn 2 m by 1 m and the path uses 10 slabs. Stage 2 uses 12 slabs and stage 3 uses 14. Let B be the number of slabs in the path at stage n.",
    f=lambda n: 2*n+8, g=lambda n: 2*n+10,
    ext="A second lawn is 3 m wide and n m long, with the same kind of path. Stage 1 uses 12 slabs, stage 2 uses 14 slabs and stage 3 uses 16 slabs. Let C be the number of slabs for this lawn at stage n.", gsym="C",
    why_q="Explain why the path needs 2 slabs for every extra metre of lawn length.",
    why_a="Each extra metre of length adds one slab to the path along the top side and one slab along the bottom side, so 2 more slabs; the 8 comes from the two ends of the path (2 × 4 slabs).",
    lim_a="The rule only applies to a rectangular lawn exactly 2 m wide with a path one slab wide; if slabs must be cut or the lawn has a corner feature the count changes.",
    k=9, N=80, m=50, gw="3 m wide lawn")
add(diff="EASY", sym="F", unit="faces",
    ctx="Amaru stacks identical wooden cubes in a tower on a table. He paints every face that can be seen or touched, so the top and the sides are painted but not the face on the table or the faces where cubes touch. Stage 1 is one cube with 5 painted faces. Stage 2 is a tower of 2 cubes with 9 painted faces. Stage n is a tower of n cubes. Let F be the number of painted faces.",
    f=lambda n: 4*n+1, g=lambda n: 3*n+2,
    ext="Amaru now lays n cubes in a straight row on the table, side by side and touching, and paints the same kinds of faces (not the faces on the table or touching). Stage 1 has 5 painted faces, stage 2 has 8 and stage 3 has 11. Let R be the number of painted faces.", gsym="R",
    why_q="Explain why the number of painted faces increases by 4 each time a cube is added to the tower.",
    why_a="Each new cube adds 4 new painted side faces. Its bottom face covers the old top face, but its own top face is painted instead, so the number of painted top faces stays at 1; hence +4 per cube and the +1 is the single painted top face.",
    lim_a="The rule counts faces for a perfect stack; a real tower of cubes would fall over once very tall, and the rule says nothing about paint thickness or hidden faces.",
    k=10, N=100, m=30, gw="a row of cubes")
add(diff="EASY", sym="S", unit="seats",
    ctx="A small concert hall has seats arranged in rows. The front row (row 1) has 12 seats and, because the hall widens towards the back, each row has 2 more seats than the row in front of it. Row 2 has 14 seats and row 3 has 16 seats. Let S be the number of seats in row n.",
    f=lambda n: 2*n+10, g=lambda n: 3*n+5,
    ext="The balcony is designed differently: its row 1 has 8 seats, row 2 has 11 seats and row 3 has 14 seats. Let B be the number of seats in row n of the balcony.", gsym="B",
    why_q="Explain what the 2 and the 10 in the rule represent in the seating plan.",
    why_a="The 2 is the number of extra seats added in each successive row; the 10 is the number of seats a notional row 0 would have (12 − 2), the starting value before the rows widen.",
    lim_a="The rule would give impossible values for rows beyond the back wall of the hall, since the number of rows is limited and the hall cannot widen forever.",
    k=8, N=30, m=17, gw="balcony rows")
add(diff="EASY", sym="L", unit="mm",
    ctx="A craft chain is made of n metal links joined in a line. Each link is 30 mm long and each link overlaps the next by 5 mm. Stage 1 is a single link, length 30 mm. Stage 2 has two links, total length 55 mm, and stage 3 has three links, total length 80 mm. Let L be the total length of the chain in millimetres at stage n.",
    f=lambda n: 25*n+5, g=lambda n: 25*n+10,
    ext="A second chain uses links 35 mm long that overlap by 10 mm. Stage 1 has length 35 mm, stage 2 has length 60 mm and stage 3 has length 85 mm. Let K be the total length of this chain in millimetres at stage n.", gsym="K",
    why_q="Explain, using the length of each link and the overlap, why the length increases by 25 mm each stage.",
    why_a="Each new link adds its length of 30 mm but 5 mm of it overlaps the previous link, so it adds 30 − 5 = 25 mm; the +5 is the overlap counted twice for the first link (30 = 25 + 5).",
    lim_a="The rule assumes links lie exactly in a straight line and overlap by exactly 5 mm; a real chain bends and stretches, and a very long chain would sag.",
    k=12, N=200, m=44, gw="the second chain")
add(diff="EASY", sym="P", unit="slices",
    ctx="Kai cuts a circular pizza with straight cuts that all pass through the centre, never cutting along the same line twice. One cut gives 2 slices (stage 1). Two cuts give 4 slices (stage 2). Three cuts give 6 slices (stage 3). Let P be the number of slices at stage n (n cuts).",
    f=lambda n: 2*n, g=lambda n: n+1,
    ext="Kai then cuts a rectangular flatbread using n straight parallel cuts from one edge to the opposite edge. One cut gives 2 pieces, two cuts give 3 pieces and three cuts give 4 pieces. Let Q be the number of pieces at stage n.", gsym="Q",
    why_q="Explain why each extra cut through the centre of the pizza adds exactly 2 slices.",
    why_a="A new cut through the centre is a diameter, so it splits two opposite existing slices in two, giving 2 extra slices each time.",
    lim_a="Slices of a pizza cannot be thinner than the pizza topping or knife allows, so for large n the slices would be unrealistic; the rule also needs every cut to go through the centre.",
    k=9, N=75, m=36, gw="the flatbread")
add(diff="EASY", sym="H", unit="cm",
    ctx="A caretaker stacks identical plastic chairs. One chair is 80 cm tall. Each extra chair placed on the stack raises the total height by only 5 cm. Stage 1 (one chair) has a height of 80 cm, stage 2 has a height of 85 cm and stage 3 has a height of 90 cm. Let H be the height of a stack of n chairs, in centimetres.",
    f=lambda n: 5*n+75, g=lambda n: 7*n+43,
    ext="She also stacks stools. One stool is 50 cm tall and each extra stool raises the stack by 7 cm. Stage 1 is 50 cm, stage 2 is 57 cm and stage 3 is 64 cm. Let G be the height of a stack of n stools, in centimetres.", gsym="G",
    why_q="Explain what the 5 and the 75 in the rule represent for the stack of chairs.",
    why_a="The 5 is the extra height added by each chair; the first chair is 80 cm = 5 + 75, so 75 cm is the part of the stack height not accounted for by the 5 cm per chair.",
    lim_a="A stack of chairs cannot be taller than the ceiling or stable; the rule also fails if the chairs are not identical.",
    k=11, N=18, m=22, gw="stools")
add(diff="EASY", sym="C", unit="pieces",
    ctx="For a festival, Lucia hangs a line of bunting. The line has 4 loop fixings in total, 2 at each end, and each triangular flag needs 3 clips. Stage 1 is a line with 1 flag, needing 7 pieces (clips and loops), stage 2 needs 10 pieces and stage 3 needs 13 pieces. Let C be the total number of pieces (clips and loops) needed for n flags.",
    f=lambda n: 3*n+4, g=lambda n: 2*n+10,
    ext="A second design uses only 2 clips per flag but needs a fixing kit of 10 pieces for the line. Stage 1 needs 12 pieces, stage 2 needs 14 pieces and stage 3 needs 16 pieces. Let D be the total number of pieces for n flags in this design.", gsym="D",
    why_q="Explain why the rule for C contains both a multiple of n and a constant.",
    why_a="Each flag needs its own 3 clips, so the amount grows by 3 per flag (3n); the 4 loop fixings are needed once however many flags there are, giving the constant 4.",
    lim_a="The rule needs a whole number of flags and a line of limited length; a very long line would need extra posts to hold it up, adding fixings not in the rule.",
    k=9, N=45, m=28, gw="the second design")

# MEDIUM
add(diff="MEDIUM", sym="S", unit="slabs and planters",
    ctx="A landscaper designs a square patio of n by n white slabs, each 1 m by 1 m, and puts one planter at each of the four corners of the patio. Stage 1 is a 1 by 1 patio with 4 planters, so 5 items. Stage 2 uses 8 items, and stage 3 uses 13 items. Let S be the total number of slabs and planters at stage n.",
    f=lambda n: n*n+4, g=lambda n: n*n+2*n+4,
    ext="The landscaper then designs a rectangular patio that is n slabs wide and (n + 2) slabs long, again with 4 corner planters. Stage 1 uses 7 items, stage 2 uses 12 items and stage 3 uses 19 items. Let R be the total number of items at stage n.", gsym="R",
    why_q="Explain why the rule for S contains the term n².",
    why_a="A square patio n slabs by n slabs uses n × n = n² slabs; the 4 planters are fixed whatever the size of the patio.",
    lim_a="A real patio cannot be larger than the garden; also the planters would take up space, so the slab count no longer equals n² near the corners.",
    k=7, N=30, m=9, gw="the rectangular patio")
add(diff="MEDIUM", sym="T", unit="tiles",
    ctx="A floor is tiled in L-shaped strips. Stage n is an L made of one column of n tiles and one row of n tiles which share the corner tile. Stage 1 is a single tile, stage 2 has 3 tiles and stage 3 has 5 tiles. Let T be the number of tiles in stage n.",
    f=lambda n: 2*n-1, g=lambda n: 4*n+1,
    ext="A different design is a plus-shaped cross. Stage n has a centre tile and four arms, each arm made of n tiles. Stage 1 has 5 tiles, stage 2 has 9 tiles and stage 3 has 13 tiles. Let X be the number of tiles in the cross at stage n.", gsym="X",
    why_q="Explain, using the shape of the L, why the rule is 2n − 1 and not 2n.",
    why_a="The column has n tiles and the row has n tiles, but the corner tile belongs to both, so it would be counted twice; subtract 1 to give 2n − 1.",
    lim_a="The rule counts whole tiles only; if the tiles were cut to fit a wall, or if n were not an integer, the rule would not apply.",
    k=11, N=60, m=40, gw="the cross")
add(diff="MEDIUM", sym="P", unit="panels",
    ctx="A solar farm is built in stages. Stage n has n rows of panels with (n + 3) panels in each row. Stage 1 has 1 row of 4 panels, stage 2 has 2 rows of 5 panels and stage 3 has 3 rows of 6 panels. Let P be the total number of panels at stage n.",
    f=lambda n: n*n+3*n, g=lambda n: 5*n+8,
    ext="Design B places panels in a single line with a fixed block of 8 spare panels. Stage 1 uses 13 panels, stage 2 uses 18 panels and stage 3 uses 23 panels. Let Q be the total number of panels in Design B at stage n.", gsym="Q",
    why_q="Explain how the structure of the rows leads to a rule of the form n(n + 3).",
    why_a="There are n rows and each row has n + 3 panels, so the total is the product n × (n + 3), which expands to n² + 3n.",
    lim_a="Land area is limited, so there is a maximum number of rows; the rule also ignores gaps between rows or access paths.",
    k=8, N=25, m=12, gw="Design B")
add(diff="MEDIUM", sym="O", unit="oranges",
    ctx="A grocer builds a pyramid display of oranges in layers. In the layer numbered n (counting from the top) the oranges form a square block n oranges wide and n oranges long. Layer 1 has 1 orange, layer 2 has 4 oranges and layer 3 has 9 oranges. Let O be the number of oranges in layer n.",
    f=lambda n: n*n, g=lambda n: n*(n+1)/2,
    ext="A second display uses triangular layers. The layer numbered n has rows of 1, 2, 3, ... up to n oranges. Layer 1 has 1 orange, layer 2 has 3 oranges and layer 3 has 6 oranges. Let T be the number of oranges in a triangular layer n.", gsym="T",
    why_q="Explain why the number of oranges in a square layer is n².",
    why_a="The layer is a square array with n rows and n oranges in each row, so n × n = n².",
    lim_a="The rule counts one layer only, it does not give the total in the whole pyramid, and real oranges would roll or compress, so very large layers are not practical.",
    k=9, N=25, m=14, gw="triangular layers", rg="n(n + 1)/2")
add(diff="MEDIUM", sym="H", unit="holes",
    ctx="A teacher folds a long paper strip concertina-style n times, giving n + 1 equal panels. She draws 3 stars on each panel and 2 extra stars on a cover tab, then punches out every star. Stage 1 has 8 holes, stage 2 has 11 holes and stage 3 has 14 holes. Let H be the total number of holes at stage n.",
    f=lambda n: 3*n+5, g=lambda n: (n+1)**2+4,
    ext="She then folds a square sheet both ways, n folds in each direction, giving (n + 1) by (n + 1) panels with 1 star on each panel plus 4 stars on the corners. Stage 1 has 8 holes, stage 2 has 13 holes and stage 3 has 20 holes. Let K be the number of holes at stage n.", gsym="K",
    why_q="Explain why n folds produce n + 1 panels, and how this leads to the term 3n in the rule for H.",
    why_a="Each fold creates one more panel than the number of folds, so n folds give n + 1 panels; with 3 stars on each panel, that is 3(n + 1) = 3n + 3, and with the 2 tab stars the rule is 3n + 5.",
    lim_a="A paper strip can only be folded a limited number of times before it becomes too thick, so the rule cannot hold for large n.",
    k=10, N=48, m=30, gw="the square sheet", rg="(n + 1)² + 4")
add(diff="MEDIUM", sym="I", unit="tiles",
    ctx="A square floor has side (n + 2) tiles. The 4 corner tiles are gold. The non-corner tiles around the outside are blue and the remaining tiles in the middle are white. Stage 1 is a 3 by 3 floor with 1 white tile in the middle, stage 2 is 4 by 4 with 4 white tiles and stage 3 is 5 by 5 with 9 white tiles. Let I be the number of white tiles at stage n.",
    f=lambda n: n*n, g=lambda n: 4*n,
    ext="At each stage, let E be the number of blue (non-corner edge) tiles. Stage 1 has 4 blue tiles, stage 2 has 8 blue tiles and stage 3 has 12 blue tiles.", gsym="E",
    why_q="Explain why the white tiles form a square of side n.",
    why_a="Removing the outer border of tiles from an (n + 2) by (n + 2) floor leaves an n by n block, so there are n × n = n² white tiles.",
    lim_a="The rule relies on a perfectly square floor with a single tile border; an alcove or a pillar in the floor would change the number of white tiles.",
    k=8, N=40, m=15, gw="the blue tiles")
add(diff="MEDIUM", sym="P", unit="posts",
    ctx="A farmer builds a row of n pens in a straight line. Each pen is 6 m wide. Along the top fence and the bottom fence, posts are placed every 2 m, including at the ends of each pen, and neighbouring pens share the posts on the dividing fence. Stage 1 (one pen) needs 8 posts. Stage 2 needs 14 posts and stage 3 needs 20 posts. Let P be the total number of posts for n pens.",
    f=lambda n: 6*n+2, g=lambda n: 9*n+3,
    ext="She then builds two rows of n pens, one behind the other, sharing the middle fence line, with posts placed every 2 m along all three horizontal fence lines. Stage 1 needs 12 posts, stage 2 needs 21 posts and stage 3 needs 30 posts. Let Q be the total number of posts for this layout.", gsym="Q",
    why_q="Explain why each extra pen adds 6 posts to the row.",
    why_a="A new 6 m pen adds 3 new posts along its top fence and 3 along its bottom fence (posts every 2 m, one end shared), which is 6 posts.",
    lim_a="The farmer's field has a fixed length, so n has a maximum; and where the ground is uneven or has a gate, posts will not be exactly 2 m apart.",
    k=9, N=35, m=26, gw="two rows of pens")
add(diff="MEDIUM", sym="R", unit="m",
    ctx="A model railway designer builds step-shaped staircases from unit squares. Stage n has n steps, each step 2 m wide and 1 m high, forming a staircase whose outline runs along every step edge. Stage 1 is one step with an outline (perimeter) of 6 m, stage 2 has a perimeter of 12 m and stage 3 has a perimeter of 18 m. Let R be the perimeter in metres at stage n.",
    f=lambda n: 6*n, g=lambda n: 10*n,
    ext="A second staircase has steps 3 m wide and 2 m high. Stage 1 has a perimeter of 10 m, stage 2 has 20 m and stage 3 has 30 m. Let W be the perimeter in metres at stage n.", gsym="W",
    why_q="Explain why the perimeter of a step staircase equals the perimeter of the rectangle that surrounds it.",
    why_a="The horizontal parts of the staircase outline add up to the width of the surrounding rectangle and the vertical parts add up to its height, so the stepped outline has the same length as the rectangle (2n + n) × 2 = 6n.",
    lim_a="The rule only applies when all steps are identical in size and the staircase is drawn on a flat plane; a real staircase with a landing would not follow it.",
    k=10, N=150, m=37, gw="the wider staircase")
add(diff="MEDIUM", sym="M", unit="matchsticks",
    ctx="Sana joins regular hexagons made of matchsticks in a straight row, each hexagon sharing one side with the next. Stage 1 is a single hexagon with 6 matchsticks, stage 2 has 2 hexagons sharing a side with 11 matchsticks, and stage 3 has 16 matchsticks. Let M be the number of matchsticks at stage n (n hexagons).",
    f=lambda n: 5*n+1, g=lambda n: 3*n+11,
    ext="Design B uses a fixed frame of 11 matchsticks plus 3 matchsticks for each hexagon. Stage 1 has 14 matchsticks, stage 2 has 17 and stage 3 has 20. Let B be the number of matchsticks in Design B at stage n.", gsym="B",
    why_q="Explain why the rule for M has coefficient 5 for n.",
    why_a="Every new hexagon shares one side with the previous hexagon so it needs 6 − 1 = 5 new matchsticks; the +1 comes from the first hexagon having all 6 sides (5 + 1).",
    lim_a="Matchsticks are of fixed length, so a long row would be fragile; also it assumes a perfectly regular row with each hexagon sharing exactly one side.",
    k=7, N=120, m=48, gw="Design B")
add(diff="MEDIUM", sym="G", unit="tiles",
    ctx="A gardener lays rectangular flower beds. The bed at stage n measures n m by (n + 1) m and is covered with n(n + 1) square 1 m tiles. Stage 1 uses 2 tiles, stage 2 uses 6 tiles and stage 3 uses 12 tiles. Let G be the number of tiles needed for the bed at stage n.",
    f=lambda n: n*(n+1), g=lambda n: 4*n+6,
    ext="Around each bed she also lays a border one tile wide (including corners). Stage 1 needs 10 border tiles, stage 2 needs 14 and stage 3 needs 18. Let E be the number of border tiles at stage n.", gsym="E",
    why_q="Explain why the number of tiles in the bed can be written as n(n + 1).",
    why_a="The bed is n tiles wide and n + 1 tiles long, so the total number of tiles is the product of its width and length, n × (n + 1).",
    lim_a="Tiles are cut at awkward corners in practice and the garden has a fixed size, so the rule is not valid for large n.",
    k=8, N=30, m=17, gw="the border", rf="n(n + 1)")

# HARD
add(diff="HARD", sym="H", unit="handshakes",
    ctx="At a school science fair, n judges meet. Every judge shakes hands exactly once with every other judge. Stage 1 is one judge, who shakes no hands (0 handshakes). Stage 2 has 2 judges and 1 handshake, stage 3 has 3 judges and 3 handshakes, and stage 4 has 6 handshakes. Let H be the total number of handshakes at stage n.",
    f=lambda n: n*(n-1)/2, g=lambda n: n-1,
    ext="At a second meeting, one chair greets each of the other n − 1 judges, and no other handshakes happen. Stage 1 has 0 handshakes, stage 2 has 1 and stage 3 has 2. Let C be the number of handshakes at stage n.", gsym="C",
    why_q="Explain why the product n(n − 1) must be divided by 2 to find the number of handshakes.",
    why_a="Each of the n judges shakes hands with n − 1 others, giving n(n − 1), but this counts every handshake twice (once for each person), so divide by 2.",
    lim_a="The rule counts only pairs; it would not be correct if people shook hands more than once, and a real meeting with a very large n is not possible in one room.",
    k=9, N=40, m=21, gw="the chair", rf="n(n − 1)/2")
add(diff="HARD", sym="D", unit="dots",
    ctx="A designer builds hexagonal dot patterns. Stage 1 is one centre dot surrounded by a ring of 6 dots (7 dots in all). Stage 2 adds a second hexagonal ring around stage 1 with 12 dots (19 dots in all). Stage 3 adds a third ring of 18 dots (37 dots in all). Stage n has n rings. Let D be the total number of dots at stage n.",
    f=lambda n: 3*n*n+3*n+1, g=lambda n: 6*n,
    ext="Let R be the number of dots in the outermost ring only, at stage n. Stage 1 has 6 dots, stage 2 has 12 dots and stage 3 has 18 dots.", gsym="R",
    why_q="Explain why the outermost ring at stage n has 6n dots, and how adding rings gives a total of 1 + 6(1 + 2 + ... + n).",
    why_a="Each side of the hexagon ring n has n dots along it (corner shared), so the ring has 6n dots; the total is the centre dot plus rings of 6, 12, ..., 6n, i.e. 1 + 6 × n(n + 1)/2 = 3n² + 3n + 1.",
    lim_a="The rule assumes perfectly regular rings of dots; for large n the dots would no longer fit on a page or screen, and the rule says nothing about gaps.",
    k=6, N=50, m=11, gw="the outer ring", rf="3n² + 3n + 1")
add(diff="HARD", sym="M", unit="matchsticks",
    ctx="Bashir builds staircases from matchsticks. Stage n is a staircase with n columns of unit squares, with column heights 1, 2, ..., n from left to right, and every unit square edge is one matchstick (shared edges are one matchstick). Stage 1 is one square with 4 matchsticks, stage 2 uses 10 matchsticks and stage 3 uses 18 matchsticks. Let M be the number of matchsticks at stage n.",
    f=lambda n: n*n+3*n, g=lambda n: 8*n+6,
    ext="Design B is a straight ramp with 8 matchsticks added at each stage and a base of 6 matchsticks. Stage 1 needs 14, stage 2 needs 22 and stage 3 needs 30 matchsticks. Let R be the number of matchsticks in the ramp at stage n.", gsym="R",
    why_q="Explain how counting the horizontal and the vertical matchsticks separately leads to a quadratic rule for M.",
    why_a="There are n(n + 3)/2 horizontal matchsticks (column k has k + 1 of them) and also n(n + 3)/2 vertical matchsticks, so the total is n(n + 3) = n² + 3n; it is quadratic because both the number of columns and their heights grow with n.",
    lim_a="A real matchstick structure of large n would collapse and the model ignores glue or thickness; it also needs n to be a whole number.",
    k=8, N=40, m=13, gw="the ramp", rf="n² + 3n")
add(diff="HARD", sym="B", unit="black squares",
    ctx="A board game has a chessboard-style pattern of black and white unit squares. Stage n is a square board with side (2n + 1) squares, coloured so that the four corner squares are black and colours alternate. Stage 1 is a 3 by 3 board with 5 black squares, stage 2 is 5 by 5 with 13 black squares and stage 3 is 7 by 7 with 25 black squares. Let B be the number of black squares at stage n.",
    f=lambda n: 2*n*n+2*n+1, g=lambda n: 2*n*n+4*n+2,
    ext="A longer board has width (2n + 1) squares and length (2n + 3) squares, with the same colouring and black corners. Stage 1 is a 3 by 5 board with 8 black squares, stage 2 is a 5 by 7 board with 18 black squares and stage 3 is a 7 by 9 board with 32 black squares. Let L be the number of black squares at stage n.", gsym="L",
    why_q="Explain why the number of black squares is one more than the number of white squares on a board with an odd side length.",
    why_a="On an odd by odd board the colours alternate along each row, and every row starts and ends with black, so each row has one more black than white; with an odd number of rows that gives exactly one more black overall.",
    lim_a="The rule applies only when corners are black and the sides are odd; a board with an even side would have equal black and white squares.",
    k=7, N=50, m=9, gw="the longer board", rf="2n² + 2n + 1")
add(diff="HARD", sym="C", unit="cubes",
    ctx="A toy maker builds 3D cube staircases. Stage n has n steps, 3 cubes deep. Step 1 is 1 cube high, step 2 is 2 cubes high, and so on up to n. Stage 1 uses 3 cubes, stage 2 uses 9 cubes and stage 3 uses 18 cubes. Let C be the number of cubes at stage n.",
    f=lambda n: 3*n*(n+1)/2, g=lambda n: 5*n*(n+1)/2,
    ext="A larger model makes the staircase 5 cubes deep instead of 3, with the same step heights. Stage 1 uses 5 cubes, stage 2 uses 15 cubes and stage 3 uses 30 cubes. Let D be the number of cubes at stage n.", gsym="D",
    why_q="Explain how adding the heights 1 + 2 + 3 + ... + n leads to the factor n(n + 1)/2 in the rule.",
    why_a="The number of cubes in one slice of the staircase is the triangular number 1 + 2 + ... + n = n(n + 1)/2, and with 3 identical slices the total is 3n(n + 1)/2.",
    lim_a="Real cubes are fixed size so very large models become impractical, and the rule needs integer n only.",
    k=8, N=60, m=10, gw="the deeper model", rf="3n(n + 1)/2", rg="5n(n + 1)/2")
add(diff="HARD", sym="P", unit="pieces",
    ctx="A baker cuts a flat round pancake using n straight cuts, each cut crossing every other cut at a different point inside the pancake, to make as many pieces as possible. 1 cut gives 2 pieces (stage 1), 2 cuts give 4 pieces (stage 2), 3 cuts give 7 pieces (stage 3) and 4 cuts give 11 pieces. Let P be the greatest number of pieces after n cuts.",
    f=lambda n: (n*n+n+2)/2, g=lambda n: n+1,
    ext="The baker then cuts a loaf of bread into slices using n parallel cuts. 1 cut gives 2 pieces, 2 cuts give 3 pieces and 3 cuts give 4 pieces. Let S be the number of slices after n parallel cuts.", gsym="S",
    why_q="Explain why the nth cut can add n new pieces to a pancake.",
    why_a="The nth cut crosses the previous n − 1 cuts at n − 1 points, which splits the cut into n segments; each segment divides an existing piece into two, adding n new pieces.",
    lim_a="The rule needs every pair of cuts to cross inside the pancake at distinct points, which becomes impossible with a knife of limited width for very large n.",
    k=8, N=30, m=14, gw="the bread loaf", rf="(n² + n + 2)/2")
add(diff="HARD", sym="W", unit="bricks",
    ctx="A wall is built in n courses (rows) with the courses getting longer towards the base. The top course has 3 bricks, the course below it has 4 bricks, and each lower course has one more brick, so course k from the top has (k + 2) bricks. Stage 1 has 3 bricks, stage 2 has 7 bricks and stage 3 has 12 bricks. Let W be the total number of bricks in a wall with n courses.",
    f=lambda n: n*(n+5)/2, g=lambda n: 4*n,
    ext="A straight-sided wall of the same height has 4 bricks in every course. Stage 1 has 4 bricks, stage 2 has 8 and stage 3 has 12. Let S be the number of bricks in the straight wall at stage n.", gsym="S",
    why_q="Explain how the sum 3 + 4 + 5 + ... + (n + 2) is related to the triangular numbers.",
    why_a="The sum is (1 + 2 + ... + n) + 2n, because each course has k + 2 bricks; n(n + 1)/2 + 2n = n(n + 5)/2.",
    lim_a="The rule assumes every course is exactly one brick longer than the one above, all the way down; a real wall has a limited site width and mortar gaps, so the rule cannot be extended to very large n.",
    k=9, N=30, m=12, gw="the straight wall", rf="n(n + 5)/2")
add(diff="HARD", sym="D", unit="diagonals",
    ctx="A designer draws regular polygons. Stage 1 is a triangle, stage 2 is a square (4 sides), stage 3 is a pentagon (5 sides) and stage n is a polygon with (n + 2) sides. She draws every diagonal (a straight line joining two vertices that are not neighbours). The triangle has 0 diagonals, the square has 2, the pentagon has 5 and the hexagon has 9. Let D be the number of diagonals at stage n.",
    f=lambda n: (n+2)*(n-1)/2, g=lambda n: n,
    ext="She then draws diagonals only from one chosen vertex, so the polygon is split into triangles. Stage 1 gives 1 triangle, stage 2 gives 2 triangles and stage 3 gives 3 triangles. Let T be the number of triangles at stage n.", gsym="T",
    why_q="Explain why each vertex of an (n + 2)-sided polygon has (n − 1) diagonals and why the total must be halved.",
    why_a="From a vertex you can draw a diagonal to every vertex except itself and its 2 neighbours: (n + 2) − 3 = n − 1; each diagonal is counted from both ends so the total is (n + 2)(n − 1)/2.",
    lim_a="The rule is for polygons with whole-number numbers of sides only; for very large n the polygon is practically a circle and the diagonals cannot be drawn clearly.",
    k=8, N=48, m=13, gw="the triangles", rf="(n + 2)(n − 1)/2")
add(diff="HARD", sym="G", unit="matches",
    ctx="In a school football league, n teams each play every other team twice, once at home and once away. Stage 1 is 1 team and 0 matches. Stage 2 has 2 teams and 2 matches, stage 3 has 3 teams and 6 matches and stage 4 has 4 teams and 12 matches. Let G be the total number of matches played at stage n.",
    f=lambda n: n*(n-1), g=lambda n: n-1,
    ext="A knockout tournament with n teams has one team eliminated in every match. Stage 1 has 0 matches, stage 2 has 1 match and stage 3 has 2 matches. Let K be the number of matches in the knockout tournament at stage n.", gsym="K",
    why_q="Explain why the rule for G does not need to be divided by 2, unlike the number of handshakes among n people.",
    why_a="A home match and an away match between two teams are different matches, so ordered pairs are counted: each of the n teams hosts n − 1 matches, giving n(n − 1) with nothing double counted.",
    lim_a="The rule assumes all teams play the same number of matches and no matches are cancelled; for large n the season would be too long to complete.",
    k=9, N=30, m=14, gw="the knockout", rf="n(n − 1)")
add(diff="HARD", sym="V", unit="dots",
    ctx="A pattern of dots is built in layers. Layer 1 is a single dot. Each new layer k adds a V-shaped group of (4k − 3) dots. Stage n consists of layers 1 up to n. Stage 1 has 1 dot, stage 2 has 6 dots (1 + 5), stage 3 has 15 dots (6 + 9) and stage 4 has 28 dots (15 + 13). Let V be the total number of dots at stage n.",
    f=lambda n: 2*n*n-n, g=lambda n: n*n,
    ext="A second pattern has stage n arranged as a square of n dots by n dots. Stage 1 has 1 dot, stage 2 has 4 dots and stage 3 has 9 dots. Let Q be the number of dots in the square pattern at stage n.", gsym="Q",
    why_q="Explain why the differences between stages 1, 6, 15, 28 increase by 4 each time.",
    why_a="The difference between stage k and stage k − 1 is the new layer, 4k − 3 dots. These layers grow by 4 dots each time (5, 9, 13, ...), so the second difference is a constant 4, which means the rule has an n² term with coefficient 4/2 = 2.",
    lim_a="The rule assumes the layers are regular V shapes without overlapping, so the dots would no longer fit on the page for large n.",
    k=7, N=40, m=15, gw="the square pattern", rf="2n² − n")

assert len(D) == 30, len(D)

def table(f, n_vals, given, qsym, unit):
    rows = ["| Stage n | " + qsym + " |", "|---|---|"]
    for n in n_vals:
        rows.append(f"| {n} | {val(f, n) if n in given else ''} |")
    return "\n".join(rows)

def build(i, d):
    f, g = d["f"], d["g"]
    sym, gsym, unit = d["sym"], d["gsym"], d["unit"]
    af = co(f); ag = co(g)
    rf = d.get("rf") or poly(f); rg = d.get("rg") or poly(g)
    quad_f = af[0] != 0; quad_g = ag[0] != 0
    nm = lambda j: NAMES[(i + j) % len(NAMES)]
    k, N, m = d["k"], d["N"], d["m"]
    # assertions on stem consistency are done via values below
    T = val(f, m)
    parts = []
    # a table
    parts.append(("a", part("Complete", f"Complete the table for stages 3, 4 and 5.\n\n" + table(f, range(1, 6), {1, 2}, sym, unit), 3,
        [f"Stage 3: {val(f,3)} (1)", f"Stage 4: {val(f,4)} (1)", f"Stage 5: {val(f,5)} (1)"], "B",
        f"{val(f,3)}, {val(f,4)}, {val(f,5)}")))
    desc_full, desc_short = ordinal_desc(f)
    descq = [f"Describe the pattern in the values of {sym} as n increases.", f"Describe how {sym} changes from one stage to the next.",
             f"Describe, in words, a pattern that you notice in the values of {sym} in your table."][i % 3]
    parts.append(("b", part("Describe", descq, 2,
        [f"Compares consecutive values / finds differences (1)", f"States the pattern: {desc_short} (1)"], "B", desc_short)))
    # rule
    if quad_f:
        ms_c = ["Identifies a quadratic pattern (constant second difference, n² term) (1)", "Correct coefficient of n² (1)", "Correct coefficient of n and constant (1)", f"Correct rule {sym} = {rf} (1) (accept equivalent forms)"]
        cm = 4
    else:
        a_, b_ = af[0], af[1]
        ms_c = [f"Identifies constant difference {int(af[1])} (1)", f"Rule has form {int(af[1])}n + c (1)", f"Correct rule {sym} = {rf} (1) (accept equivalent forms)"]
        cm = 3
    why = ("why", part("Explain", d["why_q"] if d["why_q"].startswith(("Explain", "Describe")) else d["why_q"], 3,
        ["Identifies the repeated/growing part of the structure (1)", "Links this to the correct term of the rule with reference to the diagram (1)", "Explains any remaining term (constant or adjustment) or the halving/second-difference correctly (1)"], "C", d["why_a"]))
    ruleq = [f"Find a general rule for {sym} in terms of n.", f"Write down a general rule for {sym} in terms of n.", f"Formulate an expression for {sym} in terms of n."][(i // 3) % 3]
    rule = ("c", part("Formulate" if "Formulate" in ruleq else ("Find" if ruleq.startswith("Find") else "Write down"), ruleq, cm, ms_c, "B", f"{sym} = {rf}"))
    # verify
    vk = val(f, k)
    verq = [f"Mia draws stage {k} and counts {vk} {unit}. Show that your rule gives this value.",
            f"A student works out by hand that stage {k} has {vk} {unit}. Show that your rule agrees.",
            f"Verify your rule by showing that it gives the correct value of {sym} at stage {k}, which is {vk}."][(i // 2) % 3]
    ver = ("d", part("Show that", verq, 2, [f"Substitutes n = {k} into the rule (1)", f"Evaluates correctly to {vk} (1)"], "B", f"{sym} = {vk}"))
    # predict
    vN = val(f, N)
    pq = f"Use your rule to predict the value of {sym} at stage {N}." if i % 2 == 0 else f"Find {sym} for stage {N}."
    em = 3 if quad_f else 2
    mse = ([f"Substitutes n = {N} (1)", "Correct evaluation of the n² / product term (1)", f"{sym} = {vN} (1)"] if quad_f else
           [f"Substitutes n = {N} (1)", f"{sym} = {vN} (1)"])
    pre = ("e", part("Calculate", pq, em, mse, "B", f"{vN}"))
    # solve
    if quad_f:
        sm = ["Forms the equation " + f"{rf} = {T} (1)", "Valid method: trial and improvement, factorising or formula (1)", f"n = {m} (reject any negative or non-integer solution) (1)"]
    else:
        sm = [f"Forms the equation {rf} = {T} (1)", "Rearranges correctly (1)", f"n = {m} (1)"]
    solq = [f"{nm(1)} has a display that contains {T} {unit}. Find the stage n that matches.", f"Find the stage n at which {sym} = {T}.",
            f"A design needs exactly {T} {unit}. Calculate the value of n for this design."][(i // 3) % 3]
    sol = ("f", part("Calculate" if "Calculate" in solq else "Find", solq, 3, sm, "B", f"n = {m}"))
    # justify
    claim_true = (i % 2 == 0)
    mm = m - 3 if m > 6 else m + 3
    Vc = val(f, mm) if claim_true else val(f, mm) + 1
    vals = {val(f, n) for n in range(1, 400)}
    assert (Vc in vals) == claim_true, (i, Vc)
    who = nm(2)
    if claim_true:
        jm = [f"Sets {rf} = {Vc} or tests values of n (1)", f"Finds n = {mm}, a whole number (1)", f"Concludes that {who} is correct because the stage exists (1)"]
        ja = f"Correct: n = {mm} gives {sym} = {Vc}"
    else:
        lo, hi = val(f, mm), val(f, mm + 1)
        jm = [f"Tests / solves {rf} = {Vc} (1)", f"Shows n is not a whole number (or that {Vc} lies between {lo} at n = {mm} and {hi} at n = {mm+1}) (1)", f"Concludes that {who} is not correct because no stage has {Vc} (1)"]
        ja = f"Incorrect: {lo} at n = {mm}, {hi} at n = {mm+1}, so {Vc} never occurs"
    jq = f"{who} says that there is a stage in which {sym} is exactly {Vc}. Justify whether {who} is correct."
    jus = ("g", part("Justify", jq, 3, jm, "C", ja))
    # extension
    g1, g2, g3 = (val(g, n) for n in (1, 2, 3))
    exm = ([ "Identifies structure / differences in the new values (1)", "Correct n² coefficient (1)", "Correct remaining terms (1)", f"Correct rule {gsym} = {rg} (1) (accept equivalent forms)"] if quad_g else
           [f"Identifies constant difference {int(ag[1])} (1)", f"Rule has form {int(ag[1])}n + c (1)", f"Correct rule {gsym} = {rg} (1)"])
    extq = d["ext"] + f" Find a rule for {gsym} in terms of n."
    ext = ("h", part("Find", extq, 4 if quad_g else 3, exm, "B", f"{gsym} = {rg}"))
    # compare
    fg = [val(f, n) - val(g, n) for n in range(1, 120)]
    eqs = [n for n in range(1, 120) if val(f, n) == val(g, n)]
    dg = lambda n: val(g, n) - val(f, n)
    dpoly = lambda n: Fr(g(Fr(n))) - Fr(f(Fr(n)))
    dstr = poly(dpoly)
    signs = {1 if x < 0 else (-1 if x > 0 else 0) for x in fg}  # sign of g-f
    if eqs and len(eqs) <= 2:
        es = " and ".join(str(x) for x in eqs)
        cq = f"Find the stage number(s) n at which {sym} = {gsym}, giving a reason for your answer."
        cmm = [f"Sets {rf} = {rg} (1)", "Rearranges and solves, or tests values systematically (1)", f"States n = {es} and checks both values agree (1)"]
        ca = f"n = {es}"
    elif len(signs) == 1 and 0 not in signs:
        sgn = signs.pop()
        word = f"{gsym} is greater than {sym}" if sgn == 1 else f"{sym} is greater than {gsym}"
        cq = f"Find an expression for {gsym} − {sym} in terms of n. Hence compare the two designs."
        cmm = [f"Subtracts the two rules correctly (1)", f"Simplifies to {dstr} (1)", f"Concludes {word} at every stage, with a reason (1)"]
        ca = f"{gsym} − {sym} = {dstr}; {word} at every stage"
    else:
        first = next(n for n in range(1, 120) if val(f, n) > val(g, n))
        cq = f"Find the first stage at which {sym} is greater than {gsym}. Show your working."
        cmm = [f"Compares {rf} with {rg} for different n (1)", f"Shows that at n = {first - 1} {sym} ≤ {gsym} and at n = {first} {sym} > {gsym} (1)", f"States n = {first} (1)"]
        ca = f"n = {first}"
    cmp_ = ("i", part("Find", cq, 3, cmm, "C", ca))
    # limitation
    lq = [f"State one limitation of using the rule for {sym} to model the real situation.",
          f"Comment on one limitation of your rule for {sym} when n becomes very large.",
          f"Suggest one reason why the rule for {sym} might not give a correct value in practice."][i % 3]
    lim = ("j", part("State" if lq.startswith("State") else ("Comment" if lq.startswith("Comment") else "Suggest"), lq, 2,
        ["Identifies a valid limitation linked to the context (1)", "Explains why it affects the rule or the predictions (1)"], "C", d["lim_a"]))
    order = [parts[0], parts[1], rule, ver, pre, sol, jus, why, ext, cmp_, lim] if i % 2 == 0 else \
            [parts[0], parts[1], why, rule, ver, pre, sol, jus, ext, cmp_, lim]
    P = [p for _, p in order]
    # explicit statement about the extension values
    ctx = d["ctx"]
    return ctx, P

for i, d in enumerate(D):
    ctx, P = build(i, d)
    PP("Standard Mathematics", "B-INVESTIGATION", topic=TOPIC, diff=d["diff"], context=ctx, parts=P, calc=True, sub="Investigating patterns")

write("pp-standard-mathematics-b.json")
