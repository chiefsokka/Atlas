import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part
IR = "identities and relationships"
PC = "personal and cultural expression"
d=math.degrees; rad=math.radians

# Q6 arched window
half=d(math.asin(0.8)); th=2*half
arc=th/360*2*math.pi; sec=0.5*rad(th); tri=0.5*math.sin(rad(th)); seg=sec-tri
glass=seg*120; trim=(arc+1.6)*18; tot=glass+trim
sag=1-math.cos(rad(half))
PP("Extended Mathematics","D-REALLIFE","Geometry and trigonometry","HARD",
 context="A church in a historic town has an arched window in the shape of a circular segment. The arc belongs to a circle of radius 1.0 m and the straight base (a chord) is 1.6 m long. The glazier charges 120 dollars per m² for stained glass and 18 dollars per metre for lead trim fitted round the whole boundary (arc and chord).",
 global_context=PC,
 parts=[
  part("Show that","Show that the angle at the centre of the circle subtended by the chord is 106.3° to 1 decimal place.",3,["Right-angled triangle with hypotenuse 1.0 and opposite side 0.8 (1)","sin(½θ) = 0.8, ½θ = 53.13° (1)","θ = 106.3° (1)"],"D","106.3°"),
  part("Calculate","Calculate the length of the curved arc, to 3 significant figures.",2,["106.26 ÷ 360 × 2π × 1 (1)",f"{arc:.3g} m (1)"],"D",f"{arc:.3g} m"),
  part("Calculate","Calculate the area of the sector with this angle, to 3 significant figures.",2,["106.26 ÷ 360 × π × 1² (1)",f"{sec:.3g} m² (1)"],"D",f"{sec:.3g} m²"),
  part("Calculate","Calculate the area of the triangle formed by the two radii and the chord, to 3 significant figures.",2,["½ × 1 × 1 × sin 106.26° (1)",f"{tri:.3g} m² (1)"],"D",f"{tri:.3g} m²"),
  part("Calculate","Hence find the area of the glass, to 3 significant figures.",1,[f"{sec:.4f} − {tri:.4f} = {seg:.3g} m² (1)"],"D",f"{seg:.3g} m²"),
  part("Calculate","Calculate the total cost of the glass and lead trim, to the nearest dollar.",3,[f"Glass {seg:.4f} × 120 = {glass:.2f} (1)",f"Trim (arc + 1.6) × 18 = {trim:.2f} (1)",f"Total {tot:.0f} dollars (1)"],"D",f"{tot:.0f} dollars"),
  part("Justify","A heritage rule requires the arch to rise at least 0.45 m above the chord. Justify whether the window meets the rule.",3,["Distance from centre to chord = cos 53.13° = 0.6 (1)","Height of arch = 1 − 0.6 = 0.4 m (1)","0.4 < 0.45, so the rule is not met (1)"],"C","No: 0.4 m"),
 ])

# Q11 choir
from math import comb
pall=3/11
atl_ten=1-(9*8*7)/(12*11*10)
two_alto=comb(4,2)*comb(8,1)/comb(12,3)
no_ten=(9*8*7)/(12*11*10)
PP("Extended Mathematics","D-REALLIFE","Statistics and probability","HARD",
 context="A school choir has 12 members for a regional festival: 5 sopranos, 4 altos and 3 tenors. The conductor chooses 3 members at random, without replacement, to perform a solo trio at the opening ceremony.",
 global_context=PC,
 parts=[
  part("Write down","Write down the probability that the first member chosen is a soprano.",1,["5/12 (1)"],"D","5/12"),
  part("Calculate","Find the probability that the first two members chosen are both sopranos.",2,["5/12 × 4/11 (1)","5/33 (1)"],"D","5/33"),
  part("Calculate","Find the probability that one soprano, one alto and one tenor are chosen.",3,["Number of ordered choices 5 × 4 × 3 = 60 (1)","6 orders: 6 × 60 ÷ (12 × 11 × 10) (1)","3/11 (1)"],"D","3/11"),
  part("Calculate","Find the probability that at least one tenor is chosen, to 3 significant figures.",3,["P(no tenor) = 9/12 × 8/11 × 7/10 (1)",f"= {no_ten:.4f} (1)",f"1 − {no_ten:.4f} = {atl_ten:.3f} (1)"],"D",f"{atl_ten:.3f}"),
  part("Calculate","Find the probability that exactly two altos are chosen.",3,["Ways to choose 2 altos 6 (1)","Ways to choose the third from the other 8 members: 8; total ways C(12,3) = 220 (1)","48/220 = 12/55 (1)"],"D","12/55"),
  part("Show that","Show that each individual member has probability ¼ of being chosen.",2,["P = 3/12 (1)","= ¼ (1)"],"D","1/4"),
  part("Justify","The conductor wants every voice part represented. Justify whether random choice is a suitable method.",3,["P(no tenor) = 0.382 (1)","About 38% of random choices have no tenor, so representation is not guaranteed (1)","Suggest choosing one from each part instead (1)"],"C","Not suitable"),
 ])

# Q12 dance troupe
Pf=lambda p:-10*p*p+300*p-1200
disc=math.sqrt(900-480)
r1=(30-disc)/2; r2=(30+disc)/2
PP("Extended Mathematics","D-REALLIFE","Functions and graphs","HARD",
 context="A dance troupe stages a hip-hop show. If the ticket price is p dollars, the expected attendance is A = 300 − 10p people. The show's costs are 1200 dollars. The profit in dollars is P = revenue − costs.",
 global_context=PC,
 parts=[
  part("Calculate","Find the attendance and the revenue when p = 8.",2,["A = 220 (1)","Revenue 8 × 220 = 1760 dollars (1)"],"D","220; 1760"),
  part("Show that","Show that P = −10p² + 300p − 1200.",2,["Revenue p(300 − 10p) (1)","P = 300p − 10p² − 1200 (1)"],"D","P = −10p² + 300p − 1200"),
  part("Solve","Find the ticket prices at which the troupe just breaks even, to 2 decimal places.",3,["p² − 30p + 120 = 0 (1)","Quadratic formula (1)",f"p = {r1:.2f} or {r2:.2f} (1)"],"D",f"{r1:.2f} or {r2:.2f}"),
  part("Determine","Find the ticket price that gives the greatest profit and the value of that profit.",3,["Axis p = −300 ÷ (2 × −10) = 15 (1)","Substitution (1)","P = 1050 dollars (1)"],"D","15 dollars; 1050"),
  part("Calculate","A local rule says the price cannot be above 12 dollars. Find the greatest profit under this rule.",2,["Maximum at p = 12 because 12 < 15 and P rises up to 15 (1)",f"P(12) = {Pf(12):.0f} dollars (1)"],"D",f"{Pf(12):.0f}"),
  part("Justify","The troupe prefers a price of 12 dollars to 15 dollars to make the show accessible. Justify this choice using the model.",3,[f"Profit loss only {Pf(15)-Pf(12):.0f} dollars (1)","Attendance 180 instead of 150, so 30 more people (1)","Small loss of profit for wider access (1)"],"C","Loses 90 dollars, gains 30 audience"),
  part("Comment","Comment on one limitation of using A = 300 − 10p to predict attendance.",2,["Linear demand rarely continues at extreme prices (1)","Venue capacity or competing events not included (1)"],"C","Linear demand assumption"),
 ])

# Q15 ferris wheel
h=lambda t:14-12*math.cos(rad(4.5*t))
PP("Extended Mathematics","D-REALLIFE","Functions and graphs","HARD",
 context="A festival Ferris wheel has radius 12 m with its centre 14 m above the ground. It turns once every 80 seconds. A passenger's height h metres above the ground t seconds after boarding at the lowest point is h = 14 − 12 cos(4.5t), where the angle is in degrees.",
 global_context=PC,
 parts=[
  part("State","State the lowest and highest heights of the passenger.",2,["2 m (1)","26 m (1)"],"D","2 m; 26 m"),
  part("Calculate","Calculate the height at t = 20 seconds.",1,["cos 90° = 0, h = 14 m (1)"],"D","14 m"),
  part("Calculate","Calculate the height at t = 10 seconds, to 3 significant figures.",2,["cos 45° = 0.7071 (1)",f"h = {h(10):.3g} m (1)"],"D",f"{h(10):.3g} m"),
  part("Solve","Solve 14 − 12 cos(4.5t) = 20 for 0 ≤ t ≤ 80, giving both values of t to 1 decimal place.",3,["cos(4.5t) = −0.5 (1)","4.5t = 120° or 240° (1)","t = 26.7 s and t = 53.3 s (1)"],"D","26.7 s and 53.3 s"),
  part("Calculate","Calculate the time during one turn that the passenger is above 20 m.",2,["53.33 − 26.67 (1)","26.7 s (1)"],"D","26.7 s"),
  part("Justify","The festival advertises a photo-opportunity of at least 20 seconds above 20 m on each ride. Justify whether one turn meets this claim.",2,["26.7 s ≥ 20 s (1)","Claim is met with 6.7 s to spare (1)"],"C","Met"),
  part("Write down","A new wheel with the same size turns once every 60 seconds. Write down the new equation for h.",2,["Angle per second 360 ÷ 60 = 6° (1)","h = 14 − 12 cos(6t) (1)"],"D","h = 14 − 12 cos(6t)"),
  part("Show that","Show that a passenger on the new wheel is above 20 m for 20 seconds in each turn, and compare this with the old wheel.",2,["6t = 120° and 240° gives t = 20 s and 40 s, so 20 s above 20 m (1)","Shorter than 26.7 s, although the fraction of the turn (one third) is the same (1)"],"C","20 s; same fraction"),
 ])
