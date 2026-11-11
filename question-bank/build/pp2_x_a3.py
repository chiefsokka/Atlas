import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write
from math import *
T = "Geometry and trigonometry"
def S(x, n=3):
    if x == 0: return "0"
    d = n - 1 - floor(log10(abs(x))); v = round(x, d)
    return str(int(v)) if d <= 0 else f"{v:.{d}f}"
sn = lambda a: sin(radians(a)); cs = lambda a: cos(radians(a)); tn = lambda a: tan(radians(a))
asn = lambda x: degrees(asin(x)); acs = lambda x: degrees(acos(x)); atn = lambda x: degrees(atan(x))
def Q(diff, ctx, parts, calc=True):
    PP("Extended Mathematics", "A-SET", T, diff, ctx, parts, calc=calc)

# ---------------- EASY ----------------
# E1 cuboid
V = 40*32*12; SA = 2*(40*32+32*12+40*12)
Q("EASY", "A soap maker packs cube-shaped soaps of side 4 cm into a cuboid gift box measuring 40 cm by 32 cm by 12 cm (internal dimensions). The box is made of card.",
 [part("Calculate", "Calculate the volume of the box.", 2, ["Multiplies 40 × 32 × 12 (1)", f"{V} cm³ (1)"], "A", f"{V} cm³"),
  part("Select", "Select the expression for the total surface area of the box in cm².  A: 40 × 32 × 12   B: 2(40 × 32 + 32 × 12 + 40 × 12)   C: 40 × 32 + 32 × 12 + 40 × 12   D: 4(40 + 32 + 12).  Justify your choice.", 2,
   ["Selects B (1)", "Six faces form three pairs of equal rectangles, so each product is doubled (1)"], "A", "B"),
  part("Calculate", "Work out how many soaps fill the box exactly when they are stacked without gaps.", 2,
   ["10 × 8 × 3 or 15360 ÷ 64 (1)", "240 soaps (1)"], "A", "240")])
# E2 sprinkler sector
arc = 150/360*2*pi*12; ar = 150/360*pi*144
Q("EASY", "A rotating sprinkler on a golf green waters a sector of grass. The sprinkler turns through 150° and the water reaches 12 m from the sprinkler.",
 [part("Select", "Select the fraction of a full circle that is watered.  A: 150/360   B: 150/180   C: 30/360   D: 150/(2π).  Justify your choice.", 2, ["Selects A (1)", "A full turn is 360°, so the fraction is angle ÷ 360 (1)"], "A", "A"),
  part("Calculate", "Calculate the length of the curved edge of the watered region.", 2, ["150/360 × 2π × 12 (1)", f"{S(arc)} m (1)"], "A", f"{S(arc)} m"),
  part("Calculate", "Calculate the area of grass watered.", 2, ["150/360 × π × 12² (1)", f"{S(ar)} m² (1)"], "A", f"{S(ar)} m²"),
  part("Calculate", "A thin hose is laid round the whole boundary of the watered region. Calculate its length.", 2, ["Adds two radii 24 to the arc (1)", f"{S(arc+24)} m (1)"], "A", f"{S(arc+24)} m")])
# E3 ramp
L = 0.45/sn(4.8); run = 0.45/tn(4.8); ang = asn(0.45/4.5)
Q("EASY", "A wheelchair ramp at a library entrance rises 0.45 m above the pavement and makes an angle of 4.8° with the horizontal. The ramp surface is a straight slope.",
 [part("Select", "Select the trigonometric ratio that links the ramp length L, the rise 0.45 m and the angle 4.8°.  A: cos 4.8° = 0.45/L   B: sin 4.8° = 0.45/L   C: tan 4.8° = 0.45/L   D: sin 4.8° = L/0.45.  Justify your choice.", 2, ["Selects B (1)", "Rise is opposite the angle and L is the hypotenuse, so sine is used (1)"], "A", "B"),
  part("Calculate", "Calculate the length L of the ramp surface.", 2, ["L = 0.45 ÷ sin 4.8° (1)", f"{S(L)} m (1)"], "A", f"{S(L)} m"),
  part("Calculate", "Calculate the horizontal distance covered by the ramp.", 2, ["0.45 ÷ tan 4.8° (1)", f"{S(run)} m (1)"], "A", f"{S(run)} m"),
  part("Calculate", "The ramp is redesigned with the same rise but a surface length of 4.5 m. Calculate the new angle with the horizontal.", 2, ["sin θ = 0.45/4.5 (1)", f"{S(ang)}° (1)"], "A", f"{S(ang)}°")])
# E4 lighthouse model
Q("EASY", "A model of a lighthouse is built to a scale of 1 : 50. The model is 0.84 m tall, its base has an area of 0.12 m² and it holds 0.015 m³ of water in its tank.",
 [part("Calculate", "Calculate the height of the real lighthouse in metres.", 1, ["0.84 × 50 = 42 m (1)"], "A", "42 m"),
  part("Select", "Select the scale factor for areas between the model and the real lighthouse.  A: 50   B: 100   C: 2500   D: 125 000.  Justify your choice.", 2, ["Selects C (1)", "Area scale factor is the length scale factor squared, 50² (1)"], "A", "C"),
  part("Calculate", "Calculate the area of the real base.", 2, ["0.12 × 2500 (1)", "300 m² (1)"], "A", "300 m²"),
  part("Calculate", "Calculate the capacity of the real water tank.", 2, ["0.015 × 50³ = 0.015 × 125 000 (1)", "1875 m³ (1)"], "A", "1875 m³")], calc=False)
# E5 bearings
Q("EASY", "A ferry leaves port P and sails 18 km on a bearing of 065° to reach island Q. Bearings are measured clockwise from north. The sea is calm and the path is straight.",
 [part("State", "Write down the bearing of P from Q.", 2, ["065° + 180° (1)", "245° (1)"], "A", "245°"),
  part("Calculate", "Calculate how far north of P the island Q lies.", 2, ["18 × cos 65° (1)", f"{S(18*cs(65))} km (1)"], "A", f"{S(18*cs(65))} km"),
  part("Calculate", "Calculate how far east of P the island Q lies.", 2, ["18 × sin 65° (1)", f"{S(18*sn(65))} km (1)"], "A", f"{S(18*sn(65))} km")])
# E6 zipline
Q("EASY", "On the plan of a treetop adventure park, one grid unit represents 10 m. A zipline runs in a straight line from platform A(1, 2) to platform B(9, 8).",
 [part("Show", "Show that the zipline is 100 m long.", 2, ["√(8² + 6²) = √100 = 10 units (1)", "10 × 10 m = 100 m (1)"], "A", "100 m"),
  part("Calculate", "Find the gradient of AB.", 1, ["6/8 = 3/4 (1)"], "A", "3/4"),
  part("Calculate", "Find the coordinates of the midpoint of AB, where a rest hut is built.", 2, ["((1+9)/2, (2+8)/2) (1)", "(5, 5) (1)"], "A", "(5, 5)"),
  part("Determine", "Find the equation of the line AB in the form y = mx + c.", 2, ["y = 3/4 x + c with a point substituted (1)", "y = 0.75x + 1.25 (1)"], "A", "y = 3x/4 + 5/4")], calc=False)
# E7 skylight
Q("EASY", "A circular skylight has centre O. AB is a diameter and C is a point on the circumference, so that triangle ABC is drawn on the skylight frame. Angle CAB = 37°.",
 [part("Calculate", "Find angle ACB. Give a reason.", 2, ["90° (1)", "Angle in a semicircle is a right angle (1)"], "A", "90°"),
  part("Calculate", "Find angle ABC.", 1, ["180 − 90 − 37 = 53° (1)"], "A", "53°"),
  part("Calculate", "Find angle COB.", 1, ["74° (1)"], "A", "74°"),
  part("Select", "Select the circle theorem used in part (c).  A: angles in the same segment are equal   B: the angle at the centre is twice the angle at the circumference   C: opposite angles of a cyclic quadrilateral add to 180°   D: the angle between tangent and radius is 90°.  Justify your choice.", 2, ["Selects B (1)", "Angle COB at the centre and angle CAB at the circumference stand on the same arc CB (1)"], "A", "B")], calc=False)
# E8 vectors drone
Q("EASY", "A drone inspecting a wind farm flies from base O. It first moves with displacement p = (3, 4) km and then with displacement q = (−1, 5) km, where the first number is east and the second is north.",
 [part("Calculate", "Write p + q as a column vector.", 1, ["(2, 9) (1)"], "A", "(2, 9)"),
  part("Calculate", "Find the magnitude of p.", 1, ["√(9 + 16) = 5 km (1)"], "A", "5 km"),
  part("Calculate", "Find the straight-line distance of the drone from O after both moves.", 2, ["√(2² + 9²) = √85 (1)", f"{S(sqrt(85))} km (1)"], "A", f"{S(sqrt(85))} km"),
  part("Write down", "Write down the displacement vector that returns the drone directly to O.", 1, ["(−2, −9) (1)"], "A", "(−2, −9)"),
  part("Select", "Select the true statement about the vector 2p.  A: same direction as p, twice as long   B: opposite direction to p, twice as long   C: same direction as p, half as long   D: perpendicular to p.  Justify your choice.", 2, ["Selects A (1)", "Multiplying by a positive scalar 2 keeps direction and doubles the magnitude, 2p = (6, 8) (1)"], "A", "A")], calc=False)
# E9 transformations
Q("EASY", "A mosaic artist plans a triangular tile pattern on a coordinate grid. The first tile, T, has vertices A(1, 1), B(4, 1) and C(4, 3).",
 [part("Write down", "Write down the coordinates of the image of T after reflection in the x-axis.", 2, ["(1, −1), (4, −1) (1)", "(4, −3) (1)"], "A", "(1,−1), (4,−1), (4,−3)"),
  part("Write down", "Write down the coordinates of the image of T after translation by the vector (−5, 2).", 2, ["(−4, 3), (−1, 3) (1)", "(−1, 5) (1)"], "A", "(−4,3), (−1,3), (−1,5)"),
  part("Write down", "T is enlarged with scale factor 2 and centre the origin. Write down the new coordinates.", 2, ["(2, 2), (8, 2) (1)", "(8, 6) (1)"], "A", "(2,2), (8,2), (8,6)"),
  part("Select", "Select how the area of the enlarged tile compares with T.  A: 2 times   B: 4 times   C: 8 times   D: the same.  Justify your choice.", 2, ["Selects B (1)", "Area scales by the square of the scale factor: 2² = 4 (accept 12 cm² vs 3 square units) (1)"], "A", "B")], calc=False)
# E10 funnel cone
vol = pi*36*8/3; csa = pi*6*10
Q("EASY", "A workshop oil funnel is a hollow cone. The circular opening has radius 6 cm and the vertical height from the opening to the tip is 8 cm. Oil flows through at 25 cm³ per second.",
 [part("Show", "Show that the slant height of the funnel is 10 cm.", 2, ["√(6² + 8²) (1)", "√100 = 10 cm (1)"], "A", "10 cm"),
  part("Calculate", "Calculate the volume of the funnel.", 2, ["1/3 × π × 6² × 8 (1)", f"{S(vol)} cm³ (1)"], "A", f"{S(vol)} cm³"),
  part("Calculate", "Calculate the area of sheet metal in the curved surface.", 2, ["π × 6 × 10 (1)", f"{S(csa)} cm² (1)"], "A", f"{S(csa)} cm²"),
  part("Calculate", "Calculate the time to drain a completely full funnel.", 2, [f"{S(vol,4)} ÷ 25 (1)", f"{S(vol/25)} s (1)"], "A", f"{S(vol/25)} s")])
# E11 hemisphere
hv = 2/3*pi*729; hs = 2*pi*81
Q("EASY", "A glass terrarium is shaped like a hemisphere of internal radius 9 cm, placed with its flat circular rim facing up and open to the air.",
 [part("Select", "Select the formula for the volume of a hemisphere of radius r.  A: 4/3 πr³   B: 2/3 πr³   C: 2πr²   D: 1/3 πr³.  Justify your choice.", 2, ["Selects B (1)", "A hemisphere is half of a sphere, so half of 4/3 πr³ (1)"], "A", "B"),
  part("Calculate", "Calculate the volume of the terrarium.", 2, ["2/3 × π × 9³ (1)", f"{S(hv)} cm³ (1)"], "A", f"{S(hv)} cm³"),
  part("Calculate", "Give the capacity in litres. (1 litre = 1000 cm³)", 1, [f"{S(hv/1000)} litres (1)"], "A", f"{S(hv/1000)} L"),
  part("Calculate", "The curved glass surface is polished. Calculate its area.", 2, ["2π × 9² (1)", f"{S(hs)} cm² (1)"], "A", f"{S(hs)} cm²")])
# E12 congruence
QR = sqrt(5.2**2+6.1**2-2*5.2*6.1*cs(48))
Q("EASY", "Two triangular roof braces, PQR and STU, are cut for a timber barn. PQ = ST = 5.2 m, PR = SU = 6.1 m and angle QPR = angle TSU = 48°.",
 [part("Select", "Select the condition that proves the braces are congruent.  A: SSS   B: SAS   C: ASA   D: RHS.  Justify your choice.", 2, ["Selects B (1)", "Two sides and the included angle are equal (1)"], "A", "B"),
  part("State", "State the side of triangle STU that equals QR.", 1, ["TU (1)"], "A", "TU"),
  part("Explain", "A carpenter says that two equal sides and any equal angle always prove congruence. Explain why this is incorrect.", 2, ["The angle must be between the two sides (included) (1)", "Otherwise two different triangles can be drawn (ambiguous case, SSA) (1)"], "C", "Angle must be included"),
  part("Calculate", "Calculate the length QR.", 3, ["QR² = 5.2² + 6.1² − 2 × 5.2 × 6.1 × cos 48° (1)", f"QR² = {S(QR**2,4)} (1)", f"QR = {S(QR)} m (1)"], "A", f"{S(QR)} m")])
# E13 cliff
h = 120*tn(38); th = atn(h/70)
Q("EASY", "From a kayak on the sea, a climber sees the top of a vertical sea cliff at an angle of elevation of 38°. The kayak is 120 m horizontally from the foot of the cliff.",
 [part("Calculate", "Calculate the height of the cliff.", 2, ["120 × tan 38° (1)", f"{S(h)} m (1)"], "A", f"{S(h)} m"),
  part("State", "State the angle of depression of the kayak from the top of the cliff. Give a reason.", 2, ["38° (1)", "Alternate angles between parallel lines (horizontal and sea level) (1)"], "A", "38°"),
  part("Calculate", "The kayak paddles 50 m towards the cliff. Calculate the new angle of elevation of the top.", 3, ["Horizontal distance 70 m (1)", f"tan θ = {S(h,4)}/70 (1)", f"{S(th)}° (1)"], "A", f"{S(th)}°")])
# E14 gable
H = sqrt(7.5**2-4.8**2); b = acs(4.8/7.5); ap = 180-2*b
Q("EASY", "The front of a barn roof is an isosceles triangle. The base is 9.6 m wide and each sloping side is 7.5 m long. A vertical post is fitted from the apex to the midpoint of the base.",
 [part("Calculate", "Calculate the height of the post.", 2, ["√(7.5² − 4.8²) (1)", f"{S(H)} m (1)"], "A", f"{S(H)} m"),
  part("Calculate", "Calculate the angle between a sloping side and the base.", 2, ["cos θ = 4.8/7.5 (1)", f"{S(b)}° (1)"], "A", f"{S(b)}°"),
  part("Calculate", "Calculate the angle at the apex of the roof.", 2, ["180° − 2 × 50.2° (1)", f"{S(ap)}° (1)"], "A", f"{S(ap)}°")])
# E15 area sine
ar = 0.5*48*65*sn(72); c3 = sqrt(48**2+65**2-2*48*65*cs(72))
Q("EASY", "A triangular vegetable plot has two straight edges of 48 m and 65 m that meet at an angle of 72°. The third edge is to be fenced.",
 [part("Select", "Select the formula that gives the area of the plot.  A: ½ × 48 × 65   B: ½ × 48 × 65 × sin 72°   C: 48 × 65 × cos 72°   D: ½ × 48 × 65 × tan 72°.  Justify your choice.", 2, ["Selects B (1)", "Area = ½ab sin C uses two sides and the included angle (1)"], "A", "B"),
  part("Calculate", "Calculate the area of the plot.", 2, ["½ × 48 × 65 × sin 72° (1)", f"{S(ar)} m² (1)"], "A", f"{S(ar)} m²"),
  part("Calculate", "Calculate the length of the third edge to be fenced.", 3, ["x² = 48² + 65² − 2 × 48 × 65 × cos 72° (1)", f"x² = {S(c3**2,4)} (1)", f"{S(c3)} m (1)"], "A", f"{S(c3)} m")])

# ---------------- MEDIUM ----------------
# M1 tether
a34 = 0.75*pi*36; qs = pi/4*1+pi/4*4; tot = a34+qs
Q("MEDIUM", "A rectangular tool shed measures 5 m by 4 m on level ground. A goat is tied by a 6 m rope to one corner A of the shed, on the outside. The rope cannot pass through the shed. The goat can graze everywhere the rope reaches.",
 [part("State", "State the fraction of a full circle that the goat reaches when the rope is fully stretched around corner A.", 1, ["3/4 (accept 270°) (1)"], "A", "3/4"),
  part("Calculate", "Calculate the area of this part of the grazing region.", 2, ["3/4 × π × 6² (1)", f"{S(a34)} m² (1)"], "A", f"{S(a34)} m²"),
  part("Calculate", "The rope can also swing round the two neighbouring corners of the shed. Calculate the total area of the two extra quarter-circles that the goat can reach.", 3, ["Rope left is 6 − 5 = 1 m and 6 − 4 = 2 m (1)", "1/4 × π × 1² + 1/4 × π × 2² (1)", f"{S(qs)} m² (1)"], "A", f"{S(qs)} m²"),
  part("Calculate", "Write down the total grazing area.", 1, [f"{S(tot)} m² (accept 88.8; ECF) (1)"], "A", f"{S(tot)} m²")])
# M2 sine rule
C_=180-52-68; bb=85*sn(68)/sn(52); cc=85*sn(60)/sn(52)
Q("MEDIUM", "Three rescue beacons A, B and C stand on a coastline forming triangle ABC. BC = 85 m, angle BAC = 52° and angle ABC = 68°. A cable is to be laid between each pair of beacons.",
 [part("Calculate", "Find angle ACB.", 1, ["180 − 52 − 68 = 60° (1)"], "A", "60°"),
  part("Select", "Select the rule needed to find AC.  A: Pythagoras' theorem   B: the sine rule   C: the cosine rule   D: area = ½ab sin C.  Justify your choice.", 2, ["Selects B (1)", "A side and its opposite angle (BC, 52°) are known, with the angle opposite AC (68°) (1)"], "A", "B"),
  part("Calculate", "Calculate AC.", 2, ["AC/sin 68° = 85/sin 52° (1)", f"{S(bb)} m (1)"], "A", f"{S(bb)} m"),
  part("Calculate", "Calculate AB.", 2, ["AB/sin 60° = 85/sin 52° (1)", f"{S(cc)} m (1)"], "A", f"{S(cc)} m")])
# M3 cosine, sunshade
cC = acs((7.4**2+9.1**2-12.3**2)/(2*7.4*9.1)); sA = asn(7.4*sn(cC)/12.3)
Q("MEDIUM", "A triangular shade sail for a market stall has edges of length 7.4 m, 9.1 m and 12.3 m. The designer needs to know its corner angles so that the fixing brackets can be bent correctly.",
 [part("State", "State which angle is the largest and give a reason.", 1, ["The angle opposite the 12.3 m edge, as it is the longest side (1)"], "A", "Angle opposite 12.3 m"),
  part("Calculate", "Calculate the largest angle.", 3, ["cos C = (7.4² + 9.1² − 12.3²)/(2 × 7.4 × 9.1) (1)", "cos C = −0.1019 (1)", f"{S(cC)}° (1)"], "A", f"{S(cC)}°"),
  part("Calculate", "Calculate the smallest angle.", 2, ["sin A / 7.4 = sin C / 12.3 (1)", f"{S(sA)}° (1)"], "A", f"{S(sA)}°"),
  part("Comment", "A bracket is made for a 90° corner. Comment on whether it fits any corner of this sail.", 1, ["No: the angles are about 95.8°, 36.8° and 47.4°; none is 90° (1)"], "C", "No")])
# M4 ship bearings
import math
ax, ay = 0, 0
bx = 40*sn(70); by = 40*cs(70)
cx = bx+55*sn(150); cy = by+55*cs(150)
AC = hypot(cx, cy); brg = degrees(atan2(cx, cy)) % 360
Q("MEDIUM", "A research ship leaves port A and sails 40 km on a bearing of 070° to a buoy B. It then sails 55 km on a bearing of 150° to a second buoy C. Bearings are measured clockwise from north.",
 [part("Show", "Show that angle ABC is 100°.", 2, ["Bearing of A from B = 250° (1)", "250° − 150° = 100° (1)"], "A", "100°"),
  part("Calculate", "Calculate the direct distance AC.", 3, ["AC² = 40² + 55² − 2 × 40 × 55 × cos 100° (1)", f"AC² = {S(AC**2,5)} (1)", f"AC = {S(AC)} km (1)"], "A", f"{S(AC)} km"),
  part("Calculate", "Calculate the bearing of C from A.", 3, [f"sin BAC = 55 × sin 100° ÷ {S(AC,4)} (1)", f"Angle BAC = {S(asn(55*sn(100)/AC))}° (1)", f"Bearing = 070° + {S(asn(55*sn(100)/AC))}° = {S(brg)}° (accept 117.5° to 118°) (1)"], "A", f"{S(brg)}°")])
# M5 cyclic quad
Q("MEDIUM", "A stained-glass panel is made from a circle with four points A, B, C and D on its circumference, in that order, so that ABCD is a cyclic quadrilateral. Angle ABC = 104°, angle BAD = 88° and angle DBC = 31°.",
 [part("Calculate", "Find angle ADC. Give a reason.", 2, ["76° (1)", "Opposite angles of a cyclic quadrilateral add to 180° (1)"], "A", "76°"),
  part("Calculate", "Find angle BCD.", 2, ["180° − 88° (1)", "92° (1)"], "A", "92°"),
  part("Calculate", "Find angle DAC. Give a reason.", 2, ["31° (1)", "Angles in the same segment on chord DC are equal (angle DBC) (1)"], "A", "31°"),
  part("Select", "Select the reason used in part (b).  A: angle at the centre is twice the angle at the circumference   B: opposite angles of a cyclic quadrilateral are supplementary   C: tangent is perpendicular to the radius   D: alternate segment theorem.  Justify your choice.", 2, ["Selects B (1)", "A and C are opposite corners of the cyclic quadrilateral, 88° + 92° = 180° (1)"], "A", "B")], calc=False)
# M6 tangent
OP = 12.5; aTOP = atn(10/7.5); aTPO = 90-aTOP
Q("MEDIUM", "A circular fountain has centre O and radius 7.5 m. A straight path touches the fountain at T. A bench is placed at P on the path, 10 m from T. A second straight path from P touches the fountain at S.",
 [part("State", "State the size of angle OTP and give a reason.", 1, ["90°, a tangent is perpendicular to the radius at the point of contact (1)"], "A", "90°"),
  part("Calculate", "Calculate the distance OP.", 2, ["√(7.5² + 10²) (1)", "12.5 m (1)"], "A", "12.5 m"),
  part("Calculate", "Calculate angle TPO.", 2, ["tan(TPO) = 7.5/10 (1)", f"{S(aTPO)}° (1)"], "A", f"{S(aTPO)}°"),
  part("State", "State the length PS and give a reason.", 1, ["10 m, tangents from an external point are equal in length (1)"], "A", "10 m"),
  part("Calculate", "Calculate the area of quadrilateral OTPS.", 2, ["2 × ½ × 7.5 × 10 (1)", "75 m² (1)"], "A", "75 m²")], calc=False)
# M7 statues
Q("MEDIUM", "A museum owns two geometrically similar bronze statues. The small statue is 1.2 m tall, has a surface area of 2.4 m² to be re-gilded and a mass of 90 kg. The large statue is 1.8 m tall.",
 [part("Calculate", "Write down the length scale factor from the small to the large statue.", 1, ["1.8 ÷ 1.2 = 1.5 (1)"], "A", "1.5"),
  part("Calculate", "Calculate the surface area of the large statue to be gilded.", 2, ["2.4 × 1.5² (1)", "5.4 m² (1)"], "A", "5.4 m²"),
  part("Calculate", "Calculate the mass of the large statue.", 2, ["90 × 1.5³ (1)", f"{S(90*1.5**3)} kg (accept 303.75) (1)"], "A", f"{S(90*1.5**3)} kg"),
  part("Calculate", "A third similar statue has mass 40 kg. Calculate its height.", 2, ["1.2 × ∛(40/90) (1)", f"{S(1.2*(40/90)**(1/3))} m (1)"], "A", f"{S(1.2*(40/90)**(1/3))} m")])
# M8 frustum lamp
Vb = pi*64*12/3; Vs = pi*16*6/3; Vf = Vb-Vs
Q("MEDIUM", "A ceramic lamp base is a frustum: a cone of base radius 8 cm and height 12 cm with a small cone of height 6 cm removed from the top. The small cone is similar to the large cone. The ceramic has density 2.4 g/cm³ and the frustum is solid.",
 [part("Calculate", "Find the radius of the top face of the frustum. Justify your answer.", 2, ["Radius = 8 × 6/12 = 4 cm (1)", "The cones are similar, so lengths are in the same ratio 6 : 12 (1)"], "A", "4 cm"),
  part("Calculate", "Calculate the volume of the large cone.", 2, ["1/3 × π × 8² × 12 (1)", f"{S(Vb)} cm³ (1)"], "A", f"{S(Vb)} cm³"),
  part("Calculate", "Calculate the volume of the frustum.", 2, [f"Small cone = 1/3 × π × 4² × 6 = {S(Vs)} (1)", f"{S(Vf)} cm³ (1)"], "A", f"{S(Vf)} cm³"),
  part("Calculate", "Calculate the mass of the lamp base in kilograms.", 2, [f"{S(Vf,4)} × 2.4 = {S(Vf*2.4,4)} g (1)", f"{S(Vf*2.4/1000)} kg (1)"], "A", f"{S(Vf*2.4/1000)} kg")])
# M9 vectors solar panel
Q("MEDIUM", "Diagram: a triangular solar panel has corners P, Q and R. The vector PQ = q and the vector PR = r. M is the midpoint of QR and N is the midpoint of PQ.",
 [part("Write down", "Write down QR in terms of q and r.", 1, ["r − q (1)"], "A", "r − q"),
  part("Find", "Find PM in terms of q and r.", 2, ["PM = q + ½(r − q) (1)", "½(q + r) (1)"], "A", "½(q + r)"),
  part("Show", "Show that NM is parallel to PR and state the ratio of their lengths.", 3, ["NM = PM − PN = ½(q + r) − ½q (1)", "NM = ½r, a scalar multiple of r so parallel (1)", "NM : PR = 1 : 2 (1)"], "C", "NM = ½r, ratio 1:2")], calc=False)
# M10 towers
Q("MEDIUM", "On a map where each unit is 1 km, mobile phone towers stand at A(−2, 3) and B(6, 7). A third tower is to be built on the x-axis at a point X that is the same distance from A and B.",
 [part("Find", "Find the midpoint of AB.", 1, ["(2, 5) (1)"], "A", "(2, 5)"),
  part("Find", "Find the gradient of AB.", 1, ["4/8 = 1/2 (1)"], "A", "1/2"),
  part("Find", "Find the equation of the perpendicular bisector of AB.", 3, ["Perpendicular gradient −2 (1)", "y − 5 = −2(x − 2) (1)", "y = −2x + 9 (1)"], "A", "y = −2x + 9"),
  part("Show", "Show that X is at (4.5, 0) by using the perpendicular bisector, then verify that X is equally far from A and B.", 2, ["y = 0 gives x = 4.5 (1)", "XA² = 6.5² + 3² = 51.25 = XB² = 1.5² + 7² (1)"], "C", "(4.5, 0)")], calc=False)
# M11 cone from sector (fries cone)
arcL = 192/360*2*pi*15; rr = arcL/(2*pi); hh = sqrt(225-rr**2); vv = pi*rr**2*hh/3
Q("MEDIUM", "A street-food seller makes paper cones for chips by cutting a sector of radius 15 cm and angle 192° from a flat sheet and joining the two straight edges. The curved edge of the sector becomes the circular rim of the cone.",
 [part("Calculate", "Calculate the length of the curved edge of the sector in terms of π.", 2, ["192/360 × 2π × 15 (1)", "16π cm (1)"], "A", "16π cm"),
  part("Show", "Show that the radius of the rim of the cone is 8 cm.", 2, ["2πr = 16π (1)", "r = 8 cm (1)"], "A", "8 cm"),
  part("Calculate", "Calculate the vertical height of the cone.", 2, ["√(15² − 8²) (1)", f"{S(hh)} cm (1)"], "A", f"{S(hh)} cm"),
  part("Calculate", "Calculate the volume of the cone.", 2, ["1/3 × π × 8² × h (1)", f"{S(vv)} cm³ (1)"], "A", f"{S(vv)} cm³")])
# M12 crate
Q("MEDIUM", "A crate for transporting a glass sculpture is a cuboid of internal length 1.2 m, width 0.9 m and height 0.8 m. A straight steel rod is to be placed inside the crate.",
 [part("Calculate", "Calculate the length of the diagonal of the base.", 2, ["√(1.2² + 0.9²) (1)", "1.5 m (1)"], "A", "1.5 m"),
  part("Calculate", "Calculate the length of the longest rod that fits inside the crate.", 2, ["√(1.5² + 0.8²) (1)", "1.7 m (1)"], "A", "1.7 m"),
  part("Calculate", "Calculate the angle between this longest rod and the base.", 2, ["tan θ = 0.8/1.5 (1)", f"{S(atn(0.8/1.5))}° (1)"], "A", f"{S(atn(0.8/1.5))}°"),
  part("Justify", "A rod of length 1.75 m is delivered. Justify whether it fits in the crate.", 1, ["No, 1.75 > 1.7 m (1)"], "C", "No")])
# M13 negative enlargement
Q("MEDIUM", "A pixel-art designer draws a triangular sprite PQR on a coordinate grid, with P(2, 1), Q(5, 1) and R(5, 3). The sprite is enlarged with scale factor −2 and centre the origin to make P'Q'R'.",
 [part("Write down", "Write down the coordinates of P', Q' and R'.", 3, ["P' (−4, −2) (1)", "Q' (−10, −2) (1)", "R' (−10, −6) (1)"], "A", "P'(−4,−2), Q'(−10,−2), R'(−10,−6)"),
  part("Describe", "Describe fully the single transformation that maps P'Q'R' back onto PQR.", 2, ["Enlargement (1)", "scale factor −1/2, centre (0, 0) (1)"], "A", "Enlargement, SF −1/2, centre O"),
  part("Calculate", "The sprite PQR has area 3 square units. Write down the area of P'Q'R' and the ratio of the perimeters of P'Q'R' to PQR.", 2, ["Area = 12 square units (1)", "Perimeter ratio 2 : 1 (1)"], "A", "12; 2:1")], calc=False)
# M14 segment
th = 2*asn(5/7); sec = th/360*pi*49; tri = 0.5*49*sn(th); seg = sec-tri
Q("MEDIUM", "A circular garden bed has centre O and radius 7 m. A straight path AB, 10 m long, is laid across the bed as a chord. The smaller segment cut off by the path is planted with lavender.",
 [part("Calculate", "Calculate angle AOB.", 3, ["Half-chord 5 m, sin(½θ) = 5/7 (1)", f"½θ = {S(th/2,4)}° (1)", f"{S(th)}° (1)"], "A", f"{S(th)}°"),
  part("Calculate", "Calculate the area of sector OAB.", 2, [f"{S(th,4)}/360 × π × 7² (1)", f"{S(sec)} m² (1)"], "A", f"{S(sec)} m²"),
  part("Calculate", "Calculate the area of triangle OAB.", 2, [f"½ × 7 × 7 × sin {S(th,4)}° (1)", f"{S(tri)} m² (1)"], "A", f"{S(tri)} m²"),
  part("Calculate", "Calculate the area of the lavender segment.", 1, [f"{S(seg)} m² (1)"], "A", f"{S(seg)} m²")])
# M15 perpendicular
Q("MEDIUM", "On a town plan, Ash Street is a straight road through (1, 5) with gradient 2/3. Birch Lane is built perpendicular to Ash Street and crosses it at (1, 5).",
 [part("Write down", "Write down the gradient of Birch Lane.", 1, ["−3/2 (1)"], "A", "−3/2"),
  part("Find", "Find the equation of Birch Lane.", 2, ["y − 5 = −3/2(x − 1) (1)", "y = −1.5x + 6.5 (1)"], "A", "y = −3x/2 + 13/2"),
  part("Find", "Find the x-coordinate of the point where Birch Lane meets the x-axis.", 2, ["0 = −1.5x + 6.5 (1)", "x = 13/3 = 4.33 (1)"], "A", "13/3"),
  part("Select", "Select the point that lies on Birch Lane.  A: (3, 2)   B: (5, −1)   C: (2, 4)   D: (−1, 4).  Justify your choice.", 2, ["Selects A (1)", "−1.5 × 3 + 6.5 = 2, so the coordinates satisfy the equation (1)"], "C", "A")], calc=False)

# ---------------- HARD ----------------
# H1 vector midpoint theorem
Q("HARD", "Diagram: a quadrilateral plot of land has corners A, B, C and D with position vectors a, b, c and d from a fixed origin O. A drone flies along straight paths joining the midpoints P, Q, R and S of the sides AB, BC, CD and DA in that order.",
 [part("Write down", "Write down the position vector of P in terms of a and b.", 1, ["½(a + b) (1)"], "A", "½(a + b)"),
  part("Find", "Find the vector PQ in terms of a and c.", 2, ["OQ = ½(b + c) (1)", "PQ = ½(b + c) − ½(a + b) = ½(c − a) (1)"], "A", "½(c − a)"),
  part("Find", "Find the vector SR in terms of a and c.", 2, ["OS = ½(d + a), OR = ½(c + d) (1)", "SR = ½(c + d) − ½(d + a) = ½(c − a) (1)"], "A", "½(c − a)"),
  part("Justify", "Hence justify that PQRS is a parallelogram whatever the shape of ABCD.", 2, ["PQ = SR (equal and parallel vectors) (1)", "One pair of opposite sides equal and parallel, so a parallelogram (1)"], "C", "PQ = SR so parallelogram")], calc=False)
# H2 two ships from tower
d = (cs(0),)
ax_, ay_ = 8*sn(40), 8*cs(40); bx_, by_ = 11*sn(165), 11*cs(165)
AB_ = hypot(bx_-ax_, by_-ay_); br = degrees(atan2(bx_-ax_, by_-ay_)) % 360
AB2 = 8**2+11**2-2*8*11*cs(125)
areaT = 0.5*8*11*sn(125)
Q("HARD", "A coastguard tower T watches two vessels. Vessel A is 8 km from T on a bearing of 040°. Vessel B is 11 km from T on a bearing of 165°. Bearings are measured clockwise from north.",
 [part("Calculate", "Calculate angle ATB.", 1, ["165° − 40° = 125° (1)"], "A", "125°"),
  part("Calculate", "Calculate the distance between the vessels.", 3, ["AB² = 8² + 11² − 2 × 8 × 11 × cos 125° (1)", f"AB² = {S(AB2,5)} (1)", f"AB = {S(AB_)} km (1)"], "A", f"{S(AB_)} km"),
  part("Calculate", "Calculate the bearing of B from A.", 3, [f"sin(TAB) = 11 × sin 125° ÷ {S(AB_,4)} gives angle TAB = {S(asn(11*sn(125)/AB_))}° (1)", f"Bearing of T from A = 040° + 180° = 220° (1)", f"Bearing of B from A = {S(br)}° (accept ±0.5°) (1)"], "A", f"{S(br)}°"),
  part("Calculate", "Calculate the area of triangle ATB.", 2, ["½ × 8 × 11 × sin 125° (1)", f"{S(areaT)} km² (1)"], "A", f"{S(areaT)} km²")])
# H3 alternate segment
Q("HARD", "A circular mirror has three points A, B and C on its rim. A straight metal strip PAQ touches the rim at A only. Angle PAB = 48° and angle QAC = 67°.",
 [part("Calculate", "Find angle BAC. Give a reason.", 2, ["180° − 48° − 67° (1)", "65°, angles on a straight line add to 180° (1)"], "A", "65°"),
  part("Calculate", "Find angle ACB and give the circle theorem used.", 2, ["48° (1)", "Alternate segment theorem (1)"], "A", "48°"),
  part("Calculate", "Find angle ABC.", 1, ["67° (1)"], "A", "67°"),
  part("Select", "Select the longest side of triangle ABC.  A: AB   B: BC   C: AC   D: they are equal.  Justify your choice.", 2, ["Selects C (1)", "AC is opposite the largest angle ABC = 67° (1)"], "C", "C"),
  part("Explain", "Explain why angle PAB is called the angle in the alternate segment to angle ACB.", 1, ["It is formed by the tangent and chord AB, equal to the angle in the segment on the other side of AB from the angle (1)"], "C", "Tangent-chord angle equals angle in alternate segment")], calc=False)
# H4 pyramid
half = 10*sqrt(2)/2; edge = sqrt(half**2+144); aE = atn(12/half); aF = atn(12/5)
Q("HARD", "A glass pyramid in a botanical garden has a horizontal square base of side 10 m. Its apex is vertically above the centre of the base at a height of 12 m.",
 [part("Calculate", "Calculate the volume of the pyramid.", 2, ["1/3 × 10² × 12 (1)", "400 m³ (1)"], "A", "400 m³"),
  part("Calculate", "Calculate the length of a sloping edge from a base corner to the apex.", 3, [f"Half of base diagonal = ½ × √200 = {S(half,4)} m (1)", f"√({S(half,4)}² + 12²) (1)", f"{S(edge)} m (1)"], "A", f"{S(edge)} m"),
  part("Calculate", "Calculate the angle between a sloping edge and the base.", 2, [f"tan θ = 12 ÷ {S(half,4)} (1)", f"{S(aE)}° (1)"], "A", f"{S(aE)}°"),
  part("Calculate", "Calculate the angle between a triangular face and the base.", 2, ["Distance from centre to midpoint of a side = 5 m, tan φ = 12/5 (1)", f"{S(aF)}° (1)"], "A", f"{S(aF)}°")])
# H5 conical hopper
Vfull = pi*4*5/3; w = Vfull*(3/5)**3; dh = 5*(0.5)**(1/3)
Q("HARD", "A grain hopper is an inverted cone with the tip at the bottom. Its circular top has radius 2 m and its vertical height is 5 m. Grain fills the hopper to a depth of 3 m, measured from the tip.",
 [part("Calculate", "Calculate the radius of the grain surface.", 2, ["Similar cones: r/2 = 3/5 (1)", "1.2 m (1)"], "A", "1.2 m"),
  part("Calculate", "Calculate the volume of the full hopper.", 2, ["1/3 × π × 2² × 5 (1)", f"{S(Vfull)} m³ (1)"], "A", f"{S(Vfull)} m³"),
  part("Calculate", "Use the volume scale factor to calculate the volume of grain in the hopper.", 2, ["Scale factor (3/5)³ = 0.216 (1)", f"{S(w)} m³ (1)"], "A", f"{S(w)} m³"),
  part("Calculate", "More grain is added until the hopper is exactly half full by volume. Calculate the depth of grain from the tip.", 3, ["(h/5)³ = 1/2 (1)", "h = 5 × ∛0.5 (1)", f"{S(dh)} m (1)"], "A", f"{S(dh)} m")])
# H6 cheese chords
ang = 2*asn(8/10)
Q("HARD", "A circular cheese wheel of radius 10 cm is cut by two parallel straight slices, AB and CD, as seen from above. The slice AB is 16 cm long and the slice CD is 12 cm long. The centre O of the wheel lies between the two chords.",
 [part("Calculate", "Calculate the perpendicular distance from O to AB. Give a reason for your method.", 3, ["The perpendicular from the centre bisects the chord, half-chord 8 cm (1)", "√(10² − 8²) (1)", "6 cm (1)"], "A", "6 cm"),
  part("Calculate", "Calculate angle AOB.", 2, ["sin(½AOB) = 8/10 (1)", f"{S(ang)}° (1)"], "A", f"{S(ang)}°"),
  part("Calculate", "Calculate the distance between the two parallel chords.", 2, ["Distance from O to CD = √(10² − 6²) = 8 cm (1)", "6 + 8 = 14 cm (1)"], "A", "14 cm"),
  part("Explain", "Explain why the distance would be 2 cm if both chords were on the same side of O.", 1, ["8 − 6 = 2 cm, both are measured from O along the same perpendicular line (1)"], "C", "8 − 6 = 2")], calc=False)
# H7 exact trig
Q("HARD", "A canopy over an arena is a triangle ABC. D lies on BC so that AD is perpendicular to BC. Angle ABC = 45°, angle ACB = 30° and AD = 6 m. Answers must be given in exact form (with surds), without a calculator.",
 [part("Find", "Find BD. Give a reason.", 1, ["BD = 6 m, triangle ABD is isosceles right-angled (1)"], "A", "6 m"),
  part("Find", "Show that DC = 6√3 m.", 2, ["tan 30° = 6/DC with tan 30° = 1/√3 (1)", "DC = 6√3 (1)"], "A", "6√3"),
  part("Find", "Find AB, giving your answer in the form k√2.", 2, ["AB = 6 ÷ sin 45° = 6 ÷ (√2/2) (1)", "6√2 m (1)"], "A", "6√2 m"),
  part("Find", "Find the area of triangle ABC in the form a + b√3.", 3, ["BC = 6 + 6√3 (1)", "½ × (6 + 6√3) × 6 (1)", "18 + 18√3 m² (1)"], "A", "18 + 18√3 m²")], calc=False)
# H8 sector area
r2 = 320/pi; r_ = sqrt(r2); arcl = 135/360*2*pi*r_
Q("HARD", "A decorative fan window is a sector of a circle with angle 135° and area 120 cm². The sector's radius is r cm. A metal trim is to be fitted along the entire edge of the window.",
 [part("Show", "Show that r² = 320/π.", 2, ["135/360 × π × r² = 120 (1)", "r² = 120 × 360 ÷ (135π) = 320/π (1)"], "A", "r² = 320/π"),
  part("Calculate", "Calculate r.", 1, [f"{S(r_)} cm (1)"], "A", f"{S(r_)} cm"),
  part("Calculate", "Calculate the length of the curved edge.", 2, ["135/360 × 2π × r (1)", f"{S(arcl)} cm (1)"], "A", f"{S(arcl)} cm"),
  part("Calculate", "Calculate the length of trim needed.", 2, [f"Curved edge + 2r = {S(arcl,4)} + {S(2*r_,4)} (1)", f"{S(arcl+2*r_)} cm (1)"], "A", f"{S(arcl+2*r_)} cm")])
# H9 vectors lambda mu
Q("HARD", "Diagram: a triangular wind sail has corners O, A and B, with vector OA = a and vector OB = b. M is the midpoint of OA and N is the point on OB such that ON = ¾ OB. The support wires AN and BM cross at X.",
 [part("Find", "Find the vector AN in terms of a and b.", 1, ["−a + ¾b (1)"], "A", "−a + ¾b"),
  part("Find", "Given AX = λ AN, show that OX = (1 − λ)a + ¾λ b.", 2, ["OX = OA + λAN (1)", "= a + λ(−a + ¾b) = (1 − λ)a + ¾λb (1)"], "C", "OX = (1−λ)a + ¾λb"),
  part("Find", "Given BX = μ BM, find OX in terms of μ, a and b.", 2, ["BM = ½a − b (1)", "OX = b + μ(½a − b) = ½μ a + (1 − μ)b (1)"], "A", "½μa + (1−μ)b"),
  part("Determine", "Equate the two expressions for OX to find λ and μ.", 3, ["1 − λ = ½μ and ¾λ = 1 − μ (1)", "Eliminates to find λ = 0.8 (1)", "μ = 0.4 (1)"], "A", "λ = 0.8, μ = 0.4"),
  part("Write down", "Write down OX in terms of a and b.", 1, ["OX = 0.2a + 0.6b (1)"], "A", "OX = 0.2a + 0.6b")], calc=False)
# H10 paperweight sphere in cylinder
Q("HARD", "A museum displays a solid glass sphere of radius r so that it fits exactly inside a cylindrical case: the sphere touches the top, bottom and curved wall of the case. The case is then filled with clear gel up to the top, around the sphere.",
 [part("Write down", "Write down the height of the case in terms of r.", 1, ["2r (1)"], "A", "2r"),
  part("Show", "Show that the volume of the sphere is two-thirds of the volume of the case.", 3, ["Case volume πr² × 2r = 2πr³ (1)", "Sphere volume 4/3 πr³ (1)", "4/3 ÷ 2 = 2/3 (1)"], "C", "(4/3 πr³)/(2πr³) = 2/3"),
  part("Calculate", "For r = 6 cm, calculate the volume of gel in terms of π.", 2, ["Gel = 1/3 of 2π × 6³ = 1/3 × 432π (1)", "144π cm³ (1)"], "A", "144π cm³"),
  part("Calculate", "The case is open at the top and the sphere is lifted out, leaving only the gel (r = 6 cm). Calculate the new depth of gel in the case.", 2, ["Gel volume 144π ÷ base area π × 6² (1)", "4 cm (1)"], "D", "4 cm")], calc=False)
# H11 mast
BC=sqrt(15**2+12**2); BD=sqrt(15**2+9**2); CD=sqrt(12**2+9**2-2*12*9*cs(70)); aB=acs((BC**2+BD**2-CD**2)/(2*BC*BD))
Q("HARD", "A radio mast AB stands vertically on level ground, with A at the base and B at the top, and AB = 15 m. Two straight guy wires run from B to ground anchors C and D. AC = 12 m, AD = 9 m and angle CAD = 70°.",
 [part("Calculate", "Calculate the distance CD between the anchors.", 3, ["CD² = 12² + 9² − 2 × 12 × 9 × cos 70° (1)", f"CD² = {S(CD**2,5)} (1)", f"CD = {S(CD)} m (1)"], "A", f"{S(CD)} m"),
  part("Calculate", "Calculate the length of each guy wire, BC and BD.", 2, [f"BC = √(15² + 12²) = {S(BC)} m (1)", f"BD = √(15² + 9²) = {S(BD)} m (1)"], "A", f"BC = {S(BC)} m, BD = {S(BD)} m"),
  part("Calculate", "Calculate angle CBD between the two wires.", 3, ["cos CBD = (BC² + BD² − CD²) ÷ (2 × BC × BD) (1)", f"cos CBD = {S((BC**2+BD**2-CD**2)/(2*BC*BD),4)} (1)", f"{S(aB)}° (1)"], "A", f"{S(aB)}°")])
# H12 rotation
Q("HARD", "A robot-arm designer tracks a triangular plate PQR on a coordinate grid, with P(3, 2), Q(6, 2) and R(6, 4). The plate is rotated through 90° anticlockwise about the point (2, 0) to give the image P'Q'R'.",
 [part("Find", "Find the coordinates of P', Q' and R'.", 3, ["P' (0, 1) (1)", "Q' (0, 4) (1)", "R' (−2, 4) (1)"], "A", "P'(0,1), Q'(0,4), R'(−2,4)"),
  part("State", "State two properties of the plate that are unchanged by the rotation.", 2, ["Side lengths (perimeter) (1)", "Angles (or area, shape, size) (1)"], "A", "Lengths and angles unchanged"),
  part("Describe", "Describe fully the single transformation that maps P'Q'R' onto PQR.", 3, ["Rotation (1)", "90° clockwise (1)", "about (2, 0) (1)"], "A", "Rotation 90° clockwise about (2, 0)")], calc=False)
# H13 point to line
Q("HARD", "On a map in which 1 unit represents 100 m, a straight road passes through A(0, 2) and B(4, 4). A sensor station is at P(7, 1) and a cable is to be laid from P to the road by the shortest route.",
 [part("Find", "Find the equation of the road AB.", 2, ["Gradient 1/2 (1)", "y = ½x + 2 (1)"], "A", "y = x/2 + 2"),
  part("Find", "Find the equation of the line through P perpendicular to AB.", 2, ["Gradient −2 (1)", "y = −2x + 15 (1)"], "A", "y = −2x + 15"),
  part("Find", "Find the coordinates of the point F where the cable meets the road.", 2, ["½x + 2 = −2x + 15 (1)", "F(5.2, 4.6) (1)"], "A", "(5.2, 4.6)"),
  part("Calculate", "Calculate the length of the shortest cable in metres.", 2, ["PF = √(1.8² + 3.6²) = √16.2 (1)", f"{S(sqrt(16.2)*100)} m (accept 402 m) (1)"], "A", f"{S(sqrt(16.2)*100)} m")], calc=False)
# H14 two stations
aT=180-55-42; AT=5*sn(42)/sn(aT); BT=5*sn(55)/sn(aT); nd=AT*cs(35)
Q("HARD", "Two weather stations A and B are 5 km apart, with B due east of A. A lightning strike at T is observed from A on a bearing of 035° and from B on a bearing of 312°. Bearings are measured clockwise from north.",
 [part("Calculate", "Calculate angle TAB.", 1, ["90° − 35° = 55° (1)"], "A", "55°"),
  part("Calculate", "Calculate angle ATB.", 2, ["Angle TBA = 312° − 270° = 42° (1)", "180° − 55° − 42° = 83° (1)"], "A", "83°"),
  part("Calculate", "Calculate the distance AT.", 2, ["AT/sin 42° = 5/sin 83° (1)", f"{S(AT)} km (1)"], "A", f"{S(AT)} km"),
  part("Calculate", "Calculate how far north of line AB the strike occurred.", 2, ["AT × cos 35° (1)", f"{S(nd)} km (1)"], "A", f"{S(nd)} km"),
  part("State", "State the bearing of A from T.", 1, ["215° (1)"], "A", "215°")])
# H15 belt
tl = sqrt(400-16); alpha = acs(4/20); big = 360-2*alpha; small = 360-2*(180-alpha)
belt = 2*tl + big/360*2*pi*6 + small/360*2*pi*2
Q("HARD", "Diagram: a lathe belt passes tightly round two circular pulleys with centres A and B. The big pulley has radius 6 cm, the small one radius 2 cm and AB = 20 cm. The straight parts of the belt touch the pulleys at P and Q and are common tangents with AP and BQ perpendicular to PQ.",
 [part("Show", "Show that the straight section PQ is 19.6 cm long, correct to 3 significant figures.", 3, ["Draw BR parallel to QP with R on AP, so AR = 6 − 2 = 4 and BR = PQ (1)", "PQ² = 20² − 4² (1)", f"PQ = √384 = {S(tl)} cm (1)"], "C", "19.6 cm"),
  part("Calculate", "Calculate angle PAB.", 2, ["cos(PAB) = 4/20 (1)", f"{S(alpha)}° (1)"], "A", f"{S(alpha)}°"),
  part("Calculate", "Calculate the length of belt in contact with the big pulley.", 2, [f"Angle of contact = 360° − 2 × {S(alpha,4)}° = {S(big,4)}° (1)", f"{S(big/360*2*pi*6)} cm (1)"], "A", f"{S(big/360*2*pi*6)} cm"),
  part("Calculate", "Given that the belt is in contact with the small pulley for 5.48 cm, calculate the total length of the belt.", 2, [f"2 × {S(tl,4)} + {S(big/360*2*pi*6,4)} + 5.48 (1)", f"{S(belt)} cm (accept 65.9) (1)"], "A", f"{S(belt)} cm")])
write("ext-a3.json")
