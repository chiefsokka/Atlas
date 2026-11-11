import sys, os, math, statistics as st
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part
IR = "identities and relationships"
PC = "personal and cultural expression"

# Q33 swimming club
A=[62.4,61.8,63.0,62.1,61.5,62.7,62.4,61.9,62.2]
B=[60.9,63.8,61.2,62.9,60.5,64.1,61.0,63.5,62.3]
def quart(x):
    s=sorted(x); n=len(s); m=n//2
    lo=s[:m]; hi=s[m+1:] if n%2 else s[m:]
    return st.median(lo), st.median(s), st.median(hi)
qa=quart(A); qb=quart(B)
meanA=sum(A)/9; meanB=sum(B)/9
rngA=max(A)-min(A); rngB=max(B)-min(B)
iqrA=qa[2]-qa[0]; iqrB=qb[2]-qb[0]
print("swim",meanA,meanB,qa,qb,rngA,rngB,iqrA,iqrB)
PP("Extended Mathematics","D-REALLIFE","Statistics and probability","EASY",
 context="A swimming club is choosing one swimmer for a 100 m freestyle relay and records two swimmers' times, in seconds, from nine training races.\nSwimmer A | 62.4 | 61.8 | 63.0 | 62.1 | 61.5 | 62.7 | 62.4 | 61.9 | 62.2\nSwimmer B | 60.9 | 63.8 | 61.2 | 62.9 | 60.5 | 64.1 | 61.0 | 63.5 | 62.3\nThe coach uses the quartile method that excludes the median from each half when n is odd.",
 global_context=IR,
 parts=[
  part("Calculate","Calculate the mean time for each swimmer, to 2 decimal places.",2,[f"Mean A = {meanA:.2f} s (1)",f"Mean B = {meanB:.2f} s (1)"],"D",f"A {meanA:.2f}, B {meanB:.2f}"),
  part("State","Write down the median time for each swimmer.",2,[f"Ordered A: median {qa[1]} s (1)",f"Ordered B: median {qb[1]} s (1)"],"D",f"A {qa[1]}, B {qb[1]}"),
  part("Calculate","Calculate the range for each swimmer.",2,[f"A: {max(A)} − {min(A)} = {rngA:.1f} s (1)",f"B: {max(B)} − {min(B)} = {rngB:.1f} s (1)"],"D",f"A {rngA:.1f}, B {rngB:.1f}"),
  part("Calculate","Calculate the interquartile range for each swimmer.",3,[f"A: Q1 = {qa[0]:.2f}, Q3 = {qa[2]:.2f} (1)",f"B: Q1 = {qb[0]:.2f}, Q3 = {qb[2]:.2f} (1)",f"IQR A = {iqrA:.2f} s, IQR B = {iqrB:.2f} s (1)"],"D",f"A {iqrA:.2f}, B {iqrB:.2f}"),
  part("Compare","Compare the two swimmers' performances using a measure of average and a measure of spread.",3,[f"Averages are very similar (means {meanA:.2f} and {meanB:.2f}) (1)","A has the smaller range and IQR, so is more consistent (1)","B's times vary much more from race to race (1)"],"C","Similar average; A far more consistent"),
  part("Justify","The relay needs a reliable time. Justify which swimmer the coach should choose.",3,["Chooses Swimmer A (1)","Uses spread: A's IQR/range much smaller (1)","Mentions similar average so no speed is lost / B's best 60.5 s but worst 64.1 s (1)"],"C","Swimmer A"),
 ])

# Q37 vinyl record
rpm=100/3
revs=rpm*22
c_out=2*math.pi*14.5; c_in=2*math.pi*6
v_out=rpm/60*c_out; v_in=rpm/60*c_in
area=math.pi*(14.5**2-6**2)
frac=math.pi*15**2/31**2
PP("Extended Mathematics","D-REALLIFE","Geometry and trigonometry","EASY",
 context="A collector plays a vinyl record of traditional folk songs. The record is a circle of radius 15 cm and spins at 33⅓ revolutions per minute. The grooves run from radius 14.5 cm (outer) to radius 6 cm (inner). One side plays for 22 minutes. The record is kept in a square sleeve of side 31 cm.",
 global_context=PC,
 parts=[
  part("Calculate","Calculate the number of revolutions during one 22-minute side, to the nearest whole number.",2,["33⅓ × 22 (1)",f"{revs:.0f} revolutions (1)"],"D",f"{revs:.0f}"),
  part("Calculate","Calculate the circumference of the outer groove, to 3 significant figures.",2,["2π × 14.5 (1)",f"{c_out:.1f} cm (3 s.f. {c_out:.3g}) (1)"],"D",f"{c_out:.3g} cm"),
  part("Calculate","Calculate the speed, in cm/s, of a point on the outer groove, to 3 significant figures.",3,["33⅓ rev/min = 0.5556 rev/s (1)",f"Speed = 0.5556 × {c_out:.2f} (1)",f"{v_out:.3g} cm/s (1)"],"D",f"{v_out:.3g} cm/s"),
  part("Calculate","Calculate the speed of a point on the inner groove, to 3 significant figures.",2,[f"Circumference {c_in:.2f} cm (1)",f"{v_in:.3g} cm/s (1)"],"D",f"{v_in:.3g} cm/s"),
  part("Explain","Explain why the outer groove moves faster than the inner groove although the record turns at one fixed rate.",2,["Same time per revolution (1)","Outer groove travels a longer circumference in that time / speed proportional to radius (1)"],"C","Larger radius, longer path"),
  part("Calculate","Calculate the area of the record's grooved region, to 3 significant figures.",3,["π × 14.5² − π × 6² (1)","π × (210.25 − 36) (1)",f"{area:.3g} cm² (1)"],"D",f"{area:.3g} cm²"),
  part("Justify","A shop claims the record covers more than three quarters of its sleeve's area. Justify whether this is correct.",3,[f"Record area π × 15² = {math.pi*225:.1f} cm² (1)",f"Sleeve area 961 cm²; fraction {frac:.3f} (1)",f"{frac*100:.1f}% < 75%, claim is not correct (1)"],"C","No, 73.6%"),
 ])

# Q41 language app inverse
PP("Extended Mathematics","D-REALLIFE","Algebra","EASY",
 context="A learner uses a language app to master a list of 600 Swahili words. If she learns w new words each day, the number of days d needed is given by d = 600 ÷ w.\nWords per day w | 10 | 15 | 20 | 25 | 30 | 40\nDays d | 60 | 40 | 30 | 24 | ? | 15\nShe leaves for a trip to Tanzania in 36 days.",
 global_context=PC,
 parts=[
  part("Complete","Find the missing value in the table.",1,["600 ÷ 30 = 20 (1)"],"D","20 days"),
  part("Calculate","Calculate the number of days needed if she learns 12 words each day, and if she learns 8 words each day.",2,["600 ÷ 12 = 50 days (1)","600 ÷ 8 = 75 days (1)"],"D","50 days; 75 days"),
  part("Describe","Describe how the number of days changes as the number of words per day increases, and name the type of variation.",2,["As w increases, d decreases (1)","Inverse proportion (w × d constant at 600) (1)"],"C","Inverse variation"),
  part("Determine","Determine the least whole number of words per day she must learn to finish in 36 days.",3,["600 ÷ w ≤ 36 (1)","w ≥ 16.67 (1)","17 words per day (1)"],"D","17 words"),
  part("Calculate","She only studies on 6 days of every 7. Calculate the number of whole study days available in 36 calendar days and the least whole number of words per study day to finish.",3,["36 ÷ 7 × 6 = 30.86 so 30 study days (1)","600 ÷ 30 = 20 (1)","20 words per study day (1)"],"D","20 words"),
  part("Justify","Justify whether 17 words per day is realistic for her if she can memorise at most 15 words in a session and does two sessions a day.",2,["Two sessions give up to 30 words a day (1)","17 ≤ 30 so realistic, but 20 needed on study days is also within 30 (1)"],"C","Realistic"),
  part("Explain","Explain one weakness of the model d = 600 ÷ w.",2,["Assumes every day has the same number of new words (1)","Ignores revision time / forgetting of earlier words (1)"],"C","Ignores forgetting"),
 ])
