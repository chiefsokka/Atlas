import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp2_x_d3_h import *
sd=lambda x: math.sin(math.radians(x))
def run():
    # Q31 water rocket
    Q("Functions and graphs","EASY","A school science club launches a water rocket from a flat field. The height of the rocket above the ground is modelled by h = 40t − 5t², where h is in metres and t is the time in seconds after launch, until it lands.",[
      P("Calculate","Calculate the height of the rocket at t = 2.",["40 × 2 − 5 × 4 = 60 m"],"D","60 m"),
      P("Solve","Find the time at which the rocket lands.",["40t − 5t² = 0, 5t(8 − t) = 0 (1)","t = 8 s (1)"],"D","8 s"),
      P("Calculate","Find the maximum height reached and the time at which this occurs.",["Axis of symmetry t = 4 (1)","h = 160 − 80 = 80 m (1)"],"D","80 m at t = 4 s"),
      P("Solve","Find the two times at which the rocket is at a height of 60 m.",["40t − 5t² = 60, t² − 8t + 12 = 0 (1)","(t − 2)(t − 6) = 0 (1)","t = 2 s and t = 6 s (1)"],"D","2 s and 6 s"),
      P("Write down","Write down a suitable domain for the model.",["0 ≤ t ≤ 8"],"D","0 ≤ t ≤ 8"),
      P("Interpret","Explain what the symmetry of the graph about t = 4 tells you about the flight.",["Time rising equals time falling (1)","Rocket is at the same height at t = 2 and t = 6 (1)"],"C","Rise and fall take equal time"),
      P("Comment","Comment on one way in which the real flight may differ from this model.",["Air resistance; wind; rocket runs out of water so thrust changes (any, with reason)(2)"],"C","Air resistance"),
    ])
    # Q32 traffic
    T=lambda t:12*1.3**t
    t100=math.log(100/12)/math.log(1.3); roc=(T(6)-T(2))/4; dbl=math.log(2)/math.log(1.3)
    Q("Functions and graphs","MEDIUM","A mobile network operator models its monthly data traffic T, in petabytes (PB), t years after 2024 by T = 12 × 1.3^t. The network can carry at most 150 PB per month with the current equipment.",[
      P("State","State the traffic in 2024.",["12 PB"],"D","12 PB"),
      P("Calculate","Calculate the traffic when t = 4, to 3 significant figures.",["12 × 1.3⁴ (1)",f"{T(4):.3g} PB (1)"],"D",f"{T(4):.3g} PB"),
      P("State","State the percentage increase in traffic each year.",["30%"],"D","30%"),
      P("Solve","Find the time when traffic reaches 100 PB. Give your answer to 2 significant figures.",["1.3^t = 8.33 (1)","t = ln 8.33 ÷ ln 1.3 (1)",f"t = {t100:.2g} years (1)"],"D",f"{t100:.2g} years"),
      P("Calculate","Calculate the average rate of change of traffic between t = 2 and t = 6, to 3 significant figures.",[f"T(2) = {T(2):.2f}, T(6) = {T(6):.2f} (1)",f"({T(6):.2f} − {T(2):.2f}) ÷ 4 (1)",f"{roc:.3g} PB per year (1)"],"D",f"{roc:.3g} PB per year"),
      P("Calculate","Calculate the time for traffic to double, to 3 significant figures.",["1.3^t = 2 (1)",f"t = {dbl:.3g} years (1)"],"D",f"{dbl:.3g} years"),
      P("Evaluate","The operator plans to upgrade the network when traffic reaches 150 PB. Find when this happens and evaluate whether the model is reliable for planning.",[f"1.3^t = 12.5, t = {math.log(12.5)/math.log(1.3):.1f} years (1)","Exponential growth cannot continue indefinitely; the growth rate may change (1)","Reliable only for short-term planning, check with new data (1)"],"C",f"{math.log(12.5)/math.log(1.3):.1f} years; short-term only"),
    ])
    # Q33 solar sine
    P_=lambda t:3.6*sd(15*(t-6))
    Q("Functions and graphs","HARD","The power output P kW of a rooftop solar panel on a clear day is modelled by P = 3.6 sin(15(t − 6)°), where t is the time of day in hours (24-hour clock) for 6 ≤ t ≤ 18. A home battery stores energy whenever P is greater than 2 kW.",[
      P("Calculate","Calculate the power at midday (t = 12).",["3.6 sin 90° = 3.6 kW"],"D","3.6 kW"),
      P("Calculate","Calculate the power at 09:00, to 3 significant figures.",["3.6 sin 45° (1)",f"{P_(9):.3g} kW (1)"],"D",f"{P_(9):.3g} kW"),
      P("State","State the amplitude and the maximum power of the model.",["Amplitude 3.6 (1)","Maximum 3.6 kW (1)"],"D","3.6"),
      P("Solve","Find the two times when the power is 1.8 kW.",["sin(15(t − 6)°) = 0.5 (1)","15(t − 6) = 30 or 150 (1)","t = 8 and t = 16 (1)"],"D","08:00 and 16:00"),
      P("Calculate","Cloud reduces the output to 70% of the clear-day value. Write the new equation and the new maximum power.",["P = 2.52 sin(15(t − 6)°) (1)","Max 2.52 kW (1)"],"D","P = 2.52 sin(15(t − 6)°)"),
      P("Calculate","Find the times between which the battery charges on a clear day, and the number of hours.",["sin(15(t − 6)°) > 0.5556 (1)",f"15(t − 6) = {math.degrees(math.asin(2/3.6)):.2f}° (1)",f"t = {6+math.degrees(math.asin(2/3.6))/15:.2f} to {18-math.degrees(math.asin(2/3.6))/15:.2f} (1)",f"{12-2*math.degrees(math.asin(2/3.6))/15:.1f} hours (1)"],"D",f"about 08:15 to 15:45, {12-2*math.degrees(math.asin(2/3.6))/15:.1f} h"),
      P("Comment","Comment on one limitation of this model for a real home.",["Model is symmetric; real output varies with season, shade, temperature (1)","Only valid for a clear day / daylight hours (1)"],"C","Seasonal and weather variation"),
    ])
    # Q34 inverse functions
    Q("Functions and graphs","EASY","A medical thermometer sensor works in degrees Celsius (x). The device display converts to degrees Fahrenheit using f(x) = 1.8x + 32. The sensor reads 0.6 °C too low, so a correction function g(x) = x + 0.6 is applied to the sensor reading first.",[
      P("Calculate","Calculate f(25).",["1.8 × 25 + 32 = 77"],"D","77 °F"),
      P("Determine","Find the inverse function f⁻¹(x).",["y = 1.8x + 32, x = (y − 32) ÷ 1.8 (1)","f⁻¹(x) = (x − 32) ÷ 1.8 (1)"],"D","(x − 32)/1.8"),
      P("Calculate","Use f⁻¹ to find the temperature in °C that corresponds to 98.6 °F.",["(98.6 − 32) ÷ 1.8 = 37 °C"],"D","37 °C"),
      P("Determine","Find the composite function fg(x), written as 1.8x + k.",["f(g(x)) = 1.8(x + 0.6) + 32 (1)","1.8x + 1.08 + 32 (1)","1.8x + 33.08 (1)"],"D","1.8x + 33.08"),
      P("Calculate","The sensor reads 20 °C. Calculate the temperature the display shows after correction.",["fg(20) = 36 + 33.08 = 69.08 °F"],"D","69.08 °F"),
      P("Solve","Find the temperature at which Celsius and Fahrenheit readings are equal, using f(x) = x.",["1.8x + 32 = x (1)","x = −40 (1)"],"D","−40"),
      P("Explain","Show that gf(x) is not the same as fg(x), and explain which order is correct for this device.",["gf(x) = 1.8x + 32.6 (1)","Differs from 1.8x + 33.08 (1)","Correction applies to the Celsius reading first, so fg is correct (1)"],"C","fg is correct"),
    ])
    # Q35 battery runtime
    Q("Functions and graphs","MEDIUM","A smartwatch has a battery storing 15 watt-hours (Wh) of energy. When the watch draws P watts of power, the battery lasts t = 15 ÷ P hours. A more accurate model includes a standby drain of 0.4 W: t = 15 ÷ (P + 0.4).",[
      P("Calculate","Use t = 15 ÷ P to find the battery life at P = 3 W.",["15 ÷ 3 = 5 hours"],"D","5 h"),
      P("Describe","Describe what happens to the battery life as P increases, and state the shape of the graph.",["Battery life decreases (1)","Reciprocal (hyperbola) shape / never reaches zero (1)"],"D","Decreases; reciprocal curve"),
      P("Calculate","Find the power for a battery life of 12 hours using the first model.",["12 = 15 ÷ P (1)","P = 1.25 W (1)"],"D","1.25 W"),
      P("Calculate","Use the accurate model to find the battery life at P = 3 W, to 3 significant figures.",["15 ÷ 3.4 (1)",f"{15/3.4:.3g} hours (1)"],"D",f"{15/3.4:.3g} h"),
      P("Solve","Use the accurate model to find P for a battery life of 8 hours.",["8(P + 0.4) = 15 (1)",f"P = {15/8-.4:.3f} W (1)"],"D",f"{15/8-.4:.3f} W"),
      P("State","State the equation of the vertical asymptote of t = 15 ÷ (P + 0.4).",["P = −0.4 (2)"],"D","P = −0.4"),
      P("Justify","Justify which model gives the more realistic battery life for a watch that draws 3 W.",["Accurate model is shorter (4.41 < 5) (1)","Includes standby drain that always uses energy (1)","So it is more realistic (1)"],"C","Accurate model"),
    ])
    # Q36 tracer
    A=lambda t:600*.5**(t/6); k=math.log(2)/6; t5=6*math.log2(20)
    Q("Functions and graphs","HARD","A hospital gives a patient a radioactive tracer, technetium-99m, for a medical scan. The activity A (in MBq) of the tracer t hours after the dose is A = 600 × (½)^(t ÷ 6), because the half-life is 6 hours. A scan needs an activity of at least 150 MBq.",[
      P("Calculate","Calculate the activity after 6 hours.",["600 × ½ = 300 MBq"],"D","300 MBq"),
      P("Calculate","Calculate the activity after 15 hours, to 3 significant figures.",["600 × 0.5^2.5 (1)",f"{A(15):.3g} MBq (1)"],"D",f"{A(15):.3g} MBq"),
      P("Calculate","The model can be written A = 600e^(−kt). Show that k = ln 2 ÷ 6 and calculate k to 3 significant figures.",["½ = e^(−6k) (1)","k = ln 2 ÷ 6 (1)",f"k = {k:.3g} (1)"],"D",f"k = {k:.3g}"),
      P("Calculate","Find the time at which the activity has fallen to 5% of the original dose. Give your answer to 3 significant figures.",["600 × 0.05 = 30 (1)","(½)^(t/6) = 0.05 (1)",f"t = {t5:.3g} hours (1)"],"D",f"{t5:.3g} h"),
      P("Determine","Find the latest time after the dose at which a scan can start.",["A = 150 gives (½)^(t/6) = ¼ (1)","t = 12 hours (1)"],"D","12 h"),
      P("Calculate","A second dose of 400 MBq is given at t = 6 h. Calculate the total activity at t = 12 h.",["First dose: 600 × ¼ = 150 (1)","Second dose after 6 h: 400 × ½ = 200 (1)","Total 350 MBq (1)"],"D","350 MBq"),
      P("Explain","Explain why the model is only approximate for the tracer in a patient's body.",["Body also removes the tracer biologically (1)","So real activity in the body falls faster than the physical decay (1)"],"C","Biological clearance"),
    ])
    # Q37 cloud pricing piecewise
    Q("Functions and graphs","MEDIUM","A research station stores sensor data in the cloud. The tiered monthly cost $C for g GB is: C = 0.30g for 0 ≤ g ≤ 50; C = 15 + 0.20(g − 50) for 50 < g ≤ 200; C = 45 + 0.10(g − 200) for g > 200. A flat plan charges $8 plus $0.14 per GB for any g.",[
      P("Calculate","Calculate the cost of storing 30 GB on the tiered plan.",["0.30 × 30 = $9"],"D","$9"),
      P("Calculate","Calculate the cost of storing 120 GB on the tiered plan.",["15 + 0.20 × 70 (1)","$29 (1)"],"D","$29"),
      P("Calculate","Calculate the cost of storing 250 GB on the tiered plan.",["45 + 0.10 × 50 (1)","$50 (1)"],"D","$50"),
      P("Show that","Show that the tiered cost is continuous at g = 50 and g = 200.",["At 50: 0.30 × 50 = 15 and 15 + 0 = 15 (1)","At 200: 15 + 0.2 × 150 = 45 and 45 + 0 = 45 (1)"],"D","Both pieces agree"),
      P("Solve","Find the amount of data stored for a tiered cost of $38.",["15 + 0.20(g − 50) = 38 (1)","g = 165 GB (1)"],"D","165 GB"),
      P("State","State the gradient of the third piece and interpret it.",["0.10 (1)","Each extra GB above 200 GB costs $0.10 (1)"],"D","0.10: $0.10 per GB"),
      P("Justify","Show that both plans cost $15 at 50 GB, then justify which plan is cheaper for a station that stores 120 GB.",["Flat plan 8 + 0.14 × 50 = $15 (1)","Flat at 120 GB: 8 + 16.8 = $24.80 (1)","Tiered $29 (1)","Flat plan is cheaper (1)"],"C","Flat plan, $24.80 < $29"),
    ])
    # Q38 calculus robot arm
    f=lambda x:-0.1*x*(x-2)*(x-6)
    xt=(1.6+math.sqrt(1.6**2-4*.3*1.2))/(2*.3); xt1=(1.6-math.sqrt(1.6**2-4*.3*1.2))/(2*.3)
    Q("Calculus","HARD","A robot arm moves a tool along a path. The height y cm of the tool tip above a table at a horizontal distance of x cm from the start is modelled by y = −0.1x(x − 2)(x − 6) for 0 ≤ x ≤ 6.",[
      P("State","State the values of x for which the tip is at table level.",["x = 0, 2 and 6"],"D","0, 2, 6"),
      P("Calculate","Expand the expression for y.",["x(x − 2)(x − 6) = x³ − 8x² + 12x (1)","y = −0.1x³ + 0.8x² − 1.2x (1)"],"D","y = −0.1x³ + 0.8x² − 1.2x"),
      P("Calculate","Find y when x = 1 and explain what the answer means in context.",["y = −0.5 (1)","Tip is below the table level (impossible); model not valid there (1)"],"C","−0.5: below the table"),
      P("Calculate","Find dy/dx.",["dy/dx = −0.3x² + 1.6x − 1.2 (2)"],"D","−0.3x² + 1.6x − 1.2"),
      P("Solve","Solve dy/dx = 0 to find the x-coordinates of the turning points, to 3 significant figures.",["Quadratic formula (1)",f"x = {xt1:.3g} (1)",f"x = {xt:.3g} (1)"],"D",f"{xt1:.3g}, {xt:.3g}"),
      P("Calculate","Calculate the maximum height of the tip between x = 2 and x = 6, to 2 decimal places.",["y at x = 4.43 (1)",f"{f(xt):.2f} cm (1)"],"D",f"{f(xt):.2f} cm"),
      P("Evaluate","An obstacle 1.5 cm high stands on the table at x = 4.4. Evaluate whether the tip passes over it.",[f"y(4.4) = {f(4.4):.2f} cm (1)","1.69 > 1.5 (1)","Tip clears the obstacle by about 0.2 cm, little margin for error (1)"],"C","Just clears it"),
    ])
    # Q39 robot
    Q("Calculus","EASY","A delivery robot moves along a straight corridor. Its distance s metres from the start after t seconds is s = 2t² + 3t, for 0 ≤ t ≤ 6. The robot must not travel faster than 18 m/s.",[
      P("Calculate","Calculate s when t = 4.",["2 × 16 + 12 = 44 m"],"D","44 m"),
      P("Calculate","Calculate the average speed over the first 4 seconds.",["44 ÷ 4 = 11 m/s"],"D","11 m/s"),
      P("Determine","Find an expression for the speed v = ds/dt.",["ds/dt = 4t + 3 (2)"],"D","4t + 3"),
      P("Calculate","Calculate the speed at t = 4.",["4 × 4 + 3 = 19 m/s"],"D","19 m/s"),
      P("Solve","Find t when the speed is 15 m/s.",["4t + 3 = 15 (1)","t = 3 (1)"],"D","t = 3"),
      P("Calculate","Find the acceleration.",["dv/dt = 4 m/s² (2)"],"D","4 m/s²"),
      P("Calculate","Calculate the distance travelled between t = 2 and t = 5, and the average speed over this period.",["s(5) = 65, s(2) = 14 (1)","Distance 51 m (1)","Average speed 51 ÷ 3 = 17 m/s (1)"],"D","51 m; 17 m/s"),
      P("Comment","Find when the robot first exceeds 18 m/s and comment on whether the model can be used for the whole 6 seconds.",["4t + 3 = 18 gives t = 3.75 s (1)","Speed exceeds 18 m/s for t > 3.75 (1)","Model not valid after 3.75 s, as the robot cannot exceed its limit (1)"],"C","3.75 s; not valid after"),
    ])
    # Q40 sensor field
    Q("Functions and graphs","HARD","A farm lays a cable around a rectangular field of soil sensors. A wall forms one side of the field, so the cable goes along three sides only. The cable is 40 m long. The width of the field (the sides at right angles to the wall) is x m. Cable costs $2.40 per metre and sensors cost $18 for each 10 m² of field. The budget is $450.",[
      P("Write down","Write an expression, in terms of x, for the side parallel to the wall.",["40 − 2x"],"D","40 − 2x"),
      P("Show that","Show that the area A m² of the field is A = 40x − 2x².",["A = x(40 − 2x) = 40x − 2x² (1)"],"D","Shown"),
      P("Calculate","Calculate the area when x = 8.",["320 − 128 = 192 m²"],"D","192 m²"),
      P("Determine","Write A in the form −2(x − p)² + q.",["−2(x² − 20x) (1)","−2[(x − 10)² − 100] (1)","−2(x − 10)² + 200 (1)"],"D","−2(x − 10)² + 200"),
      P("State","State the greatest possible area and the dimensions of the field that give it.",["200 m² (1)","10 m by 20 m (1)"],"D","200 m²; 10 m × 20 m"),
      P("Solve","Find the range of x for which the area is at least 150 m².",["2x² − 40x + 150 ≤ 0 (1)","(x − 5)(x − 15) ≤ 0 (1)","5 ≤ x ≤ 15 (1)"],"D","5 ≤ x ≤ 15"),
      P("Justify","Justify whether the farm can afford the cable and sensors for the largest field.",["Cable 40 × 2.40 = $96 (1)","Sensors 200 ÷ 10 × 18 = $360 (1)","Total $456 > $450, cannot afford (1)"],"C","No: $456 > $450"),
    ])
    # Q41 robot arithmetic
    u=lambda n:105+15*n
    Sn=lambda n:n/2*(240+15*(n-1))
    nn=next(n for n in range(1,200) if Sn(n)>=20000)
    Q("Sequences and series","EASY","A packing robot in a warehouse increases its daily output as it learns. On day 1 it packs 120 parcels, and its output rises by 15 parcels each day, so the daily outputs form an arithmetic sequence. Running the robot costs $0.85 per parcel packed.",[
      P("Write down","Write down the outputs for days 2 and 3.",["135 and 150"],"D","135, 150"),
      P("Determine","Find an expression for the output on day n.",["u_n = 120 + 15(n − 1) (1)","= 105 + 15n (1)"],"D","u_n = 105 + 15n"),
      P("Calculate","Calculate the output on day 20.",["105 + 300 = 405"],"D","405"),
      P("Solve","Find the first day when the output is above 600 parcels.",["105 + 15n > 600 (1)","n > 33 (1)","Day 34 (1)"],"D","Day 34"),
      P("Calculate","Calculate the total number of parcels packed in the first 20 days.",["S = 20 ÷ 2 × (120 + 405) (1)","5250 (1)"],"D","5250"),
      P("Calculate","Calculate the operating cost of packing those 5250 parcels.",["5250 × 0.85 (1)","$4462.50 (1)"],"D","$4462.50"),
      P("Determine","Find the number of days needed for the total to reach at least 20 000 parcels.",[f"S_n = n/2(240 + 15(n − 1)) ≥ 20 000 (1)",f"S_44 = {Sn(44):.0f}, S_45 = {Sn(45):.0f} (1)",f"{nn} days (1)"],"D",f"{nn} days"),
      P("Comment","The robot can pack at most 400 parcels per day. Comment on the validity of the model.",["Model gives 405 on day 20, above 400 (1)","Model invalid beyond day 19 (1)"],"C","Invalid after about day 19"),
    ])
    # Q42 app downloads
    d=lambda n:2000*1.18**(n-1); S10=2000*(1.18**10-1)/.18
    n10k=next(n for n in range(1,50) if d(n)>10000)
    nS=next(n for n in range(1,60) if 2000*(1.18**n-1)/.18>=60000)
    Q("Sequences and series","MEDIUM","A health-monitoring app is downloaded 2000 times in week 1. Each following week the number of downloads is 18% higher than in the week before. The app's servers can support a total of 60 000 downloads before an upgrade is needed.",[
      P("Calculate","Calculate the number of downloads in week 2.",["2000 × 1.18 = 2360"],"D","2360"),
      P("State","State the common ratio of the sequence.",["1.18"],"D","1.18"),
      P("Calculate","Calculate the downloads in week 10, to the nearest whole number.",["2000 × 1.18⁹ (1)",f"{d(10):.0f} (1)"],"D",f"{d(10):.0f}"),
      P("Calculate","Calculate the total number of downloads in the first 10 weeks, to the nearest whole number.",["S = 2000(1.18¹⁰ − 1) ÷ 0.18 (1)","1.18¹⁰ = 5.2338 (1)",f"{S10:.0f} (1)"],"D",f"{S10:.0f}"),
      P("Determine","Find the first week in which the downloads exceed 10 000.",["1.18^(n−1) > 5 (1)","n − 1 > 9.72 (1)",f"week {n10k} (1)"],"D",f"week {n10k}"),
      P("Determine","Find the first week in which the total downloads reach 60 000.",["Total after n weeks 2000(1.18ⁿ − 1) ÷ 0.18 (1)",f"After {nS-1} weeks {2000*(1.18**(nS-1)-1)/.18:.0f}; after {nS} weeks {2000*(1.18**nS-1)/.18:.0f} (1)",f"week {nS} (1)"],"D",f"week {nS}"),
      P("Comment","Comment on how realistic a constant 18% weekly growth is.",["Downloads cannot rise forever; market saturates (1)","Growth slows / varies with promotion (1)"],"C","Unrealistic long term"),
    ])
    # Q43 hex sensors
    u=lambda n:3*n*n-3*n+1
    Q("Sequences and series","HARD","Environmental sensors are placed in a hexagonal pattern around a central sensor in a forest. The number of sensors in the whole pattern with n rings is: 1 (n = 1), 7 (n = 2), 19 (n = 3), 37 (n = 4). A network engineer wants to know how many sensors are needed for larger patterns.",[
      P("Write down","Write down the next two terms.",["61 and 91"],"D","61, 91"),
      P("Describe","Find the first differences and the second differences.",["6, 12, 18, 24 (1)","Second difference constant 6 (1)"],"D","6, 12, 18, 24; 6"),
      P("Determine","Find an expression for the number of sensors with n rings.",["Quadratic with a = 3 (1)","Substitutes to find b = −3, c = 1 (1)","3n² − 3n + 1 (1)"],"D","3n² − 3n + 1"),
      P("Solve","Find the number of rings when there are 1801 sensors.",["3n² − 3n + 1 = 1801 (1)","n² − n − 600 = 0, (n − 25)(n + 24) = 0 (1)","n = 25 (1)"],"D","25 rings"),
      P("Show that","Show that adding the nth ring adds 6(n − 1) sensors.",["u_n − u_(n−1) = 3n² − 3n − [3(n − 1)² − 3(n − 1)] (1)","= 6n − 6 (1)","= 6(n − 1) (1)"],"C","Shown"),
      P("Determine","The network can handle at most 5000 sensors. Find the greatest number of rings possible and the sensors used.",["n² − n ≤ 1666.3 (1)",f"n = 41 gives {u(41)}, n = 42 gives {u(42)} (1)",f"41 rings, {u(41)} sensors (1)"],"D",f"41 rings, {u(41)}"),
    ])
    # Q44 fibre loss
    Pw=lambda n:20*.92**n
    n5=math.log(.25)/math.log(.92)
    Q("Sequences and series","HARD","In a fibre-optic cable, a laser signal loses 8% of its power in every 10 km section. The signal starts at 20 mW. The receiver needs at least 5 mW. Amplifiers can restore the signal to 20 mW whenever it is placed.",[
      P("Calculate","Calculate the power after the first 10 km.",["20 × 0.92 = 18.4 mW"],"D","18.4 mW"),
      P("Calculate","Calculate the power after 50 km, to 3 significant figures.",["20 × 0.92⁵ (1)",f"{Pw(5):.3g} mW (1)"],"D",f"{Pw(5):.3g} mW"),
      P("State","State the common ratio of the sequence of powers.",["0.92"],"D","0.92"),
      P("Solve","Find the least number of 10 km sections after which the power is below 5 mW.",["0.92ⁿ < 0.25 (1)",f"n > {n5:.2f} (1)","n = 17 (1)"],"D","17"),
      P("State","State the distance of the first point where the power is too low.",["170 km"],"D","170 km"),
      P("Calculate","Calculate the percentage of the original power lost after 50 km.",["1 − 0.92⁵ (1)",f"{100*(1-.92**5):.1f}% (1)"],"D",f"{100*(1-.92**5):.1f}%"),
      P("Determine","Find the greatest cable length, in whole 10 km sections, before an amplifier is needed.",[f"16 sections: {Pw(16):.2f} mW ≥ 5 (1)","160 km (1)"],"D","160 km"),
      P("Determine","A link is 400 km long. Determine the least number of amplifiers needed.",["Receiver sees at most 160 km after each restore (1)","At 160 km and 320 km (1)","2 amplifiers (1)"],"D","2"),
    ])
    # Q45 satellite storage
    Q("Number","MEDIUM","A weather satellite takes 1.8 × 10⁴ images each day. Each image is 2.4 × 10⁶ bytes. It stores them on a drive of capacity 2 × 10¹² bytes. It sends the data to the ground at 5 × 10⁷ bits per second, with 1 byte = 8 bits. A ground station can see the satellite for 10 minutes per pass.",[
      P("Calculate","Calculate the data produced in one day, in bytes, in standard form.",["1.8 × 10⁴ × 2.4 × 10⁶ (1)","4.32 × 10¹⁰ bytes (1)"],"D","4.32 × 10¹⁰ bytes"),
      P("Calculate","Write the amount from (a) in gigabytes, using 1 GB = 10⁹ bytes.",["43.2 GB"],"D","43.2 GB"),
      P("Calculate","Calculate the data produced in 30 days, in standard form.",["4.32 × 10¹⁰ × 30 (1)","1.296 × 10¹² bytes (1)"],"D","1.296 × 10¹² bytes"),
      P("Calculate","Calculate the number of complete days before the drive is full.",["2 × 10¹² ÷ 4.32 × 10¹⁰ = 46.3 (1)","46 days (1)"],"D","46 days"),
      P("Calculate","Compression reduces image size by 35%. Calculate the new daily data volume in standard form.",["0.65 × 4.32 × 10¹⁰ (1)","2.808 × 10¹⁰ bytes (1)"],"D","2.808 × 10¹⁰ bytes"),
      P("Calculate","Calculate the number of complete days to fill the drive with compressed images.",["2 × 10¹² ÷ 2.808 × 10¹⁰ = 71.2 (1)","71 days (1)"],"D","71 days"),
      P("Calculate","Calculate the time to transmit one uncompressed image, in seconds.",["2.4 × 10⁶ × 8 = 1.92 × 10⁷ bits (1)","÷ 5 × 10⁷ = 0.384 s (1)"],"D","0.384 s"),
      P("Justify","Justify whether one 10-minute pass can send one day's uncompressed images.",["18 000 × 0.384 = 6912 s (1)","10 min = 600 s (1)","6912 > 600, so no; about 12 passes needed (1)"],"C","No"),
    ])
