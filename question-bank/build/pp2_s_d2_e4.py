from pp2_s_d2_lib import *

# 12 Mekong cruise
d1 = 2*18; d3 = 1.5*24; tot = d1+d3
Q("Number", "EASY",
 "A river boat sails on the Mekong from a pier at Phnom Penh. It leaves at 08:00 and sails for 2 hours at an average speed of 18 km/h. It stops for 1 hour 30 minutes at a village market, then sails for 1 hour 30 minutes at an average speed of 24 km/h to a hotel pier. The engines burn 12 litres of fuel for every hour of sailing and fuel costs $1.10 per litre.",
 [P("Calculate", "Calculate the distance sailed before the market stop.", 1, ["2 × 18 = 36 km (1)"], "36 km"),
  P("Calculate", "Calculate the distance sailed after the market stop.", 1, ["1.5 × 24 = 36 km (1)"], "36 km"),
  P("Calculate", "Write down the time the boat arrives at the hotel pier.", 2, ["Total time 2 + 1.5 + 1.5 = 5 hours (1)", "13:00 (1)"], "13:00"),
  P("Calculate", "Calculate the average speed for the whole trip, including the stop.", 2, ["Total distance 72 km (1)", "72 ÷ 5 = 14.4 km/h (1)"], "14.4 km/h"),
  P("Calculate", "Calculate the average speed while the boat is actually sailing, to 1 decimal place.", 2, ["72 ÷ 3.5 (1)", "20.6 km/h (1)"], "20.6 km/h"),
  P("Calculate", "Calculate the cost of the fuel for the trip.", 3, ["3.5 hours of sailing (1)", "3.5 × 12 = 42 litres (1)", "42 × 1.10 = $46.20 (1)"], "$46.20"),
  P("State", "On a distance-time graph of the trip, state what the horizontal section represents.", 1, ["The boat is stationary at the market (1)"], "Stopped"),
  C("Justify", "A passenger says, \"The boat's average speed was about 20 km/h.\" Justify whether the claim is correct.", 3, ["Average speed for the whole trip is 14.4 km/h (1)", "Average speed while sailing is 20.6 km/h (1)", "The claim is correct only if the stop is ignored; for the whole trip it is not correct (1)"], "Only while sailing")])

# 13 Kyoto
Q("Algebra", "EASY",
 "A historian studies the population P (in thousands) of Kyoto during the Edo period. Rounded estimates for this question are: 1650: 410; 1700: 440; 1750: 410... ",
 []) if False else None
Q("Algebra", "EASY",
 "A historian studies the population P of Kyoto during the Edo period using rounded estimates (in thousands, for this question): 1650: 410; 1700: 440; 1750: 400; 1800: 380. Between 1700 and 1800 she models the population by a straight line, P = 440 − 0.6t, where t is the number of years after 1700.",
 [P("Calculate", "Calculate the change in population from 1650 to 1700.", 1, ["+30 thousand (1)"], "+30 thousand"),
  P("Calculate", "Calculate the percentage decrease in population from 1700 to 1800, to 1 decimal place.", 2, ["(440 − 380) ÷ 440 (1)", "13.6% (1)"], "13.6%"),
  P("Calculate", "Show that the model gives the correct population in 1800.", 2, ["t = 100 (1)", "440 − 0.6 × 100 = 380 (1)"], "380"),
  P("State", "State what the number −0.6 represents in the model.", 2, ["The change in population per year (1)", "A decrease of 600 people each year (1)"], "−600 per year"),
  P("Calculate", "Use the model to find the population in 1750 and calculate the percentage error compared with the estimate of 400 thousand.", 3, ["t = 50: 440 − 30 = 410 (1)", "(410 − 400) ÷ 400 (1)", "2.5% (1)"], "410; 2.5%"),
  P("Solve", "According to the model, in which year does the population first fall below 350 thousand?", 2, ["440 − 0.6t < 350 gives t > 150 (1)", "After 1850 (1)"], "After 1850"),
  C("Comment", "Comment on the validity of using the model to answer part (f).", 3, ["1850 is beyond the data (1700 to 1800), so it is extrapolation (1)", "Population depends on events such as famine or migration which the line ignores (1)", "So the prediction is unlikely to be reliable (1)"], "Unreliable extrapolation")])

# 14 Nullarbor
dist = 2700; fuel = dist*9.5/100; cost = fuel*2.05; tt = dist/85
Q("Number", "EASY",
 "A family drives 2700 km from Perth to Adelaide across the Nullarbor Plain. Their car uses 9.5 litres of fuel per 100 km and the fuel tank holds 70 litres. Fuel costs A$2.05 per litre on the route. They drive at an average speed of 85 km/h and decide to drive no more than 6 hours per day.",
 [P("Calculate", "Calculate the amount of fuel needed for the whole trip.", 2, ["2700 × 9.5 ÷ 100 (1)", f"{fuel} litres (1)"], f"{fuel} L"),
  P("Calculate", "Calculate the cost of the fuel, to the nearest cent.", 2, [f"{fuel} × 2.05 (1)", f"A${cost:.2f} (1)"], f"A${cost:.2f}"),
  P("Calculate", "Calculate the total driving time, in hours and minutes.", 2, ["2700 ÷ 85 (1)", f"{hm(tt)} (1)"], hm(tt)),
  P("Calculate", "Find the smallest number of days needed for the trip.", 2, [f"{tt:.2f} ÷ 6 = {tt/6:.2f} (1)", "6 days (1)"], "6 days"),
  P("Calculate", "Calculate the distance the car can travel on a full tank, to the nearest kilometre, and the least number of refuelling stops needed on the trip.", 3, ["70 ÷ 9.5 × 100 = 737 km (1)", f"2700 ÷ 737 = {2700/(70/9.5*100):.2f} (1)", "At least 3 refuelling stops (1)"], "737 km; 3 stops"),
  C("Justify", "The father suggests driving for 7 hours a day to finish in 5 days. Justify whether this plan works and whether it follows the family's rule.", 3, ["7 × 85 × 5 = 2975 km, more than 2700 km, so 5 days is enough (1)", "7 hours is more than the 6-hour limit (1)", "So the plan finishes in time but breaks the family's rule (1)"], "Works, but breaks rule"),
  C("Suggest", "Suggest one reason why the real journey may take longer than your answer to part (c).", 2, ["Stops for fuel, rest or traffic (1)", "Speed is not constant / roadworks / wind (1)"], "Stops and delays")])

# 15 floor plan
Q("Geometry and trigonometry", "EASY",
 "An architect draws a plan of an apartment in Berlin with scale 1 : 200. On the plan the living room is a rectangle 3.6 cm by 2.8 cm. The owner will cover the living room floor with square tiles. Option A: 60 cm by 60 cm tiles at $4.75 each. Option B: 50 cm by 50 cm tiles at $3.20 each. In both cases 8% extra tiles are ordered for cutting and breakages.",
 [P("Calculate", "Calculate the actual length of the living room, in metres.", 1, ["3.6 × 200 = 720 cm = 7.2 m (1)"], "7.2 m"),
  P("Calculate", "Calculate the actual area of the living room, in m².", 2, ["Width 5.6 m (1)", "7.2 × 5.6 = 40.32 m² (1)"], "40.32 m²"),
  P("Calculate", "Calculate the area of the living room on the plan, and show that the actual area is 40 000 times larger.", 2, ["3.6 × 2.8 = 10.08 cm² (1)", "10.08 × 200² = 403 200 cm² = 40.32 m² (1)"], "10.08 cm²"),
  P("Calculate", "Calculate the number of Option A tiles needed to cover the floor, before extra tiles.", 2, ["Tile area 0.36 m² (1)", "40.32 ÷ 0.36 = 112 (1)"], "112"),
  P("Calculate", "Calculate the number of Option A tiles to order, including 8% extra, rounded up.", 2, ["112 × 1.08 = 120.96 (1)", "121 tiles (1)"], "121"),
  P("Calculate", "Calculate the cost of the Option A tiles.", 1, ["121 × 4.75 = $574.75 (1)"], "$574.75"),
  C("Justify", "Calculate the cost of Option B and justify which option is cheaper.", 3, ["Tiles: 40.32 ÷ 0.25 = 161.28; × 1.08 = 174.2, so 175 tiles (1)", "175 × 3.20 = $560.00 (1)", "Option B is cheaper by $14.75 (1)"], "Option B, $560.00"),
  C("Explain", "Explain why the owner orders extra tiles.", 2, ["Tiles have to be cut at the edges (1)", "Some tiles break; the extra tiles avoid a shortage (1)"], "Cutting and breakages")])
