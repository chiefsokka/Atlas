from d4_common import *
d=math.degrees

# M6 wind turbine
a1=d(math.atan(80/120)); hub=math.hypot(80,120); a2=d(math.atan(125/120)); circ=2*math.pi*45; spd=circ*15/60
Q("Geometry and trigonometry","MEDIUM",GS,
"A wind farm in Patagonia has turbines with a vertical tower of height 80 m. The hub is at the top of the tower and each blade has length 45 m. A surveyor stands on level ground 120 m from the base of one tower, in line with the tower. The turbine rotates 15 times per minute.",
[P("Calculate","Calculate the angle of elevation of the hub from the surveyor, correct to 1 decimal place.",2,["tan θ = 80 ÷ 120 (1)",f"θ = {a1:.1f}° (1)"],"D",f"{a1:.1f}°"),
 P("Calculate","Calculate the distance from the surveyor to the hub, correct to 3 significant figures.",2,["√(80² + 120²) (1)",f"{hub:.1f} = {hub:.3g} m (1)"],"D",f"{hub:.3g} m"),
 P("Calculate","When a blade points straight up, its tip is 125 m above the ground. Calculate the angle of elevation of the tip from the surveyor.",2,["tan θ = 125 ÷ 120 (1)",f"{a2:.1f}° (1)"],"D",f"{a2:.1f}°"),
 P("Calculate","Calculate the distance travelled by a blade tip in one rotation, correct to 3 significant figures.",2,["2π × 45 (1)",f"{circ:.1f} = {circ:.3g} m (1)"],"D",f"{circ:.3g} m"),
 P("Calculate","Calculate the speed of a blade tip in metres per second, correct to 3 significant figures.",3,[f"{circ:.1f} × 15 = {circ*15:.0f} m per minute (1)","÷ 60 for seconds (1)",f"{spd:.3g} m/s (1)"],"D",f"{spd:.3g} m/s"),
 P("Calculate","Each turbine produces 2.4 GWh a year (1 GWh = 1 000 MWh). A town of 3 000 homes uses 4.8 MWh per home each year. Find the least number of turbines needed to supply the town.",3,["3 000 × 4.8 = 14 400 MWh (1)","2.4 GWh = 2 400 MWh (1)","14 400 ÷ 2 400 = 6 turbines (1)"],"D","6"),
 P("Justify","A safety rule states that homes must be at least 3 times the maximum tip height from a turbine. A home is 350 m from the tower base. Justify whether it meets the rule.",3,["Max tip height 125 m, so minimum distance 375 m (1)","350 m < 375 m (1)","The home does not meet the rule (1)"],"C","Does not meet")])

# M7 sorting machine
pf=0.6*0.92+0.4*0.05; cond=0.6*0.92/pf; two=pf**2
Q("Statistics and probability","MEDIUM",GS,
"A recycling plant in Rotterdam uses an optical machine to sort plastic items. 60% of the items arriving are PET (type 1). If an item is PET, the machine flags it as PET with probability 0.92. If an item is not PET, the machine wrongly flags it as PET with probability 0.05. The plant sells bales only if at least 98% of the items flagged as PET really are PET.",
[P("Complete","Draw or describe a tree diagram: state the probability that an item is not PET, and the probability that a non-PET item is not flagged as PET.",2,["0.4 (1)","0.95 (1)"],"D","0.4; 0.95"),
 P("Calculate","Calculate the probability that an item is PET and is flagged as PET.",2,["0.6 × 0.92 (1)","0.552 (1)"],"D","0.552"),
 P("Calculate","Show that the probability that a randomly chosen item is flagged as PET is 0.572.",2,["0.4 × 0.05 = 0.02 (1)","0.552 + 0.02 = 0.572 (1)"],"D","0.572"),
 P("Calculate","Given that an item is flagged as PET, find the probability that it is actually PET, correct to 3 significant figures.",3,["0.552 ÷ 0.572 (1)",f"= {cond:.4f} (1)",f"{cond:.3f} (1)"],"D",f"{cond:.3f}"),
 P("Calculate","Two items are chosen at random. Calculate the probability that both are flagged as PET, correct to 3 significant figures.",2,["0.572² (1)",f"{two:.3f} (1)"],"D",f"{two:.3f}"),
 P("Justify","Justify whether the plant may sell a bale of the flagged items.",3,[f"Purity {cond*100:.1f}% (1)","Required 98% (1)","Not enough, so the bale cannot be sold as it stands; flagged items need a second sort (1)"],"C",f"{cond*100:.1f}% < 98%"),
 P("Suggest","Suggest one change that could raise the purity of the flagged items.",1,["Reduce false flags (e.g. recalibrate the machine, second pass, manual check) (1)"],"C","Reduce false flags")])

# M8 microplastics
C=lambda n:24*1.06**n; first=next(n for n in range(1,80) if C(n)>40)
D_=lambda n:48*0.88**n; fd=next(n for n in range(1,80) if D_(n)<10)
Q("Functions and graphs","MEDIUM",GS,
"Scientists monitoring a coastal bay in the Philippines find 24 microplastic particles per cubic metre of water. They model the concentration C particles per m³ after n years with no action by C = 24 × 1.06ⁿ. A health agency says the concentration must stay below 40 particles per m³.",
[P("Calculate","Calculate the predicted concentration after 5 years, correct to 3 significant figures.",2,["24 × 1.06⁵ (1)",f"{C(5):.3g} (1)"],"D",f"{C(5):.3g}"),
 P("Calculate","Use a table of values to find the number of whole years after which the concentration first exceeds 40 particles per m³.",3,[f"n = {first-1}: {C(first-1):.2f} (1)",f"n = {first}: {C(first):.2f} (1)",f"{first} years (1)"],"D",f"{first} years"),
 P("Write","A clean-up programme could cut the concentration by 12% each year from a starting level of 48 particles per m³. Write a model for D after n years of clean-up.",2,["Decay factor 1 − 0.12 = 0.88 (1)","D = 48 × 0.88ⁿ (1)"],"D","D = 48 × 0.88ⁿ"),
 P("Calculate","Find the first year in which D is below 10 particles per m³.",3,[f"n = {fd-1}: {D_(fd-1):.2f} (1)",f"n = {fd}: {D_(fd):.2f} (1)",f"{fd} years (1)"],"D",f"{fd} years"),
 P("Calculate","Calculate the percentage by which the concentration with no action after 10 years exceeds the concentration with the clean-up after 10 years (to the nearest 10%).",3,[f"No action: {C(10):.2f}; clean-up: {D_(10):.2f} (1)",f"Difference/clean-up: ({C(10):.2f} − {D_(10):.2f}) ÷ {D_(10):.2f} (1)",f"About {round((C(10)-D_(10))/D_(10)*100,-1):.0f}% (1)"],"D",f"{round((C(10)-D_(10))/D_(10)*100,-1):.0f}%"),
 P("Evaluate","Evaluate the validity of the model D = 48 × 0.88ⁿ for long periods of time.",3,["Concentration never reaches zero in the model (1)","Real plastic keeps arriving from rivers / ships, so the 12% cut may not hold (1)","The model is only useful as a short-term estimate (1)"],"C","Limited validity")])

# M9 inequality
pop=8_000_000; inc=240e9
top=0.45*inc/(0.1*pop); bot=0.14*inc/(0.5*pop); avg=inc/pop
Q("Number","MEDIUM",FD,
"A country has a population of 8 million and a total yearly national income of 240 billion US dollars (USD). Official statistics (invented for this question) show that the richest 10% of people receive 45% of the national income, while the poorest 50% receive 14%. A new tax plan would move 2% of the national income from the richest 10% to the poorest 50%.",
[P("Calculate","Calculate the mean income per person for the whole country.",2,["240 × 10⁹ ÷ 8 × 10⁶ (1)",f"{avg:,.0f} USD (1)".replace(","," ")],"D",f"{avg:,.0f} USD".replace(","," ")),
 P("Calculate","Calculate the mean income of a person in the richest 10%.",3,["0.1 × 8 000 000 = 800 000 people (1)","0.45 × 240 × 10⁹ = 1.08 × 10¹¹ USD (1)",f"{top:,.0f} USD (1)".replace(","," ")],"D",f"{top:,.0f} USD".replace(","," ")),
 P("Calculate","Calculate the mean income of a person in the poorest 50%.",2,["0.14 × 240 × 10⁹ ÷ 4 000 000 (1)",f"{bot:,.0f} USD (1)".replace(","," ")],"D",f"{bot:,.0f} USD".replace(","," ")),
 P("Calculate","Express the ratio (mean income in richest 10%) : (mean income in poorest 50%) in the form n : 1, correct to the nearest whole number.",2,[f"{top:,.0f} ÷ {bot:,.0f} (1)".replace(",", " "),f"{round(top/bot)} : 1 (1)"],"D",f"{round(top/bot)} : 1"),
 P("Calculate","Calculate the new mean income in the richest 10% and the poorest 50% after the tax plan, and the new ratio in the form n : 1 to 1 decimal place.",3,[f"Richest: 43% → {0.43*inc/(0.1*pop):,.0f} USD (1)".replace(",", " "),f"Poorest: 16% → {0.16*inc/(0.5*pop):,.0f} USD (1)".replace(",", " "),f"Ratio {(0.43/0.1)/(0.16/0.5):.1f} : 1 (1)"],"D",f"{(0.43/0.1)/(0.16/0.5):.1f} : 1"),
 P("Justify","A politician says that the plan \"makes everyone equally rich\". Justify whether this claim is correct.",3,["Ratio only falls from 16 : 1 to 13.4 : 1 (1)","Richest still receive more than 13 times as much per person (1)","Claim is incorrect; inequality falls but is not removed (1)"],"C","Incorrect")])
