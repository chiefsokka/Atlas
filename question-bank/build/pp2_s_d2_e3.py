from pp2_s_d2_lib import *

# 9 Orienteering
sc = 15000
legs = [4.6, 3.8, 5.1, 2.5]; tot = sum(legs)
real = tot*sc/100; direct = math.hypot(4.6, 3.8); bear = math.degrees(math.atan(4.6/3.8))
spd = real/1000/(21.25/60)
Q("Geometry and trigonometry", "EASY",
 "An orienteering course in a Finnish forest is drawn on a map with scale 1 : 15 000. The runner visits controls in order: Start S to control 1 (4.6 cm east on the map), control 1 to control 2 (3.8 cm north), control 2 to control 3 (5.1 cm) and control 3 to the Finish (2.5 cm). Distances are measured on the map. The winning time was 21 minutes 15 seconds.",
 [P("Calculate", "Calculate the actual distance from S to control 1, in metres.", 2, ["4.6 × 15 000 = 69 000 cm (1)", "690 m (1)"], "690 m"),
  P("Calculate", "Calculate the actual length of the whole course, in kilometres.", 2, ["Total on map 16.0 cm (1)", "16.0 × 15 000 = 240 000 cm = 2.4 km (1)"], "2.4 km"),
  P("Calculate", "A junior runner runs at 7.5 minutes per kilometre. Calculate her time for the whole course.", 2, ["2.4 × 7.5 (1)", "18 minutes (1)"], "18 min"),
  P("Calculate", "Calculate the winner's average speed in km/h, to 1 decimal place.", 2, ["21 min 15 s = 0.354 h (1)", f"{spd:.1f} km/h (1)"], f"{spd:.1f} km/h"),
  P("Calculate", "Calculate the straight-line distance on the map from S to control 2.", 2, ["√(4.6² + 3.8²) (1)", f"{direct:.2f} cm (1)"], f"{direct:.2f} cm"),
  P("Calculate", "Calculate the bearing of control 2 from S, to the nearest degree.", 2, ["tan θ = 4.6 ÷ 3.8 (1)", f"{bear:.0f}° (1)"], f"{bear:.0f}°"),
  C("Justify", "A runner claims that skipping control 1 and running straight from S to control 2 would save more than 25% of the distance of the first two legs. Justify whether the claim is correct and state why the runner may not do this.", 3,
    [f"First two legs 8.4 cm; saving {8.4-direct:.2f} cm (1)", f"{(8.4-direct)/8.4*100:.0f}% saving, which is more than 25%, so the claim is correct (1)", "Skipping a control breaks the rules of the event / the runner would be disqualified (1)"], "Correct, 29%; but breaks rules")])

# 10 La Paz cable car
hor = 2600; ht = 400; L = math.hypot(hor, ht); ang = math.degrees(math.atan(ht/hor)); tm = L/5
Q("Geometry and trigonometry", "EASY",
 "A cable car line in La Paz, Bolivia, joins two stations. The horizontal distance between the stations is 2600 m and the upper station is 400 m higher. Cabins travel at 5 m/s. Each cabin carries 10 passengers and a cabin leaves every 12 seconds. The line runs for 16 hours a day. The operator expects 21 000 passengers per day, but at peak hour the demand is 2.5 times the mean hourly demand.",
 [P("Calculate", "Calculate the length of the cable between the stations, to the nearest metre.", 2, ["√(2600² + 400²) (1)", f"{L:.0f} m (1)"], f"{L:.0f} m"),
  P("Calculate", "Calculate the angle of elevation of the cable, to 1 decimal place.", 2, ["tan θ = 400 ÷ 2600 (1)", f"{ang:.1f}° (1)"], f"{ang:.1f}°"),
  P("Calculate", "Write the gradient of the line (400 ÷ 2600) as a percentage, to 1 decimal place.", 1, [f"{400/2600*100:.1f}% (1)"], f"{400/2600*100:.1f}%"),
  P("Calculate", "Calculate the journey time of one cabin, in minutes and seconds.", 2, [f"{L:.0f} ÷ 5 = {tm:.0f} s (1)", f"{int(tm//60)} min {round(tm%60)} s (1)"], f"{int(tm//60)} min {round(tm%60)} s"),
  P("Calculate", "Calculate the number of passengers the line can carry in one hour.", 2, ["3600 ÷ 12 = 300 cabins per hour (1)", "300 × 10 = 3000 passengers (1)"], "3000 per hour"),
  C("Justify", "Justify whether the line can meet the peak-hour demand.", 4, ["Mean hourly demand 21 000 ÷ 16 = 1312.5 (1)", "Peak demand 2.5 × 1312.5 = 3281.25 (1)", "Capacity 3000 is less than 3281 (1)", "So it cannot meet peak demand (1)"], "No: 3281 > 3000"),
  P("Suggest", "Suggest one change the operator could make to meet peak demand.", 2, ["Run cabins more often / larger cabins / a second line (1)", "With a reason linked to the capacity calculation (1)"], "More frequent cabins")])

# 11 Anchorage daylight
mo = ["January", "March", "May", "July", "September", "November"]; dl = [6.2, 11.9, 17.6, 18.1, 12.8, 7.2]
mean = sum(dl)/6
Q("Statistics and probability", "EASY",
 "A tourism office in Anchorage, Alaska, records the daylight hours on the 21st day of six months (approximate values for this question).\nMonth | Jan | Mar | May | Jul | Sep | Nov\nDaylight (hours) | 6.2 | 11.9 | 17.6 | 18.1 | 12.8 | 7.2\nA tour company says, \"In May there is more than 3 times as much daylight as in January.\"",
 [P("Calculate", "Calculate the range of the daylight hours.", 1, ["18.1 − 6.2 = 11.9 hours (1)"], "11.9 h"),
  P("Calculate", "Calculate the mean number of daylight hours, to 1 decimal place.", 2, ["Sum 73.8 (1)", f"73.8 ÷ 6 = {mean:.1f} hours (1)"], f"{mean:.1f}"),
  P("Calculate", "Calculate the percentage increase in daylight from January to March, to the nearest whole number.", 2, ["(11.9 − 6.2) ÷ 6.2 (1)", "92% (1)"], "92%"),
  P("Calculate", "On 21 July the sun rises at 04:12. Calculate the time of sunset, in hours and minutes.", 2, ["18.1 h = 18 h 06 min (1)", "04:12 + 18 h 06 min = 22:18 (1)"], "22:18"),
  P("Estimate", "Estimate the daylight on 21 February by finding the value halfway between January and March.", 2, ["(6.2 + 11.9) ÷ 2 (1)", "9.05 hours (1)"], "9.05 h"),
  C("Comment", "Comment on whether the estimate in part (e) is likely to be exactly correct.", 2, ["Daylight does not change at a constant rate (1)", "So the true value is only approximately 9.05 hours; the real curve is not a straight line (1)"], "Only approximate"),
  C("Justify", "Justify whether the tour company's claim is correct.", 2, ["17.6 ÷ 6.2 = 2.84 (1)", "2.84 is less than 3, so the claim is not correct (1)"], "Not correct"),
  P("Calculate", "Calculate the difference between the daylight in March and in September, and state which is longer.", 2, ["12.8 − 11.9 = 0.9 hours = 54 minutes (1)", "September has more daylight (1)"], "54 min; September")])
