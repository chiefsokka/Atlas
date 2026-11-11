import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write
from pp2_x_d2_a import Q, P, sf
cosd = lambda x: math.cos(math.radians(x)); sind = lambda x: math.sin(math.radians(x))

# M1 tide cosine
h = lambda t: 4.5 + 2.8 * cosd(29 * t)
t5 = math.degrees(math.acos(0.5/2.8)) / 29
Q("Functions and graphs", "MEDIUM",
 "At the port of Saint-Malo the depth h metres of water above the harbour sill is modelled by h = 4.5 + 2.8 cos(29t)°, where t is the time in hours after a high tide. Angles are in degrees.",
 [P("State", "State the greatest and least depth predicted by the model.", 2, ["4.5 + 2.8 = 7.3 m (1)", "4.5 − 2.8 = 1.7 m (1)"], "7.3 m and 1.7 m"),
  P("Calculate", "Find the period of the model in hours, to 2 decimal places.", 2, ["360 ÷ 29 (1)", f"{360/29:.2f} hours (1)"], f"{360/29:.2f} h"),
  P("Calculate", "Find the depth 3 hours after high tide, to 2 decimal places.", 2, ["4.5 + 2.8 cos 87° (1)", f"{h(3):.2f} m (1)"], f"{h(3):.2f} m"),
  P("Calculate", "Find the depth 6.2 hours after high tide and explain why it is almost the minimum depth.", 3, ["29 × 6.2 = 179.8° (1)", f"h = {h(6.2):.2f} m (1)", "6.2 h is about half a period, so the tide is near low water (1)"], f"{h(6.2):.2f} m"),
  P("Calculate", "Find the first time after high tide when the depth is 5 m. Give your answer in hours and minutes.", 3, ["2.8 cos(29t) = 0.5 (1)", f"29t = {math.degrees(math.acos(0.5/2.8)):.2f}°, t = {t5:.3f} h (1)", "2 hours 45 minutes (1)"], "2 h 45 min"),
  P("Comment", "Comment on one reason why the real depth may differ from the model on a given day.", 3, ["Tide height depends on the Moon's position (spring and neap tides) (1)", "Wind and air pressure change sea level (1)", "So the model's fixed maximum and period are only an approximation (1)"], "Moon, weather", "C")])

# M2 exponential
P0 = 8000; g = 1.011
pop = lambda t: P0 * g ** t
td = math.log(2) / math.log(g)
Q("Functions and graphs", "MEDIUM",
 "A historian proposes the model P = 8000 × 1.011^t for the population of a trading port on the Swahili coast, where t is the number of years after 1200. Archaeological house counts suggest the population in 1300 was about 20 000.",
 [P("State", "State the population in 1200 and the yearly percentage growth rate in the model.", 2, ["8000 (1)", "1.1% (1)"], "8000; 1.1%"),
  P("Calculate", "Calculate the model's population in 1250, to the nearest hundred.", 2, ["8000 × 1.011^50 (1)", f"{round(pop(50),-2):,.0f} (1)"], f"{round(pop(50),-2):,.0f}"),
  P("Calculate", "Calculate the model's population in 1300, to the nearest hundred.", 2, ["8000 × 1.011^100 (1)", f"{round(pop(100),-2):,.0f} (1)"], f"{round(pop(100),-2):,.0f}"),
  P("Calculate", "Find the number of years the model takes for the population to double. Give your answer to 1 decimal place.", 3, ["8000 × 1.011^t = 16 000, so 1.011^t = 2 (1)", "t = ln 2 ÷ ln 1.011 (1)", f"{td:.1f} years (1)"], f"{td:.1f} years"),
  P("Calculate", "Find the percentage difference between the model and the archaeological estimate in 1300, relative to the estimate, to 1 decimal place.", 2, [f"({pop(100):.0f} − 20 000) ÷ 20 000 (1)", f"{(pop(100)-20000)/20000*100:.1f}% (1)"], f"{(pop(100)-20000)/20000*100:.1f}%"),
  P("Evaluate", "Evaluate whether the model is reasonable for this port over 200 years.", 4, ["Model is within about 5% of the 1300 estimate (1)", "Population cannot grow by the same percentage for ever (food, space, disease) (1)", "By 1400 the model gives about 71 000, which may be unrealistic for the port's size (1)", "Conclusion: reasonable for a short time only (1)"], "Short term only", "C")])
assert round(pop(300)) > 200000

# M3 dendro
rw = [2.4,1.8,2.9,1.2,0.9,2.1,2.6,1.5,3.0,1.8]
mean = sum(rw)/10; srt = sorted(rw); med = (srt[4]+srt[5])/2
nr = 150/1.9
Q("Statistics and probability", "MEDIUM",
 "A conservator dates a pine roof beam in a Norwegian stave church by dendrochronology (counting and matching tree rings). The first ten rings measured from the centre have widths in mm: 2.4, 1.8, 2.9, 1.2, 0.9, 2.1, 2.6, 1.5, 3.0, 1.8. The core from bark to centre is 15.0 cm long and the mean ring width over the whole core is 1.9 mm.",
 [P("Calculate", "Calculate the mean width of the ten rings.", 1, [f"{mean:.2f} mm (1)"], f"{mean:.2f} mm"),
  P("Calculate", "Find the median and the range of the ten widths.", 2, [f"Median = {med} mm (1)", f"Range = {max(rw)-min(rw):.1f} mm (1)"], f"{med} mm; {max(rw)-min(rw):.1f} mm"),
  P("Calculate", "Estimate the number of rings in the whole core, to the nearest whole number.", 3, ["150 mm ÷ 1.9 mm (1)", f"{nr:.1f} (1)", f"{round(nr)} rings (1)"], f"{round(nr)} rings"),
  P("Calculate", "The outer ring is matched with the year 1473. Find the year of the innermost ring.", 2, [f"Number of rings used {round(nr)} (1)", f"1473 − {round(nr)} + 1 = {1473-round(nr)+1} (1)"], f"{1473-round(nr)+1}"),
  P("Calculate", "The narrowest ring (0.9 mm) is a drought year. Find the percentage by which it is below the mean of the ten rings, to 1 decimal place.", 2, [f"({mean:.2f} − 0.9) ÷ {mean:.2f} (1)", f"{(mean-0.9)/mean*100:.1f}% (1)"], f"{(mean-0.9)/mean*100:.1f}%"),
  P("Evaluate", "Evaluate the conservator's use of a whole-core mean ring width to estimate the age of the beam.", 3, ["Ring widths vary from year to year (1)", "Young trees grow faster, so inner rings are wider than outer ones (1)", "Counting actual rings and matching them to a reference chronology is more reliable than a mean estimate (1)"], "Counting is better", "C"),
  P("Suggest", "Suggest why a beam may be felled several years after the tree's last ring was formed or trimmed.", 2, ["Outer sapwood rings may be removed when the beam is shaped (1)", "So the last measured ring is earlier than the felling date (1)"], "Sapwood removed", "C")])

# M4 flight route
a, b, ang = 340, 275, 110
ac = math.sqrt(a*a + b*b - 2*a*b*cosd(ang))
A = math.degrees(math.asin(b * sind(ang) / ac))
x = a * sind(60) + b * sind(130); y = a * cosd(60) + b * cosd(130)
brg = math.degrees(math.atan2(x, y)) % 360
assert abs(brg - (60 + A)) < 0.01 and abs(math.hypot(x, y) - ac) < 1e-6
Q("Geometry and trigonometry", "MEDIUM",
 "A light aircraft flies between three airstrips in the Pacific. From airstrip A it flies 340 km on a bearing of 060° to airstrip B. At B it turns and flies 275 km on a bearing of 130° to airstrip C. It cruises at 220 km/h and uses 38 litres of fuel per hour.",
 [P("Show that", "Show that angle ABC is 110°.", 2, ["Bearing of A from B is 240° (1)", "240° − 130° = 110° (1)"], "110°"),
  P("Calculate", "Calculate the direct distance AC, to the nearest kilometre.", 3, ["AC² = 340² + 275² − 2 × 340 × 275 × cos 110° (1)", f"AC² = {ac*ac:.0f} (1)", f"AC = {ac:.0f} km (1)"], f"{ac:.0f} km"),
  P("Calculate", "Calculate angle BAC, to 1 decimal place.", 3, ["sin A ÷ 275 = sin 110° ÷ AC (1)", f"sin A = {b*sind(110)/ac:.4f} (1)", f"A = {A:.1f}° (1)"], f"{A:.1f}°"),
  P("Calculate", "Find the bearing of C from A, to the nearest degree.", 2, [f"060° + {A:.1f}° (1)", f"{round(60+A):03d}° (1)"], f"{round(60+A):03d}°"),
  P("Calculate", "The pilot flies directly from C back to A. Find the bearing of A from C, to the nearest degree.", 2, ["Back bearing = bearing + 180° or − 180° (1)", f"{round(60+A)+180:03d}° (accept 3 s.f. consistent with part (d)) (1)"], f"{round(60+A)+180:03d}°"),
  P("Calculate", "Find the fuel saved, in litres to 1 decimal place, by flying A to C directly instead of via B.", 3, [f"Via B: 615 km; direct {ac:.0f} km; difference {615-ac:.0f} km (1)", f"Time saved {(615-ac)/220:.2f} h (1)", f"Fuel saved {(615-ac)/220*38:.1f} litres (1)"], f"{(615-ac)/220*38:.1f} litres"),
  P("Justify", "The only fuel stop is at B, and the aircraft carries 120 litres. Justify whether the direct route is safe if a headwind slows the aircraft to 180 km/h.", 2, [f"Time {ac/180:.2f} h, fuel {ac/180*38:.1f} litres (1)", "This is less than 120 litres, so the direct route is safe (accept method with reasoning) (1)"], "Safe", "C")])

# M5 latitude arcs
lat = 60; Rm = 6371
rp = Rm * cosd(lat); cp = 2 * math.pi * rp; arc = 50 / 360 * cp; chord = 2 * rp * sind(25); eq = 50 / 360 * 2 * math.pi * Rm
Q("Geometry and trigonometry", "MEDIUM",
 "A navigator plans a sea route along the 60° N line of latitude between two harbours whose longitudes differ by 50°. Earth is modelled as a sphere of radius 6371 km. A circle of latitude at angle θ has radius 6371 × cos θ.",
 [P("Calculate", "Find the radius of the 60° N circle of latitude.", 2, ["6371 × cos 60° (1)", f"{rp:.1f} km (1)"], f"{rp:.1f} km"),
  P("Calculate", "Calculate the length of the whole 60° N circle, to 3 significant figures.", 2, [f"2π × {rp:.1f} (1)", f"{sf(cp)} km (1)"], f"{sf(cp)} km"),
  P("Calculate", "Calculate the distance along the 60° N circle between the two harbours, to the nearest 10 km.", 3, ["50 ÷ 360 of the circle (1)", f"{arc:.0f} km (1)", f"{round(arc,-1):.0f} km (1)"], f"{round(arc,-1):.0f} km"),
  P("Calculate", "Find the distance along the equator for the same 50° difference in longitude, to the nearest 10 km.", 2, ["50 ÷ 360 × 2π × 6371 (1)", f"{round(eq,-1):.0f} km (1)"], f"{round(eq,-1):.0f} km"),
  P("Explain", "Explain, using your answers, why a degree of longitude covers a shorter distance at higher latitudes.", 2, ["Circles of latitude get smaller towards the poles (1)", "At 60° the radius is half the equatorial radius, so the distance is half (1)"], "Circles shrink", "C"),
  P("Calculate", "A straight tunnel through the Earth between the two harbours has length 2 × r × sin 25°, with r the radius of the 60° N circle. Find the tunnel length and say by what percentage the sea route is longer.", 4, [f"Chord = 2 × {rp:.1f} × sin 25° = {chord:.0f} km (1)", f"Sea route {arc:.0f} km (1)", f"({arc:.0f} − {chord:.0f}) ÷ {chord:.0f} (1)", f"{(arc-chord)/chord*100:.1f}% longer (1)"], f"{chord:.0f} km; {(arc-chord)/chord*100:.1f}%", "C")])

# M6 GPS sine rule
AB = 12; Aa = 52; Bb = 71; Hh = 180 - Aa - Bb
AH = AB * sind(Bb) / sind(Hh); BH = AB * sind(Aa) / sind(Hh); dist = AH * sind(Aa); area = 0.5 * AH * BH * sind(Hh)
Q("Geometry and trigonometry", "MEDIUM",
 "Two coastguard radio stations A and B are 12 km apart on a straight shoreline. A stranded kayaker H sends a distress signal. Station A finds that angle BAH is 52° and station B finds that angle ABH is 71°. The kayaker is out at sea.",
 [P("Calculate", "Find angle AHB.", 1, [f"180 − 52 − 71 = {Hh}° (1)"], f"{Hh}°"),
  P("Calculate", "Calculate the distance AH, to 1 decimal place.", 3, ["AH ÷ sin 71° = 12 ÷ sin 57° (1)", "AH = 12 × sin 71° ÷ sin 57° (1)", f"{AH:.1f} km (1)"], f"{AH:.1f} km"),
  P("Calculate", "Calculate the distance BH, to 1 decimal place.", 3, ["BH ÷ sin 52° = 12 ÷ sin 57° (1)", "BH = 12 × sin 52° ÷ sin 57° (1)", f"{BH:.1f} km (1)"], f"{BH:.1f} km"),
  P("Calculate", "Find the shortest distance from the kayaker to the shoreline, to 1 decimal place.", 2, ["AH × sin 52° (1)", f"{dist:.1f} km (1)"], f"{dist:.1f} km"),
  P("Calculate", "A lifeboat at B travels at 30 km/h. Find the time to reach the kayaker, in minutes to the nearest minute.", 2, [f"{BH:.2f} ÷ 30 (1)", f"{round(BH/30*60)} minutes (1)"], f"{round(BH/30*60)} min"),
  P("Calculate", "Calculate the area of triangle ABH, to 1 decimal place.", 2, ["½ × AH × BH × sin 57° (1)", f"{area:.1f} km² (1)"], f"{area:.1f} km²"),
  P("Justify", "Station A's angle could be wrong by 2° either way. Justify whether the lifeboat should wait for a more accurate bearing before leaving.", 3, ["Small angle errors change the distance by only a few kilometres (1)", "Delay in a rescue is dangerous (1)", "The lifeboat should leave now and update its course as new readings arrive (1)"], "Leave now", "C")])

# M7 Kepler
T1 = 23.934; a1 = 42164; k = T1**2 / a1**3
a2 = 26560; T2 = math.sqrt(k * a2**3)
a3 = (36 / k) ** (1/3)
Q("Functions and graphs", "MEDIUM",
 "Kepler's third law says that for satellites orbiting Earth the square of the orbital period T (hours) is proportional to the cube of the orbital radius a (km): T² = k a³. A geostationary satellite has a = 42 164 km and T = 23.934 hours. Radius is measured from the centre of the Earth, whose own radius is 6371 km.",
 [P("Calculate", "Find k and write it in standard form to 3 significant figures.", 2, ["k = 23.934² ÷ 42 164³ (1)", f"{k:.2e} → {k*1e12:.2f} × 10⁻¹² (1)"], f"{k*1e12:.2f} × 10⁻¹²"),
  P("Calculate", "A navigation satellite has orbital radius 26 560 km. Find its period in hours, to 2 decimal places.", 3, ["T² = k × 26 560³ (1)", f"T² = {T2**2:.1f} (1)", f"T = {T2:.2f} h (1)"], f"{T2:.2f} h"),
  P("Calculate", "Find how many orbits this satellite completes in one sidereal day (23.934 hours), to 1 decimal place.", 2, ["23.934 ÷ 11.97 (1)", f"{T1/T2:.1f} orbits (1)"], f"{T1/T2:.1f}"),
  P("Calculate", "A weather satellite needs a period of 6.0 hours. Find its orbital radius and its altitude above the surface, to the nearest 100 km.", 4, ["a³ = 36 ÷ k (1)", f"a = {a3:.0f} km (1)", f"Altitude = {a3:.0f} − 6371 (1)", f"{round(a3-6371,-2):.0f} km (1)"], f"altitude about {round(a3-6371,-2):.0f} km"),
  P("Show that", "Show that halving the orbital radius changes the period by a factor of about 0.35.", 3, ["T² ∝ a³ so T ∝ a^1.5 (1)", "(1/2)^1.5 (1)", "= 0.354 ≈ 0.35 (1)"], "0.354", "C"),
  P("Explain", "Explain why satellites in lower orbits must travel faster than those in higher orbits.", 1, ["Gravity is stronger at lower radius, so a higher speed is needed to stay in orbit / shorter period over a smaller path (1)"], "Stronger gravity", "C")])

# M8 ring roads
rn = lambda n: 500 + 350 * (n - 1)
S10 = sum(rn(n) for n in range(1, 11))
nmax = max(n for n in range(1, 100) if rn(n) <= 6000)
area34 = math.pi * (rn(4)**2 - rn(3)**2)
Q("Sequences and series", "MEDIUM",
 "Planners of a new capital city design concentric circular ring roads around a central plaza. The innermost ring road has radius 500 m and each further ring road has a radius 350 m larger than the previous one. The city boundary has radius 6 km.",
 [P("Write", "Write an expression for the radius of the n-th ring road.", 2, ["First term 500, common difference 350 (1)", "r = 500 + 350(n − 1) = 350n + 150 (1)"], "350n + 150"),
  P("Calculate", "Calculate the length of the 5th ring road, to the nearest metre.", 3, [f"r₅ = {rn(5)} m (1)", f"2π × {rn(5)} (1)", f"{2*math.pi*rn(5):.0f} m (1)"], f"{2*math.pi*rn(5):.0f} m"),
  P("Calculate", "Find the number of ring roads that fit inside the 6 km boundary.", 3, ["500 + 350(n − 1) ≤ 6000 (1)", "n ≤ 16.7 (1)", f"{nmax} ring roads (1)"], f"{nmax}"),
  P("Calculate", "Find the sum of the radii of the first 10 rings and hence the total length of these 10 ring roads in kilometres to 1 decimal place.", 4, ["S₁₀ = 10/2 × (500 + 1 × r₁₀) with r₁₀ = 3650 (1)", f"S₁₀ = {S10} (1)", f"2π × {S10} (1)", f"{2*math.pi*S10/1000:.1f} km (1)"], f"{2*math.pi*S10/1000:.1f} km"),
  P("Calculate", "The area between the 3rd and 4th ring roads is to be a park. Find its area in km², to 2 decimal places.", 3, [f"r₃ = {rn(3)}, r₄ = {rn(4)} (1)", f"π(r₄² − r₃²) (1)", f"{area34/1e6:.2f} km² (1)"], f"{area34/1e6:.2f} km²"),
  P("Comment", "Comment on why the area between consecutive rings gets larger even though the radii increase by the same amount each time.", 2, ["Area of a ring is π(r + 350)² − πr² (1)", "= π(700r + 350²), which grows with r (1)"], "Depends on r", "C")])

# M9 cumulative frequency
ub = [10,20,30,40,50,60]; cf = [5,21,48,69,78,80]
interp = lambda target: next(ub[i-1] + (target - cf[i-1]) / (cf[i]-cf[i-1]) * 10 for i in range(1,6) if cf[i] >= target and cf[i-1] < target)
med = interp(40); q1 = interp(20); q3 = interp(60)
Q("Statistics and probability", "MEDIUM",
 "Ornithologists in northern Scotland record the arrival day of 80 swallows after 1 April. The cumulative frequency table shows the number of birds that had arrived by the end of each day.\nDay | 10 | 20 | 30 | 40 | 50 | 60\nBirds arrived | 5 | 21 | 48 | 69 | 78 | 80",
 [P("Calculate", "Find how many swallows arrived between day 30 (excluded) and day 40 (included).", 1, ["69 − 48 = 21 (1)"], "21"),
  P("Estimate", "Use linear interpolation to estimate the median arrival day, to 1 decimal place.", 3, ["40th bird lies between days 20 and 30 (1)", "20 + (40 − 21) ÷ (48 − 21) × 10 (1)", f"{med:.1f} (1)"], f"{med:.1f}"),
  P("Estimate", "Estimate the lower quartile and the upper quartile.", 3, ["20th and 60th birds (1)", f"Q1 ≈ {q1:.1f} (1)", f"Q3 ≈ {q3:.1f} (1)"], f"Q1 {q1:.1f}; Q3 {q3:.1f}"),
  P("Calculate", "Calculate the interquartile range.", 1, [f"{q3:.1f} − {q1:.1f} = {q3-q1:.1f} days (1)"], f"{q3-q1:.1f} days"),
  P("Calculate", "Find the percentage of the swallows that had arrived by the end of day 30.", 2, ["48 ÷ 80 (1)", "60% (1)"], "60%"),
  P("Interpret", "Next year the median arrival is 5 days earlier. Explain what the change suggests, and suggest one possible cause.", 3, ["Birds are arriving earlier overall (1)", "Warmer spring temperatures (1)", "Insects emerge earlier so birds migrate earlier (accept other sensible cause) (1)"], "Earlier arrival; warming", "C"),
  P("Comment", "Comment on one reason why estimates from a cumulative frequency table are not exact.", 2, ["Data is grouped into 10-day classes (1)", "Interpolation assumes birds arrive evenly within each class (1)"], "Grouped data", "C")])

# M10 Maya
import math as m
Q("Number", "MEDIUM",
 "The Maya used two calendars together. The Tzolk'in has a cycle of 260 days and the Haab' has a cycle of 365 days. A date in the Calendar Round is a pair (Tzolk'in position, Haab' position). Take day 1 as position 1 in both cycles.",
 [P("Write", "Write 260 and 365 as products of prime factors.", 2, ["260 = 2² × 5 × 13 (1)", "365 = 5 × 73 (1)"], "2²×5×13; 5×73"),
  P("Calculate", "Find the lowest common multiple of 260 and 365.", 2, ["2² × 5 × 13 × 73 (1)", "18 980 (1)"], "18 980"),
  P("Calculate", "Express your answer to part (b) in Haab' years of 365 days and in Tzolk'in cycles.", 2, ["18 980 ÷ 365 = 52 (1)", "18 980 ÷ 260 = 73 (1)"], "52 and 73"),
  P("Calculate", "A date has position 1 in both cycles. Find the positions in both cycles 1000 days later.", 3, ["1000 mod 260 = 220, so Tzolk'in position 221 (1)", "1000 mod 365 = 270, so Haab' position 271 (1)", "Both positions start at 1 so add 1 (1)"], "221 and 271"),
  P("Calculate", "There are 260 × 365 = 94 900 possible pairs. Find what fraction of them actually occur and explain why not all do.", 3, ["Only 18 980 combinations occur (1)", "18 980 ÷ 94 900 = 1/5 (1)", "Common factor 5 links the two cycles (1)"], "1/5; HCF is 5", "C"),
  P("Justify", "A scribe claims a date pair (Tzolk'in 1, Haab' 6) can occur. Using the common factor 5, justify whether he is right.", 3, ["Positions 1 and 6 differ by 5, a multiple of 5 (1)", "Both are consistent modulo 5 (1)", "So the pair can occur (yes) (1)"], "Yes: both ≡ 1 mod 5", "C")])
assert math.lcm(260, 365) == 18980

# M11 ditch
f1 = lambda x: 0.4*x*x - 2.4*x
disc = math.sqrt(2.4**2 - 4*0.4*2.5); x1 = (2.4 - disc)/0.8; x2 = (2.4 + disc)/0.8
Q("Algebra", "MEDIUM",
 "Archaeologists excavating a Roman fort ditch model the cross-section of the ditch by y = 0.4x² − 2.4x, where x is the horizontal distance in metres from the left edge and y is the height in metres relative to ground level (negative y is below ground).",
 [P("Calculate", "Find the two values of x where the ditch meets ground level and hence the width of the ditch.", 3, ["0.4x(x − 6) = 0 (1)", "x = 0 and x = 6 (1)", "Width 6 m (1)"], "6 m"),
  P("Calculate", "Find the depth of the ditch at x = 1.", 2, ["0.4 − 2.4 (1)", "−2 m, so depth 2 m (1)"], "2 m"),
  P("Calculate", "Write y in the form y = 0.4(x − p)² + q and state the greatest depth of the ditch.", 3, ["y = 0.4(x − 3)² − 3.6 (2)", "Greatest depth 3.6 m (1)"], "0.4(x−3)² − 3.6; 3.6 m"),
  P("Calculate", "Find the values of x at which the depth is 2.5 m, to 2 decimal places.", 3, ["0.4x² − 2.4x + 2.5 = 0 (1)", "Quadratic formula with discriminant 1.76 (1)", f"x = {x1:.2f} and {x2:.2f} (1)"], f"{x1:.2f}, {x2:.2f}"),
  P("Calculate", "The cross-sectional area of a parabola is two thirds of (width × depth). Find the area and the volume of soil removed for a 40 m length of ditch.", 3, ["⅔ × 6 × 3.6 = 14.4 m² (1)", "14.4 × 40 (1)", "576 m³ (1)"], "14.4 m²; 576 m³"),
  P("Suggest", "Suggest one reason why the real ditch volume may differ from your answer.", 2, ["Ditch sides are not a perfect parabola / erosion and silting (1)", "Depth and width change along its length (1)"], "Irregular", "C")])

# M12 wind
v, w = 330, 30
Q("Algebra", "MEDIUM",
 "A regional airline flies between two island airports 1260 km apart. With the wind blowing along the route, the outward flight takes 3 hours 30 minutes. The return flight, against the same wind, takes 4 hours 12 minutes. Let the aircraft's speed in still air be v km/h and the wind speed be w km/h.",
 [P("Calculate", "Find the ground speed of the outward flight in km/h.", 2, ["3 h 30 min = 3.5 h (1)", "1260 ÷ 3.5 = 360 km/h (1)"], "360 km/h"),
  P("Calculate", "Find the ground speed of the return flight in km/h.", 2, ["4 h 12 min = 4.2 h (1)", "1260 ÷ 4.2 = 300 km/h (1)"], "300 km/h"),
  P("Formulate", "Write two equations connecting v and w.", 2, ["v + w = 360 (1)", "v − w = 300 (1)"], "v + w = 360; v − w = 300"),
  P("Solve", "Solve the equations to find v and w.", 3, ["Adding: 2v = 660 (1)", "v = 330 km/h (1)", "w = 30 km/h (1)"], "v = 330, w = 30"),
  P("Calculate", "The airline adds a third island 840 km from the first, with the same wind blowing along that route. Find the flight time in each direction in hours and minutes.", 3, ["With wind: 840 ÷ 360 = 2 h 20 min (1)", "Against: 840 ÷ 300 = 2.8 h (1)", "= 2 h 48 min (1)"], "2 h 20 min; 2 h 48 min"),
  P("Explain", "Explain why the total time for the round trip is longer than 2 × 1260 ÷ 330 hours.", 3, ["No-wind round trip: 2520 ÷ 330 = 7.64 h (1)", "Actual: 3.5 + 4.2 = 7.7 h (1)", "More time is spent flying against the wind than helped by it (slower leg lasts longer) (1)"], "7.7 > 7.64", "C")])

# M13 whale regression
xs = [1,2,3,4,5,6,7]; ys = [95,210,290,420,505,610,690]
n = 7; mx = sum(xs)/n; my = sum(ys)/n
sxy = sum((a-mx)*(b-my) for a,b in zip(xs,ys)); sxx = sum((a-mx)**2 for a in xs); syy = sum((b-my)**2 for b in ys)
mm = sxy/sxx; cc = my - mm*mx; rr = sxy/math.sqrt(sxx*syy)
Q("Statistics and probability", "MEDIUM",
 "A humpback whale carries a satellite tag during its southward migration. The distance y km travelled from its starting point is logged at the end of each day x.\nDay x | 1 | 2 | 3 | 4 | 5 | 6 | 7\nDistance y (km) | 95 | 210 | 290 | 420 | 505 | 610 | 690",
 [P("Describe", "Describe the correlation between x and y and say what it means for the whale.", 2, ["Strong positive correlation (1)", "The further the days pass, the greater the distance travelled (1)"], "Strong positive"),
  P("Calculate", f"The line of best fit is y = {mm:.1f}x + {cc:.1f}. Write down the mean daily distance travelled, as shown by the gradient, to the nearest km.", 2, ["Gradient is the daily distance (1)", f"{mm:.0f} km per day (1)"], f"{mm:.0f} km/day"),
  P("Interpret", f"State what the intercept {cc:.1f} suggests and comment on whether it is sensible.", 2, [f"It predicts a distance of {cc:.1f} km at day 0 (1)", "Sensible: this is very close to 0, the whale's true starting distance (1)"], "About 0, sensible", "C"),
  P("Calculate", "Use the line to predict the distance travelled by day 10, to the nearest 10 km.", 2, [f"{mm:.2f} × 10 + {cc:.2f} (1)", f"{round(mm*10+cc,-1):.0f} km (1)"], f"{round(mm*10+cc,-1):.0f} km"),
  P("Calculate", "The feeding ground is 3200 km from the starting point. Use the model to estimate the day it arrives, to the nearest whole day.", 3, [f"{mm:.1f}x + {cc:.1f} = 3200 (1)", f"x = {(3200-cc)/mm:.1f} (1)", f"Day {round((3200-cc)/mm)} (1)"], f"Day {round((3200-cc)/mm)}"),
  P("Evaluate", "Evaluate the reliability of the prediction in part (e).", 4, [f"Data cover 7 days; part (e) extrapolates far beyond them (1)", "The whale may rest, feed or change speed (1)", f"Correlation is strong (r ≈ {rr:.3f}) so a short-term estimate is reasonable (1)", "Long-range estimate is only approximate (1)"], "Approximate only", "C")])

# M14 hijri
lm = 29.53; ly = 12 * lm; solar = 365.2422
Q("Number", "MEDIUM",
 "The Islamic (Hijri) calendar is based on the Moon's phases. One lunar month lasts about 29.53 days and a Hijri year has 12 lunar months. A Gregorian year has 365.2422 days on average. In 2025 the month of Ramadan began on 1 March.",
 [P("Calculate", "Calculate the length of a Hijri year in days.", 1, [f"12 × 29.53 = {ly:.2f} days (1)"], f"{ly:.2f} days"),
  P("Calculate", "Find how many days shorter than the Gregorian year it is, to 2 decimal places.", 2, [f"{solar} − {ly:.2f} (1)", f"{solar-ly:.2f} days (1)"], f"{solar-ly:.2f} days"),
  P("Estimate", "Estimate the date on which Ramadan began in 2026 (not a leap year).", 2, ["Starts about 10 or 11 days earlier (1)", "About 18 or 19 February (1)"], "18/19 Feb"),
  P("Calculate", "Find how many Gregorian years it takes for the start of Ramadan to return to the same season, to 1 decimal place.", 3, ["Drift per year is about 10.88 days (1)", f"{solar} ÷ {solar-ly:.2f} (1)", f"{solar/(solar-ly):.1f} years (1)"], f"{solar/(solar-ly):.1f} years"),
  P("Explain", "Explain why Ramadan does not always occur in the same season.", 2, ["Hijri year is about 11 days shorter than the solar year (1)", "So its months drift earlier through the seasons (1)"], "Drift", "C"),
  P("Calculate", "Express the Hijri year as a percentage of the Gregorian year, to 1 decimal place.", 2, [f"{ly:.2f} ÷ {solar} (1)", f"{ly/solar*100:.1f}% (1)"], f"{ly/solar*100:.1f}%"),
  P("Justify", "A farmer says the Hijri calendar is unsuitable for planning planting dates. Justify whether this is reasonable.", 3, ["Planting depends on seasons, which follow the solar year (1)", "Hijri dates shift by about 11 days each year (1)", "So the claim is reasonable: farmers use a solar or seasonal calendar (1)"], "Reasonable", "C")])

# M15 Camino AP
a0 = 15; d = 1.2; total = 790
Sn = lambda n: n/2 * (2*a0 + (n-1)*d)
nn = next(n for n in range(1, 100) if Sn(n) >= total)
Q("Sequences and series", "MEDIUM",
 "A pilgrim walks the 790 km Camino route across northern Spain. On day 1 she walks 15 km. Because she is getting fitter, she walks 1.2 km further each day than the day before, until she arrives.",
 [P("Calculate", "Find the distance she walks on day 10.", 2, ["15 + 9 × 1.2 (1)", "25.8 km (1)"], "25.8 km"),
  P("Write", "Write a formula for the distance walked on day n.", 1, ["uₙ = 15 + 1.2(n − 1) (1)"], "15 + 1.2(n − 1)"),
  P("Calculate", "Find the total distance walked after 14 days.", 3, ["S = 14/2 × (2 × 15 + 13 × 1.2) (1)", "= 7 × 45.6 (1)", f"{Sn(14):.1f} km (1)"], f"{Sn(14):.1f} km"),
  P("Show that", "Show that the total distance after n days is 0.6n² + 14.4n.", 2, ["S = n/2 × (30 + 1.2(n − 1)) (1)", "= 0.6n² + 14.4n (1)"], "0.6n² + 14.4n"),
  P("Calculate", "Find the number of days she needs to complete the 790 km.", 3, ["0.6n² + 14.4n ≥ 790 (1)", f"n = {(-14.4+math.sqrt(14.4**2+4*0.6*790))/1.2:.2f} (1)", f"{nn} days (1)"], f"{nn} days"),
  P("Evaluate", "Evaluate whether this model is realistic for the full walk.", 4, [f"Distance on the final day is {a0+(nn-1)*d:.1f} km (1)", "Walkers cannot keep increasing daily distance without limit (1)", "Rest days, hills and fatigue change daily distance (1)", "Model is reasonable only for part of the route (1)"], "Not fully realistic", "C")])
