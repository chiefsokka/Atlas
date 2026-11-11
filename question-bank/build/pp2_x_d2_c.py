import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write
from pp2_x_d2_a import Q, P, sf
cosd = lambda x: math.cos(math.radians(x)); sind = lambda x: math.sin(math.radians(x))
acosd = lambda x: math.degrees(math.acos(x)); atand = lambda x: math.degrees(math.atan(x))
def hm(hours):
    m = round(hours * 60); return f"{m//60:02d}:{m%60:02d}"

# H1 tide window
h = lambda t: 5.2 + 3.4 * cosd(29 * t)
c35 = (3.5 - 5.2) / 3.4; t35 = acosd(c35) / 29
c45 = (4.5 - 5.2) / 3.4; t45 = acosd(c45) / 29
per = 360 / 29
hw = 2 + 10/60
Q("Functions and graphs", "HARD",
 "A bulk carrier must dock at a Dutch estuary terminal where the water depth h metres at the berth is modelled by h = 5.2 + 3.4 cos(29t)°, with t the hours after a high tide. The carrier needs a depth of at least 3.5 m to move safely. High tide today is at 02:10.",
 [P("Show that", "Show that the carrier can move safely when cos(29t)° ≥ −0.5.", 2, ["5.2 + 3.4 cos(29t) ≥ 3.5 (1)", "cos(29t) ≥ −1.7 ÷ 3.4 = −0.5 (1)"], "cos ≥ −0.5"),
  P("Calculate", "Hence find the first time after high tide when the depth falls to 3.5 m. Give t to 2 decimal places.", 3, ["29t = 120° (1)", f"t = {t35:.2f} hours (1)", f"{hm(hw+t35)} approx (1)"], f"t = {t35:.2f}"),
  P("Calculate", f"The period is {per:.2f} hours. Using symmetry, find the clock times between which the carrier cannot move safely, in the first cycle after 02:10.", 4, [f"Unsafe from t = {t35:.2f} (1)", f"to t = {per:.2f} − {t35:.2f} = {per-t35:.2f} (1)", f"Start {hm(hw+t35)} (1)", f"End {hm(hw+per-t35)} (1)"], f"{hm(hw+t35)} to {hm(hw+per-t35)}"),
  P("Calculate", "Find the length of the unsafe period in hours and minutes.", 2, [f"{per:.2f} − 2 × {t35:.2f} (1)", f"{(per-2*t35):.2f} h ≈ {int((per-2*t35))} h {round(((per-2*t35)%1)*60)} min (1)"], f"{int((per-2*t35))} h {round(((per-2*t35)%1)*60)} min"),
  P("Calculate", "A fully loaded ship needs a depth of at least 4.5 m. Find the length of its continuous safe period centred on high tide, in hours to 2 decimal places.", 3, ["cos(29t) ≥ (4.5 − 5.2) ÷ 3.4 = −0.2059 (1)", f"t ≤ {t45:.2f} h (1)", f"Safe period = 2 × {t45:.2f} = {2*t45:.2f} h (1)"], f"{2*t45:.2f} h"),
  P("Justify", "Loading needs 6 continuous hours at the berth with depth at least 4.5 m. Justify whether the ship can load without interruption around high tide.", 3, [f"Safe period {2*t45:.2f} h (1)", "This is more than 6 hours (1)", f"So yes, if loading starts within {2*t45-6:.2f} h of {hm(2+10/60-t45)} (accept equivalent) (1)"], "Yes", "C")])

# H2 daylength
L = lambda d: 12 + 8 * cosd(0.9863 * (d - 172))
lo = 172 - 60 / 0.9863; hi = 172 + 60 / 0.9863
import datetime
dt = lambda d: (datetime.date(2026,1,1) + datetime.timedelta(days=d-1)).strftime("%-d %B")
d1, d2 = math.ceil(lo), math.floor(hi)
Q("Functions and graphs", "HARD",
 "A tourist office in Tromsø, Norway, models the number of daylight hours on day d of the year (d = 1 on 1 January, non-leap year) by L = 12 + 8 cos(0.9863(d − 172))°. The factor 0.9863 is 360 ÷ 365. Tour operators run 'long light' evening boat trips when daylight is at least 16 hours.",
 [P("State", "State the greatest and least number of daylight hours predicted, and the day number of the greatest.", 3, ["Greatest 20 hours (1)", "Least 4 hours (1)", "Day 172 (1)"], "20 h, 4 h, day 172"),
  P("Calculate", "Find the predicted daylight hours on day 74, to 1 decimal place.", 2, ["12 + 8 cos(0.9863 × (74 − 172)) (1)", f"{L(74):.1f} hours (1)"], f"{L(74):.1f} h"),
  P("Calculate", "Show that the trips can run when cos(0.9863(d − 172)) ≥ 0.5.", 2, ["12 + 8cos(...) ≥ 16 (1)", "8cos(...) ≥ 4, cos(...) ≥ 0.5 (1)"], "cos ≥ 0.5"),
  P("Solve", "Solve this inequality to find the first and last day numbers on which trips can run.", 4, ["0.9863|d − 172| ≤ 60° (1)", f"|d − 172| ≤ {60/0.9863:.2f} (1)", f"First day {d1} (1)", f"Last day {d2} (1)"], f"days {d1} to {d2}"),
  P("Calculate", "Find the number of days on which trips can run and the calendar dates of the first and last day.", 3, [f"{d2} − {d1} + 1 = {d2-d1+1} days (1)", f"Day {d1} is {dt(d1)} (1)", f"Day {d2} is {dt(d2)} (1)"], f"{d2-d1+1} days; {dt(d1)} to {dt(d2)}"),
  P("Evaluate", "At Tromsø the Sun does not set at all for several weeks around midsummer. Evaluate the model's accuracy at this time of year.", 3, ["Model gives a maximum of 20 hours, never 24 (1)", "So it underestimates daylight in midsummer and misses the midnight sun period (1)", "Model is a reasonable approximation at other times but the amplitude is too small / needs adjusting (1)"], "Underestimates at midsummer", "C")])

# H3 obsidian
k = 2.9 / math.sqrt(1800)
x = lambda t: k * math.sqrt(t)
tb = (4.6 / k) ** 2
Q("Functions and graphs", "HARD",
 "Archaeologists in Mesoamerica date obsidian tools by measuring the thickness x micrometres (µm) of the hydration rim that grows on a cut surface. They model x = k√t, where t is the age in years. A reference tool known to be 1800 years old has a rim of 2.9 µm.",
 [P("Calculate", "Find k to 3 significant figures.", 2, ["2.9 = k√1800 (1)", f"k = {sf(k)} (1)"], f"k = {sf(k)}"),
  P("Calculate", "Find the rim thickness predicted for a tool 3000 years old, to 2 decimal places.", 2, [f"{k:.4f} × √3000 (1)", f"{x(3000):.2f} µm (1)"], f"{x(3000):.2f} µm"),
  P("Calculate", "A tool has a rim of 4.6 µm. Find its age to the nearest 10 years.", 3, ["√t = 4.6 ÷ k (1)", f"t = (4.6 ÷ {k:.4f})² = {tb:.0f} (1)", f"{round(tb,-1):.0f} years (1)"], f"{round(tb,-1):.0f} years"),
  P("Show that", "Show that the graph of x² against t is a straight line through the origin and state its gradient.", 3, ["x² = k²t (1)", "Linear in t with no constant term, so passes through the origin (1)", f"Gradient k² = {k*k:.5f} (1)"], f"gradient {k*k:.5f}", "C"),
  P("Calculate", "Show that when the age of a tool doubles, the rim increases by about 41%.", 3, ["x₂ = k√(2t) = √2 × x₁ (1)", "√2 = 1.414 (1)", "41.4% increase (1)"], "41.4%"),
  P("Calculate", "The rim for the 4.6 µm tool is measured with an error of ±0.2 µm. Find the range of possible ages, to the nearest 10 years.", 3, [f"Lower: (4.4 ÷ {k:.4f})² = {(4.4/k)**2:.0f} (1)", f"Upper: (4.8 ÷ {k:.4f})² = {(4.8/k)**2:.0f} (1)", f"{round((4.4/k)**2,-1):.0f} to {round((4.8/k)**2,-1):.0f} years (1)"], f"{round((4.4/k)**2,-1):.0f} to {round((4.8/k)**2,-1):.0f}"),
  P("Evaluate", "Evaluate the assumption that the same value of k applies to tools found at different sites.", 2, ["Rim growth depends on temperature and humidity of burial site (1)", "k should be calibrated for each site, so ages may be unreliable otherwise (1)"], "Site-specific", "C")])

# H4 great circle
lat1, lon1, lat2, lon2 = 38.7, -9.1, 40.7, -74.0
dl = abs(lon1 - lon2)
ct = sind(lat1) * sind(lat2) + cosd(lat1) * cosd(lat2) * cosd(dl)
th = acosd(ct); gc = 6371 * math.radians(th)
mid = (lat1 + lat2) / 2
flat = 111.2 * math.hypot(lat2 - lat1, dl * cosd(mid))
Q("Geometry and trigonometry", "HARD",
 "An airline plans a great-circle route from Lisbon (38.7° N, 9.1° W) to New York (40.7° N, 74.0° W). The angle θ at Earth's centre between two points satisfies cos θ = sin φ₁ sin φ₂ + cos φ₁ cos φ₂ cos Δλ, where φ is latitude and Δλ is the difference in longitude. Earth's radius is 6371 km. Positions are approximate.",
 [P("Calculate", "Find Δλ.", 1, ["74.0 − 9.1 = 64.9° (1)"], "64.9°"),
  P("Calculate", "Find cos θ and hence θ, to 1 decimal place.", 3, ["sin 38.7° sin 40.7° + cos 38.7° cos 40.7° cos 64.9° (1)", f"cos θ = {ct:.4f} (1)", f"θ = {th:.1f}° (1)"], f"θ = {th:.1f}°"),
  P("Calculate", "Calculate the great-circle distance in km, to 3 significant figures.", 2, [f"arc = {th:.2f}/360 × 2π × 6371 (1)", f"{sf(gc)} km (1)"], f"{sf(gc)} km"),
  P("Calculate", "An aircraft cruises at 880 km/h. Find the flight time in hours and minutes.", 2, [f"{gc:.0f} ÷ 880 = {gc/880:.2f} h (1)", f"{int(gc/880)} h {round((gc/880%1)*60)} min (1)"], f"{int(gc/880)} h {round((gc/880%1)*60)} min"),
  P("Estimate", "A map approximation treats 1° of latitude as 111.2 km and 1° of longitude as 111.2 × cos(mean latitude) km. Use Pythagoras to estimate the distance.", 3, [f"North-south: {(lat2-lat1)*111.2:.1f} km (1)", f"East-west: {dl*111.2*cosd(mid):.0f} km (1)", f"{flat:.0f} km (1)"], f"{flat:.0f} km"),
  P("Evaluate", "Find the percentage by which the map approximation differs from the great-circle distance and comment on its use for flight planning.", 3, [f"({gc:.0f} − {flat:.0f}) ÷ {gc:.0f} (1)", f"{abs(gc-flat)/gc*100:.1f}% (1)", "Error is small for a short comparison but grows over long distances and high latitudes, so use the great-circle formula for planning (1)"], f"{abs(gc-flat)/gc*100:.1f}%", "C"),
  P("Suggest", "Suggest two reasons why the aircraft's actual flight path differs from the great-circle route.", 2, ["Jet stream winds: routes are adjusted to use tailwinds (1)", "Restricted airspace, weather or safety diversions (1)"], "Winds; airspace", "C")])

# H5 Roman roads
A = (2, 5); B = (10, 9); Cc = (8, 1)
m1 = (9 - 5) / (10 - 2); c1 = 5 - m1 * 2
m2 = -1 / m1; c2 = Cc[1] - m2 * Cc[0]
xi = (c2 - c1) / (m1 - m2); yi = m1 * xi + c1
dC = math.hypot(Cc[0] - xi, Cc[1] - yi)
AB = math.hypot(8, 4)
Q("Algebra", "HARD",
 "On an archaeological survey grid of Roman Britain (1 unit = 1 km) a straight road R₁ passes through the milestones A(2, 5) and B(10, 9). A second straight road R₂ is perpendicular to R₁ and passes through a fort at C(8, 1). Roman mile posts are placed every 1.48 km.",
 [P("Calculate", "Find the gradient of R₁ and write its equation in the form y = mx + c.", 3, ["Gradient (9 − 5) ÷ (10 − 2) = 0.5 (1)", "5 = 0.5 × 2 + c (1)", "y = 0.5x + 4 (1)"], "y = 0.5x + 4"),
  P("Calculate", "Find the equation of R₂.", 3, ["Perpendicular gradient −2 (1)", "1 = −2 × 8 + c (1)", "y = −2x + 17 (1)"], "y = −2x + 17"),
  P("Calculate", "Find the coordinates of the junction J where the two roads meet.", 3, ["0.5x + 4 = −2x + 17 (1)", "x = 5.2 (1)", "y = 6.6, J(5.2, 6.6) (1)"], "(5.2, 6.6)"),
  P("Calculate", "Find the distance from the fort to the junction, to 2 decimal places.", 2, ["√((8 − 5.2)² + (1 − 6.6)²) (1)", f"{dC:.2f} km (1)"], f"{dC:.2f} km"),
  P("Calculate", "Find the length of the road from A to B and the number of complete Roman mile posts between them.", 3, ["√(8² + 4²) = 8.94 km (1)", "8.94 ÷ 1.48 = 6.04 (1)", "6 complete mile posts (1)"], "8.94 km; 6"),
  P("Justify", "A surveyor suggests the midpoint of AB is on R₂. Justify whether she is correct.", 3, ["Midpoint (6, 7) (1)", "R₂ at x = 6 gives y = 5 (1)", "7 ≠ 5 so the midpoint is not on R₂ (1)"], "Not on R₂", "C")])

# H6 plot
Qa = lambda x: x * (240 - 2 * x)
Q("Algebra", "HARD",
 "A city planner designs a rectangular market square beside a canal in Utrecht. Railings are placed on the three sides not next to the canal, and 240 m of railing is available. Let x metres be the length of each of the two sides perpendicular to the canal. No railing is needed along the canal.",
 [P("Write", "Write the length of the side parallel to the canal in terms of x.", 1, ["240 − 2x (1)"], "240 − 2x"),
  P("Show that", "Show that the area A of the square is A = 240x − 2x².", 2, ["A = x(240 − 2x) (1)", "= 240x − 2x² (1)"], "A = 240x − 2x²"),
  P("Calculate", "Write A in the form A = −2(x − p)² + q.", 3, ["−2(x² − 120x) (1)", "−2(x − 60)² + 7200 (2)"], "−2(x − 60)² + 7200"),
  P("State", "State the maximum area and the dimensions of the square when this occurs.", 3, ["Maximum 7200 m² (1)", "x = 60 m (1)", "Parallel side 120 m (1)"], "7200 m²; 60 × 120"),
  P("Calculate", "Planning rules limit the square to a width x of at most 45 m. Find the greatest area now possible.", 3, ["Vertex x = 60 is not allowed, so use x = 45 (1)", "Parallel side 150 m (1)", f"Area {Qa(45)} m² (1)"], f"{Qa(45)} m²"),
  P("Calculate", "Railings cost 85 euros per metre. Find the cost of the railing used and the cost per square metre of the area in part (e), to the nearest cent.", 3, ["240 × 85 = 20 400 euros (1)", f"20 400 ÷ {Qa(45)} (1)", f"{20400/Qa(45):.2f} euros per m² (1)"], f"20 400 euros; {20400/Qa(45):.2f} per m²"),
  P("Justify", "A councillor argues that the width limit costs the city only a small fraction of the possible area. Justify whether this is correct.", 2, [f"Loss {7200-Qa(45)} m² of 7200 (1)", f"That is {(7200-Qa(45))/7200*100:.1f}%, so the claim is correct (1)"], "Correct", "C")])

# H7 ground track
nrot = 360 * 96 / 1440
u = lambda n: 40 - 24 * (n - 1)
Q("Sequences and series", "HARD",
 "A remote-sensing satellite completes one orbit every 96 minutes. On each orbit it crosses the equator heading north. Earth turns eastward 360° every 1440 minutes, so each successive crossing is further west. On orbit 1 the satellite crosses the equator at longitude 40° E. A longitude west of 0° counts as negative, and 360° is a full turn.",
 [P("Show that", "Show that the crossing point moves 24° west on each orbit.", 2, ["360 × 96 ÷ 1440 (1)", "= 24° (1)"], "24°"),
  P("Write", "Write an expression for the longitude of the crossing on orbit n, as an arithmetic sequence.", 2, ["u₁ = 40, d = −24 (1)", "uₙ = 40 − 24(n − 1) (1)"], "40 − 24(n − 1)"),
  P("Calculate", "Find the longitude of the crossing on orbit 8, using E or W.", 2, [f"40 − 24 × 7 = {u(8)}° (1)", "128° W (1)"], "128° W"),
  P("Show that", "Show that the crossing on orbit 16 is at the same longitude as on orbit 1.", 3, [f"u₁₆ = 40 − 24 × 15 = {u(16)}° (1)", "−320° + 360° (1)", "= 40° E (1)"], "40° E"),
  P("Calculate", "Find the number of days after which the pattern of crossings repeats exactly.", 2, ["15 orbits × 96 minutes = 1440 minutes (1)", "1 day (1)"], "1 day"),
  P("Calculate", "The satellite's camera covers a swath 1600 km wide at the equator. One degree of longitude on the equator is 111.3 km. Find the width of the swath in degrees and the percentage of the equator imaged during the repeat cycle, to 1 decimal place.", 4, ["1600 ÷ 111.3 = 14.4° (1)", "Crossings are 24° apart (1)", "Fraction 14.4 ÷ 24 (1)", f"{1600/111.3/24*100:.1f}% (1)"], f"{1600/111.3:.1f}°, {1600/111.3/24*100:.1f}%", "C"),
  P("Justify", "The agency wants to image the whole equator in the 15-orbit cycle. Justify the minimum swath width, in km to the nearest 10 km, that is needed.", 2, ["Swath must at least equal the 24° gap (1)", f"24 × 111.3 = {24*111.3:.0f} ≈ {round(24*111.3,-1):.0f} km (1)"], f"{round(24*111.3,-1):.0f} km", "C")])

# H8 butterflies
a8, r8 = 800, 0.85
Sn = lambda n, r=r8: a8 * (1 - r ** n) / (1 - r)
ninf = a8 / (1 - r8)
n4200 = next(n for n in range(1, 60) if Sn(n) >= 4200)
Q("Sequences and series", "HARD",
 "Monarch butterflies migrate south in relay: each generation flies a leg and then stops to breed. In a model, the first leg is 800 km and every later leg is 0.85 times as long as the leg before. The overwintering site is 4200 km from the start.",
 [P("Calculate", "Find the length of the 3rd leg.", 2, ["800 × 0.85² (1)", f"{800*0.85**2:.0f} km (1)"], f"{800*0.85**2:.0f} km"),
  P("Calculate", "Find the total distance covered after 8 legs, to the nearest km.", 3, ["S₈ = 800(1 − 0.85⁸) ÷ (1 − 0.85) (1)", f"0.85⁸ = {0.85**8:.4f} (1)", f"{Sn(8):.0f} km (1)"], f"{Sn(8):.0f} km"),
  P("Calculate", "Find the greatest total distance the model allows, however many legs are flown.", 2, ["S∞ = 800 ÷ (1 − 0.85) (1)", f"{ninf:.0f} km (1)"], f"{ninf:.0f} km"),
  P("Calculate", "Find the number of legs needed to reach the overwintering site.", 4, ["800(1 − 0.85ⁿ) ÷ 0.15 ≥ 4200 (1)", "0.85ⁿ ≤ 0.2125 (1)", f"n ≥ ln 0.2125 ÷ ln 0.85 = {math.log(0.2125)/math.log(0.85):.2f} (1)", f"{n4200} legs (1)"], f"{n4200} legs"),
  P("Calculate", "Find the percentage of the maximum possible distance reached after 5 legs, to 1 decimal place.", 2, [f"S₅ = {Sn(5):.0f} km (1)", f"{Sn(5)/ninf*100:.1f}% (1)"], f"{Sn(5)/ninf*100:.1f}%"),
  P("Justify", "A drought reduces the ratio between legs to 0.80. Justify whether the butterflies can still reach the site.", 3, ["S∞ = 800 ÷ 0.2 = 4000 km (1)", "4000 < 4200 (1)", "They can never reach the site under this model (1)"], "No", "C"),
  P("Evaluate", "Evaluate one weakness of modelling the legs as a geometric sequence.", 2, ["Real legs depend on weather, wind and food (1)", "A perfectly constant ratio is unlikely (1)"], "Weather varies", "C")])

# H9 island probability
pA, pB, fA, fB = 0.6, 0.4, 0.8, 0.55
pF = pA * fA + pB * fB; pAF = pA * fA / pF
Q("Statistics and probability", "HARD",
 "Tracked seabirds leaving a colony first rest on island A with probability 0.6 or island B with probability 0.4. From island A a bird reaches the feeding ground F with probability 0.8, and from island B it reaches F with probability 0.55. Otherwise it returns to the colony. Birds act independently.",
 [P("Complete", "Write the probability that a bird goes via A and does not reach F, and the probability that it goes via B and does not reach F.", 2, ["0.6 × 0.2 = 0.12 (1)", "0.4 × 0.45 = 0.18 (1)"], "0.12; 0.18"),
  P("Calculate", "Find the probability that a bird reaches F.", 3, ["0.6 × 0.8 = 0.48 (1)", "0.4 × 0.55 = 0.22 (1)", "0.70 (1)"], "0.70"),
  P("Calculate", "A bird is seen at F. Find the probability that it went via island A, to 3 significant figures.", 3, ["P(A ∩ F) ÷ P(F) (1)", "0.48 ÷ 0.70 (1)", f"{pAF:.3f} (1)"], f"{pAF:.3f}"),
  P("Calculate", "Two birds set out. Find the probability that both reach F.", 2, ["0.7 × 0.7 (1)", "0.49 (1)"], "0.49"),
  P("Calculate", "Three birds set out. Find the probability that at least one reaches F, to 3 significant figures.", 3, ["1 − P(none reach) (1)", "1 − 0.3³ (1)", f"{1-0.3**3:.3f} (1)"], f"{1-0.3**3:.3f}"),
  P("Justify", "A conservation team can protect only one island. Justify which island it should protect to help the most birds reach F.", 3, ["Birds reaching F via A: 0.48 (1)", "Birds reaching F via B: 0.22 (1)", "Protect A since more than twice as many successful birds pass through it (1)"], "Island A", "C")])

# H10 vessel
r_, hh = 18, 40
Vc = math.pi * r_**2 * hh; Vh = 2/3 * math.pi * r_**3; Vt = Vc + Vh
SA = 2*math.pi*r_*hh + 2*math.pi*r_**2 + math.pi*r_**2
Q("Geometry and trigonometry", "HARD",
 "Archaeologists in the Aegean reconstruct a storage jar from fragments. The interior is modelled as a cylinder of radius 18 cm and height 40 cm, topped by a hemisphere of the same radius. A museum plans a replica at scale 1 : 4. The jar once held olive oil.",
 [P("Calculate", "Calculate the volume of the cylindrical part, to the nearest cm³.", 2, ["π × 18² × 40 (1)", f"{Vc:.0f} cm³ (1)"], f"{Vc:.0f} cm³"),
  P("Calculate", "Calculate the volume of the hemisphere, to the nearest cm³.", 2, ["⅔ × π × 18³ (1)", f"{Vh:.0f} cm³ (1)"], f"{Vh:.0f} cm³"),
  P("Calculate", "Find the capacity of the jar in litres, to 1 decimal place.", 2, [f"{Vc:.0f} + {Vh:.0f} = {Vt:.0f} cm³ (1)", f"{Vt/1000:.1f} litres (1)"], f"{Vt/1000:.1f} L"),
  P("Calculate", "A trader needs to carry 1000 litres of oil. Find the smallest number of full jars needed.", 2, [f"1000 ÷ {Vt/1000:.1f} = {1000/(Vt/1000):.2f} (1)", f"{math.ceil(1000/(Vt/1000))} jars (1)"], f"{math.ceil(1000/(Vt/1000))}"),
  P("Calculate", "Find the capacity of the 1 : 4 replica in litres, to 2 decimal places.", 3, ["Volume scale factor (1/4)³ = 1/64 (1)", f"{Vt/1000:.1f} ÷ 64 (1)", f"{Vt/1000/64:.2f} litres (1)"], f"{Vt/1000/64:.2f} L"),
  P("Calculate", "The outside of the full-size jar (curved cylinder wall, hemisphere and flat base) is painted. Find the painted area in m² to 2 decimal places.", 3, ["Cylinder wall 2π × 18 × 40, hemisphere 2π × 18², base π × 18² (1)", f"Total {SA:.0f} cm² (1)", f"{SA/10000:.2f} m² (1)"], f"{SA/10000:.2f} m²"),
  P("Evaluate", "Evaluate why the real jar's capacity may be smaller than your answer to part (c).", 2, ["Wall thickness reduces the interior and the shape is not an exact cylinder-hemisphere (1)", "Jar may be filled below the rim / reconstructed from fragments with error (1)"], "Walls, shape", "C")])

# H11 vectors
cur = (4, -2); hrs = 3; speed = 20
want = (0, 60)
net = (0, 54 + 0)
ship_for_target = (want[0] - cur[0]*hrs, want[1] - cur[1]*hrs)
sp = math.hypot(*ship_for_target) / hrs
bear = (360 - atand(abs(ship_for_target[0]) / ship_for_target[1])) % 360
act = (0 + cur[0]*hrs, 60 + cur[1]*hrs)
Q("Geometry and trigonometry", "HARD",
 "A ferry sails from a harbour H to an island 60 km due north. Using east and north as the axes, a steady current moves the water with velocity (4, −2) km/h. The ferry can travel through the water at 20 km/h. The crossing takes 3 hours. Positions are written as column vectors in km, with the harbour as the origin.",
 [P("Calculate", "Find the displacement caused by the current in 3 hours.", 1, [f"3 × (4, −2) = (12, −6) (1)"], "(12, −6)"),
  P("Calculate", "The captain steers directly towards the island at 20 km/h (due north) and ignores the current. Find the ferry's position after 3 hours.", 2, ["Steering vector (0, 60) (1)", "(0, 60) + (12, −6) = (12, 54) (1)"], "(12, 54)"),
  P("Calculate", "Find how far the ferry is from the island after 3 hours, to 1 decimal place.", 2, ["Island (0, 60), ferry (12, 54) (1)", f"√(12² + 6²) = {math.hypot(12,6):.1f} km (1)"], f"{math.hypot(12,6):.1f} km"),
  P("Calculate", "Find the vector through the water the ferry must travel in 3 hours to arrive exactly at the island.", 3, ["Needed (0, 60) = steering + (12, −6) (1)", "Steering = (−12, 66) (1)", "Per hour (−4, 22) (1)"], "(−12, 66)"),
  P("Calculate", "Find the speed through the water needed, to 1 decimal place.", 2, ["√((−4)² + 22²) (1)", f"{sp:.1f} km/h (1)"], f"{sp:.1f} km/h"),
  P("Calculate", "Find the bearing the ferry must steer, to the nearest degree.", 3, ["Angle west of north tan⁻¹(4 ÷ 22) (1)", f"{atand(4/22):.1f}° (1)", f"Bearing {round(bear):03d}° (1)"], f"{round(bear):03d}°"),
  P("Justify", "Justify whether the ferry can reach the island in 3 hours.", 2, [f"Needs {sp:.1f} km/h, which is more than 20 km/h (1)", "So it cannot reach in 3 hours; it needs a longer time (1)"], "No", "C")])
assert sp > 20

# H12 star
sec = 236
tstar = lambda n: 21*3600 - sec*(n-1)
nfirst = next(n for n in range(1, 400) if sec*(n-1) >= 10800)
def clock(s): return f"{int(s//3600):02d}:{int(s%3600//60):02d}:{int(s%60):02d}"
Q("Sequences and series", "HARD",
 "Traditional navigators in Polynesia use rising stars as a night clock. A bright star rises at 21:00 on night 1. Because a sidereal day is 3 minutes 56 seconds shorter than a solar day of 24 hours, the star rises 3 minutes 56 seconds earlier on each following night.",
 [P("Show that", "Show that 3 minutes 56 seconds is 236 seconds.", 1, ["3 × 60 + 56 = 236 (1)"], "236 s"),
  P("Write", "Write an expression, in seconds after midnight, for the rising time on night n.", 2, ["u₁ = 75 600 (21:00 in seconds), d = −236 (1)", "uₙ = 75 600 − 236(n − 1) (1)"], "75 600 − 236(n − 1)"),
  P("Calculate", "Find the rising time on night 11, to the nearest second.", 2, [f"75 600 − 236 × 10 = {tstar(11)} (1)", f"{clock(tstar(11))} (1)"], clock(tstar(11))),
  P("Calculate", "Find the first night on which the star rises at or before 18:00.", 3, ["236(n − 1) ≥ 10 800 (1)", f"n − 1 ≥ {10800/236:.2f} (1)", f"Night {nfirst} (1)"], f"night {nfirst}"),
  P("Calculate", "Find the number of nights needed for the rising time to move a full 24 hours earlier, to 1 decimal place.", 2, ["86 400 ÷ 236 (1)", f"{86400/236:.1f} nights (1)"], f"{86400/236:.1f}"),
  P("Explain", "Explain how your answer to part (e) links to the length of the year.", 3, ["Almost 366 nights, close to a year (1)", "After about a year the star rises at the same clock time again (1)", "Earth makes one more rotation relative to the stars than solar days in a year (1)"], "One extra rotation", "C"),
  P("Justify", "A navigator uses the star's rising to estimate the time. Justify why the navigator must know the date.", 2, ["Rising time shifts nearly 4 minutes a night, about 2 hours in a month (1)", "Without the date the clock time cannot be found (1)"], "Date needed", "C")])
assert 365 < 86400/236 < 367

# H13 ice core
a13, r13 = 0.25, 0.998
Sd = lambda n: a13 * (1 - r13**n) / (1 - r13)
Sinf = a13 / (1 - r13)
n80 = math.log(1 - 80 / Sinf) / math.log(r13)
Q("Sequences and series", "HARD",
 "Glaciologists drilling an ice core in Antarctica count annual layers. In a model the top layer (year 1) is 0.25 m thick and each older layer is 0.998 times as thick as the layer above it, because ice thins as it is compressed. Depth is measured from the surface.",
 [P("Calculate", "Find the thickness of the layer for year 100, to 3 significant figures.", 2, ["0.25 × 0.998⁹⁹ (1)", f"{sf(a13*0.998**99)} m (1)"], f"{sf(a13*0.998**99)} m"),
  P("Calculate", "Find the depth of the bottom of year 300, to 1 decimal place.", 3, ["S₃₀₀ = 0.25(1 − 0.998³⁰⁰) ÷ (1 − 0.998) (1)", f"0.998³⁰⁰ = {0.998**300:.4f} (1)", f"{Sd(300):.1f} m (1)"], f"{Sd(300):.1f} m"),
  P("Calculate", "Find the greatest depth that can be reached by counting layers in this model.", 2, ["S∞ = 0.25 ÷ 0.002 (1)", "125 m (1)"], "125 m"),
  P("Calculate", "Find the number of years represented by the top 80 m of ice.", 4, ["125(1 − 0.998ⁿ) = 80 (1)", "0.998ⁿ = 0.36 (1)", f"n = ln 0.36 ÷ ln 0.998 = {n80:.1f} (1)", f"{math.ceil(n80)} years (1)"], f"{math.ceil(n80)} years"),
  P("Justify", "A team claims to have dated ice at a depth of 130 m by counting annual layers. Justify whether this is consistent with the model.", 2, ["Maximum depth is 125 m (1)", "130 m exceeds it, so not consistent (the model would need a different thinning ratio) (1)"], "Not consistent", "C"),
  P("Evaluate", "Evaluate one weakness of the model for very deep ice.", 2, ["Real thinning depends on flow and pressure, not a constant ratio (1)", "Layers near bedrock are folded and cannot be counted (1)"], "Flow and folding", "C")])

# H14 airline LP
prof = lambda x, y: 3100*x + 5200*y
Q("Algebra", "HARD",
 "A regional airline schedules x short-haul flights and y long-haul flights each week. A short-haul flight uses 3 crew units and a long-haul flight uses 7 crew units. In total there are at most 88 crew units available, at most 20 aircraft slots, and the airline must run at least 4 long-haul flights to keep a route licence. Each short-haul flight earns a profit of 3100 dollars and each long-haul flight earns 5200 dollars.",
 [P("Formulate", "Write three inequalities (besides x ≥ 0) for the crew units, aircraft slots and licence requirement.", 3, ["3x + 7y ≤ 88 (1)", "x + y ≤ 20 (1)", "y ≥ 4 (1)"], "3x + 7y ≤ 88; x + y ≤ 20; y ≥ 4"),
  P("Show that", "Show that the lines 3x + 7y = 88 and x + y = 20 intersect at (13, 7).", 3, ["Substitute x = 20 − y: 60 − 3y + 7y = 88 (1)", "y = 7 (1)", "x = 13 (1)"], "(13, 7)"),
  P("Calculate", "The feasible region has corners at (0, 4), (16, 4), (13, 7) and (0, 12.57). Show that (16, 4) satisfies all constraints and find the profit at (0, 4), (16, 4) and (13, 7).", 4, ["(16, 4): 48 + 28 = 76 ≤ 88 and 20 ≤ 20 (1)", f"(0, 4): {prof(0,4)} (1)", f"(16, 4): {prof(16,4)} (1)", f"(13, 7): {prof(13,7)} (1)"], f"{prof(0,4)}, {prof(16,4)}, {prof(13,7)}"),
  P("Calculate", "At (0, 12.57) only whole flights are possible. Find the profit for 12 long-haul flights and no short-haul flights, and state the best of all the schedules.", 3, ["y = 12: 3(0) + 84 = 84 ≤ 88 (1)", f"Profit {prof(0,12)} (1)", f"Best is (13, 7) with {prof(13,7)} dollars (1)"], f"best (13, 7): {prof(13,7)}"),
  P("Interpret", "State what x = 13 and y = 7 mean for the airline.", 1, ["13 short-haul and 7 long-haul flights per week (1)"], "13 and 7"),
  P("Justify", "Crew units fall to 80 while all else stays the same. Justify whether (13, 7) is still possible.", 2, ["3 × 13 + 7 × 7 = 88 (1)", "88 > 80, so it is not possible (1)"], "Not possible", "C")])
assert prof(13,7) > prof(16,4) > prof(0,12) and 3*0+7*12 <= 88

# H15 scale model
k15 = math.sqrt(135000000 / 540)
Q("Geometry and trigonometry", "HARD",
 "A city council builds a model of a covered market hall for a planning exhibition. The real roof covers 13 500 m² and the roof of the model has area 540 cm². The model hall holds 480 cm³ of water. The model's tallest point is 1.2 cm above its base.",
 [P("Calculate", "Show that the area scale factor is 250 000 and hence that the length scale is 1 : 500.", 3, ["13 500 m² = 1.35 × 10⁸ cm² (1)", "1.35 × 10⁸ ÷ 540 = 250 000 (1)", "√250 000 = 500, so 1 : 500 (1)"], "1 : 500"),
  P("Calculate", "Find the real height of the tallest point in metres.", 2, ["1.2 × 500 = 600 cm (1)", "6 m (1)"], "6 m"),
  P("Calculate", "Find the real internal volume in m³.", 3, ["Volume scale factor 500³ = 1.25 × 10⁸ (1)", "480 × 1.25 × 10⁸ = 6 × 10¹⁰ cm³ (1)", "60 000 m³ (1)"], "60 000 m³"),
  P("Show that", "Show that the mean internal height of the hall is about 4.4 m.", 2, ["Mean height = volume ÷ floor area = 60 000 ÷ 13 500 (1)", "4.44 m (1)"], "4.44 m"),
  P("Calculate", "The model has windows of total area 90 cm². Find the real window area in m².", 2, ["90 × 250 000 = 2.25 × 10⁷ cm² (1)", "2250 m² (1)"], "2250 m²"),
  P("Justify", "For a public display, a 1 : 200 model is proposed on a square board of side 60 cm. Justify whether the roof area fits on the board.", 3, ["Area scale factor 200² = 40 000 (1)", "1.35 × 10⁸ ÷ 40 000 = 3375 cm² (1)", "Board area 3600 cm² > 3375 cm², so it can fit if the roof shape allows (1)"], "Area fits (3375 < 3600)", "C")])

