from pp2_s_d2_lib import *

# 1 Tatra map
sc = 50000; d_cm = 7.2; dist = d_cm * sc / 100000; t = dist / 3
lake = 2.4 * (sc / 100000) ** 2
rise = 1100; grad = rise / (dist * 1000) * 100
tsum = 7 * 60 + 45 + round(t * 60) + 45; ret = 4.5 / 4 * 60
back = tsum + ret
Q("Number", "EASY",
 f"A hiking map of the Tatra Mountains in Slovakia has a scale of 1 : {sc:,}. The path from a mountain hut to a summit measures {d_cm} cm on the map. The hut is at 1000 m above sea level and the summit is at 2100 m. A group walks uphill at an average speed of 3 km/h. A small lake near the path covers 2.4 cm² on the map.",
 [P("Calculate", "Calculate the actual length of the path from the hut to the summit, in kilometres.", 2, [f"{d_cm} × {sc:,} = {d_cm*sc:,.0f} cm (1)", f"{dist} km (1)"], f"{dist} km"),
  P("Calculate", "Calculate the time the group takes to walk to the summit. Give your answer in hours and minutes.", 2, [f"{dist} ÷ 3 = {t} hours (1)", f"{hm(t)} (1)"], hm(t)),
  P("Calculate", "The group leaves the hut at 07:45. Write down the time they reach the summit.", 1, [f"{clock(7*60+45+round(t*60))} (1)"], clock(7*60+45+round(t*60))),
  P("Calculate", "Calculate the actual area of the lake, in km².", 3, ["1 cm on the map represents 0.5 km (1)", "Area scale: 1 cm² represents 0.25 km² (1)", f"2.4 × 0.25 = {lake:.1f} km² (1)"], f"{lake:.1f} km²"),
  P("Calculate", "The group climbs 1100 m over the path. Calculate the average gradient as a percentage, assuming the actual length of the path is the horizontal distance. Give your answer to 1 decimal place.", 2, [f"1100 ÷ {dist*1000:.0f} (1)", f"{grad:.1f}% (1)"], f"{grad:.1f}%"),
  C("Justify", f"The group stays 45 minutes at the summit, then walks down a different path of 4.5 km at 4 km/h. The last bus leaves the hut at 11:00. Justify whether the group catches the bus.", 3,
    [f"Descent time 4.5 ÷ 4 = 1.125 h = {ret:.1f} minutes (1)", f"Arrives back at about {clock(round(back))} (1)", "This is before 11:00, so they catch the bus (1)"], "Yes, about 10:50"),
  C("Suggest", "Suggest one reason why the actual walking distance may be greater than the distance calculated from the map measurement.", 2, ["The path bends and climbs / the measurement on the map is a straight-line or horizontal measurement (1)", "A map shows horizontal distance, not the slope length (1)"], "Path is longer because of bends and slope")])

# 2 Tokyo timetable
dep = [2, 9, 15, 24, 30, 38, 45]
iv = [b - a for a, b in zip(dep, dep[1:])]
mean = sum(iv) / len(iv); med = sorted(iv)[2:4]; medv = sum(med) / 2
Q("Statistics and probability", "EASY",
 "Trains leave Shinjuku station towards Tokyo station on one metro line. The departure times between 08:00 and 09:00 are 08:02, 08:09, 08:15, 08:24, 08:30, 08:38 and 08:45. The journey to Tokyo station takes 22 minutes. The operator advertises: \"A train leaves every 7 minutes.\"",
 [P("Calculate", "Write down the six time intervals, in minutes, between consecutive departures.", 2, ["Any four correct (1)", f"{iv} (1)"], str(iv)),
  P("Calculate", "Calculate the mean interval between departures, to 2 decimal places.", 2, [f"{sum(iv)} ÷ 6 (1)", f"{mean:.2f} minutes (1)"], f"{mean:.2f} min"),
  P("Determine", "Find the median interval and the range of the intervals.", 2, [f"Median {medv:g} minutes (1)", f"Range 9 − 6 = {max(iv)-min(iv)} minutes (1)"], f"median {medv:g}, range {max(iv)-min(iv)}"),
  P("Determine", "A passenger arrives at the platform at 08:17. Find the time she arrives at Tokyo station.", 2, ["Next train 08:24 (1)", "08:24 + 22 min = 08:46 (1)"], "08:46"),
  C("Justify", "From Tokyo station the passenger walks 8 minutes to her office and must arrive by 08:55. Justify whether she is on time.", 3, ["08:46 + 8 min = 08:54 (1) (ECF)", "08:54 is before 08:55 (1)", "So she is on time, with 1 minute to spare (1)"], "On time (08:54)"),
  C("Evaluate", "Use your answers to (b) and (c) to comment on the operator's advertisement.", 3, ["Mean 7.17 and median 7 are close to 7 minutes, so the claim is reasonable on average (1)", "Intervals vary from 6 to 9 minutes (1)", "So trains are not exactly every 7 minutes; the claim is only approximate (1)"], "Reasonable on average, not exact"),
  P("Suggest", "Suggest one reason why actual departure times in rush hour might differ from the timetable.", 2, ["Delays from crowding or signal problems (1)", "Linked effect on later trains (1)"], "Delays / crowding")])

# 3 Mumbai tides
rate = 3.0 / 6.25; tt = 1.4 / rate
Q("Functions and graphs", "EASY",
 "A harbour near Mumbai publishes this tide table for one day. The chart datum is the level of the sea bed in the harbour.\nEvent | Time | Height (m)\nHigh tide | 05:40 | 3.9\nLow tide | 11:55 | 0.9\nHigh tide | 18:10 | 4.1\nLow tide | 00:20 (next day) | 1.1\nA fishing boat needs at least 2.5 m of water to cross a sandbar at the harbour mouth.",
 [P("Calculate", "Calculate the tidal range between the high tide at 05:40 and the low tide at 11:55.", 1, ["3.0 m (1)"], "3.0 m"),
  P("Calculate", "Find the time between the two high tides, in hours and minutes.", 2, ["18:10 − 05:40 (1)", "12 h 30 min (1)"], "12 h 30 min"),
  P("Calculate", "Assume the water level falls at a constant rate from 05:40 to 11:55. Calculate the rate of fall in metres per hour.", 2, ["Time 6.25 hours (1)", "3.0 ÷ 6.25 = 0.48 m/h (1)"], "0.48 m/h"),
  P("Calculate", "Using your answer to (c), find the time at which the height first falls to 2.5 m.", 3, ["Fall needed 3.9 − 2.5 = 1.4 m (1)", f"1.4 ÷ 0.48 = {tt:.2f} h = 2 h 55 min (1)", "05:40 + 2 h 55 min = 08:35 (1)"], "08:35"),
  P("Justify", "The captain plans to cross the sandbar at 08:45. Justify whether the plan is safe.", 2, ["Water is below 2.5 m after 08:35 (1)", "08:45 is later than 08:35, so it is not safe (1)"], "Not safe"),
  C("Evaluate", "The constant-rate assumption is not completely realistic. State whether the real water level at 08:35 is likely to be higher or lower than 2.5 m, and give a reason. (Tides change slowly near high tide and fastest in the middle.)", 3, ["Real level higher than predicted (1)", "The fall is slow at first near the high tide (1)", "So the real level has fallen less than the straight-line model suggests / sandbar closes later (1)"], "Higher; slow start of fall"),
  P("Calculate", "Calculate the mean of the four tide heights in the table.", 2, ["3.9 + 0.9 + 4.1 + 1.1 = 10.0 (1)", "10.0 ÷ 4 = 2.5 m (1)"], "2.5 m")])

# 4 Reykjavik
yrs = [1900, 1930, 1960, 1990, 2020]; pop = [6700, 28000, 72000, 98000, 131000]
pc = [(pop[i+1]-pop[i])/pop[i]*100 for i in range(4)]
Q("Number", "EASY",
 "A historian records the approximate population of Reykjavik, Iceland, every 30 years (values rounded for this question).\nYear | 1900 | 1930 | 1960 | 1990 | 2020\nPopulation | 6 700 | 28 000 | 72 000 | 98 000 | 131 000",
 [P("Calculate", "Calculate the increase in population from 1900 to 1930.", 1, ["21 300 (1)"], "21 300"),
  P("Calculate", "Calculate the percentage increase in population from 1900 to 1930, to the nearest whole number.", 3, ["Increase 21 300 (1)", "21 300 ÷ 6700 × 100 (1)", "318% (1)"], "318%"),
  P("Determine", "Find the 30-year period with the greatest increase in the number of people.", 2, ["Increases 21 300, 44 000, 26 000, 33 000 (1)", "1930 to 1960 (1)"], "1930–1960"),
  P("Calculate", "Calculate the mean yearly increase in population from 1990 to 2020.", 2, ["33 000 ÷ 30 (1)", "1100 people per year (1)"], "1100 per year"),
  P("Predict", "Assuming the same yearly increase continues, predict the population in 2050.", 2, ["131 000 + 30 × 1100 (1)", "164 000 (1)"], "164 000"),
  P("Write", "Write the 2020 population in standard form.", 1, ["1.31 × 10⁵ (1)"], "1.31 × 10⁵"),
  C("Justify", "A newspaper says, \"The population has more than doubled since 1960.\" Justify whether this is correct.", 2, ["131 000 ÷ 72 000 = 1.82 (1)", "1.82 is less than 2, so the statement is not correct (1)"], "Not correct"),
  C("Comment", "Comment on how reliable your prediction for 2050 is.", 3, ["It assumes the same yearly increase (1)", "Past increases were not constant: they varied between 700 and 1470 per year (1)", "It is a long-range extrapolation so it is not very reliable (1)"], "Not very reliable")])
