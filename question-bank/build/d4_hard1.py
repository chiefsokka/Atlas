from d4_common import *
d=math.degrees; rad=math.radians

# H1 half-life pollutant
C=lambda t:80*0.5**(t/9)
t10=9*math.log(80/10)/math.log(2); t5=9*math.log2(80/5)
dr=1-0.5**(1/9)
alt=lambda t:80*0.92**t; tA=math.log(10/80)/math.log(0.92)
Q("Functions and graphs","HARD",GS,
"A constructed wetland in Peru is used to clean river water polluted by small-scale gold mining. The concentration of a pollutant, C micrograms per litre (µg/L), t days after the water enters the wetland is modelled by C = 80 × (0.5)^(t/9). The safe limit for drinking water is 10 µg/L. A second wetland uses a different plant species and is modelled by C = 80 × 0.92ᵗ.",
[P("Calculate","Find the concentration after 9 days and after 27 days.",2,["After 9 days: 40 µg/L (1)","After 27 days: 80 × 0.5³ = 10 µg/L (1)"],"D","40; 10"),
 P("Explain","Explain what the number 9 represents in the first model.",1,["The half-life: time in days for the concentration to halve (1)"],"D","Half-life 9 days"),
 P("Calculate","Show that the concentration first reaches the safe limit of 10 µg/L after exactly 27 days.",2,["0.5^(t/9) = 1/8 = 0.5³ (1)","t/9 = 3, t = 27 (1)"],"D","t = 27"),
 P("Calculate","Use logarithms to find the time for the concentration to fall to 5 µg/L, correct to 1 decimal place.",3,["0.5^(t/9) = 1/16 (1)","t/9 = log(16) ÷ log(2) = 4 (1)","t = 36 days (1)"],"D","36 days"),
 P("Calculate","Calculate the percentage by which the concentration falls each day in the first model, correct to 2 significant figures.",3,["Daily factor 0.5^(1/9) (1)",f"= {0.5**(1/9):.4f} (1)",f"Decrease {dr*100:.1f}% ≈ {dr*100:.2g}% per day (1)"],"D",f"{dr*100:.2g}%"),
 P("Calculate","Use logarithms to find the time taken for the second wetland to reach 10 µg/L, correct to 1 decimal place.",3,["80 × 0.92ᵗ = 10, 0.92ᵗ = 0.125 (1)","t = log 0.125 ÷ log 0.92 (1)",f"{tA:.1f} days (1)"],"D",f"{tA:.1f} days"),
 P("Justify","Justify which wetland is more suitable for a village that needs safe water as quickly as possible, and state one other factor the village should consider.",3,["First wetland reaches 10 µg/L at 27 days; second needs 24.9 days (1)","Second wetland is faster by about 2 days (1)","Another factor e.g. cost, space, upkeep, species suited to the climate (1)"],"C","Second wetland")])

# H2 transit fare quadratic
R=lambda f:f*(12000-2400*f)
disc=25-4*3.75; f1=(5-math.sqrt(disc))/2; f2=(5+math.sqrt(disc))/2
Q("Algebra","HARD",GS,
"A city bus network in Quito wants to set the fare f (in US dollars) for a single trip. Studies suggest that the number of passengers per day is n = 12 000 − 2 400f. The daily revenue is R = f × n. The daily cost of running the buses is 9 000 USD. The city also wants to carry at least 8 000 passengers a day to reduce car use.",
[P("Calculate","Find the number of passengers per day and the daily revenue when the fare is 1.50 USD.",3,["n = 12 000 − 3 600 = 8 400 (1)","R = 1.5 × 8 400 (1)","12 600 USD (1)"],"D","8 400; 12 600 USD"),
 P("Show that","Show that R = 12 000f − 2 400f².",1,["R = f(12 000 − 2 400f) = 12 000f − 2 400f² (1)"],"D","Shown"),
 P("Calculate","Find the fare that gives maximum revenue and calculate this revenue.",3,["f = 12 000 ÷ (2 × 2 400) (1)","f = 2.50 USD (1)",f"R = {R(2.5):.0f} USD (1)"],"D","2.50 USD; 15 000 USD"),
 P("Calculate","Solve 12 000f − 2 400f² = 9 000 to find the fares at which revenue equals cost, correct to 2 decimal places.",3,["2 400f² − 12 000f + 9 000 = 0, i.e. f² − 5f + 3.75 = 0 (1)","f = (5 ± √10) ÷ 2 (1)",f"f = {f1:.2f} and f = {f2:.2f} (1)"],"D",f"{f1:.2f}; {f2:.2f}"),
 P("Calculate","Find the highest fare that still carries at least 8 000 passengers a day.",2,["12 000 − 2 400f ≥ 8 000 (1)","f ≤ 1.67 USD (1)"],"D","1.67 USD"),
 P("Justify","Justify the range of fares the city should consider if the buses must cover their costs and carry at least 8 000 passengers per day.",3,[f"Cover costs: {f1:.2f} ≤ f ≤ {f2:.2f} (1)","Ridership: f ≤ 1.67 (1)",f"So the fare should be between {f1:.2f} and 1.67 USD (1)"],"C",f"{f1:.2f} to 1.67 USD"),
 P("Evaluate","Evaluate one limitation of this linear model of passenger numbers.",2,["n becomes negative for large fares (f > 5) and the model cannot predict zero use accurately (1)","Passenger numbers also depend on other factors, e.g. fuel price, weather, income (1)"],"C","Limitation")])

# H3 landfill calculus
W=lambda t:-0.04*t**3+1.2*t**2+30*t; dW=lambda t:-0.12*t**2+2.4*t+30
Q("Calculus","HARD",GS,
"A landfill site near Lagos has been receiving waste since it opened. The mass of waste W, in thousand tonnes, t years after opening is modelled by W = −0.04t³ + 1.2t² + 30t, for 0 ≤ t ≤ 25. The landfill capacity is 800 thousand tonnes.",
[P("Calculate","Calculate the mass of waste in the landfill after 20 years.",2,["−0.04 × 8 000 + 1.2 × 400 + 600 (1)",f"{W(20):.0f} thousand tonnes (1)"],"D",f"{W(20):.0f}"),
 P("Find","Find dW/dt.",2,["−0.12t² (1)","+ 2.4t + 30 (1)"],"D","−0.12t² + 2.4t + 30"),
 P("Calculate","Calculate the rate at which waste is arriving when t = 5, and state its units.",2,[f"{dW(5):g} (1)","thousand tonnes per year (1)"],"D",f"{dW(5):g} thousand tonnes/year"),
 P("Calculate","Find the value of t at which the rate of waste arriving is greatest, and the greatest rate.",3,["d²W/dt² = −0.24t + 2.4 = 0 (1)","t = 10 (1)",f"Rate = {dW(10):g} thousand tonnes per year (1)"],"D","t = 10; 42"),
 P("Calculate","Use trial and improvement to find in which year the landfill first reaches its capacity of 800 thousand tonnes.",3,[f"W(21) = {W(21):.1f} < 800 (1)",f"W(22) = {W(22):.1f} > 800 (1)","During year 22 (1)"],"D","Year 22"),
 P("Justify","The city introduces a recycling scheme that reduces the rate of arriving waste by 25% for all years after t = 10. Justify whether the landfill will still reach capacity before t = 25.",4,[f"Waste at t = 10: W(10) = {W(10):.0f} (1)",f"Original W(25) = {W(25):.0f}, so waste added in years 10 to 25 = {W(25)-W(10):.0f} (1)",f"New W(25) = {W(10):.0f} + 0.75 × {W(25)-W(10):.0f} = {W(10)+0.75*(W(25)-W(10)):.2f} (1)","751.25 < 800, so capacity is not reached before t = 25 (1)"],"C","Not reached: 751.25")])
