import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write

S = "Extended Mathematics"
T = "D-REALLIFE"
IR, OST, PCE, SCI, GS, FD = ("identities and relationships", "orientation in space and time", "personal and cultural expression",
    "scientific and technical innovation", "globalization and sustainability", "fairness and development")
def r(x, n=2):
    v = round(x, n)
    return int(v) if n == 0 else v
def Q(topic, diff, gc, ctx, parts):
    PP(S, T, topic, diff, ctx, parts, calc=True, global_context=gc)

# ---------------- 1 grouped mean
fr = [6, 11, 13, 7, 3]; mids = [15, 45, 75, 105, 150]
fx = sum(a * b for a, b in zip(fr, mids)); mean = fx / 40
Q("Statistics and probability", "EASY", IR,
"A class of 40 students in Year 10 recorded the time t minutes they spent on social media in one day. The class is investigating how screen time affects friendships.\nTime t (minutes) | 0 ≤ t < 30 | 30 ≤ t < 60 | 60 ≤ t < 90 | 90 ≤ t < 120 | 120 ≤ t < 180\nNumber of students | 6 | 11 | 13 | 7 | 3",
[part("State", "Write down the modal class.", 1, ["60 ≤ t < 90"], "D", "60 ≤ t < 90"),
 part("Calculate", "Calculate an estimate of the mean time spent on social media.", 3,
  ["Uses midpoints 15, 45, 75, 105, 150 (1)", f"Σfx = {fx} (1)", f"{fx} ÷ 40 = {mean} minutes (1)"], "D", f"{mean} minutes"),
 part("Explain", "Explain why your answer to part (b) is only an estimate.", 1, ["Data is grouped, so exact values are unknown; midpoints are assumed (1)"], "C", "Grouped data"),
 part("Calculate", "A student is chosen at random. Find the probability that they spent at least 90 minutes on social media.", 2,
  ["6+11+13 = 30, so 10 students (1)", "10/40 = 1/4 = 0.25 (1)"], "D", "0.25"),
 part("State", "State the class that contains the median time.", 1, ["Cumulative frequencies 6, 17, 30: 20th value is in 60 ≤ t < 90 (1)"], "D", "60 ≤ t < 90"),
 part("Comment", "Ana says, \"More than half of our class spends less than one hour on social media.\" Comment on Ana's claim using the data.", 3,
  ["Students under 60 minutes: 6 + 11 = 17 (1)", "17/40 = 42.5% (1)", "This is less than 50%, so the claim is not supported (1)"], "C", "Not supported: 42.5%"),
 part("Justify", "The class wants to tell the school how long a typical student spends online. Justify whether the mean or the modal class is the better summary here.", 4,
  ["Chooses one measure (1)", "Mean uses all the data / reflects the three students in the long upper class (1)", "Modal class ignores how spread the data is OR is easy to read (1)", f"Conclusion linked to context, e.g. mean ≈ {mean} min is more informative; accept modal class if justified (1)"], "C", "Mean, with reasons"),
])

# ---------------- 2 currency
usd = 850; rate = 0.92; comm = usd * rate * 0.025; got = usd * rate - comm
spent = 700; left = got - spent; back = left * 1.05
loss = (usd - back - spent / 0.92 * 0) # unused
Q("Number", "EASY", IR,
"Imani travels from Kenya to a school exchange in Germany. A currency bureau exchanges US dollars (USD) to euros (EUR) at 1 USD = 0.92 EUR and then charges 2.5% commission on the euro amount converted. At the end of the trip, unspent euros are changed back at 1 EUR = 1.05 USD with no commission.",
[part("Calculate", "Imani exchanges 850 USD. Calculate the amount in euros before commission is taken.", 1, [f"850 × 0.92 = {r(usd*rate)} EUR (1)"], "D", f"{r(usd*rate)} EUR"),
 part("Calculate", "Calculate the commission, in euros.", 2, ["2.5% of 782 (1)", f"{r(comm,2)} EUR (1)"], "D", f"{r(comm,2)} EUR"),
 part("Calculate", "Write down the amount Imani receives after commission.", 1, [f"{r(got,2)} EUR (accept ECF)"], "D", f"{r(got,2)} EUR"),
 part("Calculate", "Imani spends 700 EUR in Germany. Calculate how many USD she receives when she changes the rest back.", 3,
  [f"Remaining {r(left,2)} EUR (1)", f"{r(left,2)} × 1.05 (1)", f"{r(back,2)} USD (1)"], "D", f"{r(back,2)} USD"),
 part("Show that", "A second bureau charges a fixed fee of 12 USD instead of commission. Show that the commission at the first bureau equals 12 USD when 480 USD is exchanged (to the nearest dollar).", 3,
  ["480 × 0.92 = 441.6 EUR (1)", "2.5% = 11.04 EUR (1)", "11.04 ÷ 0.92 = 12 USD (1)"], "D", "12 USD"),
 part("Justify", "Imani's friend plans to exchange 300 USD. Justify which bureau she should choose.", 3,
  ["Commission bureau cost ≈ 300 × 0.025 = 7.50 USD (1)", "Fixed fee 12 USD is larger (1)", "Choose the commission bureau, since it is cheaper below 480 USD (1)"], "C", "Commission bureau"),
 part("Suggest", "Suggest one reason why the real exchange rate may change during the trip.", 2, ["Rates float with supply and demand / economic events (1)", "So the returning rate would not stay 1.05 (1)"], "C", "Rates float"),
])

# ---------------- 3 water tank linear
V = lambda t: 1200 - 15 * t
Q("Algebra", "EASY", FD,
"A village in a dry region stores drinking water in one tank. The council models the volume V litres in the tank t days after it is filled by V = 1200 − 15t, for 0 ≤ t ≤ 80. Each day, the whole village uses the same amount of water.",
[part("Explain", "State what the numbers 1200 and 15 represent in the model.", 2, ["1200 is the starting volume in litres (1)", "15 is the litres used per day (1)"], "D", "1200 start, 15 L/day"),
 part("Complete", "Find V when t = 10, t = 25 and t = 40.", 3, [f"V(10) = {V(10)} (1)", f"V(25) = {V(25)} (1)", f"V(40) = {V(40)} (1)"], "D", f"{V(10)}, {V(25)}, {V(40)}"),
 part("Calculate", "Find the day on which there are 300 litres left.", 2, ["1200 − 15t = 300 (1)", "t = 60 (1)"], "D", "t = 60"),
 part("Show that", "Show that the tank empties on day 80.", 2, ["1200 − 15t = 0 (1)", "t = 80 (1)"], "D", "t = 80"),
 part("Suggest", "Suggest one limitation of the model.", 2, ["Assumes the same use every day (1)", "Use changes with weather, population or leaks (1)"], "C", "Constant use assumed"),
 part("Justify", "The council orders a tanker as soon as the tank first drops below 400 litres. The delivery takes 10 days. Justify whether the tank will reach 200 litres before the tanker arrives.", 4,
  ["V < 400 gives t > 53.3, so ordered on day 54 (1)", "Arrives on day 64 (1)", "V(64) = 240 litres (1)", "240 > 200, so the tank does not reach 200 litres (1)"], "C", "No: 240 L on day 64"),
 part("Calculate", "Find the gradient of the graph of V against t and explain its sign.", 2, ["Gradient −15 (1)", "Negative because the volume is decreasing (1)"], "D", "−15"),
])

# ---------------- 4 festival tickets
Q("Algebra", "EASY", PCE,
"A street festival offers two ticket plans for its ride area. Plan A costs 5 dollars entry plus 2.50 dollars per ride. Plan B costs 15 dollars entry plus 1.50 dollars per ride. Let n be the number of rides taken by one visitor.",
[part("Formulate", "Write an expression for the total cost of Plan A and of Plan B in terms of n.", 2, ["A = 5 + 2.5n (1)", "B = 15 + 1.5n (1)"], "D", "A = 5 + 2.5n; B = 15 + 1.5n"),
 part("Calculate", "Find the cost of each plan for 6 rides.", 2, ["A = 20 (1)", "B = 24 (1)"], "D", "A $20, B $24"),
 part("Calculate", "Find the number of rides for which both plans cost the same.", 3, ["5 + 2.5n = 15 + 1.5n (1)", "n = 10 (1)", "Cost $30 (1)"], "D", "10 rides, $30"),
 part("State", "Write down the plan that is cheaper for 14 rides and the saving.", 2, ["A = 40, B = 36 (1)", "Plan B cheaper by $4 (1)"], "D", "B by $4"),
 part("Interpret", "Explain what the number 1.5 tells you about Plan B.", 1, ["Each extra ride costs $1.50 (1)"], "D", "$1.50 per ride"),
 part("Justify", "A group of friends usually take between 8 and 12 rides each. Justify which plan you would recommend to them.", 4,
  ["For 8 rides A = 25, B = 27 (1)", "For 12 rides A = 35, B = 33 (1)", "Costs are close; B saves at higher numbers (1)", "Reasoned recommendation, e.g. B if they expect more than 10 rides, A if fewer (1)"], "C", "Depends; break-even at 10"),
 part("State", "State one assumption made in this comparison.", 1, ["Prices stay fixed / no extra fees or discounts (1)"], "C", "Fixed prices"),
])

# ---------------- 5 best fit plants
Q("Statistics and probability", "EASY", SCI,
"A biology club tests how much fertiliser x grams a tomato plant needs. After six weeks the height y centimetres of each plant is measured.\nx | 0 | 2 | 4 | 6 | 8 | 10\ny | 13 | 17 | 19 | 24 | 26 | 31\nThe club draws the line of best fit y = 1.8x + 12.",
[part("Describe", "Describe the correlation between fertiliser and height.", 1, ["Strong positive correlation (1)"], "D", "Strong positive"),
 part("Interpret", "State the meaning of the number 12 and the number 1.8 in the equation.", 2, ["12: predicted height with no fertiliser (1)", "1.8: extra cm per gram of fertiliser (1)"], "D", "12 cm; 1.8 cm/g"),
 part("Calculate", "Use the line to predict the height when 7 grams of fertiliser are used.", 2, ["1.8 × 7 + 12 (1)", "24.6 cm (1)"], "D", "24.6 cm"),
 part("Calculate", "Find the amount of fertiliser that the line predicts for a plant of height 30 cm.", 2, ["1.8x + 12 = 30 (1)", "x = 10 g (1)"], "D", "10 g"),
 part("Calculate", "For x = 6 the measured height is 24 cm. Find the difference between the measured and predicted heights.", 2, ["Predicted = 22.8 (1)", "Difference 1.2 cm (1)"], "D", "1.2 cm"),
 part("Comment", "A club member uses the line to predict the height for 40 grams of fertiliser. Comment on the reliability of this prediction.", 3, ["40 is outside the range 0–10 (extrapolation) (1)", "Prediction would be 84 cm (1)", "Too much fertiliser may harm the plant, so the trend may not continue (1)"], "C", "Unreliable"),
 part("Justify", "The club claims, \"More fertiliser always makes tomato plants grow taller.\" Justify whether the data supports this claim.", 3,
  ["Data show an increase over 0–10 g (1)", "Only six plants and a limited range tested (1)", "Claim says \"always\", which the data cannot show (1)"], "C", "Not fully supported"),
])

# ---------------- 6 cans packaging
Vc = math.pi * 3.5**2 * 11; Vb = 4 * 3 * 7 * 7 * 11 / 7  # placeholder
box_l, box_w, box_h = 28, 21, 11
nc = 4 * 3
Vbox = box_l * box_w * box_h
Vcans = nc * Vc
Q("Geometry and trigonometry", "EASY", GS,
"A company ships 12 cylindrical tins of tomatoes in a cardboard box. Each tin has radius 3.5 cm and height 11 cm. The box is a cuboid, 28 cm long, 21 cm wide and 11 cm high, and the tins stand upright in 4 rows of 3.",
[part("Calculate", "Calculate the volume of one tin. Give your answer to the nearest cm³.", 3, ["V = πr²h (1)", "π × 3.5² × 11 (1)", f"{r(Vc,0)} cm³ (1)"], "D", f"{r(Vc,0)} cm³"),
 part("Calculate", "Calculate the volume of the box.", 1, [f"28 × 21 × 11 = {Vbox} cm³ (1)"], "D", f"{Vbox} cm³"),
 part("Calculate", "Calculate the percentage of the box volume that is filled by tins. Give your answer to 1 decimal place.", 3, [f"12 tins = {r(Vcans,0)} cm³ (1)", f"{r(Vcans,0)} ÷ {Vbox} × 100 (1)", f"{r(Vcans/Vbox*100,1)}% (1)"], "D", f"{r(Vcans/Vbox*100,1)}%"),
 part("Calculate", "Calculate the area of cardboard in the box, ignoring flaps and overlaps.", 2, ["2(28×21 + 28×11 + 21×11) (1)", f"{2*(28*21+28*11+21*11)} cm² (1)"], "D", f"{2*(28*21+28*11+21*11)} cm²"),
 part("Explain", "Explain why the tins cannot fill the whole box.", 1, ["Circles/cylinders leave gaps between them (1)"], "C", "Gaps"),
 part("Suggest", "Suggest one way the company could reduce packaging waste.", 2, ["Valid suggestion, e.g. a box shaped to fit tins / shrink wrap in a tray (1)", "Linked to less cardboard or less space (1)"], "C", "Tray packaging"),
 part("Justify", "The company considers a box that holds 12 tins in 2 rows of 6. Justify whether this box needs more or less cardboard, using calculations.", 4,
  ["Dimensions 42 cm × 14 cm × 11 cm (1)", f"Surface area 2(42×14 + 42×11 + 14×11) = {2*(42*14+42*11+14*11)} cm² (1)", f"Compared with {2*(28*21+28*11+21*11)} cm² (1)", "More cardboard, so the 4 by 3 arrangement is better (1)"], "C", "More cardboard"),
])
# 7 amphitheatre arithmetic seq
a1, d = 18, 4; n = 20
an = a1 + (n - 1) * d; Sn = n * (a1 + an) // 2
Q("Sequences and series", "EASY", PCE,
"An open-air theatre in the shape of a half-circle has seats in rows. The first row has 18 seats and each following row has 4 more seats than the row before. The theatre has 20 rows. A local dance troupe will perform there.",
[part("State", "Write down the number of seats in the second and third rows.", 1, ["22 and 26 (1)"], "D", "22, 26"),
 part("Formulate", "Write an expression for the number of seats in row n.", 2, ["u_n = 18 + 4(n − 1) (1)", "= 4n + 14 (1)"], "D", "4n + 14"),
 part("Calculate", "Find the number of seats in the last row.", 1, [f"{an} (1)"], "D", f"{an}"),
 part("Calculate", "Calculate the total number of seats in the theatre.", 3, ["S = n/2 (first + last) (1)", f"10 × (18 + {an}) (1)", f"{Sn} (1)"], "D", f"{Sn}"),
 part("Calculate", "Tickets cost 12 dollars. Find the income if every seat is sold.", 2, [f"{Sn} × 12 (1)", f"{Sn*12} dollars (1)"], "D", f"{Sn*12} dollars"),
 part("Calculate", "The troupe wants a theatre with at least 1500 seats using the same pattern. Find the smallest number of rows needed.", 3,
  ["S_n = n(2n + 16) ≥ 1500 formed (1)", "Tests n = 23: 1426 (too few); n = 24: 1536 (1)", "24 rows (1)"], "D", "24 rows"),
 part("Justify", "The designer suggests keeping 20 rows but adding 6 seats per row instead of 4. Justify whether this would give at least 1400 seats.", 3,
  ["u_20 = 18 + 19×6 = 132 (1)", "S = 10 × (18 + 132) = 1500 (1)", "1500 ≥ 1400, so yes (1)"], "C", "Yes, 1500 seats"),
])

# ---------------- 8 standard form data
sp = 2.5e8; fsz = 4.6e9  # bits/s , bits
t = fsz / sp
Q("Number", "EASY", SCI,
"A research station uses a satellite link to send data. The link transfers 2.5 × 10⁸ bits every second. A weather data file has a size of 4.6 × 10⁹ bits. A second, older link transfers 8 × 10⁷ bits per second.",
[part("Calculate", "Calculate the time, in seconds, to send the weather file on the satellite link.", 2, ["4.6×10⁹ ÷ 2.5×10⁸ (1)", f"{r(t,1)} seconds (1)"], "D", f"{r(t,1)} s"),
 part("Calculate", "Calculate the time for the older link to send the same file. Give your answer to 3 significant figures.", 2, ["4.6×10⁹ ÷ 8×10⁷ (1)", f"{r(fsz/8e7,1)} seconds (1)"], "D", f"{r(fsz/8e7,1)} s"),
 part("Calculate", "How many times faster is the satellite link than the older link?", 2, ["2.5×10⁸ ÷ 8×10⁷ (1)", "3.125 (accept 3.13) (1)"], "D", "3.125 times"),
 part("Calculate", "The station sends 30 files each day. Find the total data sent per day. Give your answer in standard form.", 2, ["30 × 4.6×10⁹ (1)", "1.38 × 10¹¹ bits (1)"], "D", "1.38 × 10¹¹ bits"),
 part("Calculate", "The satellite link can only be used for 4 hours each day. Calculate the number of whole files it can send in that time.", 3,
  ["4 × 3600 = 14400 s (1)", f"14400 × 2.5×10⁸ = 3.6×10¹² bits (1)", f"3.6×10¹² ÷ 4.6×10⁹ = {3.6e12/4.6e9:.1f}, so 782 files (1)"], "D", "782 files"),
 part("Comment", "Comment on whether 30 files per day is a reasonable load for the link.", 2, ["30 files is far below 782 (1)", "So the link easily copes, with spare capacity (1)"], "C", "Easily copes"),
 part("Suggest", "Suggest one reason why actual transfer times may be longer than calculated.", 2, ["Weather/interference, shared bandwidth, or error correction (1)", "Link speed is not constant (1)"], "C", "Interference"),
 part("Justify", "The station can pay to upgrade the older link to 3 × 10⁸ bits per second. Justify whether it should keep the satellite link.", 3, ["New speed 3×10⁸ > 2.5×10⁸ (1)", "Time = 15.3 s vs 18.4 s (1)", "Conclusion with cost or reliability considered (1)"], "C", "Depends on cost"),
])

# ---------------- 9 cyclist
Q("Algebra", "EASY", OST,
"Kofi cycles from his home to a market and back. Distance is measured from home. He leaves at 8:00 and cycles at a steady speed for 30 minutes to reach a market 9 km away. He stays for 20 minutes, then cycles home at a steady speed, arriving at 9:30.",
[part("Calculate", "Calculate Kofi's speed on the way to the market in km/h.", 2, ["9 km in 0.5 h (1)", "18 km/h (1)"], "D", "18 km/h"),
 part("State", "Write down the time when Kofi leaves the market.", 1, ["8:50 (1)"], "D", "8:50"),
 part("Calculate", "Calculate the time Kofi takes to cycle home and his speed on the way home.", 3, ["Home journey 8:50 to 9:30 = 40 min (1)", "9 ÷ (40/60) (1)", "13.5 km/h (1)"], "D", "40 min; 13.5 km/h"),
 part("Calculate", "Calculate Kofi's average speed for the whole trip, including the stop.", 3, ["Total distance 18 km (1)", "Total time 1.5 h (1)", "12 km/h (1)"], "D", "12 km/h"),
 part("Explain", "Explain why the average speed is lower than both cycling speeds.", 1, ["The 20-minute stop counts as time with no distance (1)"], "C", "Includes stop"),
 part("Formulate", "Write an equation for the distance d km from home t hours after 8:00 for 0 ≤ t ≤ 0.5.", 2, ["d = 18t (1)", "Valid domain / units (1)"], "D", "d = 18t"),
 part("Justify", "Kofi's sister leaves home at 8:30 by bus at 36 km/h along the same road to the market. Justify whether she arrives before Kofi leaves the market.", 3, ["Bus time 9 ÷ 36 = 0.25 h = 15 min (1)", "Arrives 8:45 (1)", "8:45 is before 8:50, so yes (1)"], "C", "Yes: 8:45 vs 8:50"),
])

# ---------------- 10 cumulative frequency clinic
cf = [(10, 8), (20, 25), (30, 52), (40, 74), (50, 86), (60, 90)]
Q("Statistics and probability", "EASY", FD,
"A community clinic wants fair access to care. It recorded the waiting time of 90 patients on one day. The table shows the cumulative frequency.\nWaiting time (minutes), less than | 10 | 20 | 30 | 40 | 50 | 60\nCumulative frequency | 8 | 25 | 52 | 74 | 86 | 90",
[part("Complete", "Write down the number of patients who waited between 20 and 30 minutes.", 1, ["52 − 25 = 27 (1)"], "D", "27"),
 part("Calculate", "Complete the frequency for 40 to 50 minutes and 50 to 60 minutes.", 2, ["12 (1)", "4 (1)"], "D", "12 and 4"),
 part("Estimate", "Use the cumulative frequency graph to estimate the median waiting time. State which value on the cumulative frequency axis you used.", 3, ["Uses 45 (1)", "Interpolates in 20 – 30 class: 20 + (20/27)×10 (1)", "≈ 27.4 minutes (accept 27 – 28) (1)"], "D", "≈ 27.4 minutes"),
 part("Estimate", "Estimate the number of patients who waited more than 45 minutes.", 2, ["Interpolation between 74 at 40 and 86 at 50: 80 at 45 (1)", "90 − 80 = 10 patients (1)"], "D", "10"),
 part("Calculate", "The clinic aims for 80% of patients to wait under 40 minutes. Determine whether the aim was met.", 3, ["74 ÷ 90 (1)", "82.2% (1)", "≥ 80%, so aim met (1)"], "D", "Yes, 82.2%"),
 part("Comment", "Patients who wait over 50 minutes are from the poorest district. Comment on what the clinic should do with this information.", 2, ["Only 4 patients, may be a pattern (1)", "Suggests investigating or adding staff in a way that is fair (1)"], "C", "Investigate"),
 part("Justify", "Another clinic says, \"The median is a better measure of waiting time than the maximum.\" Justify this statement.", 3, ["Median is not affected by extreme values (1)", "Maximum depends on one patient (1)", "Median represents the typical patient (1)"], "C", "Median is typical"),
])

# ---------------- 11 ramp trig
import math as m
h = 0.9; ang = 4.8
L = h / m.sin(m.radians(ang)); base = h / m.tan(m.radians(ang))
Q("Geometry and trigonometry", "EASY", FD,
"A public library is building a wheelchair ramp to a doorway that is 0.9 m above the ground. Accessibility rules say that the ramp must rise at an angle of at most 4.8° above the horizontal. The ramp is a straight slope, with a flat landing at the top.",
[part("Calculate", "Calculate the minimum length of the sloping surface of the ramp. Give your answer to 2 decimal places.", 3, ["sin 4.8° = 0.9 ÷ L (1)", "L = 0.9 ÷ sin 4.8° (1)", f"{r(L,2)} m (1)"], "D", f"{r(L,2)} m"),
 part("Calculate", "Calculate the horizontal distance from the bottom of the ramp to the wall.", 3, ["tan 4.8° = 0.9 ÷ x (1)", "x = 0.9 ÷ tan 4.8° (1)", f"{r(base,2)} m (1)"], "D", f"{r(base,2)} m"),
 part("Calculate", "The ramp is 1.5 m wide. Calculate the volume of the concrete in the triangular prism that forms the ramp.", 3, ["V = ½ × base × height × width (1)", f"½ × {r(base,2)} × 0.9 × 1.5 (1)", f"{r(0.5*r(base,2)*0.9*1.5,2)} m³ (1)"], "D", f"{r(0.5*r(base,2)*0.9*1.5,2)} m³"),
 part("Calculate", "The designer has only 9 m of horizontal space. Calculate the angle of the ramp if it fits exactly into 9 m.", 2, ["tan θ = 0.9 ÷ 9 (1)", "5.7° (1)"], "D", "5.7°"),
 part("State", "State whether this ramp meets the rule.", 1, ["No, 5.7° is above 4.8° (1)"], "D", "No"),
 part("Justify", "Suggest and justify a change that allows the ramp to meet the rule in 9 m of space.", 3, ["Idea e.g. add a landing and turn the ramp / raise nothing / switch-back (1)", "Reduces the angle or lengthens the slope (1)", "Link to rule or calculation (1)"], "C", "Switchback ramp"),
 part("Comment", "Explain why accessibility rules limit the angle of ramps.", 1, ["Steeper ramps are hard for wheelchair users to climb safely (1)"], "C", "Safety"),
])

# ---------------- 12 data plan inequality
cost75 = 20 + 4 * (7.5 - 5)
Q("Algebra", "EASY", IR,
"Mei is choosing a mobile data plan. Plan X costs 20 dollars per month and includes 5 GB of data. Each extra GB beyond 5 GB costs 4 dollars. Plan Y costs a fixed 34 dollars per month with unlimited data. Let g be the number of GB Mei uses in a month, with g > 5.",
[part("Formulate", "Write an expression for the monthly cost of Plan X in dollars.", 2, ["Extra data = g − 5 (1)", "C = 20 + 4(g − 5) (accept 4g) (1)"], "D", "C = 20 + 4(g − 5) = 4g"),
 part("Calculate", "Find the cost of Plan X when Mei uses 7.5 GB.", 1, [f"{cost75} dollars (1)"], "D", f"{cost75} dollars"),
 part("Solve", "Mei has a budget of 35 dollars. Solve an inequality to find the greatest amount of data she can use on Plan X.", 3, ["20 + 4(g − 5) ≤ 35 (1)", "4g ≤ 35 (1)", "g ≤ 8.75 GB (1)"], "D", "8.75 GB"),
 part("Calculate", "Find the amount of data at which Plan X and Plan Y cost the same.", 2, ["4g = 34 (1)", "g = 8.5 GB (1)"], "D", "8.5 GB"),
 part("Select", "Select the statement that is true. A: Plan X is cheaper for all values of g. B: Plan X is cheaper when g < 8.5. C: Plan Y is cheaper when g < 8.5. D: Both plans always cost the same. Give a reason for your choice.", 2, ["B (1)", "Plan X cost 4g is below 34 when g < 8.5 (1)"], "C", "B"),
 part("Justify", "Mei uses 6, 7, 9 and 10 GB in four consecutive months. Justify which plan is cheaper overall.", 4, ["Plan X costs 24 + 28 + 36 + 40 = 128 (1)", "Plan Y costs 4 × 34 = 136 (1)", "X is cheaper by 8 dollars (1)", "Conclusion, noting the risk of higher use (1)"], "C", "X, 128 vs 136"),
 part("Suggest", "Suggest one factor, other than cost, that Mei should consider.", 1, ["e.g. network coverage or contract length (1)"], "C", "Coverage"),
])

# ---------------- 13 battery
cap = lambda n: 4300 * 0.85 ** n
nn = math.log(0.6) / math.log(0.85)
Q("Functions and graphs", "MEDIUM", GS,
"Phone batteries lose capacity as they age. A manufacturer models the capacity C in mAh of a certain battery after n years by C = 4300 × 0.85ⁿ. A phone is thought to need a battery replacement when the capacity drops below 60% of the original. Reducing electronic waste is a goal for the company.",
[part("State", "Write down the initial capacity and the percentage lost each year.", 2, ["4300 mAh (1)", "15% (1)"], "D", "4300 mAh; 15%"),
 part("Calculate", "Calculate the capacity after 3 years, to the nearest mAh.", 2, ["4300 × 0.85³ (1)", f"{r(cap(3),0)} mAh (1)"], "D", f"{r(cap(3),0)} mAh"),
 part("Complete", "Find the capacity after 1, 2, 4 and 5 years, to the nearest mAh.", 2, [f"{r(cap(1),0)} and {r(cap(2),0)} (1)", f"{r(cap(4),0)} and {r(cap(5),0)} (1)"], "D", f"{r(cap(1),0)}, {r(cap(2),0)}, {r(cap(4),0)}, {r(cap(5),0)}"),
 part("Calculate", "Use the table of values to find the first whole year in which a replacement is needed. Show your working.", 3, ["60% of 4300 = 2580 mAh (1)", f"C(3) = {r(cap(3),0)} (above), C(4) = {r(cap(4),0)} (1)", "Year 4 (1)"], "D", "Year 4"),
 part("Calculate", "Solve 4300 × 0.85ⁿ = 2580 to find the exact time in years, to 2 decimal places.", 2, ["n = log 0.6 ÷ log 0.85 (1)", f"{r(nn,2)} years (1)"], "D", f"{r(nn,2)} years"),
 part("Comment", "Comment on one limitation of the exponential model.", 2, ["Battery wear depends on charging habits and temperature (1)", "Model assumes a constant percentage loss each year (1)"], "C", "Constant rate assumed"),
 part("Justify", "The company says: \"Our batteries last at least three years before replacement.\" Justify whether the model supports this statement.", 3, ["C(3) above 2580 (1)", f"{r(nn,2)} > 3 years (1)", "Statement is supported by the model (1)"], "C", "Supported: 3.14 years"),
])

# ---------------- 14 microfinance loan
P = 2000
comp = P * 1.01 ** 18; simp = P * (1 + 0.14 * 1.5)
Q("Number", "MEDIUM", FD,
"A woman starting a small bakery borrows 2000 dollars. Lender A charges 12% annual interest compounded monthly (1% each month), and charges no repayments until the loan ends after 18 months. Lender B, a community group, charges 14% simple interest per year for the 18 months.",
[part("Calculate", "Calculate the amount to repay to Lender A after 18 months, to the nearest dollar.", 3, ["2000 × 1.01^18 (1)", f"{comp:.2f} (1)", f"{r(comp,0)} dollars (1)"], "D", f"{r(comp,0)} dollars"),
 part("Calculate", "Calculate the amount to repay to Lender B after 18 months.", 3, ["Interest = 2000 × 0.14 × 1.5 (1)", f"{r(P*0.14*1.5,0)} dollars (1)", f"Total {r(simp,0)} dollars (1)"], "D", f"{r(simp,0)} dollars"),
 part("State", "State which lender is cheaper and by how much, to the nearest dollar.", 2, ["Lender A (1)", f"{r(simp-comp,0)} dollars (1)"], "D", f"A by about {r(simp-comp,0)} dollars"),
 part("Calculate", "Find the percentage increase in the amount owed to Lender A over the 18 months, to 1 decimal place.", 2, [f"({comp:.2f} − 2000) ÷ 2000 (1)", f"{r((comp/P-1)*100,1)}% (1)"], "D", f"{r((comp/P-1)*100,1)}%"),
 part("Explain", "Explain why 12% annual interest compounded monthly is not the same as 12% simple interest.", 2, ["Interest is added to the balance each month (1)", "Later interest is earned on previous interest (1)"], "C", "Interest on interest"),
 part("Calculate", "Lender B's loan lasts 3 years instead. Show that the amount owed to Lender A is then more than the amount owed to Lender B.", 3, [f"A: 2000 × 1.01^36 = {2000*1.01**36:.2f} (1)", f"B: 2000 × (1 + 0.14×3) = {2000*(1+0.14*3):.0f} (1)", "A is larger (1)"], "D", f"{r(2000*1.01**36,0)} vs {2000*(1+0.14*3):.0f}"),
 part("Justify", "Justify which lender she should choose if she expects to repay after 18 months, and one reason she might choose the other.", 3, ["Lender A cheaper by figure above (1)", "Lender B is a community group: perhaps flexible/trust (1)", "Consistent final decision (1)"], "C", "Lender A on cost"),
])

# ---------------- 15 stopping distance quadratic
d_ = lambda v: 0.2 * v + 0.006 * v * v
vv = (-0.2 + math.sqrt(0.04 + 4 * 0.006 * 30)) / (2 * 0.006)
Q("Functions and graphs", "MEDIUM", SCI,
"An engineer designs the braking system of an autonomous bus. She models the stopping distance d metres at speed v km/h by d = 0.2v + 0.006v². The bus must be able to stop within the 30 m gap that its sensors detect in a school zone.",
[part("Calculate", "Find the stopping distance at 30 km/h and at 50 km/h.", 2, [f"{r(d_(30),1)} m (1)", f"{r(d_(50),1)} m (1)"], "D", f"{r(d_(30),1)} m; {r(d_(50),1)} m"),
 part("Calculate", "By what percentage does the stopping distance increase when the speed rises from 30 km/h to 50 km/h?", 2, [f"({r(d_(50),1)} − {r(d_(30),1)}) ÷ {r(d_(30),1)} (1)", f"{r((d_(50)/d_(30)-1)*100,0)}% (1)"], "D", f"{r((d_(50)/d_(30)-1)*100,0)}%"),
 part("Show that", "Show that the stopping distance is 30 m when 0.006v² + 0.2v − 30 = 0.", 1, ["Set d = 30 and rearrange (1)"], "D", "Rearranged"),
 part("Solve", "Solve the equation in part (c) to find the greatest speed, to 1 decimal place, at which the bus can stop within 30 m.", 3, ["Formula with a = 0.006, b = 0.2, c = −30 (1)", "v = (−0.2 + √0.76) ÷ 0.012 (1)", f"{r(vv,1)} km/h (negative root rejected) (1)"], "D", f"{r(vv,1)} km/h"),
 part("Explain", "Explain why the negative solution is rejected.", 1, ["Speed cannot be negative (1)"], "C", "Speed ≥ 0"),
 part("Interpret", "Explain why the stopping distance is not directly proportional to speed.", 2, ["v² term means distance grows faster than speed (1)", "Doubling speed more than doubles distance (1)"], "C", "v² term"),
 part("Justify", "The school zone speed limit is 40 km/h. Justify whether the bus can safely stop within the 30 m gap at this limit.", 3, [f"d(40) = {r(d_(40),1)} m (1)", f"{r(d_(40),1)} < 30 (1)", "Yes, with a margin of 12.4 m (accept ECF) (1)"], "C", f"Yes: {r(d_(40),1)} m"),
 part("Suggest", "Suggest one real-life factor that would make the true stopping distance longer than the model predicts.", 1, ["Wet road / worn brakes / heavy load (1)"], "C", "Wet road"),
])

# ---------------- 16 fountain
hf = lambda x: 0.6 + 4 * x - 0.8 * x * x
land = (4 + math.sqrt(16 + 4 * 0.8 * 0.6)) / 1.6
x1 = (4 - math.sqrt(16 - 4 * 0.8 * 3.4)) / 1.6; x2 = (4 + math.sqrt(16 - 4 * 0.8 * 3.4)) / 1.6
Q("Functions and graphs", "MEDIUM", PCE,
"For a cultural festival, a town square has a fountain whose jet of water leaves a nozzle and falls into a pool. The height h metres of the water at a horizontal distance x metres from the nozzle is modelled by h = 0.6 + 4x − 0.8x². A performer will stand 4.5 m from the nozzle.",
[part("State", "Write down the height of the nozzle above the ground.", 1, ["0.6 m (1)"], "D", "0.6 m"),
 part("Calculate", "Find the height of the jet at x = 1.", 1, [f"{r(hf(1),1)} m (1)"], "D", f"{r(hf(1),1)} m"),
 part("Calculate", "Find the maximum height of the jet and the horizontal distance at which it occurs.", 3, ["Axis of symmetry x = 4 ÷ (2×0.8) (1)", "x = 2.5 m (1)", f"h = {r(hf(2.5),1)} m (1)"], "D", f"{r(hf(2.5),1)} m at x = 2.5 m"),
 part("Calculate", "Find the distance from the nozzle at which the water lands in the pool (h = 0). Give your answer to 2 decimal places.", 3, ["0.8x² − 4x − 0.6 = 0 (1)", "Quadratic formula substitution (1)", f"x = {r(land,2)} m (1)"], "D", f"{r(land,2)} m"),
 part("Calculate", "Find the values of x, to 2 decimal places, for which the jet is higher than 4 m.", 3, ["0.8x² − 4x + 3.4 = 0 (1)", f"x = {r(x1,2)} and x = {r(x2,2)} (1)", f"{r(x1,2)} < x < {r(x2,2)} (1)"], "D", f"{r(x1,2)} < x < {r(x2,2)}"),
 part("Justify", "The performer is 1.8 m tall and stands 4.5 m from the nozzle. Justify whether the performer will get wet.", 3, [f"h(4.5) = {r(hf(4.5),1)} m (1)", f"{r(hf(4.5),1)} > 1.8 (1)", "The jet is above head height at the performer's position, so the performer is not hit (1)"], "C", "Water above 1.8 m: dry"),
 part("Suggest", "Suggest one reason why the real jet may differ from the model on a windy day.", 2, ["Wind pushes the water sideways (1)", "Landing distance and shape change (1)"], "C", "Wind"),
])

# ---------------- 17 tide
ht = lambda t: 3.1 + 2.4 * math.sin(math.radians(30 * t))
al = math.degrees(math.asin(0.9 / 2.4)); t1 = al / 30; t2 = 6 - t1
Q("Functions and graphs", "MEDIUM", OST,
"The depth h metres of water at the entrance of a harbour is modelled by h = 3.1 + 2.4 sin(30t), where t is the number of hours after midnight and the angle is in degrees. A cargo ship needs a depth of at least 4 m to enter the harbour channel safely.",
[part("State", "Write down the maximum and minimum depths of water in the model.", 2, ["Maximum 5.5 m (1)", "Minimum 0.7 m (1)"], "D", "5.5 m; 0.7 m"),
 part("Calculate", "Find the time between two consecutive high tides.", 2, ["Period = 360 ÷ 30 (1)", "12 hours (1)"], "D", "12 hours"),
 part("Calculate", "Find the depth of water at 02:00.", 2, ["3.1 + 2.4 sin 60° (1)", f"{r(ht(2),2)} m (1)"], "D", f"{r(ht(2),2)} m"),
 part("Calculate", "At what time does the first high tide occur?", 1, ["t = 3, which is 03:00 (1)"], "D", "03:00"),
 part("Solve", "Solve 3.1 + 2.4 sin(30t) = 4 for 0 ≤ t ≤ 6 to find the two times when the depth is 4 m. Give times to 2 decimal places.", 4, ["sin(30t) = 0.375 (1)", f"30t = {r(al,1)}° (1)", f"t = {r(t1,2)} (1)", f"Second solution 180° − {r(al,1)}° gives t = {r(t2,2)} (1)"], "D", f"t = {r(t1,2)} and t = {r(t2,2)}"),
 part("Calculate", "Find the length of time, in hours and minutes, for which the depth exceeds 4 m in this first tide.", 2, [f"{r(t2,2)} − {r(t1,2)} ≈ {r(t2-t1,2)} h (accept 4.53 or 4.54) (1)", f"{int((t2-t1)*60)} min approx: 4 h {round(((t2-t1)-4)*60)} min (1)"], "D", f"4 h {round(((t2-t1)-4)*60)} min"),
 part("Justify", "The ship's crossing of the channel takes 4 hours and 40 minutes and needs at least 4 m of water throughout. Justify whether the crossing can be made safely during this first tide.", 3, [f"Safe window is {r(t2-t1,2)} h (1)", "Crossing needs 4.67 h (1)", "4.67 > 4.53, so it cannot be completed safely (1)"], "C", "No"),
 part("Suggest", "Suggest one reason why the real depth might differ from the model.", 1, ["Weather / air pressure / seasonal tides (1)"], "C", "Weather"),
])

# ---------------- 18 commute box plot
Q("Statistics and probability", "MEDIUM", GS,
"Two schools, one in a city centre (School A) and one in a rural area (School B), surveyed students on the length of their journey to school in minutes. The five-number summaries are shown.\nSchool | Minimum | Lower quartile | Median | Upper quartile | Maximum\nA | 5 | 12 | 20 | 28 | 55\nB | 4 | 10 | 16 | 35 | 48\nEach school surveyed 240 students. An outlier is any value above Q3 + 1.5 × IQR.",
[part("Calculate", "Find the interquartile range for each school.", 2, ["A: 16 (1)", "B: 25 (1)"], "D", "A 16; B 25"),
 part("Calculate", "Find the range for each school.", 2, ["A: 50 (1)", "B: 44 (1)"], "D", "A 50; B 44"),
 part("Calculate", "Show that the maximum for School A is an outlier but that School B has no outlier.", 3, ["A: 28 + 1.5×16 = 52 (1)", "55 > 52, so outlier (1)", "B: 35 + 37.5 = 72.5 > 48, no outlier (1)"], "D", "A outlier; B none"),
 part("Estimate", "Estimate the number of students in School B whose journey is longer than 35 minutes.", 2, ["25% of 240 (1)", "60 students (1)"], "D", "60"),
 part("State", "State which school has the more consistent journey times and give a reason using a statistic.", 2, ["School A (1)", "IQR 16 is less than 25 (1)"], "D", "A, smaller IQR"),
 part("Compare", "Compare the journey times of the two schools using the median and the spread.", 3, ["Median A 20 > B 16 (1)", "B has larger IQR / spread of upper half (1)", "Conclusion in context, e.g. typical journey shorter at B but some very long (1)"], "C", "B shorter median, A more consistent"),
 part("Justify", "A transport planner says, \"Both schools need extra bus routes.\" Justify one policy choice based on the data.", 3, ["Chooses a school or both (1)", "Uses upper quartile 35 min at B (a quarter above) or the outlier at A (1)", "Reasoned conclusion (1)"], "C", "B upper quartile"),
])

# ---------------- 19 packaging
Vb = 1000; sa_cub = 2 * (8 * 8 + 2 * 8 * (1000 / 64))
hcy = 1000 / (math.pi * 16); sa_cyl = 2 * math.pi * 16 + 2 * math.pi * 4 * hcy
cost = lambda a: a * 0.0012
Q("Geometry and trigonometry", "MEDIUM", GS,
"A juice company wants to reduce the card it uses for one-litre cartons (1 litre = 1000 cm³). Design 1 is a square-based cuboid with a base of 8 cm by 8 cm. Design 2 is a closed cylinder with radius 4 cm. Card costs 0.0012 dollars per cm², and both designs must hold exactly 1000 cm³.",
[part("Calculate", "Find the height of Design 1.", 2, ["8 × 8 × h = 1000 (1)", "h = 15.625 cm (1)"], "D", "15.625 cm"),
 part("Calculate", "Find the total surface area of Design 1.", 3, ["Base and top 2 × 64 = 128 (1)", "Sides 4 × 8 × 15.625 = 500 (1)", "628 cm² (1)"], "D", "628 cm²"),
 part("Calculate", "Find the height of Design 2 to 2 decimal places.", 2, ["π × 4² × h = 1000 (1)", f"h = {r(hcy,2)} cm (1)"], "D", f"{r(hcy,2)} cm"),
 part("Calculate", "Find the total surface area of Design 2 to 1 decimal place.", 3, ["2πr² = 100.5 (1)", f"2πrh = {r(2*math.pi*4*hcy,1)} (1)", f"{r(sa_cyl,1)} cm² (1)"], "D", f"{r(sa_cyl,1)} cm²"),
 part("Calculate", "The company makes 500 000 cartons a year. Find the annual saving in card cost by using Design 2 rather than Design 1.", 3, [f"Saving per carton {r(sa_cub-sa_cyl,1)} cm² (1)", f"× 0.0012 × 500000 (1)", f"{r((sa_cub-sa_cyl)*0.0012*500000,0)} dollars (accept ± 50) (1)"], "D", f"About {r((sa_cub-sa_cyl)*0.0012*500000,0)} dollars"),
 part("Suggest", "Suggest one practical reason why the company might still choose the cuboid.", 2, ["Cuboids stack/pack with no gaps in boxes or are easier to print/grip (1)", "Explained link to storage/transport (1)"], "C", "Packs without gaps"),
 part("Justify", "Justify which design you would recommend to the company.", 3, ["Compares surface area/cost (1)", "Mentions sustainability or cost saving (1)", "Considers one practical factor and gives a conclusion (1)"], "C", "Cylinder on material; cuboid on packing"),
])

# ---------------- 20 stadium drinks line through two points
yl = lambda x: 10 * x + 20
Q("Statistics and probability", "MEDIUM", PCE,
"At a football stadium, the number y of cold drinks sold during a match depends on the temperature x °C. Vendors draw a line of best fit on a scatter graph. The line passes through the points (10, 120) and (30, 320). The matches in the data all took place when the temperature was between 8 °C and 34 °C.",
[part("Calculate", "Find the gradient of the line of best fit.", 2, ["(320 − 120) ÷ (30 − 10) (1)", "10 (1)"], "D", "10"),
 part("Formulate", "Find the equation of the line in the form y = mx + c.", 2, ["y − 120 = 10(x − 10) or c from substitution (1)", "y = 10x + 20 (1)"], "D", "y = 10x + 20"),
 part("Interpret", "State what the gradient tells the vendors about drink sales.", 1, ["Each 1 °C rise adds about 10 drinks (1)"], "D", "10 drinks per °C"),
 part("Calculate", "Predict the number of drinks sold on a day with a temperature of 27 °C.", 2, ["10 × 27 + 20 (1)", "290 (1)"], "D", "290"),
 part("Calculate", "On one day the vendors sold 410 drinks. Find the temperature predicted by the line.", 2, ["10x + 20 = 410 (1)", "39 °C (1)"], "D", "39 °C"),
 part("Comment", "Comment on the reliability of your answer to part (e).", 2, ["39 is outside the 8–34 °C range of the data (extrapolation) (1)", "Sales may level off in extreme heat or stock may run out (1)"], "C", "Extrapolation"),
 part("Interpret", "Explain the meaning of the value 20 in the equation, and say whether it makes sense.", 2, ["Predicted sales at 0 °C (1)", "Plausible but outside the data so less reliable (1)"], "C", "Sales at 0 °C"),
 part("Justify", "The vendors have 300 drinks in stock and the forecast is 28 °C. Justify whether they should order more.", 3, ["10 × 28 + 20 = 300 (1)", "Stock exactly equals prediction, no buffer (1)", "Recommends ordering extra, since the model is only an estimate (1)"], "C", "Order extra"),
])

# ---------------- 21 viral geometric
sh = [5 * 3 ** i for i in range(4)]
Sn = lambda n: 5 * (3 ** n - 1) // 2
n12 = next(n for n in range(1, 30) if Sn(n) > 1e6)
Q("Sequences and series", "MEDIUM", IR,
"A student posts a video online. In the first hour 5 people share it. In each following hour, the number of new shares is three times the number of new shares in the previous hour. Let u_n be the number of new shares in hour n.",
[part("State", "Write down the number of new shares in each of the first four hours.", 1, [f"{sh[0]}, {sh[1]}, {sh[2]}, {sh[3]} (1)"], "D", f"{sh}"),
 part("Formulate", "Write a formula for u_n, and find the number of new shares in hour 8.", 3, ["u_n = 5 × 3^(n−1) (1)", "u_8 = 5 × 3⁷ (1)", f"{5*3**7} (1)"], "D", f"u_n = 5·3^(n−1); {5*3**7}"),
 part("Calculate", "Find the total number of shares after 8 hours.", 3, ["S_n = 5(3ⁿ − 1) ÷ (3 − 1) (1)", "5 × 6560 ÷ 2 (1)", f"{Sn(8)} (1)"], "D", f"{Sn(8)}"),
 part("Calculate", "Find the first hour in which the total number of shares exceeds one million.", 3, ["5(3ⁿ − 1) ÷ 2 > 1 000 000 (1)", f"n = 11 gives {Sn(11)} (too small) (1)", f"n = {n12} gives {Sn(n12)} (1)"], "D", f"Hour {n12}"),
 part("Compare", "A second model says the video gets a constant 2500 new shares each hour. Find the total after 9 hours in each model.", 3, [f"Constant: 22500 (1)", f"Geometric: {Sn(9)} (1)", "Geometric model is much larger (1)"], "D", f"{Sn(9)} vs 22500"),
 part("Suggest", "Suggest one reason why the geometric model cannot continue indefinitely.", 2, ["The number of people online is finite (1)", "Interest fades / audience overlaps (1)"], "C", "Finite audience"),
 part("Justify", "Justify which model is more realistic for the first 3 hours, giving a reason.", 3, ["Choose a model (1)", "Evidence: viral spreading multiplies as each sharer reaches new people (1)", "Acknowledge which fits later times (1)"], "C", "Geometric early on"),
])

# ---------------- 22 simultaneous charity credits
Q("Algebra", "MEDIUM", FD,
"A food bank gives volunteers credits that can be exchanged for groceries. Credits are given for each hour of volunteering and for each food item collected. Ana did 3 hours and collected 4 items and earned 36 credits. Ben did 5 hours and collected 2 items and earned 46 credits. A rival charity gives 6 credits per hour and 5 credits per item.",
[part("Formulate", "Let x be the credits per hour and y the credits per item. Write two equations.", 2, ["3x + 4y = 36 (1)", "5x + 2y = 46 (1)"], "D", "3x+4y=36; 5x+2y=46"),
 part("Solve", "Solve the equations to find x and y.", 4, ["Doubling second: 10x + 4y = 92 (1)", "Subtract: 7x = 56 (1)", "x = 8 (1)", "y = 3 (1)"], "D", "x = 8, y = 3"),
 part("Calculate", "Sam volunteers for 7 hours and collects 4 items. Find the credits Sam earns at the food bank and at the rival charity.", 3, ["Food bank 56 + 12 = 68 (1)", "Rival 42 + 20 = 62 (1)", "Both values correct (1)"], "D", "68; 62"),
 part("Calculate", "Lee volunteers for 2 hours and collects 10 items. Find the credits earned at each organisation.", 2, ["Food bank 16 + 30 = 46 (1)", "Rival 12 + 50 = 62 (1)"], "D", "46; 62"),
 part("Compare", "Compare the two organisations' credit schemes in terms of what they reward.", 2, ["Food bank rewards time more (8 vs 6 per hour) (1)", "Rival rewards collecting items more (5 vs 3) (1)"], "C", "FB rewards time; rival items"),
 part("Justify", "A new volunteer is able to give mostly time (several hours) and cannot carry many items. Justify which organisation she should choose.", 3, ["Chooses food bank (1)", "8 > 6 credits per hour (1)", "Example calculation, e.g. 6 hours, 1 item: 51 vs 41 (1)"], "C", "Food bank"),
])
# ---------------- 23 drone bearings
A = (0, 0)
B = (3.2 * math.sin(math.radians(60)), 3.2 * math.cos(math.radians(60)))
C = (B[0] + 2.1 * math.sin(math.radians(130)), B[1] + 2.1 * math.cos(math.radians(130)))
AC = math.sqrt(3.2 ** 2 + 2.1 ** 2 - 2 * 3.2 * 2.1 * math.cos(math.radians(110)))
angA = math.degrees(math.asin(2.1 * math.sin(math.radians(110)) / AC))
brg = (math.degrees(math.atan2(C[0], C[1]))) % 360
area = 0.5 * 3.2 * 2.1 * math.sin(math.radians(110))
Q("Geometry and trigonometry", "MEDIUM", OST,
"A drone surveys a coastline. It flies from A to B, a distance of 3.2 km, on a bearing of 060°. It then flies from B to C, a distance of 2.1 km, on a bearing of 130°. Finally it flies straight back from C to A.",
[part("Show that", "Show that angle ABC is 110°.", 2, ["Bearing of A from B is 240° (1)", "240° − 130° = 110° (1)"], "D", "110°"),
 part("Calculate", "Calculate the length AC to 2 decimal places.", 3, ["Cosine rule AC² = 3.2² + 2.1² − 2(3.2)(2.1)cos 110° (1)", f"AC² = {AC**2:.2f} (1)", f"AC = {r(AC,2)} km (1)"], "D", f"{r(AC,2)} km"),
 part("Calculate", "Calculate angle BAC, to 1 decimal place.", 3, ["Sine rule sin A ÷ 2.1 = sin 110° ÷ AC (1)", "sin A = 2.1 sin 110° ÷ AC (1)", f"A = {r(angA,1)}° (1)"], "D", f"{r(angA,1)}°"),
 part("Calculate", "Find the bearing on which the drone must fly from C to A, to the nearest degree.", 3, [f"Bearing of C from A = 60° + {r(angA,1)}° = {r(60+angA,1)}° (1)", "Back bearing is +180° (1)", f"{r((60+angA+180)%360,0)}° (1)"], "D", f"{r((60+angA+180)%360,0)}°"),
 part("Calculate", "Calculate the area enclosed by the flight path, to 1 decimal place.", 2, ["½ × 3.2 × 2.1 × sin 110° (1)", f"{r(area,1)} km² (1)"], "D", f"{r(area,1)} km²"),
 part("Calculate", "The drone flies at 40 km/h and has battery for 16 minutes of flight. Determine whether it can complete the route.", 3, [f"Total distance {r(3.2+2.1+AC,2)} km (1)", f"Time = {r((3.2+2.1+AC)/40*60,1)} minutes (1)", "14.5 is less than 16 minutes, so the route can be completed (1)"], "D", "Yes, about 14.5 min"),
 part("Justify", "The pilot wants a safety margin of 25% of the battery time. Justify whether the route still meets this requirement.", 2, ["Usable time 75% of 16 = 12 minutes (1)", "Route time 14.5 min is more than 12, so it fails the requirement (1)"], "C", "No: 14.5 > 12"),
])

# ---------------- 24 recycling tree
p1 = 0.7; pc = 0.85; pn = 0.4
both = p1 * pc; one = p1 * (1 - pc) + (1 - p1) * pn; w2 = both + (1 - p1) * pn
cond = both / w2
Q("Statistics and probability", "MEDIUM", GS,
"A city starts a recycling campaign. Each household is checked in two consecutive weeks to see whether its bin was sorted correctly. In week 1 the probability that a bin is sorted correctly is 0.7. If it was sorted correctly in week 1, the probability that it is sorted correctly in week 2 is 0.85. If it was not sorted correctly in week 1, this probability is 0.4.",
[part("State", "State the probability that a bin is sorted correctly and the probability it is not sorted correctly in week 2, given it was NOT sorted correctly in week 1.", 2, ["Correct 0.4 (1)", "Not correct 0.6 (1)"], "D", "0.4; 0.6"),
 part("Calculate", "Find the probability that a household sorts correctly in both weeks.", 2, ["0.7 × 0.85 (1)", f"{r(both,3)} (1)"], "D", f"{r(both,3)}"),
 part("Calculate", "Find the probability that a household sorts correctly in exactly one of the two weeks.", 3, ["0.7 × 0.15 = 0.105 (1)", "0.3 × 0.4 = 0.12 (1)", f"{r(one,3)} (1)"], "D", f"{r(one,3)}"),
 part("Calculate", "Find the probability that a household sorts correctly in at least one of the two weeks.", 2, ["1 − 0.3 × 0.6 (1)", "0.82 (1)"], "D", "0.82"),
 part("Calculate", "There are 600 households. Estimate how many sort correctly in week 2.", 3, [f"P(correct in week 2) = {r(both,3)} + 0.12 (1)", f"= {r(w2,3)} (1)", f"{r(600*w2,0)} households (1)"], "D", f"{r(600*w2,0)}"),
 part("Calculate", "A bin is found to be sorted correctly in week 2. Find the probability that it was also correct in week 1, to 3 decimal places.", 3, ["Conditional probability, numerator 0.595 (1)", "Denominator 0.715 (1)", f"{r(cond,3)} (1)"], "D", f"{r(cond,3)}"),
 part("Justify", "The council says the campaign is working because the proportion sorting correctly rose from week 1 to week 2. Justify whether the data support this claim.", 3, ["Week 1 0.7, week 2 0.715 (1)", "Increase is small (1)", "Only two weeks and an estimate, so conclusion is weak; also the same households (1)"], "C", "Weak support"),
])

# ---------------- 25 half-life
C0 = 80
conc = lambda t: C0 * 0.5 ** (t / 6)
tt = 6 * math.log(5 / 80) / math.log(0.5)
tmin = 6 * math.log(20 / 80) / math.log(0.5)
tx = 6 * math.log(10 / 80) / math.log(0.5)
Q("Functions and graphs", "HARD", SCI,
"A patient is given a medicine and the concentration in the blood is modelled by C = 80 × 0.5^(t/6), where C is in mg per litre and t is the time in hours since the dose. The medicine is effective only while C is at least 20 mg per litre. The body is considered to have cleared the medicine once C falls to 5 mg per litre.",
[part("State", "Write down the half-life of the medicine.", 1, ["6 hours (1)"], "D", "6 hours"),
 part("Calculate", "Calculate the concentration after 15 hours, to 1 decimal place.", 2, ["80 × 0.5^(15/6) (1)", f"{r(conc(15),1)} mg/L (1)"], "D", f"{r(conc(15),1)} mg/L"),
 part("Calculate", "Calculate how many hours it takes for the concentration to fall to 20 mg per litre.", 3, ["0.5^(t/6) = 0.25 (1)", "t/6 = 2 (1)", "t = 12 hours (1)"], "D", "12 hours"),
 part("Calculate", "Calculate the time for the concentration to fall to 5 mg per litre.", 3, ["0.5^(t/6) = 1/16 (1)", "t/6 = 4 (1)", f"t = {r(tt,0)} hours (1)"], "D", f"{r(tt,0)} hours"),
 part("Calculate", "Another medicine has the concentration C = 80 × 0.7ᵗ. Solve to find when it falls to 20 mg per litre, to 2 decimal places.", 3, ["0.7ᵗ = 0.25 (1)", "t = ln 0.25 ÷ ln 0.7 (1)", f"{r(math.log(0.25)/math.log(0.7),2)} hours (1)"], "D", f"{r(math.log(0.25)/math.log(0.7),2)} hours"),
 part("Compare", "Compare how quickly the two medicines lose effectiveness, and state which lasts longer.", 2, ["First 12 h vs second 3.89 h (1)", "First medicine lasts longer (1)"], "C", "First lasts longer"),
 part("Evaluate", "The patient takes a second dose after 12 hours, which adds 80 mg per litre to whatever concentration remains. Evaluate whether the concentration just before the second dose is high enough to remain effective, and state one limitation of the model.", 4, ["Concentration at 12 h is 20 (1)", "20 ≥ 20 so just effective (1)", "Just after second dose 20 + 80 = 100 (1)", "Limitation e.g. rate of removal depends on the patient (1)"], "C", "Just effective at 20 mg/L"),
])

# ---------------- 26 garden fence optimisation
Aw = lambda x: x * (60 - 2 * x)
Q("Algebra", "HARD", FD,
"A community group has 60 m of fencing to make a rectangular vegetable garden for local families. One side of the garden is against a wall and needs no fence. The two sides at right angles to the wall each have length x metres, and the side parallel to the wall has length (60 − 2x) metres.",
[part("Calculate", "Find the area of the garden when x = 10.", 2, ["10 × (60 − 20) (1)", "400 m² (1)"], "D", "400 m²"),
 part("Show that", "Show that the area A m² is given by A = 60x − 2x².", 1, ["A = x(60 − 2x) = 60x − 2x² (1)"], "D", "Expanded"),
 part("Calculate", "Complete the square (or use symmetry) to find the value of x that gives the greatest area, and the greatest area.", 4, ["A = −2(x² − 30x) (1)", "A = −2(x − 15)² + 450 (1)", "x = 15 (1)", "Maximum 450 m² (1)"], "D", "x = 15; 450 m²"),
 part("Solve", "The group needs an area of at least 400 m². Solve 60x − 2x² ≥ 400 to find the possible values of x.", 3, ["2x² − 60x + 400 ≤ 0 (1)", "Roots x = 10 and x = 20 (1)", "10 ≤ x ≤ 20 (1)"], "D", "10 ≤ x ≤ 20"),
 part("Calculate", "The wall is only 25 m long, so 60 − 2x ≤ 25. Find the smallest allowed value of x and the area for that value.", 3, ["x ≥ 17.5 (1)", "17.5 × 25 (1)", "437.5 m² (1)"], "D", "x = 17.5; 437.5 m²"),
 part("Explain", "Explain why the greatest area in part (c) cannot be used when the wall is 25 m long.", 2, ["At x = 15 the side along the wall is 30 m (1)", "30 > 25 so the wall is too short (1)"], "C", "30 m > 25 m"),
 part("Justify", "Justify the value of x the group should choose, and state the dimensions of the garden.", 3, ["Maximises area within the constraint: x = 17.5 (1)", "Dimensions 17.5 m by 25 m (1)", "Link to the graph: area decreases beyond x = 15 so the smallest x ≥ 17.5 is best (1)"], "C", "17.5 m by 25 m"),
])

# ---------------- 27 calculus cart
s_ = lambda t: 0.6 * t * t - 0.04 * t ** 3
v_ = lambda t: 1.2 * t - 0.12 * t * t
Q("Calculus", "HARD", SCI,
"An autonomous delivery cart in a warehouse starts from rest and moves along a straight aisle. Its distance s metres from the start after t seconds is s = 0.6t² − 0.04t³, for 0 ≤ t ≤ 10. At t = 10 the cart stops.",
[part("Calculate", "Find the distance of the cart from the start when t = 5.", 2, ["0.6×25 − 0.04×125 (1)", f"{r(s_(5),0)} m (1)"], "D", f"{r(s_(5),0)} m"),
 part("Calculate", "Differentiate s to find an expression for the velocity v.", 2, ["ds/dt (1)", "v = 1.2t − 0.12t² (1)"], "D", "v = 1.2t − 0.12t²"),
 part("Calculate", "Find the velocity when t = 2.", 1, [f"{r(v_(2),2)} m/s (1)"], "D", f"{r(v_(2),2)} m/s"),
 part("Show that", "Show that the cart is at rest when t = 10.", 2, ["1.2t − 0.12t² = 0 (1)", "t(1.2 − 0.12t) = 0, t = 10 (1)"], "D", "t = 10"),
 part("Calculate", "Find the time at which the velocity is greatest, and the greatest velocity.", 4, ["Acceleration a = 1.2 − 0.24t (1)", "a = 0 at t = 5 (1)", f"v(5) = {r(v_(5),1)} (1)", "m/s (1)"], "D", f"t = 5 s, {r(v_(5),1)} m/s"),
 part("Calculate", "Calculate the average speed over the 10 seconds.", 2, [f"s(10) = {r(s_(10),0)} m (1)", f"{r(s_(10),0)} ÷ 10 = {r(s_(10)/10,0)} m/s (1)"], "D", f"{r(s_(10)/10,0)} m/s"),
 part("Justify", "The aisle is 22 m long and a barrier stands at its end. Justify whether the cart will reach the barrier, and state one limitation of the model.", 4, ["Total distance s(10) = 20 m (1)", "20 < 22 so it stops 2 m before the barrier (1)", "Model only valid for 0 ≤ t ≤ 10 (1)", "Real carts load-dependent / friction (1)"], "C", "Stops 2 m short"),
])

# ---------------- 28 wind turbine
hw = lambda t: 60 + 35 * math.sin(math.radians(90 * t))
a1_ = math.degrees(math.asin(20 / 35)); tA = a1_ / 90; tB = 2 - tA
a2_ = math.degrees(math.asin(10 / 35)); tC = (180 + a2_) / 90; tD = (360 - a2_) / 90
Q("Functions and graphs", "HARD", OST,
"The tip of one blade of a wind turbine moves in a circle. Its height h metres above the ground at time t seconds is modelled by h = 60 + 35 sin(90t), where the angle is in degrees. A wildlife group is worried about birds flying at heights between 80 m and 95 m near the turbine.",
[part("State", "Write down the lowest and highest heights of the blade tip.", 2, ["Lowest 25 m (1)", "Highest 95 m (1)"], "D", "25 m; 95 m"),
 part("Calculate", "Find the time for one complete revolution and hence the number of revolutions per minute.", 3, ["Period = 360 ÷ 90 = 4 s (1)", "60 ÷ 4 (1)", "15 revolutions per minute (1)"], "D", "4 s; 15 rpm"),
 part("Calculate", "Find the height of the blade tip when t = 1.5.", 2, ["60 + 35 sin 135° (1)", f"{r(hw(1.5),2)} m (1)"], "D", f"{r(hw(1.5),2)} m"),
 part("Solve", "Solve 60 + 35 sin(90t) = 80 for 0 ≤ t ≤ 4. Give both times to 2 decimal places.", 4, ["sin(90t) = 20/35 (1)", f"90t = {r(a1_,1)}° (1)", f"t = {r(tA,2)} (1)", f"t = {r(tB,2)} (1)"], "D", f"{r(tA,2)} s and {r(tB,2)} s"),
 part("Calculate", "Find the percentage of each revolution for which the tip is above 80 m, to 1 decimal place.", 3, [f"Time above 80 m = {r(tB,3)} − {r(tA,3)} (1)", f"{r(tB-tA,2)} s (1)", f"{r((tB-tA)/4*100,1)}% (1)"], "D", f"{r((tB-tA)/4*100,1)}%"),
 part("Solve", "Find the first time after t = 0 when the tip is at 50 m, to 2 decimal places.", 3, ["sin(90t) = −10/35 (1)", f"90t = {r(180+a2_,1)}° (1)", f"t = {r(tC,2)} s (1)"], "D", f"{r(tC,2)} s"),
 part("Justify", "Justify whether the turbine's blade tip is in the birds' flight band (80 m to 95 m) for more than a quarter of the time.", 3, [f"Fraction {r((tB-tA)/4*100,1)}% (1)", "More than 25% (1)", "Concludes yes; model assumes a constant speed (1)"], "C", "Yes, about 30.6%"),
])

# ---------------- 29 scholarship series
G = lambda n: 500 * (1.06 ** n - 1) / 0.06
Ar = lambda n: n * (1000 + 40 * (n - 1)) / 2
ng = next(n for n in range(1, 50) if G(n) >= 10000); na = next(n for n in range(1, 50) if Ar(n) >= 10000)
Q("Sequences and series", "HARD", FD,
"A village association starts a scholarship fund. In year 1 it deposits 500 dollars. Plan G increases each year's deposit by 6% of the previous year's deposit. Plan A increases each year's deposit by a fixed 40 dollars. Interest on the fund is ignored. The goal is to reach a total of at least 10 000 dollars.",
[part("Calculate", "Find the deposit in year 2 and in year 3 under Plan G.", 2, ["530 (1)", "561.80 (1)"], "D", "530; 561.80"),
 part("Calculate", "Find the deposit in year 10 under Plan A.", 2, ["500 + 9 × 40 (1)", "860 dollars (1)"], "D", "860"),
 part("Calculate", "Find the total deposited after 10 years under Plan G. Give your answer to the nearest dollar.", 3, ["S = 500(1.06ⁿ − 1) ÷ 0.06 (1)", "n = 10 substitution (1)", f"{r(G(10),0)} dollars (1)"], "D", f"{r(G(10),0)} dollars"),
 part("Calculate", "Find the total deposited after 10 years under Plan A.", 2, ["10/2 × (500 + 860) (1)", f"{r(Ar(10),0)} dollars (1)"], "D", f"{r(Ar(10),0)}"),
 part("Calculate", "Find the first year in which each plan has a total of at least 10 000 dollars.", 4, [f"Plan G n = {ng-1}: {r(G(ng-1),0)} (too low) (1)", f"Plan G n = {ng}: {r(G(ng),0)} (1)", f"Plan A n = {na-1}: {r(Ar(na-1),0)}, n = {na}: {r(Ar(na),0)} (1)", f"Both reach the goal in year {ng} (1)"], "D", f"Both year {ng}"),
 part("Calculate", "Find the totals under each plan after 20 years.", 3, [f"Plan G {r(G(20),0)} (1)", f"Plan A {r(Ar(20),0)} (1)", "Plan G larger after 20 years (1)"], "D", f"G {r(G(20),0)}; A {r(Ar(20),0)}"),
 part("Justify", "The association expects to continue for at least 25 years. Justify which plan it should choose.", 3, ["Plan G total larger from year 16 onwards (1)", "Geometric growth overtakes arithmetic in the long term (1)", "Mention risk: larger later deposits may be hard to sustain (1)"], "C", "Plan G long-term"),
])

# ---------------- 30 coffee price chain
exTax = 12.60 / 1.05; farm = exTax * 0.18; farm2 = farm * 1.25; newEx = exTax + (farm2 - farm); newRet = newEx * 1.05
Q("Number", "HARD", GS,
"A bag of fair-trade coffee costs 12.60 dollars in a shop, and this includes 5% sales tax. Without tax, farmers receive 18% of the price. A new fair-trade scheme raises the amount paid to farmers by 25%. The shop passes the whole increase on to customers.",
[part("Calculate", "Calculate the price of the bag before sales tax.", 2, ["12.60 ÷ 1.05 (1)", f"{r(exTax,2)} dollars (1)"], "D", f"{r(exTax,2)} dollars"),
 part("Calculate", "Calculate the amount received by the farmers per bag at present.", 2, ["18% of 12.00 (1)", f"{r(farm,2)} dollars (1)"], "D", f"{r(farm,2)} dollars"),
 part("Calculate", "Calculate the new amount received by farmers per bag after the 25% increase.", 2, ["2.16 × 1.25 (1)", f"{r(farm2,2)} dollars (1)"], "D", f"{r(farm2,2)} dollars"),
 part("Calculate", "Calculate the new price in the shop, including 5% sales tax. Give your answer to the nearest cent.", 3, [f"Increase {r(farm2-farm,2)} dollars (1)", f"New price before tax {r(newEx,2)} (1)", f"× 1.05 = {r(newRet,2)} dollars (1)"], "D", f"{r(newRet,2)} dollars"),
 part("Calculate", "Calculate the percentage increase in the shop price, to 1 decimal place.", 2, [f"({r(newRet,2)} − 12.60) ÷ 12.60 (1)", f"{r((r(newRet,2)/12.60-1)*100,1)}% (1)"], "D", f"{r((r(newRet,2)/12.60-1)*100,1)}%"),
 part("Calculate", "Calculate the new percentage of the pre-tax price that goes to farmers, to 1 decimal place.", 2, [f"{r(farm2,2)} ÷ {r(newEx,2)} (1)", f"{r(farm2/newEx*100,1)}% (1)"], "D", f"{r(farm2/newEx*100,1)}%"),
 part("Justify", "A shopper says, \"Farmers' pay rose by 25% but the shop price rose by far less, so it is good value.\" Justify whether this statement is fair, referring to your answers.", 3, ["Compares 25% with the shop-price percentage rise (1)", "Farmers' share is still only about 21.5% (1)", "Balanced conclusion linked to fairness (1)"], "C", "Fair on value, farmers' share still small"),
])

# ---------------- 31 two-way table conditional probability
Q("Statistics and probability", "HARD", IR,
"A school surveyed 200 students on whether they speak a language other than the school language at home (bilingual) and whether they belong to a school club.\n | In a club | Not in a club | Total\nBilingual | 48 | 32 | 80\nNot bilingual | 40 | 80 | 120\nTotal | 88 | 112 | 200",
[part("Calculate", "A student is chosen at random. Find the probability that the student is bilingual.", 1, ["80/200 = 0.4 (1)"], "D", "0.4"),
 part("Calculate", "Find the probability that a student chosen at random is in a club given that they are bilingual.", 2, ["48/80 (1)", "0.6 (1)"], "D", "0.6"),
 part("Calculate", "Find the probability that a student chosen at random is in a club given that they are not bilingual.", 2, ["40/120 (1)", "1/3 ≈ 0.333 (1)"], "D", "1/3"),
 part("Show that", "Show that being bilingual and being in a club are not independent events.", 3, ["P(bilingual) × P(club) = 0.4 × 0.44 = 0.176 (1)", "P(both) = 48/200 = 0.24 (1)", "0.176 ≠ 0.24, so not independent (1)"], "D", "0.176 ≠ 0.24"),
 part("Calculate", "Two students are chosen at random without replacement. Find the probability that both are bilingual, to 3 decimal places.", 3, ["80/200 × 79/199 (1)", "Correct substitution (1)", f"{r(80/200*79/199,3)} (1)"], "D", f"{r(80/200*79/199,3)}"),
 part("Calculate", "Two students are chosen without replacement from those in a club. Find the probability that exactly one is bilingual, to 3 decimal places.", 3, ["48/88 × 40/87 + 40/88 × 48/87 (1)", "Two arrangements (1)", f"{r(2*48*40/(88*87),3)} (1)"], "D", f"{r(2*48*40/(88*87),3)}"),
 part("Justify", "The head teacher says, \"Bilingual students are more likely to join clubs, so we should put on more clubs that use home languages.\" Justify whether the data support the first part of this statement, and comment on the conclusion.", 3, ["0.6 > 1/3 supports the claim (1)", "Association does not prove cause (1)", "Suggestion needs more evidence, e.g. which clubs they join (1)"], "C", "Supports association only"),
])

# ---------------- 32 cone grain pile
rr, hh = 3.0, 2.4
Vco = math.pi * rr * rr * hh / 3; sl = math.sqrt(rr * rr + hh * hh); ca = math.pi * rr * sl
mass = Vco * 750
Q("Geometry and trigonometry", "HARD", FD,
"A grain store in a farming cooperative holds a pile of maize in the shape of a cone. The pile has base radius 3.0 m and perpendicular height 2.4 m. Maize has a density of 750 kg per cubic metre. A second, smaller pile has the same shape and a height of 1.2 m.",
[part("Calculate", "Calculate the volume of the large pile, to 2 decimal places.", 2, ["V = ⅓πr²h (1)", f"{r(Vco,2)} m³ (1)"], "D", f"{r(Vco,2)} m³"),
 part("Calculate", "Calculate the mass of maize in the large pile, to the nearest kilogram.", 2, [f"{r(Vco,2)} × 750 (1)", f"{r(mass,0)} kg (accept 16 965 to 16 970) (1)"], "D", f"{r(mass,0)} kg"),
 part("Calculate", "Calculate the slant height of the pile.", 2, ["√(3² + 2.4²) (1)", f"{r(sl,2)} m (1)"], "D", f"{r(sl,2)} m"),
 part("Calculate", "Calculate the area of tarpaulin needed to cover the curved surface of the large pile, to 1 decimal place.", 2, ["πrl (1)", f"{r(ca,1)} m² (1)"], "D", f"{r(ca,1)} m²"),
 part("Calculate", "The smaller pile is mathematically similar to the large pile. Find the volume of the small pile and its mass.", 4, ["Scale factor 1/2 (1)", "Volume ratio 1/8 (1)", f"Volume {r(Vco/8,2)} m³ (1)", f"Mass {r(mass/8,0)} kg (1)"], "D", f"{r(Vco/8,2)} m³; {r(mass/8,0)} kg"),
 part("Calculate", "Find the ratio of the curved surface area of the small pile to that of the large pile.", 2, ["Area scale factor (1/2)² (1)", "1 : 4 (1)"], "D", "1 : 4"),
 part("Justify", "The cooperative has a tarpaulin of area 40 m² and wants a 10% overlap for tying down. Justify whether it can cover the large pile.", 3, [f"Required {r(ca*1.1,1)} m² (1)", f"{r(ca*1.1,1)} < 40 (1)", "Yes, with about 0.2 m² spare, so little margin for wind (1)"], "C", "Yes, narrowly"),
])

# ---------------- 33 inverse square wifi
k = 0.5 * 16
Q("Functions and graphs", "HARD", SCI,
"A school technician studies the strength S of a wireless signal at a distance d metres from a router. The strength is inversely proportional to the square of the distance. At d = 4 m, S = 0.5 in the units used by the meter. Lessons need S of at least 0.15.",
[part("Show that", "Show that S = 8 ÷ d².", 2, ["S = k ÷ d² and 0.5 = k ÷ 16 (1)", "k = 8 (1)"], "D", "k = 8"),
 part("Calculate", "Find the strength at d = 10 m.", 1, ["0.08 (1)"], "D", "0.08"),
 part("Calculate", "Find the distance at which the strength is 0.2, to 2 decimal places.", 2, ["8 ÷ d² = 0.2, d² = 40 (1)", f"{r(math.sqrt(40),2)} m (1)"], "D", f"{r(math.sqrt(40),2)} m"),
 part("Describe", "Describe what happens to the strength when the distance is doubled.", 2, ["S is divided by 4 (1)", "Since 1/(2d)² = 1/(4d²) (1)"], "D", "Quarter"),
 part("Calculate", "Find the greatest distance at which lessons can be held, to 2 decimal places.", 3, ["8 ÷ d² ≥ 0.15 (1)", "d² ≤ 53.3 (1)", f"d ≤ {r(math.sqrt(8/0.15),2)} m (1)"], "D", f"{r(math.sqrt(8/0.15),2)} m"),
 part("Comment", "Comment on one limitation of the model in a real classroom.", 2, ["Walls/furniture/people block the signal (1)", "So the strength falls faster than the model predicts (1)"], "C", "Obstacles"),
 part("Justify", "A classroom has desks up to 8 m from the router. Justify whether students at the back can use the network for lessons and suggest one solution.", 4, ["S(8) = 0.125 (1)", "0.125 < 0.15 (1)", "Cannot use the network reliably (1)", "Solution e.g. move the router or add a second one, with reason (1)"], "C", "No; S = 0.125"),
])

# ---------------- 34 boat rational
Q("Algebra", "HARD", OST,
"A river ferry travels 24 km upstream and then 24 km downstream between two towns. The river flows at 3 km/h. The speed of the ferry in still water is v km/h, where v > 3. The whole round trip takes 6 hours, not including stops.",
[part("Formulate", "Write an expression for the speed of the ferry upstream and downstream.", 1, ["Upstream v − 3, downstream v + 3 (1)"], "D", "v − 3 and v + 3"),
 part("Formulate", "Write an equation for the total time of the trip in hours.", 2, ["Time = distance ÷ speed (1)", "24/(v − 3) + 24/(v + 3) = 6 (1)"], "D", "24/(v−3) + 24/(v+3) = 6"),
 part("Show that", "Show that the equation can be written as v² − 8v − 9 = 0.", 3, ["24(v + 3) + 24(v − 3) = 6(v² − 9) (1)", "48v = 6v² − 54 (1)", "v² − 8v − 9 = 0 (1)"], "D", "v² − 8v − 9 = 0"),
 part("Solve", "Solve the equation and state the speed of the ferry in still water.", 3, ["(v − 9)(v + 1) = 0 (1)", "v = 9 or −1 (1)", "9 km/h, negative rejected (1)"], "D", "9 km/h"),
 part("Calculate", "Find the time taken upstream and the time taken downstream.", 2, ["24 ÷ 6 = 4 h (1)", "24 ÷ 12 = 2 h (1)"], "D", "4 h; 2 h"),
 part("Calculate", "Calculate the average speed for the whole round trip.", 2, ["48 ÷ 6 (1)", "8 km/h (1)"], "D", "8 km/h"),
 part("Justify", "The company upgrades the engine so that v = 11 km/h. Justify whether the round trip can now be completed in under 5 hours.", 3, ["24 ÷ 8 = 3 h (1)", "24 ÷ 14 ≈ 1.71 h (1)", "Total 4.71 h < 5 h, so yes (1)"], "C", "Yes: 4.71 h"),
 part("Explain", "Explain why the average speed is lower than the still-water speed of 9 km/h.", 2, ["More time is spent going slowly against the current (1)", "Than gained travelling with it (1)"], "C", "More time upstream"),
])

# ---------------- 35 histogram museum
cl = [(0, 10, 12), (10, 20, 30), (20, 40, 66), (40, 60, 48), (60, 90, 24)]
fd = [f / (b - a) for a, b, f in cl]; mids = [(a + b) / 2 for a, b, f in cl]
mean = sum(m * f for m, (a, b, f) in zip(mids, cl)) / 180
med = 20 + (90 - 42) / 66 * 20
Q("Statistics and probability", "HARD", PCE,
"A museum records the ages of 180 visitors to an exhibition of traditional textiles. The data are grouped in classes of different width and will be shown in a histogram.\nAge a (years) | 0 ≤ a < 10 | 10 ≤ a < 20 | 20 ≤ a < 40 | 40 ≤ a < 60 | 60 ≤ a < 90\nNumber of visitors | 12 | 30 | 66 | 48 | 24",
[part("Calculate", "Calculate the frequency density for each class.", 3, ["Frequency density = frequency ÷ class width (1)", "1.2, 3, 3.3 (1)", "2.4, 0.8 (1)"], "D", "1.2, 3, 3.3, 2.4, 0.8"),
 part("Explain", "State the class with the greatest frequency density and explain why frequency density, rather than frequency, is used for the heights of bars in a histogram.", 2, ["20 ≤ a < 40 (density 3.3) (1)", "Class widths differ, so the area of a bar (not its height) represents the frequency (1)"], "C", "20–40; area represents frequency"),
 part("Calculate", "Calculate an estimate of the mean age. Give your answer to 1 decimal place.", 3, ["Midpoints 5, 15, 30, 50, 75 (1)", "Σfx = 6690 (1)", f"{r(mean,1)} years (1)"], "D", f"{r(mean,1)} years"),
 part("Calculate", "Estimate the median age, to 1 decimal place.", 3, ["90th value, cumulative 42 before the 20–40 class (1)", "20 + (48/66) × 20 (1)", f"{r(med,1)} years (1)"], "D", f"{r(med,1)} years"),
 part("Estimate", "Estimate the number of visitors aged 30 to 50.", 3, ["Half of the 20–40 class: 33 (1)", "Half of the 40–60 class: 24 (1)", "57 visitors (1)"], "D", "57"),
 part("Estimate", "Entry is free for visitors under 18 years. Estimate the number of free visitors.", 2, ["12 + 0.8 × 30 (1)", "36 visitors (1)"], "D", "36"),
 part("Justify", "A museum guide says, \"Our exhibition mainly appeals to young adults.\" Justify whether the data support this, using the histogram.", 3, ["Highest density at 20–40 (3.3) (1)", "But the 40–60 class also has a high density 2.4 (1)", "Conclusion: partly supported; also depends on exhibition location/sample (1)"], "C", "Partly supported"),
])

# ---------------- 36 EV motorbikes exponential vs linear
a0, y3 = 15, 50.6
b = (y3 / a0) ** (1 / 3); lin = (y3 - a0) / 3
ey = lambda t: a0 * b ** t
ly = lambda t: a0 + lin * t
tk = math.log(1000 / a0) / math.log(b)
Q("Functions and graphs", "HARD", GS,
"A country records its yearly sales of electric motorbikes, in thousands. Let t be the number of years after 2019.\nt | 0 | 3\nSales y (thousands) | 15 | 50.6\nAnalysts fit the exponential model y = a × bᵗ to these two data points. The country has about 1 200 thousand motorbikes registered in total, and a plan to replace petrol bikes.",
[part("State", "Write down the value of a.", 1, ["a = 15 (1)"], "D", "15"),
 part("Calculate", "Find the value of b, to 2 decimal places.", 3, ["15 × b³ = 50.6 (1)", "b³ = 3.373 (1)", f"b = {r(b,2)} (1)"], "D", f"{r(b,2)}"),
 part("Interpret", "Using b = 1.5, state the yearly percentage growth that the model predicts.", 1, ["50% (1)"], "D", "50%"),
 part("Calculate", "Using y = 15 × 1.5ᵗ, find the predicted sales in 2025 (t = 6), to the nearest thousand.", 2, ["15 × 1.5⁶ (1)", f"{r(15*1.5**6,0)} thousand (1)"], "D", f"{r(15*1.5**6,0)} thousand"),
 part("Calculate", "Find the first year in which the model predicts sales above 1 000 thousand.", 3, ["15 × 1.5ᵗ > 1000 (1)", f"t > ln(66.7) ÷ ln 1.5 = {r(math.log(1000/15)/math.log(1.5),2)} (1)", "t = 11, so 2030 (1)"], "D", "2030"),
 part("Compare", "A second model is linear through the same two points, y = 15 + 11.87t. Actual sales in 2025 were 120 thousand. Find the predicted value for 2025 from the linear model and say which model is closer.", 3, ["15 + 11.87 × 6 = 86.2 thousand (1)", "Exponential error 51, linear error about 34 (1)", "Linear is closer for 2025 (1)"], "D", "86 thousand; linear closer"),
 part("Evaluate", "Evaluate the exponential model, referring to the actual 2025 sales and to the total number of registered motorbikes.", 3, ["It overestimates 2025 (171 vs 120) (1)", "Exponential growth cannot continue as the market has a limit of 1 200 thousand (1)", "Suggests a model with an upper limit (e.g. logistic) is better in the long term (1)"], "C", "Overestimates; ignores market limit"),
 part("Suggest", "Suggest one reason why growth in sales might slow down.", 1, ["Market saturation / cost of batteries / charging infrastructure (1)"], "C", "Saturation"),
])
write("pp-extended-mathematics-d.json")
