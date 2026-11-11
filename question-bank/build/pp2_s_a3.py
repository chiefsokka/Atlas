import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write
from math import pi, sin, cos, tan, asin, acos, atan, sqrt, radians as R, degrees as D
p = part
def s(x, n=3):
    v = float(f"{x:.{n}g}")
    return f"{v:g}"
def G(d, ctx, parts):
    PP("Standard Mathematics", "A-SET", "Geometry and trigonometry", d, ctx, parts, calc=True)

# ---------------- EASY ----------------
V = pi*0.8**2*1.5; CSA = 2*pi*0.8*1.5
G("EASY", "A community garden in Dhaka stores rainwater in an upright cylindrical tank. The tank has a radius of 0.8 m and a height of 1.5 m. Volunteers pump the water out with a hand pump.",
 [p("Calculate", "Calculate the volume of the tank. Give your answer in m³ correct to 3 significant figures.", 2, ["Substitution π × 0.8² × 1.5 (1)", f"{s(V)} m³ (1)"], "A", f"{s(V)} m³"),
  p("Calculate", "Write your answer to part (a) in litres, given that 1 m³ = 1000 litres.", 1, [f"{s(V*1000)} litres (accept {V*1000:.0f})"], "A", f"{s(V*1000)} litres"),
  p(["Select","Justify"], "Select the expression for the curved surface area of the tank. A: πr²h   B: 2πrh   C: 2πr(r + h)   D: πrh. Justify your choice.", 2, ["B selected (1)", "Curved surface unrolls into a rectangle of length 2πr (circumference) and width h, so area 2πrh; A is volume, C includes both circular ends (1)"], "C", "B"),
  p("Calculate", f"The pump removes 12 litres every minute. Calculate how long it takes to empty a full tank. Give your answer in hours and minutes, to the nearest minute.", 2, [f"{V*1000:.0f} ÷ 12 ≈ {V*1000/12:.1f} minutes (1)", f"{int(round(V*1000/12))//60} h {int(round(V*1000/12))%60} min (1)"], "A", f"{int(round(V*1000/12))//60} h {int(round(V*1000/12))%60} min")])

G("EASY", "A zip-line at an adventure park runs in a straight cable from a launch platform down to a landing platform. The landing platform is 24 m away horizontally and 7 m lower than the launch platform. Diagram: a right-angled triangle with horizontal side 24 m, vertical side 7 m and the cable as the hypotenuse.",
 [p("Calculate", "Calculate the length of the cable.", 2, ["√(24² + 7²) = √625 (1)", "25 m (1)"], "A", "25 m"),
  p("Calculate", "Calculate the angle the cable makes with the horizontal. Give your answer to 1 decimal place.", 2, ["tan θ = 7/24 (1)", f"{D(atan(7/24)):.1f}° (1)"], "A", f"{D(atan(7/24)):.1f}°"),
  p("Complete", "Two other zip-lines have right-angled triangle layouts. Complete the missing values. Line 2: horizontal 15 m, vertical ___ m, cable 17 m. Line 3: horizontal ___ m, vertical 20 m, cable 29 m.", 2, ["8 m (1)", "21 m (1)"], "A", "8 m; 21 m"),
  p("Justify", "A third line has horizontal distance 20 m and vertical drop 15 m. A 26 m cable is available. Justify whether it is long enough.", 2, ["Length needed = √(20² + 15²) = 25 m (1)", "25 < 26 so the cable is long enough (1)"], "C", "Yes, 25 m < 26 m")])

h = 6*sin(R(5)); hz = 6*cos(R(5)); gr = tan(R(5))
G("EASY", "A wheelchair ramp is built at the entrance of a library. The ramp is a straight slope of length 6 m that rises at an angle of 5° to the horizontal ground.",
 [p(["Select"], "Select the trigonometric ratio you would use to find the height of the ramp. A: sin 5°   B: cos 5°   C: tan 5°.", 1, ["A (sin = opposite ÷ hypotenuse, with the 6 m slope as hypotenuse) (1)"], "A", "A: sin"),
  p("Calculate", "Calculate the height of the top of the ramp above the ground. Give your answer to 3 significant figures.", 2, ["6 × sin 5° (1)", f"{s(h)} m (1)"], "A", f"{s(h)} m"),
  p("Calculate", "Calculate the horizontal distance covered by the ramp. Give your answer to 3 significant figures.", 2, ["6 × cos 5° (1)", f"{s(hz)} m (1)"], "A", f"{s(hz)} m"),
  p("Justify", "The building code says the gradient (height ÷ horizontal distance) must not exceed 1/12. Justify whether this ramp meets the code.", 2, [f"Gradient = tan 5° = {gr:.4f} (accept {h/hz:.4f}) (1)", f"1/12 = {1/12:.4f}; gradient is greater, so the ramp does not meet the code (1)"], "C", "No")])

CA = pi*6*15; hh = sqrt(15**2-6**2); 
G("EASY", "A craft shop sells cone-shaped party hats made from card with no base. Each hat has a base radius of 6 cm and a slant height of 15 cm.",
 [p("Calculate", "Calculate the curved surface area of one hat using A = πrl. Give your answer to the nearest cm².", 2, ["π × 6 × 15 (1)", f"{CA:.0f} cm² (1)"], "A", f"{CA:.0f} cm²"),
  p("Calculate", "Calculate the vertical height of the hat. Give your answer to 1 decimal place.", 2, ["h² = 15² − 6² = 189 (1)", f"{hh:.1f} cm (1)"], "A", f"{hh:.1f} cm"),
  p("Calculate", "Calculate the volume of the hat using V = ⅓πr²h. Give your answer to 3 significant figures.", 2, ["⅓ × π × 6² × 13.7... (1)", f"{s(pi*36*hh/3)} cm³ (1)"], "A", f"{s(pi*36*hh/3)} cm³"),
  p("Calculate", "The shop makes 20 hats. Calculate the total area of card needed, in m², to 3 significant figures.", 2, [f"20 × {CA:.1f} = {20*CA:.0f} cm² (1)", f"{s(20*CA/10000)} m² (1)"], "A", f"{s(20*CA/10000)} m²")])

ex = 40*sin(R(65)); no = 40*cos(R(65))
G("EASY", "A ferry sails from port A to port B on a bearing of 065°. The journey is a straight line of 40 km. A bearing is measured clockwise from north.",
 [p("State", "Write down the bearing of A from B.", 1, ["245° (1)"], "A", "245°"),
  p("Calculate", "Calculate how far east of A the port B lies. Give your answer to 3 significant figures.", 2, ["40 × sin 65° (1)", f"{s(ex)} km (1)"], "A", f"{s(ex)} km"),
  p("Calculate", "Calculate how far north of A the port B lies. Give your answer to 3 significant figures.", 2, ["40 × cos 65° (1)", f"{s(no)} km (1)"], "A", f"{s(no)} km"),
  p(["Select","Justify"], "A second ferry leaves A on a bearing of 290°. Select the compass direction it sails closest to. A: north-east   B: north-west   C: south-west   D: south-east. Justify your choice.", 2, ["B (north-west) selected (1)", "270° is west and 360° is north, so 290° lies between west and north, closer to west-north-west (1)"], "C", "B: north-west")])

G("EASY", "A mountain map uses a coordinate grid with 1 unit = 0.5 km. A hiking trail runs in a straight line from hut A (2, 3) to hut B (10, 9).",
 [p("Calculate", "Find the coordinates of the midpoint of AB, where a picnic stop is planned.", 2, ["((2+10)/2, (3+9)/2) (1)", "(6, 6) (1)"], "A", "(6, 6)"),
  p("Calculate", "Find the gradient of the trail AB.", 2, ["(9 − 3)/(10 − 2) (1)", "3/4 (accept 0.75) (1)"], "A", "3/4"),
  p("Calculate", "Calculate the length of AB in grid units, and hence the real length of the trail in km.", 2, ["√(8² + 6²) = 10 units (1)", "10 × 0.5 = 5 km (1)"], "A", "10 units; 5 km"),
  p("Complete", "A third hut C (14, y) lies on the same straight line as A and B. Find y.", 2, ["Gradient 3/4 so y − 3 = 3/4 × (14 − 2) (1)", "y = 12 (1)"], "A", "y = 12")])

G("EASY", "A quilt pattern is designed on a coordinate grid. Triangle T has vertices P(1, 1), Q(4, 1) and R(1, 3).",
 [p("Complete", "T is translated by the vector (3, 2). Write down the coordinates of the image P′, Q′ and R′.", 2, ["P′(4, 3) (1)", "Q′(7, 3) and R′(4, 5) (1)"], "A", "P′(4,3), Q′(7,3), R′(4,5)"),
  p("Complete", "T is reflected in the y-axis. Write down the coordinates of the image of Q.", 1, ["(−4, 1) (1)"], "A", "(−4, 1)"),
  p(["Select","Justify"], "Triangle T has image with vertices (−1, −1), (−4, −1) and (−1, −3). Select the single transformation. A: reflection in the x-axis   B: rotation of 180° about the origin   C: translation by (−5, −2)   D: reflection in the y-axis. Justify your choice.", 3, ["B selected (1)", "Each point (x, y) maps to (−x, −y) (1)", "This is a 180° rotation about O; a reflection would change only one coordinate sign and a translation adds the same vector to every point (1)"], "C", "B"),
  p("Calculate", "Triangle T is enlarged by scale factor 2 with centre the origin. Find the area of the image.", 1, ["Area of T = 3, so image area = 3 × 4 = 12 square units (1)"], "A", "12")])

G("EASY", "A roof frame in the shape of an isosceles triangle ABC has AB = AC and the angle at the apex A is 110°. A wooden strut DE joins D on AB to E on AC and is parallel to the base BC. Point F lies on BC extended beyond C.",
 [p("Calculate", "Calculate the size of angle ABC. Show your working.", 2, ["(180 − 110) ÷ 2 (1)", "35° (1)"], "A", "35°"),
  p("State", "State the size of angle ADE and give a reason.", 2, ["35° (1)", "Corresponding angles on parallel lines DE and BC (1)"], "A", "35°, corresponding angles"),
  p("Calculate", "Find angle ACF, the exterior angle at C.", 2, ["Exterior angle = sum of the two opposite interior angles (110° + 35°), or 180° − 35° (1)", "145° (1)"], "A", "145°"),
  p("Explain", "A support runs from A to the midpoint M of BC. Explain why angle AMB is 90°.", 2, ["Triangles ABM and ACM are congruent (AB = AC, BM = CM, AM common) (1)", "So angles AMB and AMC are equal and on a straight line, each 90° (1)"], "C", "Congruent triangles so equal angles on a straight line")])

G("EASY", "A circular fountain in a town square has a diameter of 7.2 m. A paved border 1.0 m wide is to be laid around the outside of the fountain.",
 [p("Calculate", "Calculate the circumference of the fountain. Give your answer to 3 significant figures.", 2, ["π × 7.2 (1)", f"{s(pi*7.2)} m (1)"], "A", f"{s(pi*7.2)} m"),
  p("Calculate", "Calculate the area of the water surface. Give your answer to 3 significant figures.", 2, ["π × 3.6² (1)", f"{s(pi*3.6**2)} m² (1)"], "A", f"{s(pi*3.6**2)} m²"),
  p("Calculate", "Calculate the area of the paved border.", 3, ["Outer radius 4.6 m (1)", f"π × 4.6² − π × 3.6² = {pi*4.6**2:.2f} − {pi*3.6**2:.2f} (1)", f"{s(pi*(4.6**2-3.6**2))} m² (1)"], "A", f"{s(pi*(4.6**2-3.6**2))} m²"),
  p("Select", "Select the correct unit for the area of the border. A: m   B: m²   C: m³.", 1, ["B (1)"], "A", "B: m²")])

G("EASY", "A museum builds a scale model of a lighthouse. The real lighthouse is 36 m tall and the model is 90 cm tall. The model and the lighthouse are mathematically similar.",
 [p("Calculate", "Write the scale of the model in the form 1 : n.", 2, ["36 m = 3600 cm; 3600 ÷ 90 (1)", "1 : 40 (1)"], "A", "1 : 40"),
  p("Calculate", "The model base has a diameter of 15 cm. Find the diameter of the real base in metres.", 1, ["15 × 40 = 600 cm = 6 m (1)"], "A", "6 m"),
  p("Calculate", "The paint needed for the model's surface is 0.45 m². Find the surface area of the real lighthouse.", 2, ["Area scale factor 40² = 1600 (1)", "0.45 × 1600 = 720 m² (1)"], "A", "720 m²"),
  p("Calculate", "The model holds 0.002 m³ of sand. Find the volume of the real lighthouse interior in m³.", 2, ["Volume scale factor 40³ = 64 000 (1)", "0.002 × 64 000 = 128 m³ (1)"], "A", "128 m³")])

A = 0.5*2.4*1.5; sl = sqrt(1.2**2+1.5**2); tot = 2*A + 2*sl*3 + 2.4*3
G("EASY", "A scout camp uses a tent shaped like a triangular prism lying on one rectangular face. The triangular end has base 2.4 m and perpendicular height 1.5 m. The tent is 3 m long. The floor is included in the fabric.",
 [p("Calculate", "Calculate the area of one triangular end.", 2, ["½ × 2.4 × 1.5 (1)", f"{A:.2f} m² (1)"], "A", f"{A:.1f} m²"),
  p("Calculate", "Calculate the volume of the tent.", 2, ["1.8 × 3 (1)", f"{A*3:.1f} m³ (1)"], "A", f"{A*3:.1f} m³"),
  p("Calculate", "Calculate the total area of fabric, including the floor and both triangular ends. Give your answer to 3 significant figures.", 4, [f"Slant length √(1.2² + 1.5²) = {sl:.3f} m (1)", f"Two sloping rectangles 2 × {sl:.3f} × 3 = {2*sl*3:.2f} m² (1)", "Floor 2.4 × 3 = 7.2 m² and two ends 3.6 m² (1)", f"{s(tot)} m² (1)"], "A", f"{s(tot)} m²")])

G("EASY", "A bathroom is being tiled with identical regular hexagonal tiles. Tiles meet at corner points where their vertices touch.",
 [p("Calculate", "Calculate the size of one exterior angle of a regular hexagon.", 1, ["360 ÷ 6 = 60° (1)"], "A", "60°"),
  p("Calculate", "Calculate the size of one interior angle of a regular hexagon.", 1, ["180 − 60 = 120° (1)"], "A", "120°"),
  p("Explain", "Explain why three hexagonal tiles can meet at a point without gaps.", 2, ["3 × 120° = 360° (1)", "Angles around a point add to 360°, so there is no gap or overlap (1)"], "C", "3 × 120° = 360°"),
  p("Justify", "Justify why regular pentagonal tiles cannot be used in the same way.", 2, ["Interior angle of a regular pentagon is 108° (1)", "360 ÷ 108 = 3.33 is not a whole number, so tiles would leave a gap or overlap (1)"], "C", "108° does not divide 360°"),
  p(["Select","Justify"], "Select the regular polygon with an interior angle of 135°. A: hexagon   B: octagon   C: decagon. Justify your choice.", 2, ["B (octagon) selected (1)", "Exterior angle 180 − 135 = 45° and 360 ÷ 45 = 8 sides (1)"], "A", "B: octagon")])

G("EASY", "A shipping company packs boxes into a container. Each box is a cuboid measuring 60 cm by 40 cm by 30 cm and holds identical cylindrical tins of radius 5 cm and height 30 cm standing upright in one layer.",
 [p("Calculate", "Calculate the volume of the box in cm³.", 1, ["60 × 40 × 30 = 72 000 cm³ (1)"], "A", "72 000 cm³"),
  p("Calculate", "Calculate the total outer surface area of the box.", 2, ["2(60×40 + 60×30 + 40×30) (1)", "10 800 cm² (1)"], "A", "10 800 cm²"),
  p("Calculate", "Write the volume of the box in m³.", 1, ["0.072 m³ (1)"], "A", "0.072 m³"),
  p("Calculate", "The tins are arranged in 6 rows of 4. Calculate the percentage of the box volume filled by tins. Give your answer to 3 significant figures.", 3, ["Volume of one tin π × 5² × 30 = 2356.2 cm³ (1)", "24 tins: 56 549 cm³ (1)", f"56 549 ÷ 72 000 × 100 = {s(24*pi*25*30/72000*100)}% (1)"], "A", f"{s(24*pi*25*30/72000*100)}%")])

G("EASY", "A school swimming pool has a cross-section (side view) in the shape of a trapezium. The shallow end is 1.2 m deep, the deep end is 2.0 m deep, and the horizontal length of the pool floor is 15 m. The pool is 8 m wide.",
 [p("Calculate", "Calculate the area of the trapezium cross-section.", 2, ["½ × (1.2 + 2.0) × 15 (1)", "24 m² (1)"], "A", "24 m²"),
  p("Calculate", "Calculate the volume of the pool in m³.", 2, ["24 × 8 (1)", "192 m³ (1)"], "A", "192 m³"),
  p("Calculate", "Write the volume in litres.", 1, ["192 000 litres (1)"], "A", "192 000 litres"),
  p("Calculate", "A pump adds water at 4000 litres per hour. Calculate how many hours it takes to fill the pool from empty.", 2, ["192 000 ÷ 4000 (1)", "48 hours (1)"], "A", "48 hours")])

G("EASY", "A garden sprinkler waters a sector-shaped region of lawn. The sprinkler sits at the centre O of the sector, the radius is 6 m and the angle at O is 120°.",
 [p("State", "State the fraction of a full circle covered by the sprinkler.", 1, ["120/360 = 1/3 (1)"], "A", "1/3"),
  p("Calculate", "Calculate the area of lawn watered. Give your answer to 3 significant figures.", 2, ["⅓ × π × 6² (1)", f"{s(pi*36/3)} m² (1)"], "A", f"{s(pi*12)} m²"),
  p("Calculate", "Calculate the length of the curved edge of the watered region.", 2, ["⅓ × 2π × 6 (1)", f"{s(4*pi)} m (1)"], "A", f"{s(4*pi)} m"),
  p("Calculate", "A thin hose is laid around the whole boundary of the sector (two straight edges and the arc). Calculate the length of hose needed.", 2, ["Two radii 12 m plus arc 12.57 m (1)", f"{s(12+4*pi)} m (1)"], "A", f"{s(12+4*pi)} m")])

# ---------------- MEDIUM ----------------
AT = 80*sin(R(71))/sin(R(57)); wd = AT*sin(R(52)); BT = 80*sin(R(52))/sin(R(57))
G("MEDIUM", "Two surveyors stand at points A and B on one bank of a straight river, 80 m apart. They both look at a tree T on the opposite bank. They measure angle TAB = 52° and angle TBA = 71°.",
 [p("Calculate", "Calculate the size of angle ATB.", 1, ["180 − 52 − 71 = 57° (1)"], "A", "57°"),
  p("Calculate", "Use the sine rule to calculate the distance AT. Give your answer to 3 significant figures.", 3, ["AT/sin 71° = 80/sin 57° (1)", "AT = 80 × sin 71° ÷ sin 57° (1)", f"{s(AT)} m (1)"], "A", f"{s(AT)} m"),
  p("Calculate", "Calculate the width of the river (the shortest distance from T to line AB).", 2, ["AT × sin 52° (1)", f"{s(wd)} m (1)"], "A", f"{s(wd)} m"),
  p(["Select","Justify"], "Select the longest side of triangle ATB. A: AB   B: AT   C: BT. Justify your choice.", 2, ["B (AT) selected (1)", "AT is opposite the largest angle, 71° (1)"], "C", "B: AT")])

PQ2 = 120**2+150**2-2*120*150*cos(R(70)); PQ = sqrt(PQ2)
G("MEDIUM", "Two delivery drones take off from the same launch pad O. Drone P flies 120 m on a bearing of 040°. Drone Q flies 150 m on a bearing of 110°. Both then hover.",
 [p("Show that", "Show that angle POQ is 70°.", 1, ["110° − 40° = 70° (1)"], "A", "110 − 40 = 70"),
  p(["Select","Justify"], "Select the correct expression for PQ². A: 120² + 150² − 2 × 120 × 150 × cos 70°   B: 120² + 150² + 2 × 120 × 150 × cos 70°   C: 150² − 120²   D: (120 + 150)². Justify your choice.", 2, ["A selected (1)", "The cosine rule c² = a² + b² − 2ab cos C applies because two sides and the included angle are known (1)"], "C", "A"),
  p("Calculate", "Calculate the distance PQ between the drones. Give your answer to 3 significant figures.", 3, [f"PQ² = {PQ2:.1f} (1)", "Square root (1)", f"{s(PQ)} m (1)"], "A", f"{s(PQ)} m"),
  p("Justify", "The drones can only link by radio if they are less than 160 m apart. Justify whether they can link.", 2, [f"PQ = {PQ:.1f} m (1)", "156.8 < 160 so they can link (ECF from (c)) (1)"], "C", "Yes")])

ar = 0.5*48*65*sin(R(38)); C = D(asin(1000/(0.5*48*65*2)))
G("MEDIUM", "A farmer buys a triangular field. Two of its boundary fences measure 48 m and 65 m, and the angle between them is 38°.",
 [p("Calculate", "Calculate the area of the field. Give your answer to 3 significant figures.", 3, ["Area = ½ab sin C (1)", "½ × 48 × 65 × sin 38° (1)", f"{s(ar)} m² (1)"], "A", f"{s(ar)} m²"),
  p("Calculate", "Write the area in hectares (1 hectare = 10 000 m²).", 1, [f"{s(ar/10000)} ha (accept {ar/10000:.4f}) (1)"], "A", f"{s(ar/10000)} ha"),
  p("Calculate", "The field is sold at $35 per m². Calculate the price, to the nearest $100.", 2, [f"{ar:.1f} × 35 = ${ar*35:.0f} (1)", f"${round(ar*35,-2):.0f} (1)"], "A", f"${round(ar*35,-2):.0f}"),
  p("Calculate", "A second field with the same two fence lengths has an area of 1000 m². Find the acute angle between the fences.", 2, ["sin C = 1000 ÷ (½ × 48 × 65) = 0.641 (1)", f"{C:.1f}° (1)"], "A", f"{C:.1f}°")])

d1 = 45/tan(R(18)); d2 = 45/tan(R(32)); los = 45/sin(R(18))
G("MEDIUM", "A coastguard stands on a cliff top 45 m above sea level and sees a small boat at an angle of depression of 18°. The sea is horizontal.",
 [p("State", "State the angle of elevation of the coastguard from the boat and give a reason.", 1, ["18° because alternate angles are equal (1)"], "A", "18°"),
  p("Calculate", "Calculate the horizontal distance from the cliff base to the boat. Give your answer to 3 significant figures.", 2, ["tan 18° = 45 ÷ d (1)", f"{s(d1)} m (1)"], "A", f"{s(d1)} m"),
  p("Calculate", "Calculate the length of the line of sight from the coastguard to the boat.", 2, ["45 ÷ sin 18° (1)", f"{s(los)} m (1)"], "A", f"{s(los)} m"),
  p("Calculate", "The boat moves towards the cliff until the angle of depression is 32°. Calculate how far it moved.", 3, [f"New distance 45 ÷ tan 32° = {d2:.1f} m (1)", f"{d1:.1f} − {d2:.1f} (1)", f"{s(d1-d2)} m (ECF) (1)"], "A", f"{s(d1-d2)} m")])

rr = 5.5; vh = 2/3*pi*rr**3; sh = 2*pi*rr**2; vc = pi*rr**2*3
G("MEDIUM", "An astronomy club's observatory has a roof that is a hemisphere of radius 5.5 m, sitting on a cylindrical wall of the same radius and 3 m height. The curved roof is to be repainted.",
 [p("Calculate", "Calculate the volume of the hemispherical roof space using V = ⅔πr³. Give your answer to 3 significant figures.", 2, ["⅔ × π × 5.5³ (1)", f"{s(vh)} m³ (1)"], "A", f"{s(vh)} m³"),
  p("Calculate", "Calculate the curved surface area of the roof using A = 2πr².", 2, ["2 × π × 5.5² (1)", f"{s(sh)} m² (1)"], "A", f"{s(sh)} m²"),
  p("Calculate", f"One litre of paint covers 8 m². Calculate the minimum whole number of litres needed for one coat.", 2, [f"{sh:.1f} ÷ 8 = {sh/8:.2f} (1)", f"{math.ceil(sh/8)} litres (1)"], "A", f"{math.ceil(sh/8)} litres"),
  p("Calculate", "Calculate the total volume of the observatory, including the cylindrical wall.", 2, [f"Cylinder π × 5.5² × 3 = {vc:.1f} m³ (1)", f"{s(vh+vc)} m³ (1)"], "A", f"{s(vh+vc)} m³")])

cyl = pi*9*8; cone = pi*9*2/3; ls = sqrt(13); roof = pi*3*ls
G("MEDIUM", "A farm stores grain in a silo. The silo is a cylinder of radius 3 m and height 8 m, topped with a cone of the same radius and vertical height 2 m. The grain has density 750 kg per m³.",
 [p("Calculate", "Calculate the volume of the cylinder.", 2, ["π × 3² × 8 (1)", f"{s(cyl)} m³ (1)"], "A", f"{s(cyl)} m³"),
  p("Calculate", "Calculate the volume of the conical top.", 2, ["⅓ × π × 3² × 2 (1)", f"{s(cone)} m³ (1)"], "A", f"{s(cone)} m³"),
  p("Calculate", "Calculate the slant height of the cone and hence the area of the conical roof.", 3, [f"Slant height √(3² + 2²) = {ls:.3f} m (1)", "πrl = π × 3 × 3.606 (1)", f"{s(roof)} m² (1)"], "A", f"{s(roof)} m²"),
  p("Calculate", "The silo is completely full. Calculate the mass of grain in tonnes (1 tonne = 1000 kg).", 2, [f"({cyl:.1f} + {cone:.1f}) × 750 = {(cyl+cone)*750:.0f} kg (1)", f"{s((cyl+cone)*750/1000)} tonnes (1)"], "A", f"{s((cyl+cone)*750/1000)} tonnes")])

G("MEDIUM", "A candle maker produces two mathematically similar candles. The small candle is 12 cm tall with a volume of 150 cm³ and a label area of 64 cm². The large candle is 18 cm tall.",
 [p("Calculate", "Calculate the linear scale factor from the small candle to the large candle.", 1, ["18 ÷ 12 = 1.5 (1)"], "A", "1.5"),
  p(["Select","Justify"], "Select the ratio of the volumes (small : large). A: 1 : 1.5   B: 1 : 2.25   C: 1 : 3.375   D: 1 : 4.5. Justify your choice.", 2, ["C selected (1)", "Volume scale factor = 1.5³ = 3.375 (1)"], "A", "C"),
  p("Calculate", "Calculate the volume of the large candle.", 2, ["150 × 3.375 (1)", "506.25 cm³ (accept 506) (1)"], "A", "506 cm³"),
  p("Calculate", "Calculate the label area of the large candle.", 2, ["Area factor 1.5² = 2.25 (1)", "64 × 2.25 = 144 cm² (1)"], "A", "144 cm²")])

G("MEDIUM", "A steel bridge has a support frame made of two triangles, ABD and CBD, sharing the side BD. The beam lengths satisfy AB = CB and AD = CD. Angle ABD is 34°.",
 [p(["Select","Justify"], "Select the condition that proves triangles ABD and CBD are congruent. A: SSS   B: SAS   C: ASA   D: RHS. Justify your choice.", 3, ["A selected (1)", "AB = CB, AD = CD (1)", "BD is common to both triangles, so all three pairs of sides are equal (1)"], "C", "A: SSS"),
  p("State", "State the angle in triangle CBD that equals angle BAD.", 1, ["Angle BCD (corresponding angles of congruent triangles) (1)"], "A", "BCD"),
  p("Calculate", "Find angle ABC, giving a reason.", 2, ["Angle CBD = 34° as congruent triangles (1)", "ABC = 2 × 34 = 68° (1)"], "A", "68°"),
  p("Explain", "Another pair of triangles each has two sides of 7 cm and 9 cm and a 40° angle that is NOT between those sides. Explain why they might not be congruent.", 2, ["Two sides and a non-included angle (SSA) is not a congruence condition (1)", "Two different triangles can be drawn with the same measurements (1)"], "C", "SSA is not sufficient")])

G("MEDIUM", "A circular arena has centre O. Points A, B, C and D lie on its edge, and AD is a diameter. Angle AOB = 104° and angle ADB = 52°.",
 [p("State", "Angle ACB is subtended by the same arc AB. State its size and give a circle theorem reason.", 2, ["52° (1)", "Angle at the centre is twice the angle at the circumference (1)"], "A", "52°"),
  p("Calculate", "Calculate angle ABD and give a reason.", 2, ["90° (1)", "Angle in a semicircle is 90° (1)"], "A", "90°"),
  p("Calculate", "Calculate angle BAD.", 2, ["180 − 90 − 52 (1)", "38° (1)"], "A", "38°"),
  p("Show that", "Show that angle OAB is also 38°.", 2, ["OA = OB (radii), so triangle OAB is isosceles (1)", "(180 − 104) ÷ 2 = 38° (1)"], "C", "(180 − 104) ÷ 2 = 38°")])

BP = sqrt(18**2+24**2); br = 90 + D(atan(24/18)); bb = br+180; tm = BP/14
G("MEDIUM", "A trawler leaves harbour P and sails 18 km due east (bearing 090°) to point A. It then sails 24 km due south (bearing 180°) to point B. The whole trip takes 3 hours.",
 [p("Calculate", "Calculate the direct distance PB.", 2, ["√(18² + 24²) (1)", "30 km (1)"], "A", "30 km"),
  p("Calculate", "Calculate the bearing of B from P, to the nearest degree.", 3, ["Angle APB = tan⁻¹(24 ÷ 18) = 53.1° (1)", "Bearing = 90° + 53.1° (1)", f"{br:.0f}° (accept {br:.1f}°) (1)"], "A", f"{br:.0f}°"),
  p("State", "State the bearing of P from B, to the nearest degree.", 1, [f"{br:.0f}° + 180° = {bb:.0f}° (1)"], "A", f"{bb:.0f}°"),
  p("Calculate", "The average speed on the outward trip is 14 km/h. The trawler returns directly from B to P at 14 km/h. Calculate the time taken in hours and minutes, to the nearest minute.", 2, [f"30 ÷ 14 = {tm:.3f} hours (1)", f"{int(tm)} h {round((tm-int(tm))*60)} min (1)"], "A", f"{int(tm)} h {round((tm-int(tm))*60)} min")])

G("MEDIUM", "A town planner draws two roads on a coordinate grid. Road R₁ passes through A(−2, 1) and B(4, 4).",
 [p("Calculate", "Find the gradient of R₁.", 2, ["(4 − 1) ÷ (4 − (−2)) (1)", "1/2 (1)"], "A", "1/2"),
  p("Calculate", "Find the equation of R₁ in the form y = mx + c.", 2, ["m = 0.5 and substituting a point (1)", "y = 0.5x + 2 (1)"], "A", "y = 0.5x + 2"),
  p("Calculate", "Road R₂ is perpendicular to R₁ and passes through B. Find the equation of R₂.", 2, ["Gradient −2 (1)", "y − 4 = −2(x − 4), so y = −2x + 12 (1)"], "A", "y = −2x + 12"),
  p(["Select","Justify"], "Select the point that lies on R₁. A: (2, 3)   B: (6, 6)   C: (8, 7)   D: (10, 8). Justify your choice.", 2, ["A selected (1)", "At x = 2, y = 0.5 × 2 + 2 = 3; the other points do not satisfy the equation (1)"], "C", "A")])

G("MEDIUM", "A game designer draws a logo on a screen grid. Triangle ABC has vertices A(2, 1), B(4, 1) and C(4, 4).",
 [p("Complete", "Triangle ABC is enlarged by scale factor 2 with centre the origin. Write down the coordinates of A′, B′ and C′.", 2, ["A′(4, 2) (1)", "B′(8, 2) and C′(8, 8) (1)"], "A", "A′(4,2), B′(8,2), C′(8,8)"),
  p("Calculate", "Find the area of triangle ABC and of its image A′B′C′.", 2, ["Area ABC = ½ × 2 × 3 = 3 (1)", "Image area = 3 × 2² = 12 (1)"], "A", "3 and 12"),
  p("Describe", "Describe fully the single transformation that maps A′B′C′ back onto ABC.", 2, ["Enlargement, centre origin (1)", "Scale factor ½ (1)"], "A", "Enlargement, scale factor ½, centre O"),
  p("Complete", "ABC is now enlarged with scale factor −2, centre the origin. Write down the image of C.", 1, ["(−8, −8) (1)"], "A", "(−8, −8)")])

bd = sqrt(1.2**2+0.9**2); dg = sqrt(bd**2+0.8**2); ang = D(atan(0.8/bd))
G("MEDIUM", "A surveyor transports a straight ranging pole in a rectangular wooden crate that is 1.2 m long, 0.9 m wide and 0.8 m high (internal measurements).",
 [p("Calculate", "Calculate the length of the diagonal of the base of the crate.", 2, ["√(1.2² + 0.9²) (1)", "1.5 m (1)"], "A", "1.5 m"),
  p("Calculate", "Calculate the length of the longest straight pole that fits in the crate (the space diagonal).", 2, ["√(1.5² + 0.8²) (1)", "1.7 m (1)"], "A", "1.7 m"),
  p("Justify", "Justify whether a 1.75 m pole can be stored inside the crate.", 2, ["1.75 > 1.7 (1)", "So it cannot fit (1)"], "C", "No"),
  p("Calculate", "Calculate the angle between the space diagonal and the base of the crate. Give your answer to 1 decimal place.", 2, ["tan θ = 0.8 ÷ 1.5 (1)", f"{ang:.1f}° (1)"], "A", f"{ang:.1f}°")])

sl2 = sqrt(81+16); fa = 0.5*8*sl2; sa = 64+4*fa
G("MEDIUM", "A glass paperweight is a square-based pyramid with base side 8 cm and perpendicular height 9 cm. The glass has density 2.5 g per cm³.",
 [p("Calculate", "Calculate the volume of the pyramid using V = ⅓ × base area × height.", 2, ["⅓ × 64 × 9 (1)", "192 cm³ (1)"], "A", "192 cm³"),
  p("Calculate", "Calculate the slant height of one triangular face, from the midpoint of a base edge to the apex. Give your answer to 3 significant figures.", 2, ["√(9² + 4²) (1)", f"{s(sl2)} cm (1)"], "A", f"{s(sl2)} cm"),
  p("Calculate", "Calculate the total surface area, including the base.", 3, [f"Face area ½ × 8 × {sl2:.3f} = {fa:.2f} cm² (1)", "4 faces plus base 64 cm² (1)", f"{s(sa)} cm² (1)"], "A", f"{s(sa)} cm²"),
  p("Calculate", "Calculate the mass of the paperweight in grams.", 1, ["192 × 2.5 = 480 g (1)"], "A", "480 g")])

tl = sqrt(13**2-5**2); an = D(acos(5/13)); kite = 2*0.5*5*tl
G("MEDIUM", "A ski-lift cable passes over a circular wheel with centre O and radius 5 m. From a fixed point P, which is 13 m from O, the straight cable touches the wheel at T.",
 [p("State", "State the size of angle OTP and give the circle theorem.", 2, ["90° (1)", "A tangent is perpendicular to the radius at the point of contact (1)"], "A", "90°"),
  p("Calculate", "Calculate the length PT.", 2, ["√(13² − 5²) (1)", "12 m (1)"], "A", "12 m"),
  p("Calculate", "Calculate angle TOP to 1 decimal place.", 2, ["cos θ = 5 ÷ 13 (1)", f"{an:.1f}° (1)"], "A", f"{an:.1f}°"),
  p("Calculate", "A second cable from P touches the wheel at T′ on the other side. Using the equal tangent lengths, calculate the area of quadrilateral OTPT′.", 2, ["Two congruent right-angled triangles, each ½ × 5 × 12 = 30 (1)", "60 m² (1)"], "A", "60 m²")])
