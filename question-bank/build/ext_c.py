from common import *
import math
S = "Extended Mathematics"
d2r = math.radians
T = "Geometry and trigonometry"

# Pythagoras / right-angled trigonometry
add(S, T, "Pythagoras and right-angled trigonometry", "EASY", 3,
    "In triangle PQR, angle PQR = 90°, PQ = 8.4 cm and QR = 11.2 cm.\n(a) Calculate PR. [2]\n(b) Calculate angle QPR, to the nearest degree. [1]",
    [f"(a) BP1 (1): √(8.4² + 11.2²)", f"BP2 (1): {fmt(math.hypot(8.4,11.2), dp=1)} cm",
     f"(b) BP1 (1): {fmt(math.degrees(math.atan(11.2/8.4)), dp=0)}°"],
    f"(a) {fmt(math.hypot(8.4,11.2), dp=1)} cm  (b) {fmt(math.degrees(math.atan(11.2/8.4)), dp=0)}°", calc=True, command=["Calculate"], criterion="A")
h = 40 * math.tan(d2r(34))
add(S, T, "Pythagoras and right-angled trigonometry", "MEDIUM", 4,
    "From a point 40 m from the base of a vertical tower, the angle of elevation of the top of the tower is 34°. The observer's eyes are 1.6 m above the ground.\n"
    "Find the height of the tower above the ground, to 3 significant figures.",
    ["BP1 (1): tan 34° = h/40", f"BP2 (1): h = {fmt(h, dp=2)}", "BP3 (1): add 1.6 m", f"BP4 (1): {fmt(h+1.6, sf=3)} m"],
    f"{fmt(h+1.6, sf=3)} m", calc=True, command=["Find"], criterion="D")
# bearings
x = 12 * math.cos(d2r(50)); y = 12 * math.sin(d2r(50))
add(S, T, "Bearings", "MEDIUM", 5,
    "A ship sails 12 km on a bearing of 050° from port A to point B.\n(a) Find how far B is north of A. [2]\n(b) Find how far B is east of A. [2]\n(c) Write down the bearing of A from B. [1]",
    [f"(a) BP1 (1): 12 cos 50°", f"BP2 (1): {fmt(x, dp=2)} km", f"(b) BP1 (1): 12 sin 50°", f"BP2 (1): {fmt(y, dp=2)} km", "(c) BP1 (1): 230°"],
    f"(a) {fmt(x, dp=2)} km  (b) {fmt(y, dp=2)} km  (c) 230°", calc=True, command=["Find", "Write down"], criterion="A")
# sine rule
A_, B_, a_ = 52, 71, 9.4
C_ = 180 - A_ - B_; b_ = a_ * math.sin(d2r(B_)) / math.sin(d2r(A_))
add(S, T, "Sine and cosine rules", "MEDIUM", 4,
    f"In triangle ABC, angle A = {A_}°, angle B = {B_}° and BC = {a_} cm.\nCalculate the length of AC.",
    [f"BP1 (1): angle C = {C_}° (may be implied)", f"BP2 (1): AC/sin {B_}° = {a_}/sin {A_}°", f"BP3 (1): AC = {a_} × sin {B_}° ÷ sin {A_}°", f"BP4 (1): {fmt(b_, dp=1)} cm"],
    f"{fmt(b_, dp=1)} cm", calc=True, command=["Calculate"], criterion="A")
# cosine rule
a, b, c = 7.2, 9.5, 11.0
ang = math.degrees(math.acos((a * a + b * b - c * c) / (2 * a * b)))
add(S, T, "Sine and cosine rules", "MEDIUM", 4,
    f"Triangle XYZ has XY = {a} cm, XZ = {b} cm and YZ = {c} cm.\nCalculate the size of angle YXZ, to 1 decimal place.",
    [f"BP1 (1): cos X = ({a}² + {b}² − {c}²) / (2 × {a} × {b})", f"BP2 (1): cos X = {fmt((a*a+b*b-c*c)/(2*a*b), dp=4)}", f"BP3 (1): X = cos⁻¹({fmt((a*a+b*b-c*c)/(2*a*b), dp=4)})", f"BP4 (1): {fmt(ang, dp=1)}°"],
    f"{fmt(ang, dp=1)}°", calc=True, command=["Calculate"], criterion="A")
# area of triangle
add(S, T, "Sine and cosine rules", "HARD", 6,
    "In triangle PQR, PQ = 14 cm, PR = 10 cm and angle QPR = 65°.\n(a) Calculate the area of the triangle. [2]\n(b) Calculate QR. [2]\n(c) Calculate the shortest distance from P to the line QR. [2]",
    [f"(a) BP1 (1): ½ × 14 × 10 × sin 65°", f"BP2 (1): {fmt(0.5*14*10*math.sin(d2r(65)), dp=1)} cm²",
     f"(b) BP1 (1): QR² = 14² + 10² − 2(14)(10)cos 65°", f"BP2 (1): {fmt(math.sqrt(14**2+10**2-280*math.cos(d2r(65))), dp=1)} cm",
     "(c) BP1 (1): area = ½ × QR × d  → d = 2 × area ÷ QR", f"BP2 (1): {fmt(2*0.5*14*10*math.sin(d2r(65))/math.sqrt(14**2+10**2-280*math.cos(d2r(65))), dp=1)} cm"],
    f"(a) {fmt(0.5*14*10*math.sin(d2r(65)), dp=1)} cm²  (b) {fmt(math.sqrt(14**2+10**2-280*math.cos(d2r(65))), dp=1)} cm  (c) {fmt(2*0.5*14*10*math.sin(d2r(65))/math.sqrt(14**2+10**2-280*math.cos(d2r(65))), dp=1)} cm",
    calc=True, command=["Calculate"], criterion="A")
# circle: arc, sector
r = 8; th = 135
arc = th / 360 * 2 * math.pi * r; sec = th / 360 * math.pi * r * r
add(S, T, "Circles: arcs and sectors", "MEDIUM", 4,
    f"A sector of a circle has radius {r} cm and angle {th}°.\n(a) Calculate the arc length. [2]\n(b) Calculate the area of the sector. [2]",
    [f"(a) BP1 (1): {th}/360 × 2π × {r}", f"BP2 (1): {fmt(arc, dp=1)} cm", f"(b) BP1 (1): {th}/360 × π × {r}²", f"BP2 (1): {fmt(sec, dp=1)} cm²"],
    f"(a) {fmt(arc, dp=1)} cm  (b) {fmt(sec, dp=1)} cm²", calc=True, command=["Calculate"], criterion="A")
add(S, T, "Circles: arcs and sectors", "HARD", 6,
    "A sector of a circle of radius r cm has an arc length of 15 cm and an area of 60 cm².\n(a) Show that r = 8. [3]\n(b) Find the angle of the sector in radians. [1]\n(c) Find the perimeter of the sector. [2]",
    ["(a) BP1 (1): arc = rθ = 15 and area = ½r²θ = 60", "BP2 (1): ½ r (rθ) = 60 → ½ r × 15 = 60", "BP3 (1): r = 8  [AG]",
     "(b) BP1 (1): θ = 15/8 = 1.875 rad", "(c) BP1 (1): 15 + 2 × 8", "BP2 (1): 31 cm"],
    "r = 8; θ = 1.875 rad; perimeter 31 cm", command=["Show that", "Find"], criterion="A")
# circle theorems
add(S, T, "Circle theorems", "MEDIUM", 4,
    "Points A, B, C and D lie on a circle with centre O, in that order round the circle. Angle AOC = 124°, where AOC is the angle at the centre standing on the minor arc AC, and B lies on the major arc.\n"
    "(a) Explain why angle ABC = 62°. [2]\n(b) Angle ADC is opposite angle ABC in the cyclic quadrilateral ABCD. Find angle ADC, giving a reason. [2]",
    ["(a) BP1 (1): angle at the centre is twice the angle at the circumference (subtended by the same arc)", "BP2 (1): 124° ÷ 2 = 62°",
     "(b) BP1 (1): 180° − 62°", "BP2 (1): 118°; opposite angles of a cyclic quadrilateral sum to 180°"],
    "(a) angle at centre = 2 × angle at circumference  (b) 118°", command=["Explain", "Find"], criterion="A")
add(S, T, "Circle theorems", "MEDIUM", 4,
    "A tangent from external point T touches a circle with centre O at P. The radius is 5 cm and OT = 13 cm.\n(a) Explain why angle OPT = 90°. [1]\n(b) Calculate TP. [2]\n(c) Calculate angle POT. [1]",
    ["(a) BP1 (1): a tangent is perpendicular to the radius at the point of contact", "(b) BP1 (1): √(13² − 5²)", "BP2 (1): 12 cm", f"(c) BP1 (1): cos⁻¹(5/13) = {fmt(math.degrees(math.acos(5/13)), dp=1)}°"],
    f"(b) 12 cm  (c) {fmt(math.degrees(math.acos(5/13)), dp=1)}°", calc=True, command=["Explain", "Calculate"], criterion="A")
# similarity
add(S, T, "Similarity and scale", "MEDIUM", 4,
    "Two similar cones have heights 6 cm and 15 cm. The smaller cone has a volume of 80 cm³.\n(a) State the linear scale factor. [1]\n(b) Find the volume of the larger cone. [3]",
    ["(a) BP1 (1): 15/6 = 2.5", "(b) BP1 (1): volume scale factor 2.5³", "BP2 (1): 15.625", "BP3 (1): 80 × 15.625 = 1250 cm³"],
    "(a) 2.5  (b) 1250 cm³", command=["State", "Find"], criterion="A")
add(S, T, "Similarity and scale", "HARD", 5,
    "Two similar bottles have capacities of 0.5 litres and 1.25 litres. The label on the smaller bottle has an area of 48 cm².\nFind the area of the label on the larger bottle, assuming it is similar.",
    ["BP1 (1): volume ratio 1.25/0.5 = 2.5", "BP2 (1): linear scale factor ∛2.5 = 1.357…", "BP3 (1): area scale factor (∛2.5)² = 1.842…", "BP4 (1): 48 × 1.842…", f"BP5 (1): {fmt(48*2.5**(2/3), dp=1)} cm²"],
    f"{fmt(48*2.5**(2/3), dp=1)} cm²", calc=True, command=["Find"], criterion="D")
# 3D
d_diag = math.sqrt(12**2 + 5**2); ang3 = math.degrees(math.atan(7 / d_diag))
add(S, T, "Three-dimensional geometry", "HARD", 6,
    "A cuboid ABCDEFGH has base ABCD with AB = 12 cm and BC = 5 cm, and height AE = 7 cm.\n(a) Calculate the length of the diagonal AC. [2]\n(b) Calculate the length of the space diagonal AG. [2]\n(c) Calculate the angle between AG and the base ABCD. [2]",
    [f"(a) BP1 (1): √(12² + 5²)", "BP2 (1): 13 cm", f"(b) BP1 (1): √(13² + 7²)", f"BP2 (1): {fmt(math.sqrt(169+49), dp=1)} cm",
     "(c) BP1 (1): tan θ = 7/13", f"BP2 (1): {fmt(math.degrees(math.atan(7/13)), dp=1)}°"],
    f"(a) 13 cm  (b) {fmt(math.sqrt(218), dp=1)} cm  (c) {fmt(math.degrees(math.atan(7/13)), dp=1)}°", calc=True, command=["Calculate"], criterion="A")
# trig graph
add(S, T, "Trigonometric functions", "MEDIUM", 4,
    "The graph of y = 3 sin(2x) + 1 is drawn for 0° ≤ x ≤ 360°.\n(a) State the amplitude. [1]\n(b) State the period. [1]\n(c) State the maximum and minimum values of y. [2]",
    ["(a) BP1 (1): 3", "(b) BP1 (1): 180°", "(c) BP1 (1): maximum 4", "BP2 (1): minimum −2"], "(a) 3  (b) 180°  (c) max 4, min −2", command=["State"], criterion="A")
add(S, T, "Trigonometric equations", "HARD", 5,
    "Solve 2 sin x = 1.4 for 0° ≤ x ≤ 360°.",
    ["BP1 (1): sin x = 0.7", f"BP2 (1): x = {fmt(math.degrees(math.asin(0.7)), dp=1)}°", f"BP3 (1): x = 180° − {fmt(math.degrees(math.asin(0.7)), dp=1)}° = {fmt(180-math.degrees(math.asin(0.7)), dp=1)}°", "BP4 (1): no further solutions in the interval", "BP5 (1): both solutions and no extras"],
    f"x = {fmt(math.degrees(math.asin(0.7)), dp=1)}° or {fmt(180-math.degrees(math.asin(0.7)), dp=1)}°", calc=True, command=["Solve"], criterion="A")
# vectors
add(S, T, "Vectors", "MEDIUM", 4,
    "A = (1, 2) and B = (7, 10) are points on a grid. M is the midpoint of AB.\n(a) Write the vector AB as a column vector. [1]\n(b) Find the coordinates of M. [1]\n(c) Find the length of AB. [2]",
    ["(a) BP1 (1): (6, 8) as a column vector", "(b) BP1 (1): (4, 6)", "(c) BP1 (1): √(6² + 8²)", "BP2 (1): 10"], "(a) (6, 8)  (b) (4, 6)  (c) 10", command=["Write", "Find"], criterion="A")
add(S, T, "Transformations", "MEDIUM", 4,
    "Triangle T has vertices (1, 1), (3, 1) and (3, 4).\n(a) T is reflected in the line y = x. Write down the coordinates of the image of (3, 4). [1]\n(b) T is enlarged with scale factor 2 and centre the origin. Write down the coordinates of the image of (3, 4). [1]\n(c) Find the area of the enlarged triangle. [2]",
    ["(a) BP1 (1): (4, 3)", "(b) BP1 (1): (6, 8)", "(c) BP1 (1): original area ½ × 2 × 3 = 3, scale factor 2² = 4", "BP2 (1): 12 square units"], "(a) (4, 3)  (b) (6, 8)  (c) 12", command=["Write down", "Find"], criterion="A")
