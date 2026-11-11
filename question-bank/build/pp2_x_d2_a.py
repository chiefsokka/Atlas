import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write
S = "Extended Mathematics"; T = "D-REALLIFE"; GC = "orientation in space and time"
def Q(topic, diff, ctx, parts):
    PP(S, T, topic, diff, ctx, parts, calc=True, global_context=GC)
def P(cmd, text, marks, ms, ans, crit="D"):
    return part(cmd, text, marks, ms, crit, ans)
def f(x, n=2):
    return f"{x:,.{n}f}" if abs(x) >= 10000 else f"{x:.{n}f}"
def sf(x, n=3):
    from math import log10, floor
    if x == 0: return "0"
    d = n - 1 - floor(log10(abs(x)))
    v = round(x, d)
    return f"{v:.{max(d,0)}f}"

# 1 Arctic tern
d1, t1, d2, t2 = 21400, 96, 23100, 88
a1 = d1 / t1; a2 = d2 / t2; h1 = a1 / 24; ov = (d1 + d2) / (t1 + t2); mean2 = (a1 + a2) / 2
Q("Number", "EASY",
 f"A research team fits an Arctic tern with a light geolocator. On its southward journey the bird flies {d1:,} km in {t1} days. On its northward journey it flies {d2:,} km in {t2} days. Earth's circumference is 40 075 km.",
 [P("Calculate", "Calculate the mean distance flown per day on the southward journey, to 3 significant figures.", 2, ["21 400 ÷ 96 (1)", f"{sf(a1)} km per day (1)"], f"{sf(a1)} km/day"),
  P("Calculate", f"Convert your answer to part (a) into kilometres per hour, to 3 significant figures.", 3, ["Uses 24 hours in a day (1)", f"{a1:.2f} ÷ 24 (1)", f"{sf(h1)} km/h (1)"], f"{sf(h1)} km/h"),
  P("Calculate", "Calculate the mean distance per day on the northward journey.", 2, ["23 100 ÷ 88 (1)", f"{sf(a2,4)} km per day (1)"], f"{sf(a2,4)} km/day"),
  P("Calculate", "Calculate the total distance flown and the total number of days.", 2, [f"{d1+d2:,} km (1)", f"{t1+t2} days (1)"], f"{d1+d2:,} km in {t1+t2} days"),
  P("Write", "Write the total distance in standard form.", 1, ["4.45 × 10⁴ km (1)"], "4.45 × 10⁴ km"),
  P("Calculate", "Find how many times the total distance would go around the Earth, to 2 decimal places.", 2, ["44 500 ÷ 40 075 (1)", f"{(d1+d2)/40075:.2f} (1)"], f"{(d1+d2)/40075:.2f}"),
  P("Justify", f"Tomasz says, \"The mean daily distance for the whole year is the mean of the two daily distances in (a) and (c).\" Justify whether he is correct by finding the overall mean distance per day.", 3,
    [f"Overall mean = {d1+d2:,} ÷ {t1+t2} = {sf(ov,4)} km/day (1)", f"Mean of the two values = {sf(mean2,4)} km/day (1)", "The values differ (the journeys take different numbers of days), so Tomasz is not correct (1)"], "Not correct", "C")])

# 2 map scale
sc = 25000; trail = 14.8; line = 9.6
rt = trail * sc / 100000; rl = line * sc / 100000
Q("Number", "EASY",
 "A walking map of the Cappadocia valleys in Türkiye has a scale of 1 : 25 000. A walker measures a winding trail between two villages as 14.8 cm on the map. The straight-line distance between the same villages is 9.6 cm on the map. A lake appears on the map with an area of 6 cm².",
 [P("Calculate", "Calculate the real length of the trail in kilometres.", 2, ["14.8 × 25 000 = 370 000 cm (1)", f"{rt} km (1)"], f"{rt} km"),
  P("Calculate", "Calculate the real straight-line distance between the villages in kilometres.", 2, ["9.6 × 25 000 = 240 000 cm (1)", f"{rl} km (1)"], f"{rl} km"),
  P("Calculate", "Find the percentage by which the trail is longer than the straight-line distance, to 1 decimal place.", 2, [f"({rt} − {rl}) ÷ {rl} (1)", f"{(rt-rl)/rl*100:.1f}% (1)"], f"{(rt-rl)/rl*100:.1f}%"),
  P("Calculate", "The walker travels at 4 km/h along the trail. Find the walking time in minutes.", 2, [f"{rt} ÷ 4 = {rt/4} hours (1)", f"{rt/4*60:.1f} minutes (1)"], f"{rt/4*60:.1f} min"),
  P("Calculate", "Find the real area of the lake in square kilometres.", 3, ["Area scale factor = 25 000² (1)", "6 × 6.25 × 10⁸ = 3.75 × 10⁹ cm² = 375 000 m² (1)", "0.375 km² (1)"], "0.375 km²"),
  P("Justify", "A second map of the same valley has scale 1 : 100 000. Justify which map is more suitable for a walker who needs to follow small footpaths.", 3,
    ["Chooses 1 : 25 000 (1)", "Larger scale shows more detail / 1 cm is only 250 m (1)", "1 : 100 000 would squeeze footpaths into very small lengths (1)"], "1 : 25 000", "C"),
  P("Suggest", "Suggest why the real trail may be even longer than the distance measured on the map.", 2, ["The map shows horizontal distance (1)", "Slopes and tight bends make the real path longer than the measured line (1)"], "Slopes and bends", "C")])

# 3 time zones
from datetime import datetime, timedelta
dep = datetime(2026,1,14,2,35); dur = timedelta(hours=13, minutes=50)
arr_d = dep + dur; arr_s = arr_d + timedelta(hours=7)
dep2 = datetime(2026,1,16,21,10); dur2 = timedelta(hours=14, minutes=20)
arr2 = dep2 + dur2 - timedelta(hours=7)
v1 = 12050 / (13 + 50/60); v2 = 12050 / (14 + 20/60)
Q("Number", "EASY",
 "Dubai uses UTC+4 and Sydney uses UTC+11 in January. Flight EK-X leaves Dubai at 02:35 local time on 14 January and takes 13 hours 50 minutes to reach Sydney. The return flight leaves Sydney at 21:10 local time on 16 January and takes 14 hours 20 minutes. The flight path is 12 050 km long.",
 [P("Calculate", "Find the time difference between the two cities and state which city is ahead.", 2, ["7 hours (1)", "Sydney is ahead (1)"], "7 h, Sydney ahead"),
  P("Calculate", "Find the local time in Sydney when the first flight lands, including the day.", 3, ["02:35 + 13:50 = 16:25 Dubai time (1)", "Add 7 hours (1)", "23:25 on 14 January (1)"], "23:25, 14 Jan"),
  P("Calculate", "Calculate the mean speed of the first flight in kilometres per hour, to the nearest whole number.", 2, ["13 h 50 min = 13.83 h (1)", f"{round(v1)} km/h (1)"], f"{round(v1)} km/h"),
  P("Calculate", "Find the local time and date in Dubai when the return flight lands.", 3, ["21:10 + 14:20 = 11:30 next day in Sydney time (1)", "Subtract 7 hours (1)", "04:30 on 17 January (1)"], "04:30, 17 Jan"),
  P("Explain", f"The mean speed of the return flight is {round(v2)} km/h. Suggest a reason why it is lower than on the outward flight.", 2, [f"Return speed {round(v2)} km/h is lower (1)", "Headwinds (jet stream) on the return journey (1)"], "Headwind", "C"),
  P("Justify", "After landing in Sydney, a passenger needs 55 minutes for baggage and immigration and 25 minutes to reach a station. The last train leaves at 00:15. Justify whether the passenger catches it.", 3,
    ["23:25 + 55 min + 25 min (1)", "Arrives 00:45 (1)", "00:45 is after 00:15, so the train is missed (1)"], "Missed", "C")])

# 4 tide table
hi1, lo1, hi2, lo2 = 11.8, 1.6, 12.1, 1.4
rate = (hi1 - lo1) / 6.25
h630 = hi1 - rate * (3 + 10/60)
tt = (hi1 - 5) / rate
Q("Algebra", "EASY",
 "Hall's Harbour has a very large tidal range. A harbour board publishes these predictions for one day.\nTime | 03:10 | 09:25 | 15:35 | 21:50\nTide | high 11.8 m | low 1.6 m | high 12.1 m | low 1.4 m\nA fishing boat can only leave the harbour when the water is at least 5 m deep.",
 [P("Calculate", "Calculate the tidal range for each of the two cycles (high to the following low).", 2, [f"11.8 − 1.6 = {hi1-lo1:.1f} m (1)", f"12.1 − 1.4 = {hi2-lo2:.1f} m (1)"], "10.2 m and 10.7 m"),
  P("Calculate", "Find the time between the two high tides, in hours and minutes.", 2, ["15:35 − 03:10 (1)", "12 hours 25 minutes (1)"], "12 h 25 min"),
  P("Estimate", "Assuming the same gap, estimate the time of the next high tide.", 2, ["15:35 + 12:25 (1)", "04:00 the next day (1)"], "04:00 next day"),
  P("Calculate", "Between 03:10 and 09:25 the board assumes the water level falls at a constant rate. Find the depth at 06:20, to 2 decimal places.", 3,
    [f"Rate = 10.2 ÷ 6.25 = {rate:.3f} m/h (1)", "Time elapsed 3 h 10 min = 3.167 h (1)", f"11.8 − {rate:.3f} × 3.167 = {h630:.2f} m (1)"], f"{h630:.2f} m"),
  P("Calculate", "Using the same model, find the time (to the nearest minute) when the depth falls to 5 m.", 3,
    ["11.8 − 1.632t = 5 (1)", f"t = {tt:.2f} h = 4 h 10 min (1)", "07:20 (1)"], "07:20"),
  P("Comment", "Real tides follow a smooth wave shape, flatter near high water. Comment on whether the boat can safely leave until 07:20.", 3,
    ["Near high water the true level falls more slowly than the line, but later falls faster (1)", "So at 07:20 the true depth is below the linear estimate (about 4.2 m) (1)", "The boat should leave earlier than 07:20 / the model overestimates the safe time (1)"], "Leave earlier", "C")])

# 5 calendar
leap = len([y for y in range(1900,2101) if y%4==0 and (y%100!=0 or y%400==0)])
cyc = 400*365 + 97
Q("Number", "EASY",
 "The Gregorian calendar adds a leap day to every year divisible by 4, except century years (such as 1900) unless they are divisible by 400. The older Julian calendar added a leap day every 4 years without exception, so its mean year was 365.25 days. The true tropical year is about 365.2422 days.",
 [P("Calculate", "How many leap years are there between 1900 and 2100 inclusive in the Gregorian calendar?", 2, ["51 years divisible by 4 (1)", f"1900 and 2100 are not leap years, so {leap} (1)"], f"{leap}"),
  P("Show that", "Show that there are 97 leap years in every 400-year cycle, and hence find the number of days in the cycle.", 3, ["100 − 4 + 1 = 97 leap years (1)", "400 × 365 + 97 (1)", f"{cyc:,} days (1)"], f"{cyc:,} days"),
  P("Calculate", "Find the mean length of a Gregorian year, to 4 decimal places.", 1, [f"{cyc} ÷ 400 = {cyc/400:.4f} (1)"], f"{cyc/400:.4f}"),
  P("Calculate", "Find, to the nearest year, how long the Julian calendar took to gain 1 day on the tropical year.", 3, ["365.25 − 365.2422 = 0.0078 days per year (1)", "1 ÷ 0.0078 (1)", "128 years (1)"], "128 years"),
  P("Show that", "The Julian calendar was used from 325 AD until 1582. Show that it had gained about 10 days over this time.", 3, ["1582 − 325 = 1257 years (1)", "1257 × 0.0078 (1)", "9.8 days ≈ 10 days (1)"], "9.8 ≈ 10"),
  P("Calculate", "Find how many years the Gregorian calendar needs to gain 1 day on the tropical year.", 2, [f"{cyc/400:.4f} − 365.2422 = 0.0003 days per year (1)", "1 ÷ 0.0003 ≈ 3333 years (1)"], "about 3300 years"),
  P("Comment", "Comment on whether people living in the next 1000 years need a further calendar reform.", 2, ["In 1000 years the drift is about 0.3 days (1)", "Less than one day, so no urgent reform is needed (1)"], "Not needed", "C")])

# 6 radiocarbon
hl = 5730
pct = lambda t: 100 * 0.5 ** (t / hl)
est = 5730 + (50 - 40) / 25 * 5730
true = hl * math.log(0.4) / math.log(0.5)
Q("Functions and graphs", "EASY",
 "Archaeologists dating a bone from a Neolithic grave use radiocarbon. The percentage of carbon-14 left halves every 5730 years (the half-life).\nAge (years) | 0 | 5730 | 11 460 | 17 190 | 22 920\nCarbon-14 left (%) | 100 | 50 | ? | ? | ?",
 [P("Complete", "Complete the three missing values in the table.", 3, ["25 (1)", "12.5 (1)", "6.25 (1)"], "25, 12.5, 6.25"),
  P("State", "A sample has 12.5% of its carbon-14 left. State its age.", 1, ["17 190 years (1)"], "17 190 years"),
  P("Calculate", "Use the formula P = 100 × 0.5^(t/5730) to find the percentage left after 2000 years, to 1 decimal place.", 2, ["100 × 0.5^(2000/5730) (1)", f"{pct(2000):.1f}% (1)"], f"{pct(2000):.1f}%"),
  P("Calculate", "The method is not reliable beyond about 50 000 years. Find the percentage left after 50 000 years, to 2 significant figures, and explain why this causes difficulty.", 3,
    [f"{pct(50000):.2f}% ≈ {sf(pct(50000),2)}% (1)", "Very little carbon-14 remains (1)", "It is too small to measure accurately / contamination matters more (1)"], f"{sf(pct(50000),2)}%", "C"),
  P("Estimate", "A sample has 40% left. Use a straight line between (5730, 50) and (11 460, 25) to estimate its age to the nearest 10 years.", 3,
    ["40 is 10 below 50 on a fall of 25 (1)", "5730 + (10/25) × 5730 (1)", f"{round(est,-1):.0f} years (1)"], f"{round(est,-1):.0f} years"),
  P("Calculate", f"The exact age is {round(true)} years. Find the percentage error of your estimate in part (e) (use your unrounded estimate {est:.0f}), to 1 decimal place.", 2, [f"({est:.0f} − {true:.0f}) ÷ {true:.0f} (1)", f"{(est-true)/true*100:.1f}% (1)"], f"{(est-true)/true*100:.1f}%"),
  P("Explain", "Explain why the straight-line estimate is too high.", 2, ["The true graph is a curve that bends below the straight line (1)", "The percentage falls more quickly at first, so 40% is reached sooner than the line suggests (1)"], "Curve below line", "C")])

# 7 satellite
R = 6371; alt = 540; r = R + alt; circ = 2 * math.pi * r; per = 95.5
vm = circ / per; vh = vm * 60; orbits = 1440 / per; rot = 360 * per / 1440
Q("Number", "EASY",
 "An Earth-observation satellite orbits 540 km above the surface in a circular path. Earth's radius is 6371 km. The satellite completes one orbit in 95.5 minutes.",
 [P("Show that", "Show that the radius of the satellite's orbit is 6911 km.", 2, ["Orbit radius = Earth radius + altitude (1)", "6371 + 540 = 6911 km (1)"], "6911 km"),
  P("Calculate", "Calculate the length of one orbit, to 3 significant figures.", 2, ["2 × π × 6911 (1)", f"{sf(circ)} km (1)"], f"{sf(circ)} km"),
  P("Calculate", "Calculate the satellite's speed in kilometres per minute, to 1 decimal place.", 2, [f"{circ:.0f} ÷ 95.5 (1)", f"{vm:.1f} km/min (1)"], f"{vm:.1f} km/min"),
  P("Write", "Write the speed in kilometres per hour in standard form to 3 significant figures.", 2, [f"{vm:.1f} × 60 = {vh:.0f} (1)", f"{vh/1e4:.2f} × 10⁴ km/h (1)"], f"{vh/1e4:.2f} × 10⁴ km/h"),
  P("Calculate", "Find the number of complete orbits in one day.", 2, ["1440 ÷ 95.5 = 15.08 (1)", "15 complete orbits (1)"], "15"),
  P("Calculate", "During one orbit the Earth rotates beneath the satellite. Find the angle, to 1 decimal place, that the Earth turns through in 95.5 minutes.", 3,
    ["Earth turns 360° in 1440 minutes (1)", "360 × 95.5 ÷ 1440 (1)", f"{rot:.1f}° (1)"], f"{rot:.1f}°"),
  P("Suggest", "Suggest why the satellite does not photograph the same strip of ground on each orbit.", 2, ["Earth rotates about 23.9° between orbits (1)", "So the satellite passes over a different strip each time (1)"], "Earth rotates", "C")])

# 8 population
p48, p50, p00 = 14200, 8946, 10100
Q("Number", "EASY",
 "A historian studies a market town in Tuscany using tax records. The recorded population was 14 200 in 1348, 8946 in 1350 after an outbreak of plague, and 10 100 in 1400.",
 [P("Calculate", "Calculate the percentage decrease in population from 1348 to 1350, to 1 decimal place.", 2, [f"({p48}−{p50}) ÷ {p48} (1)", f"{(p48-p50)/p48*100:.1f}% (1)"], f"{(p48-p50)/p48*100:.1f}%"),
  P("Calculate", "Calculate the percentage increase from 1350 to 1400, to 1 decimal place.", 2, [f"({p00}−{p50}) ÷ {p50} (1)", f"{(p00-p50)/p50*100:.1f}% (1)"], f"{(p00-p50)/p50*100:.1f}%"),
  P("Calculate", "Find the percentage by which the 1400 population is below the 1348 population, to 1 decimal place.", 2, [f"({p48}−{p00}) ÷ {p48} (1)", f"{(p48-p00)/p48*100:.1f}% (1)"], f"{(p48-p00)/p48*100:.1f}%"),
  P("Calculate", "Find the mean yearly increase in population between 1350 and 1400.", 2, [f"({p00}−{p50}) ÷ 50 (1)", f"{(p00-p50)/50:.2f} people per year (1)"], f"{(p00-p50)/50:.2f} per year"),
  P("Estimate", "Assuming the same yearly increase continues, estimate the year in which the population returns to 14 200.", 3,
    [f"({p48}−{p00}) ÷ {(p00-p50)/50:.2f} (1)", f"{(p48-p00)/((p00-p50)/50):.1f} years (1)", f"Year {1400+math.ceil((p48-p00)/((p00-p50)/50))} (1)"], f"{1400+math.ceil((p48-p00)/((p00-p50)/50))}"),
  P("Comment", "Comment on whether a constant yearly increase is a sensible assumption for a population.", 2, ["Populations usually change by a percentage, not a fixed number (1)", "Growth depends on births, migration and disease, which vary (1)"], "Not realistic", "C"),
  P("Suggest", "Suggest two reasons why historical tax records may give an unreliable population figure.", 2, ["Some people were not recorded / avoided tax (1)", "Records were incomplete, lost or counted households not people (1)"], "Missing people; households", "C")])

# 9 park
pl = (8+12)/2*6; real = pl * 500**2 / 10000
Q("Geometry and trigonometry", "EASY",
 "A city planner designs a pocket park in a dense district of Lisbon. On the plan (scale 1 : 500) the park is a trapezium with parallel sides of 8 cm and 12 cm and a distance of 6 cm between them.",
 [P("Calculate", "Find the lengths of the two parallel sides and the width of the park in metres.", 2, ["8 cm → 40 m and 12 cm → 60 m (1)", "6 cm → 30 m (1)"], "40 m, 60 m, 30 m"),
  P("Calculate", "Find the area of the park on the plan.", 1, ["½ (8 + 12) × 6 = 60 cm² (1)"], "60 cm²"),
  P("Calculate", "Calculate the real area of the park in m².", 3, ["½ (40 + 60) × 30 (1)", "= 1500 m² (1)", "Check: 60 × 500² = 1.5 × 10⁷ cm² = 1500 m² (1)"], "1500 m²"),
  P("Calculate", "Paving covers 40% of the park at 38 euros per m². Find the paving cost.", 3, ["40% of 1500 = 600 m² (1)", "600 × 38 (1)", "22 800 euros (1)"], "22 800 euros"),
  P("Calculate", "One tree is planted for every 75 m² of the remaining area. Find the number of trees.", 2, ["Remaining area 900 m² (1)", "900 ÷ 75 = 12 trees (1)"], "12"),
  P("Justify", "A rule says at least 25% of the park must be shaded. Each tree shades a circle of radius 3 m. Justify whether the design meets the rule.", 4,
    ["Shade per tree = π × 3² = 28.27 m² (1)", f"12 trees: {12*math.pi*9:.1f} m² (1)", f"{12*math.pi*9/1500*100:.1f}% of 1500 (1)", "Less than 25% so the rule is not met (1)"], "Not met (22.6%)", "C")])

# 10 wildebeest
fr = [4,9,18,12,7]; mid = [5,15,25,35,45]
mean = sum(a*b for a,b in zip(fr,mid))/50
Q("Statistics and probability", "EASY",
 "Rangers fit GPS collars to 50 wildebeest in the Serengeti-Mara migration. The distance d km moved by each animal in one day is recorded.\nDistance d (km) | 0 ≤ d < 10 | 10 ≤ d < 20 | 20 ≤ d < 30 | 30 ≤ d < 40 | 40 ≤ d < 50\nNumber of animals | 4 | 9 | 18 | 12 | 7",
 [P("State", "State the modal class and its frequency.", 2, ["20 ≤ d < 30 (1)", "18 (1)"], "20 ≤ d < 30; 18"),
  P("Calculate", "Calculate an estimate of the mean daily distance.", 3, ["Midpoints 5, 15, 25, 35, 45 (1)", "Σfx = 1340 (1)", f"1340 ÷ 50 = {mean} km (1)"], f"{mean} km"),
  P("Complete", "Write the cumulative frequencies for the five classes.", 2, ["4, 13, 31 (1)", "43, 50 (1)"], "4, 13, 31, 43, 50"),
  P("State", "State the class containing the median.", 1, ["25th and 26th values lie in 20 ≤ d < 30 (1)"], "20 ≤ d < 30"),
  P("Calculate", "A collared animal is chosen at random. Find the probability that it moved at least 30 km.", 2, ["12 + 7 = 19 (1)", "19/50 = 0.38 (1)"], "0.38"),
  P("Estimate", "A herd has 1 200 000 animals. Estimate how many moved at least 30 km that day.", 2, ["0.38 × 1 200 000 (1)", "456 000 (1)"], "456 000"),
  P("Comment", "Comment on how reliable it is to use these 50 collared animals to describe the whole herd.", 3, ["Sample is tiny compared with 1.2 million (1)", "Collared animals may not be chosen at random / may be from one area (1)", "Estimate is a rough guide only; a larger, random sample would be better (1)"], "Rough only", "C")])

# 11 ship
dE, dS = 36, 27; hyp = math.hypot(dE, dS); ang = math.degrees(math.atan(dS/dE))
Q("Geometry and trigonometry", "EASY",
 "A research ship leaves port and sails 36 km on a bearing of 090°. It then turns and sails 27 km on a bearing of 180° to reach a survey point. The ship burns 2.4 litres of fuel per kilometre and carries 130 litres of reserve fuel for the return to port.",
 [P("Show that", "Show that the straight-line distance from the port to the survey point is 45 km.", 3, ["The two legs meet at a right angle (1)", "36² + 27² = 2025 (1)", "√2025 = 45 km (1)"], "45 km"),
  P("Calculate", "Calculate the angle at the port between the 090° direction and the straight line to the survey point, to 1 decimal place.", 2, ["tan θ = 27 ÷ 36 (1)", f"θ = {ang:.1f}° (1)"], f"{ang:.1f}°"),
  P("Calculate", "Find the bearing of the survey point from the port, to the nearest degree.", 1, [f"90° + {ang:.1f}° = {round(90+ang)}° (1)"], f"{round(90+ang)}°"),
  P("Calculate", "Find the bearing of the port from the survey point, to the nearest degree.", 2, ["Back bearing = bearing + 180° or − 180° (1)", f"{round(90+ang+180)}° (1)"], f"{round(90+ang+180)}°"),
  P("Calculate", "The ship returns directly to the port at 18 km/h. Find the time in hours and minutes.", 2, ["45 ÷ 18 = 2.5 h (1)", "2 hours 30 minutes (1)"], "2 h 30 min"),
  P("Justify", "Justify whether the reserve fuel is enough for the direct return, and whether it would be enough to retrace the two original legs.", 3,
    ["Direct: 45 × 2.4 = 108 litres ≤ 130, enough (1)", "Retracing: 63 × 2.4 = 151.2 litres > 130, not enough (1)", "So the ship must return directly (1)"], "Direct only", "C"),
  P("Suggest", "Suggest two reasons why the real fuel use on the return trip might be higher than 2.4 litres per kilometre.", 2, ["Headwind, current or rough seas increase drag (1)", "Higher speed or a heavier load increases consumption (1)"], "Weather; speed", "C")])

# 12 obelisk
H = 9.6 * math.tan(math.radians(38))
Q("Geometry and trigonometry", "EASY",
 "At the temple of Karnak a surveyor measures the shadow of a stone obelisk on level ground. When the Sun's angle of elevation is 38°, the shadow is 9.6 m long. The surveyor later repeats the measurement at other times of day.",
 [P("Calculate", "Calculate the height of the obelisk, to 3 significant figures.", 3, ["tan 38° = height ÷ 9.6 (1)", "height = 9.6 × tan 38° (1)", f"{sf(H)} m (1)"], f"{sf(H)} m"),
  P("Calculate", "Later the shadow is 4.0 m long. Find the Sun's angle of elevation, to 1 decimal place.", 3, [f"tan θ = {H:.2f} ÷ 4.0 (1)", f"θ = tan⁻¹({H/4:.3f}) (1)", f"{math.degrees(math.atan(H/4)):.1f}° (1)"], f"{math.degrees(math.atan(H/4)):.1f}°"),
  P("Calculate", "Find the shadow length when the elevation is 20°, to 1 decimal place.", 2, [f"{H:.2f} ÷ tan 20° (1)", f"{H/math.tan(math.radians(20)):.1f} m (1)"], f"{H/math.tan(math.radians(20)):.1f} m"),
  P("Explain", "Explain why the shadow is exactly as long as the obelisk is tall when the elevation is 45°.", 2, ["tan 45° = 1 (1)", "So height ÷ shadow = 1 and the two are equal (1)"], "tan 45° = 1", "C"),
  P("Calculate", "Eratosthenes found that the Sun's angle differed by 7.2° between two Egyptian cities 800 km apart along a north-south line. Use this to calculate Earth's circumference.", 3, ["7.2° is 1/50 of a full turn (1)", "800 × 360 ÷ 7.2 (1)", "40 000 km (1)"], "40 000 km"),
  P("State", "State one assumption in the method used in part (e).", 2, ["Earth is a sphere (1)", "Sun's rays are parallel / the cities are on the same meridian (1)"], "Sphere; parallel rays", "C")])

# 13 train
leg1 = 75/60; sp1 = 120/leg1; sp2 = 125/leg1; tot = 245/2.75
Q("Algebra", "EASY",
 "An international train runs from Vienna to Budapest via Győr. It leaves Vienna at 08:10 and arrives in Győr at 09:25. After a 15-minute stop it leaves Győr at 09:40 and arrives in Budapest at 10:55. Vienna to Győr is 120 km and Győr to Budapest is 125 km.",
 [P("Calculate", "Find the time of the first leg in hours as a decimal.", 2, ["75 minutes (1)", "1.25 hours (1)"], "1.25 h"),
  P("Calculate", "Find the mean speed on the first leg.", 2, ["120 ÷ 1.25 (1)", "96 km/h (1)"], "96 km/h"),
  P("Calculate", "Find the mean speed on the second leg.", 2, ["125 ÷ 1.25 (1)", "100 km/h (1)"], "100 km/h"),
  P("Calculate", "Find the mean speed for the whole journey including the stop, to 1 decimal place.", 3, ["Total distance 245 km (1)", "Total time 2.75 h (1)", f"{tot:.1f} km/h (1)"], f"{tot:.1f} km/h"),
  P("Explain", "Explain why this speed is less than the mean of 96 and 100.", 2, ["The time stopped is included (1)", "No distance is covered during the stop (1)"], "Stop included", "C"),
  P("Calculate", "The train leaves Győr 12 minutes late at 09:52 but must still arrive at 10:55. Find the speed it needs on the second leg.", 3, ["Time available 63 min = 1.05 h (1)", "125 ÷ 1.05 (1)", f"{125/1.05:.1f} km/h (1)"], f"{125/1.05:.1f} km/h"),
  P("Justify", "The line's speed limit is 110 km/h. Justify whether the train can still arrive on time.", 1, ["119.0 > 110, so it cannot arrive on time (1)"], "No", "C")])

# 14 salmon
Q("Algebra", "EASY",
 "Biologists track a chinook salmon swimming upstream in the Columbia River. Its distance d km from the river mouth is recorded t days after tagging.\nt (days) | 0 | 2 | 3 | 4 | 6 | 7 | 8\nd (km) | 15 | 71 | ? | 127 | 183 | ? | 239\nThe data follow the model d = 28t + 15.",
 [P("Interpret", "State what the numbers 28 and 15 mean in this situation.", 2, ["28 is the km travelled per day (1)", "15 is the distance from the river mouth at tagging (1)"], "28 km/day; 15 km start"),
  P("Complete", "Find the two missing distances in the table.", 2, ["t = 3: 99 (1)", "t = 7: 211 (1)"], "99 and 211"),
  P("Calculate", "Find d when t = 10.", 1, ["295 km (1)"], "295 km"),
  P("Calculate", "The spawning ground is 520 km from the river mouth. Find the day on which the salmon first reaches it.", 3, ["28t + 15 = 520 (1)", f"t = {505/28:.2f} (1)", "Day 19 (1)"], "Day 19"),
  P("Calculate", "A second salmon follows d = 22t + 40. Find when the two salmon are at the same distance, and that distance.", 3, ["28t + 15 = 22t + 40 (1)", f"t = {25/6:.2f} days (1)", f"d = {28*25/6+15:.1f} km (1)"], f"t = 4.17, d = {28*25/6+15:.1f} km"),
  P("Suggest", "Suggest why the linear model may not be valid for the entire journey.", 2, ["Salmon rest, and river flow and temperature vary (1)", "So the speed is not constant (1)"], "Speed varies", "C"),
  P("State", "State what the 40 in the second salmon's model tells you and which salmon is slower.", 2, ["It was tagged 40 km from the river mouth (1)", "The second salmon is slower (22 km/day < 28 km/day) (1)"], "40 km start; second slower")])

# 15 horizon
hz = lambda h: 3.57 * math.sqrt(h)
Q("Functions and graphs", "EASY",
 "Sailors estimate how far they can see to the horizon with the formula d = 3.57√h, where d is the distance in kilometres and h is the height of the observer's eyes above sea level in metres. A lighthouse keeper's eye is 25 m above the sea, and a ship's lookout's eye is 9 m above the sea.",
 [P("Calculate", "Calculate the distance to the horizon for the keeper, to 2 decimal places.", 2, ["3.57 × √25 (1)", f"{hz(25):.2f} km (1)"], f"{hz(25):.2f} km"),
  P("Calculate", "Calculate the distance to the horizon for the lookout.", 2, ["3.57 × √9 (1)", f"{hz(9):.2f} km (1)"], f"{hz(9):.2f} km"),
  P("Calculate", "The keeper and lookout can see each other if the distance between them is at most the sum of their horizon distances. Find this maximum distance.", 2, ["17.85 + 10.71 (1)", f"{hz(25)+hz(9):.2f} km (1)"], f"{hz(25)+hz(9):.2f} km"),
  P("Justify", "A ship is 27 km from the lighthouse. Justify whether the keeper and the lookout can see each other.", 2, ["27 < 28.56 (1)", "So they can see each other (1)"], "Yes", "C"),
  P("Calculate", "A new tower must let the keeper see a horizon 30 km away. Find the height needed, to 3 significant figures.", 3, ["30 = 3.57√h (1)", "h = (30 ÷ 3.57)² (1)", f"{sf((30/3.57)**2)} m (1)"], f"{sf((30/3.57)**2)} m"),
  P("Explain", "Explain why doubling the height does not double the distance to the horizon.", 2, ["The distance depends on the square root of h, not on h (1)", "Doubling h multiplies d by √2 ≈ 1.41 only (1)"], "Square root", "C"),
  P("State", "State what happens to the graph of d against h as h increases.", 2, ["d increases (1)", "but more and more slowly (the graph curves and flattens) (1)"], "Increasing, flattening", "C")])
