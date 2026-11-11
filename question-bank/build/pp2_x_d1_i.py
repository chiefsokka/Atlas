import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part
IR = "identities and relationships"
PC = "personal and cultural expression"
d=math.degrees; rad=math.radians

# Q34 cathedral spire
r=3; hc=12; hs=8
l=math.hypot(r,hs); csa=math.pi*r*l; vc=math.pi*r*r*hs/3; vcy=math.pi*r*r*hc
ang=d(math.atan(hs/r)); tour=d(math.atan((20-1.6)/20))
vm=vc*1e6/40**3
PP("Extended Mathematics","D-REALLIFE","Geometry and trigonometry","HARD",
 context="A cathedral in an old trading town has a cylindrical tower of radius 3 m and height 12 m, topped by a copper-clad conical spire of height 8 m and base radius 3 m. A heritage group is building a 1 : 40 scale model for visitors. Copper sheet costs 95 dollars per m² for the curved surface of the spire.",
 global_context=PC,
 parts=[
  part("Calculate","Calculate the slant height of the cone, to 3 significant figures.",2,["√(3² + 8²) (1)",f"{l:.3g} m (1)"],"D",f"{l:.3g} m"),
  part("Calculate","Calculate the curved surface area of the spire, to 3 significant figures.",2,["π × 3 × 8.544 (1)",f"{csa:.3g} m² (1)"],"D",f"{csa:.3g} m²"),
  part("Calculate","Calculate the cost of the copper sheet, to the nearest 10 dollars.",2,[f"{csa:.2f} × 95 (1)",f"{csa*95:.0f}, i.e. about {round(csa*95,-1):.0f} dollars (1)"],"D",f"{round(csa*95,-1):.0f}"),
  part("Calculate","Calculate the volume of the spire, to 3 significant figures.",2,["⅓ × π × 3² × 8 (1)",f"{vc:.3g} m³ (1)"],"D",f"{vc:.3g} m³"),
  part("Calculate","Calculate the volume of the cylindrical tower, to 3 significant figures.",2,["π × 3² × 12 (1)",f"{vcy:.3g} m³ (1)"],"D",f"{vcy:.3g} m³"),
  part("Calculate","A visitor with eye height 1.6 m stands on level ground 20 m from the centre line of the tower. Calculate the angle of elevation of the tip of the spire, to 1 decimal place.",3,["Tip height 12 + 8 = 20 m, so 18.4 m above eye level (1)","tan θ = 18.4 ÷ 20 (1)",f"θ = {tour:.1f}° (1)"],"D",f"{tour:.1f}°"),
  part("Calculate","Calculate the volume of the model's spire in cm³, to 3 significant figures.",3,["Volume scale factor 40³ = 64 000 (1)","75.4 m³ = 75 398 224 cm³ (1)",f"{vm:.3g} cm³ (1)"],"D",f"{vm:.3g} cm³"),
 ])

# Q35 lanterns
A=[32*1.5**i for i in range(6)]; SA=sum(A)
B=[32+40*i for i in range(6)]; SB=sum(B)
PP("Extended Mathematics","D-REALLIFE","Sequences and series","HARD",
 context="At a lantern festival, volunteers release sky lanterns each evening. Plan A: 32 lanterns on night 1, and each night 1.5 times as many as the night before. Plan B: 32 lanterns on night 1 and 40 more each night than the night before. The festival lasts 6 nights and the organisers have a supply of 1000 lanterns.",
 global_context=PC,
 parts=[
  part("Show that","Show that Plan A is a geometric sequence and write the number of lanterns on night 2 and night 3.",2,["Common ratio 1.5 (1)","48 and 72 (1)"],"D","48, 72"),
  part("Find","Find an expression for the number of lanterns released on night n under Plan A.",1,["32 × 1.5^(n − 1) (1)"],"D","32 × 1.5^(n−1)"),
  part("Calculate","Calculate the number of lanterns released on night 6 under Plan A.",1,[f"{A[5]:.0f} (1)"],"D",f"{A[5]:.0f}"),
  part("Calculate","Calculate the total number of lanterns used in the 6 nights under Plan A.",3,["S = 32(1.5⁶ − 1) ÷ (1.5 − 1) (1)","= 32 × 10.390625 ÷ 0.5 (1)",f"{SA:.0f} lanterns (1)"],"D",f"{SA:.0f}"),
  part("Show that","The organisers think about a 7th night under Plan A. Show that they would not have enough lanterns.",3,["Night 7: 243 × 1.5 = 364.5, so 365 lanterns (1)",f"Total {SA:.0f} + 365 = {SA+365:.0f} (1)","1030 > 1000 (1)"],"D","1030 > 1000"),
  part("Calculate","Calculate the total number of lanterns under Plan B for the 6 nights.",3,["Night 6: 32 + 5 × 40 = 232 (1)","S = 6/2 × (32 + 232) (1)",f"{SB} lanterns (1)"],"D",f"{SB}"),
  part("Justify","The mayor wants at least 700 lanterns released over the 6 nights and for as few as possible to be left unused. Justify which plan to choose.",3,[f"Plan A gives {SA:.0f} < 700, so does not meet the target (1)",f"Plan B gives {SB} ≥ 700 (1)",f"Plan B uses {SB}, leaving {1000-SB} lanterns spare (1)"],"C","Plan B"),
  part("Comment","Comment on one limitation of assuming lantern numbers rise by a constant ratio each night.",2,["Crowd size and weather are not constant (1)","Growth cannot continue indefinitely; supply limits apply (1)"],"C","Supply and crowd limits"),
 ])

# Q39 chess
G=lambda n:n*(n-1)//2
PP("Extended Mathematics","D-REALLIFE","Algebra","HARD",
 context="A chess club runs a round-robin tournament, in which each of n players plays every other player exactly once. Each game lasts 1.5 hours. The club has 3 boards, so 3 games can be played at the same time. The hall is available for 8 hours each day.",
 global_context=IR,
 parts=[
  part("Calculate","Calculate the number of games with 8 players.",1,["8 × 7 ÷ 2 = 28 (1)"],"D","28"),
  part("Complete","Complete the table of games G for n = 4, 5, 6.",2,["6 and 10 (1)","15 (1)"],"D","6, 10, 15"),
  part("Explain","Explain why G = n(n − 1) ÷ 2.",2,["Each player plays n − 1 opponents, giving n(n − 1) pairings (1)","Each game counted twice, so divide by 2 (1)"],"C","Each game counted twice"),
  part("Solve","The tournament has 45 games. Form and solve an equation to find n.",3,["n(n − 1) = 90, n² − n − 90 = 0 (1)","(n − 10)(n + 9) = 0 (1)","n = 10 (reject −9) (1)"],"D","n = 10"),
  part("Calculate","For the 45-game tournament, calculate the number of days the hall is needed.",3,["45 ÷ 3 = 15 rounds (1)","15 × 1.5 = 22.5 hours (1)","22.5 ÷ 8 = 2.8, so 3 days (1)"],"D","3 days"),
  part("Solve","In a double round-robin each pair plays twice, so there are n(n − 1) games. A tournament has 132 games. Find n.",3,["n² − n − 132 = 0 (1)","(n − 12)(n + 11) = 0 (1)","n = 12 (1)"],"D","n = 12"),
  part("Justify","The club has 24 players. Justify whether a round-robin is practical, comparing it with a knockout tournament (23 games).",3,[f"Round-robin has {G(24)} games (1)",f"{G(24)} ÷ 3 = {G(24)//3} rounds, {G(24)//3*1.5:.0f} hours, about {G(24)//3*1.5/8:.1f} days (1)","Knockout needs 23 games, so it is far more practical although players may play fewer games (1)"],"C","Impractical; use knockout"),
 ])

# Q40 theatre spotlights
AB=6; AT=9.5; BT=8.2
cosT=(AT**2+BT**2-AB**2)/(2*AT*BT); T=d(math.acos(cosT))
cosA=(AB**2+AT**2-BT**2)/(2*AB*AT); A_=d(math.acos(cosA))
area=0.5*AT*BT*math.sin(math.acos(cosT))
h=2*area/AB
MT=math.sqrt(9+AT**2-2*3*AT*cosA)
ratio=(AT/BT)**2
PP("Extended Mathematics","D-REALLIFE","Geometry and trigonometry","HARD",
 context="A theatre technician lights a point T on the stage with two spotlights A and B fixed on a horizontal bar. The spotlights are 6 m apart. The distance from A to T is 9.5 m and from B to T is 8.2 m. Light intensity at T is inversely proportional to the square of the distance from the lamp.",
 global_context=PC,
 parts=[
  part("Calculate","Calculate the angle ATB between the two beams, to 1 decimal place.",3,["Cosine rule with the angle opposite AB (1)","cos T = (9.5² + 8.2² − 6²) ÷ (2 × 9.5 × 8.2) (1)",f"T = {T:.1f}° (1)"],"D",f"{T:.1f}°"),
  part("Calculate","Calculate the angle TAB, to 1 decimal place.",3,["Cosine rule (1)","cos A = (6² + 9.5² − 8.2²) ÷ (2 × 6 × 9.5) (1)",f"A = {A_:.1f}° (1)"],"D",f"{A_:.1f}°"),
  part("Calculate","Calculate the area of triangle ABT, to 3 significant figures.",2,["½ × 9.5 × 8.2 × sin T (1)",f"{area:.3g} m² (1)"],"D",f"{area:.3g} m²"),
  part("Calculate","Hence find the perpendicular distance from T to the line AB, to 3 significant figures.",2,["Area = ½ × 6 × h (1)",f"h = {h:.3g} m (1)"],"D",f"{h:.3g} m"),
  part("Calculate","A third lamp M is at the midpoint of AB. Calculate MT, to 3 significant figures.",3,["Triangle AMT with AM = 3 (1)","MT² = 3² + 9.5² − 2 × 3 × 9.5 × cos A (1)",f"MT = {MT:.3g} m (1)"],"D",f"{MT:.3g} m"),
  part("Justify","Justify which of lamps A or B gives the brighter light at T and by what percentage, assuming the lamps are identical.",3,["B is closer so brighter (1)",f"Intensity ratio (9.5 ÷ 8.2)² = {ratio:.3f} (1)",f"B is about {(ratio-1)*100:.0f}% brighter (1)"],"C",f"B, about {(ratio-1)*100:.0f}% brighter"),
  part("Suggest","Suggest one way to make the two lamps give equal brightness at T, and explain why it works.",2,["Move A closer or increase B's distance / dim B (1)","Equal distances or intensities give equal light by the inverse-square rule (1)"],"C","Equalise distance or power"),
 ])

# Q42 hip-hop studio
cf=[12,42,78,108,120]
med=20+(60-42)/36*5
q1=15+(30-12)/30*5; q3=25+(90-78)/30*10
u28=78+0.3*30
u18=12+0.6*30
mids=[12.5,17.5,22.5,30,45]; fr=[12,30,36,30,12]
mean=sum(m*f for m,f in zip(mids,fr))/120
print(med,q1,q3,u28,u18,mean)
PP("Extended Mathematics","D-REALLIFE","Statistics and probability","HARD",
 context="A hip-hop dance studio records the ages of its 120 members.\nAge a (years) | 10 ≤ a < 15 | 15 ≤ a < 20 | 20 ≤ a < 25 | 25 ≤ a < 35 | 35 ≤ a < 55\nMembers | 12 | 30 | 36 | 30 | 12\nThe studio is planning classes and discounts.",
 global_context=IR,
 parts=[
  part("Complete","Write down the cumulative frequencies for the five classes.",2,["12, 42, 78 (1)","108, 120 (1)"],"D","12, 42, 78, 108, 120"),
  part("Estimate","Estimate the median age, to 1 decimal place, using the assumption that ages are spread evenly within a class.",3,["60th value lies in 20 ≤ a < 25 (1)","20 + (60 − 42) ÷ 36 × 5 (1)",f"{med:.1f} years (1)"],"D",f"{med:.1f}"),
  part("Estimate","Estimate the interquartile range, to 1 decimal place.",3,[f"Q1 (30th value) = {q1:.1f} (1)",f"Q3 (90th value) = {q3:.2f} (1)",f"IQR = {q3-q1:.1f} years (1)"],"D",f"{q3-q1:.1f}"),
  part("Estimate","Estimate the number of members younger than 28.",2,["Part of the 25-35 class: 3/10 × 30 = 9 (1)","78 + 9 = 87 (1)"],"D","87"),
  part("Calculate","Members aged under 18 receive a discount. Estimate the percentage of members who qualify.",2,["12 + 0.6 × 30 = 30 (1)","30 ÷ 120 = 25% (1)"],"D","25%"),
  part("Calculate","Calculate an estimate of the mean age.",3,["Midpoints 12.5, 17.5, 22.5, 30, 45 (1)","Σfx = 2925 (1)",f"2925 ÷ 120 = {mean:.1f} years (1)"],"D",f"{mean:.1f}"),
  part("Explain","Compare the mean and median and say what this tells you about the shape of the age distribution.",2,[f"Mean {mean:.1f} > median {med:.1f} (1)","Distribution is positively skewed: a few older members raise the mean (1)"],"C","Positive skew"),
  part("Justify","The studio will promote a new beginner class to its largest age group. Justify which age group to target, taking the class widths into account.",2,["Frequency density: 20-25 has 36 ÷ 5 = 7.2 per year, highest (1)","Target ages 20 to 25, even though the 25-35 class is wider (1)"],"C","Ages 20-25"),
 ])

# Q45 kite festival
L=80; el=52
H=L*math.sin(rad(el)); Hd=L*math.cos(rad(el))
BC=math.sqrt(Hd**2+35**2-2*Hd*35*math.cos(rad(70)))
elB=d(math.atan(H/BC)); str_B=math.hypot(BC,H)
maxang=d(math.acos(50/80))
PP("Extended Mathematics","D-REALLIFE","Geometry and trigonometry","HARD",
 context="At a kite festival a team member at ground point A flies a kite K on a straight 80 m line at an angle of elevation of 52°. The kite is directly above ground point C. A second team member stands at B, 35 m from A, where angle CAB = 70°. The ground is level. Festival rules say a kite must be at least 50 m horizontally from the person flying it.",
 global_context=PC,
 parts=[
  part("Calculate","Calculate the height of the kite above the ground, to 3 significant figures.",2,["80 sin 52° (1)",f"{H:.3g} m (1)"],"D",f"{H:.3g} m"),
  part("Calculate","Calculate the horizontal distance AC, to 3 significant figures.",2,["80 cos 52° (1)",f"{Hd:.3g} m (1)"],"D",f"{Hd:.3g} m"),
  part("Calculate","Calculate the distance BC, to 3 significant figures.",3,["BC² = AC² + AB² − 2 × AC × AB × cos 70° (1)","Substitution with AC = 49.25 and AB = 35 (1)",f"BC = {BC:.3g} m (1)"],"D",f"{BC:.3g} m"),
  part("Calculate","Calculate the angle of elevation of the kite from B, to 1 decimal place.",2,["tan θ = 63.04 ÷ BC (1)",f"θ = {elB:.1f}° (1)"],"D",f"{elB:.1f}°"),
  part("Calculate","Calculate the length of straight line needed from B to the kite, to 3 significant figures.",2,["√(BC² + 63.04²) (1)",f"{str_B:.3g} m (1)"],"D",f"{str_B:.3g} m"),
  part("Justify","Justify whether the kite at C obeys the festival rule about horizontal distance.",2,["Horizontal distance AC = 49.25 m (1)","49.25 m < 50 m, so the rule is broken by 0.75 m (1)"],"C","Rule broken"),
  part("Determine","Find the greatest angle of elevation, to 1 decimal place, for the 80 m line so that the horizontal distance stays at least 50 m.",3,["80 cos θ ≥ 50 (1)","cos θ ≥ 0.625 (1)",f"θ ≤ {maxang:.1f}° (1)"],"D",f"{maxang:.1f}°"),
  part("Comment","Comment on one assumption made when modelling the kite line as a straight line.",2,["Wind causes the line to sag or curve (1)","Real horizontal distance and height are smaller than calculated (1)"],"C","Line sags"),
 ])
