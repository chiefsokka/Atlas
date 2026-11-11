import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp2_s_d3_h import *

def run():
    # E1 warehouse robots
    cost1=1.92*0.18
    Q("Number","EASY","Sorting robots in a parcel warehouse each carry a battery of capacity 2.4 kWh. A robot uses 0.32 kWh per hour while working. The charger supplies 0.8 kWh per hour. Robots are charged from 20% back to 100% at the end of each shift. Electricity costs $0.18 per kWh.",[
      P("Calculate","Calculate how many hours a robot can work on one full charge.",["2.4 ÷ 0.32 = 7.5 hours"],"D","7.5 h"),
      P("Calculate","Calculate the percentage of the battery used during a 3-hour shift.",["0.32 × 3 = 0.96 kWh (1)","0.96 ÷ 2.4 × 100 = 40% (1)"],"D","40%"),
      P("Calculate","Calculate the time needed to charge a battery from 20% to 100%. Give your answer in hours and minutes.",["Energy needed 0.8 × 2.4 = 1.92 kWh (1)","1.92 ÷ 0.8 = 2.4 hours (1)","2 hours 24 minutes (1)"],"D","2 h 24 min"),
      P("Calculate","Calculate the cost of electricity for one charge from 20% to 100%, to the nearest cent.",["1.92 × 0.18 (1)",f"$0.35 ({cost1:.4f}) (1)"],"D","$0.35"),
      P("Calculate","The warehouse has 25 robots, each charged once per day. Calculate the electricity cost of charging the fleet for 30 days.",["25 × 1.92 = 48 kWh per day (1)","48 × 30 = 1440 kWh (1)","1440 × 0.18 = $259.20 (1)"],"D","$259.20"),
      P("Write down","One kWh equals 3.6 × 10⁶ joules. Write the battery capacity in joules in standard form.",["2.4 × 3.6 × 10⁶ (1)","8.64 × 10⁶ J (1)"],"D","8.64 × 10⁶ J"),
      P("Comment","After 500 charging cycles the battery has only 80% of its original capacity. A shift lasts 7 hours. Comment on whether a fully charged robot can complete the shift.",["80% of 2.4 = 1.92 kWh, so 1.92 ÷ 0.32 = 6 hours (1)","6 hours < 7 hours (1)","Conclusion: cannot complete shift; needs recharge or new battery (1)"],"C","No: only 6 hours"),
    ])
    # E2 3D print times
    t=[38,41,44,44,47,47,47,50,52,55,96]
    Q("Statistics and probability","EASY",f"A university maker space records the time, in minutes, taken by its Printer A to complete 11 consecutive 3D-printing jobs: {', '.join(map(str,t))}. Printer B completed 11 similar jobs with a mean time of 49 minutes and a range of 8 minutes.",[
      P("Write down","Write down the mode of the times for Printer A.",["47 minutes"],"D","47"),
      P("Write down","Write down the median time for Printer A.",["Sixth value of 11 ordered values = 47 minutes"],"D","47"),
      P("Calculate","Calculate the mean time for Printer A.",[f"Sum = {sum(t)} (1)",f"{sum(t)} ÷ 11 = {sum(t)/11:.0f} minutes (1)"],"D",f"{sum(t)/11:.0f} min"),
      P("Calculate","Calculate the range of the times for Printer A.",["96 − 38 = 58 minutes"],"D","58"),
      P("Calculate","The 96-minute job failed and had to be restarted. Calculate the mean of the other 10 jobs and explain why it is a better measure of typical printing time.",[f"({sum(t)} − 96) ÷ 10 = {(sum(t)-96)/10} minutes (2)","Mean is affected by the extreme value 96 which is not typical (1)"],"C","46.5 minutes"),
      P("Justify","The lab manager must choose the more consistent printer for overnight printing. Justify which printer to choose using the range.",["Printer B range 8 minutes (1)","Printer A range 58 minutes (or 11 without the outlier) is larger (1)","Smaller range means more consistent, so Printer B (1)"],"C","Printer B: smaller range"),
      P("Calculate","The machine runs 8 hours a day. Using the median job time for Printer A, calculate how many complete jobs it can print in one day.",["8 × 60 = 480 minutes (1)","480 ÷ 47 = 10.2 so 10 jobs (1)"],"D","10 jobs"),
      P("Calculate","A job is chosen at random from the 11 jobs. Find the probability that it took more than 50 minutes.",["Jobs over 50 are 52, 55, 96 (1)","3/11 (1)"],"D","3/11"),
    ])
    # E3 data plan
    g=[4,7,9,11,13,6]; costs=[12+4*max(0,x-5) for x in g]
    Q("Algebra","EASY","A mobile company sells a Starter data plan for $12 per month that includes 5 GB of data. Each extra GB above 5 GB costs $4. Its Unlimited plan costs a flat $34 per month. A student's monthly data use over six months was 4, 7, 9, 11, 13 and 6 GB.",[
      P("Calculate","Calculate the monthly cost on the Starter plan for 3 GB of data.",["$12"],"D","$12"),
      P("Calculate","Calculate the monthly cost on the Starter plan for 8 GB of data.",["3 extra GB × 4 = 12 (1)","12 + 12 = $24 (1)"],"D","$24"),
      P("Write down","Write an expression for the cost C dollars on the Starter plan when the data used g is more than 5 GB. Give your answer in the form C = ag + b.",["C = 12 + 4(g − 5) (1)","C = 4g − 8 (1)"],"D","C = 4g − 8"),
      P("Solve","A user pays $40 on the Starter plan. Find how much data they used.",["4g − 8 = 40 (1)","g = 12 GB (1)"],"D","12 GB"),
      P("Solve","Find the least whole number of GB for which the Unlimited plan is cheaper than the Starter plan.",["4g − 8 > 34 (1)","g > 10.5 (1)","11 GB (1)"],"D","11 GB"),
      P("Calculate","Calculate the student's total cost over the six months on each plan and state which plan was cheaper.",[f"Starter total = {sum(costs)} (costs {costs}) (1)","Unlimited 6 × 34 = 204 (1)",f"Starter cheaper by ${204-sum(costs)} (1)"],"D",f"Starter ${sum(costs)}, Unlimited $204"),
      P("State","State what the numbers 12 and 4 represent in the Starter plan.",["12 is the fixed monthly charge / price of the plan (1)","4 is the cost in dollars per extra GB (1)"],"D","12 = fixed fee; 4 = cost per extra GB"),
    ])
    # E4 sensor lamp
    h=3.2; a=math.radians(35)
    d=h/math.tan(a); bl=h/math.sin(a); dh=(h-1.7)/math.tan(a); bl25=h/math.sin(math.radians(25))
    Q("Geometry and trigonometry","EASY","A motion-sensor lamp is fixed to a vertical wall 3.2 m above level ground. Its sensor beam is a straight line pointing downward at an angle of depression of 35° from the horizontal. Assume the wall meets the ground at a right angle and a person's head is 1.7 m above the ground.",[
      P("Calculate","Calculate the horizontal distance from the wall to the point where the beam meets the ground. Give your answer to 3 significant figures.",["tan 35° = 3.2 ÷ d (1)","d = 3.2 ÷ tan 35° (1)",f"{d:.2f} m (1)"],"D",f"{d:.2f} m"),
      P("Calculate","Calculate the length of the beam from the lamp to the ground, to 3 significant figures.",["sin 35° = 3.2 ÷ length (1)",f"{bl:.2f} m (1)"],"D",f"{bl:.2f} m"),
      P("State","State the angle of elevation of the lamp from the point where the beam meets the ground, and give a reason.",["35°, alternate angles are equal / parallel horizontal lines (1)"],"C","35°"),
      P("Calculate","Calculate how far from the wall the beam passes through a point at head height of 1.7 m.",["Vertical drop from lamp to head height 3.2 − 1.7 = 1.5 m (1)","1.5 ÷ tan 35° (1)",f"{dh:.2f} m (1)"],"D",f"{dh:.2f} m"),
      P("Calculate","The sensor detects motion only up to 6 m along the beam. Calculate the percentage of the 6 m range that the beam uses to reach the ground.",[f"{bl:.2f} ÷ 6 (1)",f"{bl/6*100:.1f}% (1)"],"D",f"{bl/6*100:.1f}%"),
      P("Justify","The installer tilts the beam to an angle of depression of 25°. Justify whether the beam can then reach the ground within its 6 m range.",["Length = 3.2 ÷ sin 25° (1)",f"= {bl25:.2f} m (1)","7.57 m is more than 6 m so it cannot reach the ground (1)"],"C","No: 7.57 m > 6 m"),
    ])
    # E5 garden light
    Q("Functions and graphs","EASY","A solar garden light stores energy during the day. The charge level C (as a percentage) after t hours of direct sunlight is modelled by C = 12t + 8, where t is between 0 and the time it becomes fully charged.",[
      P("Calculate","Calculate the charge level when t = 0 and when t = 5.",["t = 0: C = 8 (1)","t = 5: C = 68 (1)"],"D","8% and 68%"),
      P("State","State what the number 12 means in this model.",["The charge increases by 12 percentage points each hour"],"D","12% per hour"),
      P("Solve","Find the number of hours needed for the charge to reach 80%.",["12t + 8 = 80 (1)","t = 6 hours (1)"],"D","6 h"),
      P("Calculate","Calculate the time for the light to be fully charged (100%). Give your answer in hours and minutes.",["12t + 8 = 100 (1)","t = 7.67 hours (1)","7 hours 40 minutes (1)"],"D","7 h 40 min"),
      P("State","Write the domain of t for which this model is valid.",["0 ≤ t (1)","t ≤ 7.67 (1)"],"C","0 ≤ t ≤ 7.67"),
      P("Calculate","At night the light uses 6.5% of its charge per hour and shines only while its charge is at least 20%. Starting from 100%, find the number of complete hours that it shines.",["100 − 6.5h ≥ 20 (1)","h ≤ 12.3 (1)","12 hours (1)"],"D","12 h"),
      P("Comment","On a cloudy day the gradient halves to 6 but the intercept is unchanged. Calculate the time to reach 80% and comment on the effect.",["(80 − 8) ÷ 6 = 12 hours (1)","Twice as long as in direct sunshine (1)","Cloudy days may not give enough daylight to charge (1)"],"C","12 h, twice as long"),
    ])
    # E6 subscription
    m=7.99; yr=79.90
    Q("Number","EASY","A language-learning app offers a monthly subscription for €7.99 or an annual subscription for €79.90. The exchange rate is €1 = US$1.08. A student discount takes 25% off the annual price. A US bank charges 3% on any payment made in euros.",[
      P("Calculate","Calculate the cost of 12 monthly payments in euros.",[f"12 × 7.99 = €{12*m:.2f}"],"D",f"€{12*m:.2f}"),
      P("Calculate","Calculate how much is saved over a year by choosing the annual subscription instead of 12 monthly payments.",[f"{12*m:.2f} − 79.90 = €{12*m-yr:.2f}"],"D",f"€{12*m-yr:.2f}"),
      P("Calculate","Express the saving in part (b) as a percentage of the cost of 12 monthly payments, to 3 significant figures.",[f"{12*m-yr:.2f} ÷ {12*m:.2f} × 100 (1)",f"{(12*m-yr)/(12*m)*100:.1f}% (1)"],"D",f"{(12*m-yr)/(12*m)*100:.1f}%"),
      P("Calculate","Calculate the annual subscription price in US dollars, to the nearest cent.",["79.90 × 1.08 (1)",f"${yr*1.08:.2f} (1)"],"D",f"${yr*1.08:.2f}"),
      P("Calculate","Calculate the student price of the annual subscription in euros.",["79.90 × 0.75 (1)",f"€{yr*.75:.2f} (1)"],"D",f"€{yr*.75:.2f}"),
      P("Calculate","A US student buys the student annual subscription. Calculate the total amount charged in dollars, including the 3% bank charge.",["59.925 × 1.08 = 64.72 (1)",f"× 1.03 (1)",f"${yr*.75*1.08*1.03:.2f} (1)"],"D",f"${yr*.75*1.08*1.03:.2f}"),
      P("Justify","A learner expects to use the app for only 8 months. Justify which subscription (monthly or annual, without discount) is cheaper.",[f"8 × 7.99 = €{8*m:.2f} (1)","Compared with €79.90 for annual (1)","Monthly is cheaper for 8 months (1)"],"C","Monthly: €63.92 < €79.90"),
      P("Calculate","Write the value of US$1 in euros, to 3 significant figures.",["1 ÷ 1.08 (1)",f"€{1/1.08:.3f} (1)"],"D",f"€{1/1.08:.3f}"),
    ])
    # E7 syringe
    V=math.pi*0.8**2*6; x=2.5/(math.pi*0.64)
    Q("Geometry and trigonometry","EASY","A medical syringe barrel is a cylinder with an inner diameter of 1.6 cm and a length of 6.0 cm. When the plunger is pulled fully out, the barrel is full of liquid. Note 1 cm³ = 1 mL.",[
      P("Write down","Write down the inner radius of the barrel.",["0.8 cm"],"D","0.8 cm"),
      P("Calculate","Calculate the volume of the barrel in cm³, to 3 significant figures.",["V = π × 0.8² × 6 (1)",f"{V:.1f} cm³ (1)"],"D",f"{V:.1f} cm³"),
      P("State","State the capacity of the barrel in millilitres, to the nearest mL.",["12 mL"],"D","12 mL"),
      P("Calculate","A nurse needs a dose of 2.5 mL. Calculate the distance the plunger is pulled out from the empty position to draw this dose.",["Cross-section area π × 0.8² = 2.011 cm² (1)","2.5 ÷ 2.011 (1)",f"{x:.2f} cm (1)"],"D",f"{x:.2f} cm"),
      P("Calculate","Calculate the dose of 2.5 mL as a percentage of the volume of the barrel, to 3 significant figures.",[f"2.5 ÷ {V:.2f} × 100 (1)",f"{2.5/V*100:.1f}% (1)"],"D",f"{2.5/V*100:.1f}%"),
      P("Calculate","A treatment needs 40 mL of medicine in 2.5 mL doses. Calculate the number of doses, and the least number of full barrels of liquid needed to supply all the doses.",["40 ÷ 2.5 = 16 doses (1)",f"40 ÷ {V:.2f} = {40/V:.2f} (1)","4 barrels (1)"],"D","16 doses, 4 barrels"),
      P("Show that","Show that a full barrel holds about 4.8 doses of 2.5 mL.",[f"{V:.2f} ÷ 2.5 (1)",f"{V/2.5:.2f} ≈ 4.8 (1)"],"C","4.8"),
      P("Suggest","Suggest one assumption made when calculating the volume of liquid the barrel holds.",["Ignores the volume taken by the tip / plunger, barrel is a perfect cylinder (any sensible)(2)"],"C","Perfect cylinder, no tip volume"),
    ])
    # E8 step counter
    st=[8420,11050,9760,12300,7890,10200,13640]; tot=sum(st)
    Q("Number","EASY","A fitness wristband counts steps using a motion sensor. A user's average stride length is 0.74 m, and burning one kilocalorie takes about 25 steps for this user. The daily step goals is 10 000. The steps counted from Monday to Sunday were: 8420, 11050, 9760, 12300, 7890, 10200, 13640.",[
      P("Calculate","Calculate the distance in kilometres walked in 10 000 steps.",["10 000 × 0.74 = 7400 m (1)","7.4 km (1)"],"D","7.4 km"),
      P("Calculate","Calculate the total and the mean number of steps per day, to the nearest whole number.",[f"Total = {tot} (1)",f"{tot} ÷ 7 = {tot/7:.2f} (1)",f"Mean = {round(tot/7)} (1)"],"D",f"{tot}; {round(tot/7)}"),
      P("State","State the number of days on which the goal was reached.",["11050, 12300, 10200, 13640 so 4 days"],"D","4"),
      P("Calculate","Write the number of days the goal was reached as a percentage of the week, to 3 significant figures.",[f"4 ÷ 7 × 100 = {4/7*100:.1f}%"],"D",f"{4/7*100:.1f}%"),
      P("Calculate","Calculate the total distance in kilometres walked in the week, to 3 significant figures.",[f"{tot} × 0.74 = {tot*.74:.0f} m (1)",f"{tot*.74/1000:.1f} km (1)"],"D",f"{tot*.74/1000:.1f} km"),
      P("Calculate","Calculate the kilocalories burned in the week, to 3 significant figures.",[f"{tot} ÷ 25 (1)",f"{tot/25:.0f} kcal (1)"],"D",f"{tot/25:.0f} kcal"),
      P("Calculate","Calculate the percentage by which Sunday's steps exceed Friday's steps.",["(13640 − 7890) ÷ 7890 × 100 (1)",f"{(13640-7890)/7890*100:.1f}% (1)"],"D",f"{(13640-7890)/7890*100:.1f}%"),
      P("Calculate","The sensor may over-count steps by up to 3%. Calculate the lowest possible true total for the week, to the nearest whole number.",[f"Counted = 103% of true total (1)",f"{tot} ÷ 1.03 = {tot/1.03:.0f} (1)"],"D",f"{round(tot/1.03)}"),
    ])
    # E9 printing services
    Q("Algebra","EASY","A school robotics team needs a printed bracket and compares two 3D-printing services. Print Lab charges a set-up fee of $5 per order plus $0.12 for every gram of plastic used. Maker Hub has no set-up fee and charges $0.20 per gram. A third service, Flat Fab, charges $9 per order for any part up to 100 g.",[
      P("Calculate","Calculate the cost of printing a 40 g part with each of Print Lab and Maker Hub.",["Print Lab: 5 + 0.12 × 40 = $9.80 (1)","Maker Hub: 0.20 × 40 = $8.00 (1)"],"D","$9.80 and $8.00"),
      P("Write down","Write a formula for the cost C dollars of printing g grams at each of the two services.",["Print Lab: C = 5 + 0.12g (1)","Maker Hub: C = 0.2g (1)"],"D","C = 5 + 0.12g; C = 0.2g"),
      P("Solve","Find the mass at which Print Lab and Maker Hub cost the same.",["5 + 0.12g = 0.2g (1)","5 = 0.08g (1)","g = 62.5 grams (1)"],"D","62.5 g"),
      P("Calculate","Calculate the cost of a 100 g part at Print Lab and at Maker Hub, and state which is cheaper.",["Print Lab 5 + 12 = $17 (1)","Maker Hub $20 (1)"],"D","Print Lab, $17 < $20"),
      P("State","State which of these two services is cheaper for parts lighter than 62.5 g.",["Maker Hub"],"C","Maker Hub"),
      P("Calculate","The team orders three 85 g brackets in one order. Calculate the cost at each of Print Lab and Maker Hub.",["Total mass 255 g (1)","Print Lab 5 + 0.12 × 255 = $35.60 (1)","Maker Hub 0.2 × 255 = $51.00 (1)"],"D","$35.60 and $51.00"),
      P("Justify","Justify which of the three services is cheapest for a single 50 g part.",["Print Lab 5 + 6 = $11 (1)","Maker Hub $10 (1)","Flat Fab $9, so Flat Fab is cheapest (1)"],"C","Flat Fab, $9"),
    ])
    # E10 soil sensor
    Q("Statistics and probability","EASY","A greenhouse soil sensor records the moisture level y (%) of a tomato bed x days after it was last watered. The scatter graph shows strong correlation, and the line of best fit is y = −3.2x + 85. One recorded point was (5, 70).",[
      P("State","State the type of correlation shown by the scatter graph.",["Negative correlation"],"C","Negative"),
      P("Explain","Explain what the gradient −3.2 means in this context.",["Moisture decreases by about 3.2 percentage points (1)","per day since watering (1)"],"D","Loses 3.2% moisture a day"),
      P("State","State what the intercept 85 represents.",["Moisture just after watering (x = 0) is about 85%"],"D","85% when watered"),
      P("Calculate","Use the line of best fit to predict the moisture level 6 days after watering.",["−3.2 × 6 + 85 (1)","65.8% (1)"],"D","65.8%"),
      P("Calculate","Tomatoes need at least 45% moisture. Find the number of whole days after watering for which the line predicts the moisture is still at least 45%.",["−3.2x + 85 ≥ 45 (1)","x ≤ 12.5 (1)","12 days (1)"],"D","12 days"),
      P("Calculate","Find the difference between the recorded value at x = 5 and the value predicted by the line.",["Predicted = −16 + 85 = 69 (1)","70 − 69 = 1 percentage point above the line (1)"],"D","1 above"),
      P("Comment","A student uses the line to predict the moisture after 30 days. Comment on the reliability of this prediction.",["Predicted y = −3.2 × 30 + 85 = −11 (1)","Moisture cannot be negative (1)","Extrapolation beyond the data range is unreliable (1)"],"C","Unreliable: −11% is impossible"),
    ])
    # E11 microchip
    dens=1.2e10/1.4e-4
    Q("Number","EASY","A microprocessor chip is a square with side length 2.5 × 10⁻³ m. The smallest feature, a transistor, has width 7 nanometres (1 nm = 10⁻⁹ m). The chip contains 1.2 × 10¹⁰ transistors in a total area of 1.4 × 10⁻⁴ m².",[
      P("Select","Select the correct standard form for 7 nm in metres. A 7 × 10⁹ m, B 7 × 10⁻⁹ m, C 0.7 × 10⁻⁸ m, D 70 × 10⁻¹⁰ m.",["B (1)","Reason: standard form needs 1 ≤ a < 10 and negative power for small numbers (1)"],"A","B"),
      P("Calculate","Calculate how many transistor widths fit across the side of the chip. Give your answer in standard form to 3 significant figures.",["2.5 × 10⁻³ ÷ 7 × 10⁻⁹ (1)",f"{2.5e-3/7e-9/1e5:.2f} × 10⁵ (1)"],"D",f"{2.5e-3/7e-9/1e5:.2f} × 10⁵"),
      P("Calculate","Calculate the number of transistors per square metre. Give your answer in standard form to 3 significant figures.",["1.2 × 10¹⁰ ÷ 1.4 × 10⁻⁴ (1)",f"{dens/1e13:.2f} × 10¹³ (1)"],"D",f"{dens/1e13:.2f} × 10¹³"),
      P("Calculate","Given 1 m² = 10⁶ mm², write the number of transistors per mm² in standard form.",["8.57 × 10¹³ ÷ 10⁶ (1)",f"{dens/1e6/1e7:.2f} × 10⁷ (1)"],"D",f"{dens/1e6/1e7:.2f} × 10⁷"),
      P("Calculate","Each transistor can switch on and off 2 × 10⁹ times per second. Calculate the total number of switches per second for all transistors, in standard form.",["1.2 × 10¹⁰ × 2 × 10⁹ (1)","2.4 × 10¹⁹ (1)"],"D","2.4 × 10¹⁹"),
      P("Calculate","A human hair is 8 × 10⁻⁵ m wide. Calculate how many transistor widths fit across one hair, to 3 significant figures in standard form.",["8 × 10⁻⁵ ÷ 7 × 10⁻⁹ (1)",f"{8e-5/7e-9/1e4:.2f} × 10⁴ (1)"],"D",f"{8e-5/7e-9/1e4:.2f} × 10⁴"),
      P("Calculate","The next design shrinks the transistor width to 5 nm. Calculate the percentage decrease in width, to 3 significant figures.",["(7 − 5) ÷ 7 × 100 (1)",f"{2/7*100:.1f}% (1)"],"D",f"{2/7*100:.1f}%"),
    ])
    # E12 survey drone
    dd=math.hypot(120,90); br=math.degrees(math.atan(120/90))
    Q("Geometry and trigonometry","EASY","A survey drone takes off from point S and flies 120 m due east to point E, then flies 90 m due north to point N. It flies at a constant speed of 12 m/s. Its battery supports 25 minutes of flight from full.",[
      P("Calculate","Calculate the straight-line distance from N back to S.",["120² + 90² = 22 500 (1)","√22 500 = 150 m (1)"],"D","150 m"),
      P("Calculate","Calculate the total distance flown from S to E to N.",["120 + 90 = 210 m"],"D","210 m"),
      P("Calculate","Calculate the time taken to fly from S to N via E.",["210 ÷ 12 (1)","17.5 s (1)"],"D","17.5 s"),
      P("Calculate","Calculate the bearing of N from S, to 3 significant figures.",["N is 90 m north and 120 m east of S (1)","tan θ = 120 ÷ 90 (1)",f"Bearing {br:.1f}° from north (1)"],"D",f"{br:.1f}°"),
      P("Calculate","Write down the bearing of S from N.",[f"{br:.1f}° + 180° (1)",f"{br+180:.1f}° (1)"],"D",f"{br+180:.1f}°"),
      P("Calculate","The drone flies S to E to N, then returns directly to S. Calculate the percentage of the 25-minute battery time used.",["Total distance 210 + 150 = 360 m, time 30 s (1)","30 ÷ 1500 × 100 = 2% (1)"],"D","2%"),
      P("Suggest","Suggest how a strong wind from the west would change the time of the flight from S to E, and one effect on the battery.",["Faster ground speed on the way east (1)","Return leg slower/against wind and may use more battery (1)"],"C","Faster outward, slower return"),
    ])
    # E13 app users two-way
    Q("Statistics and probability","EASY","A meditation app has 200 sampled users. The table shows their phone type and plan: Android Free 62, Android Premium 38, iOS Free 54, iOS Premium 46.",[
      P("Calculate","Find the total number of Free users and the total number of Premium users.",["62 + 54 = 116 (1)","38 + 46 = 84 (1)"],"D","116 Free, 84 Premium"),
      P("Calculate","A user is chosen at random. Find the probability that the user is on the Premium plan.",["84 ÷ 200 = 0.42"],"D","0.42"),
      P("Calculate","Find the probability that a randomly chosen user uses iOS and has the Premium plan.",["46 ÷ 200 = 0.23"],"D","0.23"),
      P("Calculate","An Android user is chosen at random. Find the probability that they have the Premium plan.",["Total Android = 100 (1)","38 ÷ 100 = 0.38 (1)"],"D","0.38"),
      P("Calculate","Find the probability that a randomly chosen user uses Android or has the Free plan.",["Android 100 + Free 116 − both 62 (1)","154 (1)","154 ÷ 200 = 0.77 (1)"],"D","0.77"),
      P("Calculate","Two different users are chosen at random. Find the probability that both are Premium users, to 3 significant figures.",["84/200 × 83/199 (2)",f"{84/200*83/199:.3f} (1)"],"D",f"{84/200*83/199:.3f}"),
      P("Justify","The marketing team believes iOS users are more likely to be Premium than Android users. Use the data to justify whether the belief is supported.",["iOS: 46 ÷ 100 = 46% (1)","Android: 38% (1)","46% > 38%, so supported by this sample (1)"],"C","Supported: 46% vs 38%"),
      P("Calculate","The app has 5000 users in total with the same proportions. Estimate the number of Premium users.",["0.42 × 5000 = 2100 (2)"],"D","2100"),
    ])
    # E14 infusion
    Q("Algebra","EASY","An infusion pump delivers a volume V mL of fluid to a patient over T hours at a rate R mL per hour, where R = V ÷ T. A hospital pump has a maximum rate of 400 mL/h.",[
      P("Calculate","Find the rate R when V = 500 mL and T = 4 hours.",["500 ÷ 4 = 125 mL/h"],"D","125 mL/h"),
      P("Calculate","A pump delivers fluid at 75 mL/h for 6 hours. Find the volume delivered.",["V = R × T (1)","75 × 6 = 450 mL (1)"],"D","450 mL"),
      P("Solve","Rearrange R = V ÷ T to make T the subject, and find the time to deliver 250 mL at 60 mL/h. Give your answer in hours and minutes.",["T = V ÷ R (1)","250 ÷ 60 = 4.17 h (1)","4 hours 10 minutes (1)"],"D","T = V/R; 4 h 10 min"),
      P("Calculate","Find the shortest time in which the pump can deliver 1.2 litres (1 litre = 1000 mL).",["1200 ÷ 400 (1)","3 hours (1)"],"D","3 h"),
      P("Calculate","A drip uses 20 drops per mL. Calculate the number of drops per minute when the rate is 120 mL/h.",["120 × 20 = 2400 drops per hour (1)","2400 ÷ 60 (1)","40 drops per minute (1)"],"D","40 per min"),
      P("Calculate","A patient weighing 65 kg needs 0.8 mg of a drug per kg per hour. The drug solution contains 4 mg per mL. Calculate the pump rate in mL/h.",["0.8 × 65 = 52 mg per hour (1)","52 ÷ 4 = 13 mL/h (1)"],"D","13 mL/h"),
      P("Comment","A nurse needs to give 1500 mL in 24 hours. Calculate the rate and comment on whether it is within the pump's limit.",["1500 ÷ 24 = 62.5 mL/h (1)","62.5 < 400 so it is within the limit (1)"],"C","62.5 mL/h; within limit"),
    ])
    # E15 temperature sensor
    Q("Functions and graphs","EASY","A digital temperature sensor reports in degrees Fahrenheit (°F) while a lab notebook uses degrees Celsius (°C). The conversion is F = 1.8C + 32.",[
      P("Calculate","Convert 25 °C to °F.",["1.8 × 25 + 32 = 77 °F"],"D","77 °F"),
      P("Calculate","Calculate the sensor reading when water boils at 100 °C.",["212 °F"],"D","212 °F"),
      P("Solve","Find the temperature at which the Celsius and Fahrenheit readings are equal.",["C = 1.8C + 32 (1)","−0.8C = 32 so C = −40 (1)"],"D","−40"),
      P("Write down","Rearrange the formula to make C the subject.",["F − 32 = 1.8C (1)","C = (F − 32) ÷ 1.8 (1)"],"D","C = (F − 32)/1.8"),
      P("State","State what the gradient 1.8 means in this context.",["A rise of 1 °C is a rise of 1.8 °F"],"D","1.8 °F per °C"),
      P("Calculate","The sensor has an accuracy of ±0.5 °C. State the range of possible Fahrenheit readings when the true temperature is 20 °C.",["Lowest 19.5 °C = 67.1 °F (1)","Highest 20.5 °C = 68.9 °F (1)"],"D","67.1 °F to 68.9 °F"),
      P("Justify","A fever alarm is set at 38.5 °C. The sensor shows 104 °F. Justify whether the alarm should sound.",["(104 − 32) ÷ 1.8 = 40 °C (1)","40 > 38.5 so alarm should sound (1)"],"C","Yes, 40 °C"),
      P("Calculate","A faulty sensor uses F = 1.8C + 30. Calculate its error at 20 °C and at 80 °C and comment.",["Error at 20 °C is −2 °F (1)","Error at 80 °C is also −2 °F (1)","Constant error because only the intercept differs (1)"],"C","Error −2 °F in both"),
    ])
