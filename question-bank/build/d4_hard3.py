from d4_common import *
d=math.degrees; rad=math.radians

# H9 solar sine
Ps=lambda t:4.8*math.sin(rad(15*(t-6)))
tmin=6+math.degrees(math.asin(3/4.8))/15; tmax=18-(tmin-6)
trap=1.5*(0+2*(Ps(9)+Ps(12)+Ps(15))+0); exact=4.8*12/math.pi*2
Q("Functions and graphs","HARD",FD,
"A solar mini-grid in a village in Rajasthan powers a health clinic and a school. Between 06:00 and 18:00 the power output P kilowatts (kW) is modelled by P = 4.8 sin(15(t − 6))°, where t is the time in hours after midnight (so 06:00 is t = 6). The clinic needs at least 3 kW to run its vaccine fridge and equipment.",
[P("Calculate","Calculate the power output at 09:00, correct to 3 significant figures.",2,["4.8 sin 45° (1)",f"{Ps(9):.3g} kW (1)"],"D",f"{Ps(9):.3g} kW"),
 P("State","State the maximum output and the time at which it occurs.",2,["4.8 kW (1)","12:00 (t = 12) (1)"],"D","4.8 kW at 12:00"),
 P("Calculate","Solve 4.8 sin(15(t − 6))° = 3 to find the first time after 06:00 at which the output reaches 3 kW. Give your answer in hours and minutes to the nearest minute.",3,["sin(15(t − 6))° = 0.625 (1)","15(t − 6) = 38.68, t = 8.58 (1)",f"{int(tmin)}:{round((tmin-int(tmin))*60):02d} (1)"],"D",f"{int(tmin)}:{round((tmin-int(tmin))*60):02d}"),
 P("Calculate","Using the symmetry of the graph about noon, find the time at which output falls below 3 kW, and the total hours in the day that output is at least 3 kW (1 decimal place).",3,[f"t = 18 − ({tmin:.2f} − 6) = {tmax:.2f} (1)",f"{int(tmax)}:{round((tmax-int(tmax))*60):02d} (1)",f"{tmax-tmin:.1f} hours (1)"],"D",f"{tmax-tmin:.1f} hours"),
 P("Calculate","Use the trapezium rule with strips of width 3 hours (outputs at t = 6, 9, 12, 15, 18) to estimate the total energy produced in kWh.",3,["Outputs 0, 3.39, 4.8, 3.39, 0 (1)","1.5 × (0 + 2(3.394 + 4.8 + 3.394) + 0) (1)",f"{trap:.1f} kWh (1)"],"D",f"{trap:.1f} kWh"),
 P("Evaluate","The exact energy is 36.7 kWh. Calculate the percentage error of your estimate and say whether it is an over- or under-estimate.",2,[f"({exact:.1f} − {trap:.1f}) ÷ {exact:.1f} × 100 = {(exact-trap)/exact*100:.1f}% (1)","Under-estimate because chords lie below the concave curve (1)"],"C",f"{(exact-trap)/exact*100:.1f}% under"),
 P("Justify","The clinic uses 2.2 kW all day for 12 hours but the grid only produces power when the sun shines. Justify why the village needs battery storage, using the model.",3,["Clinic needs 26.4 kWh in the 12 hours (1)","Output is below 2.2 kW early and late in the day (1)","So batteries are needed to supply the fridge outside the peak hours and at night (1)"],"C","Batteries needed")])

# H10 wages SD
import statistics as st
before=[95,102,110,118,120,131,140,164]; after=[120 if x<120 else x for x in before]
mb=st.mean(before); ma=st.mean(after); sb=st.pstdev(before); sa=st.pstdev(after)
Q("Statistics and probability","HARD",FD,
"A government introduces a minimum monthly wage of 120 US dollars (USD) for textile workers. A researcher records the wages of 8 workers in a factory before and after the change. Before: 95, 102, 110, 118, 120, 131, 140, 164. After: workers earning less than 120 USD are raised to exactly 120 USD and everyone else's wage is unchanged.",
[P("Write","Write down the 8 wages after the change.",1,["120, 120, 120, 120, 120, 131, 140, 164 (1)"],"D","120 ×5, 131, 140, 164"),
 P("Calculate","Calculate the mean wage before and after the change, correct to 2 decimal places.",2,[f"Before: {sum(before)} ÷ 8 = {mb:.2f} USD (1)",f"After: {sum(after)} ÷ 8 = {ma:.2f} USD (1)"],"D",f"{mb:.2f}; {ma:.2f}"),
 P("Calculate","Use your calculator (population standard deviation σ) to find the standard deviation of the wages before and after the change, correct to 3 significant figures.",3,[f"Before: {sb:.3g} USD (2)",f"After: {sa:.3g} USD (1)"],"D",f"{sb:.3g}; {sa:.3g}"),
 P("Compare","Compare the two sets of wages using the mean and the standard deviation.",3,["The mean has risen (1)","The standard deviation has fallen, so the wages are less spread out (1)","The change reduces the gap between the lowest-paid and others (1)"],"C","Mean up, SD down"),
 P("Calculate","Calculate the percentage increase in the total monthly wage bill the factory must pay for these 8 workers.",2,[f"After − before = {sum(after)-sum(before)} USD (1)",f"{(sum(after)-sum(before))/sum(before)*100:.1f}% (1)"],"D",f"{(sum(after)-sum(before))/sum(before)*100:.1f}%"),
 P("Justify","A factory owner argues that the minimum wage unfairly helps only four workers, while the others receive nothing extra. Justify whether the change is fair, using the data.",4,[f"Wage bill rise is only {(sum(after)-sum(before))/sum(before)*100:.1f}% (1)","Workers just above 120 USD, such as the 131 USD worker, now earn little more than the lowest-paid (1)","A reasoned judgement, e.g. helps those below the living threshold but may compress pay differences/jobs risk (1)","Links the judgement to the standard deviation result, i.e. wages are now less spread (1)"],"C","Reasoned judgement")])

# H11 reservoir calculus
h=lambda t:0.01*t**3-0.36*t**2+3.6*t+10; dh=lambda t:0.03*t**2-0.72*t+3.6
tt=12+math.sqrt(24)
Q("Calculus","HARD",FD,
"A reservoir supplies drinking water to a town in northern Kenya. After the rains stop, the water depth h metres at the pump intake, t weeks later, is modelled by h = 0.01t³ − 0.36t² + 3.6t + 10, for 0 ≤ t ≤ 24. The pump cannot work if the depth falls below 17 metres.",
[P("Calculate","Calculate the depth when t = 0 and when t = 10.",2,["h(0) = 10 (1)",f"h(10) = {h(10):.1f} m (1)"],"D",f"10; {h(10):.1f}"),
 P("Find","Find dh/dt.",2,["0.03t² (1)","− 0.72t + 3.6 (1)"],"D","0.03t² − 0.72t + 3.6"),
 P("Calculate","Calculate the rate of change of depth when t = 10, and interpret your answer.",3,[f"dh/dt = 3 − 7.2 + 3.6 = {dh(10):.1f} (1)","Units: metres per week (1)","The depth is falling by 0.6 m per week at that time (1)"],"D","−0.6 m per week"),
 P("Calculate","Solve dh/dt = 0 to find the values of t at which the depth is stationary, correct to 2 decimal places.",3,["t² − 24t + 120 = 0 (1)","t = 12 ± √24 (1)",f"t = {12-math.sqrt(24):.2f} and t = {tt:.2f} (1)"],"D",f"{12-math.sqrt(24):.2f}; {tt:.2f}"),
 P("Calculate","Calculate the depth at t = 12 + √24 and state whether it is a maximum or minimum.",2,[f"h({tt:.2f}) = {h(tt):.2f} m (1)","Minimum (the gradient changes from negative to positive) (1)"],"D",f"{h(tt):.2f} m; minimum"),
 P("Justify","Justify whether the pump can work throughout the 24 weeks, and suggest one action the town could take.",3,[f"Lowest depth is {h(tt):.2f} m, which is {'below' if h(tt)<17 else 'above'} 17 m (1)","So the pump " + ("fails for part of the period (accept times when h < 17)" if h(tt)<17 else "works throughout") + " (1)","A sensible action, e.g. deepen the intake / ration water / alternate supply (1)"],"C","Pump fails" if h(tt)<17 else "Pump works")])

# H12 scale model desalination
k=40
Q("Geometry and trigonometry","HARD",GS,
"An engineer builds a scale model of a cylindrical seawater storage tank for a desalination plant in Cape Verde. The model holds 25 000 cm³ and the real tank holds 1 600 m³. The model tank is 20 cm high. The real tank is to be painted inside with a protective coating, and one litre of coating covers 6 m².",
[P("Calculate","Show that the volume scale factor from the model to the real tank is 64 000.",3,["1 600 m³ = 1.6 × 10⁹ cm³ (1)","1.6 × 10⁹ ÷ 25 000 (1)","= 64 000 (1)"],"D","64 000"),
 P("Calculate","Hence find the length scale factor k, and the height of the real tank.",3,["k³ = 64 000 (1)","k = 40 (1)","Height 20 × 40 = 800 cm = 8 m (1)"],"D","k = 40; 8 m"),
 P("Calculate","The model has an inside curved surface of area 2 507 cm² (excluding the top and base). Calculate the area of the real tank's curved inside surface, in m², correct to 3 significant figures.",3,["Area scale factor 40² = 1 600 (1)","2 507 × 1 600 = 4 011 200 cm² (1)","401 m² (1)"],"D","401 m²"),
 P("Calculate","Calculate the volume of coating, in litres, needed for the curved surface, and the number of 5-litre tins to buy.",3,["401.12 ÷ 6 = 66.9 litres (1)","66.9 ÷ 5 = 13.4 (1)","14 tins (1)"],"D","66.9 L; 14 tins"),
 P("Calculate","Calculate the radius of the real tank's base, correct to 3 significant figures, given that its volume is 1 600 m³ and its height is 8 m.",3,["V = πr²h, r² = 1 600 ÷ (8π) (1)",f"r² = {1600/(8*math.pi):.2f} (1)",f"r = {math.sqrt(1600/(8*math.pi)):.3g} m (1)"],"D",f"{math.sqrt(1600/(8*math.pi)):.3g} m"),
 P("Suggest","Suggest why the plant's designers use a scale model before building, and give one limitation of testing a model.",2,["Tests design or flow cheaply before costly construction (1)","Limitation, e.g. forces/pressure/material behaviour do not scale in the same way (1)"],"C","Reason and limitation")])
