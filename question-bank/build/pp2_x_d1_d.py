import sys, os, math, statistics as st
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part
IR = "identities and relationships"
PC = "personal and cultural expression"

# Q4 forgetting curve
RA=lambda t:100*0.85**t; RB=lambda t:100*0.92**t
tA50=math.log(0.5)/math.log(0.85); tB50=math.log(0.5)/math.log(0.92); tA60=math.log(0.6)/math.log(0.85)
PP("Extended Mathematics","D-REALLIFE","Functions and graphs","MEDIUM",
 context="A language-learning app models how much of a new vocabulary list a learner still remembers t days after studying it, without any review. Model A (typical learner): R = 100 × 0.85ᵗ. Model B (learner using the app's memory cards): R = 100 × 0.92ᵗ. In both, R is the percentage remembered.",
 global_context=PC,
 parts=[
  part("Calculate","Use Model A to find R when t = 0 and when t = 3, to 3 significant figures.",2,["t = 0: R = 100 (1)",f"t = 3: R = {RA(3):.3g}% (1)"],"D",f"100; {RA(3):.3g}"),
  part("Calculate","Use Model A to find the percentage remembered after 7 days, to 3 significant figures.",1,[f"{RA(7):.3g}% (1)"],"D",f"{RA(7):.3g}%"),
  part("Solve","Find, to 2 significant figures, after how many days Model A predicts that a learner remembers less than 50%.",3,["0.85ᵗ = 0.5 (1)","t = ln 0.5 ÷ ln 0.85 (1)",f"t = {tA50:.1f} days, so after about {tA50:.2g} days (1)"],"D",f"{tA50:.2g} days"),
  part("Show that","Show that Model B predicts the learner using memory cards remembers more after 7 days than Model A.",2,[f"Model B: R = {RB(7):.3g}% (1)",f"{RB(7):.3g}% > {RA(7):.3g}% (1)"],"D",f"{RB(7):.3g}% > {RA(7):.3g}%"),
  part("Determine","Determine how many days longer Model B takes than Model A to fall to 50%, to 1 decimal place.",2,[f"Model B: t = {tB50:.2f} days (1)",f"Difference {tB50-tA50:.1f} days (1)"],"D",f"{tB50-tA50:.1f} days"),
  part("Explain","State the value that R approaches as t becomes very large and explain what this means for the learner.",2,["R approaches 0 (1)","The model never predicts exactly 0%: some memory remains/forgetting slows (1)"],"C","Approaches 0"),
  part("Justify","The app sends a review reminder when a learner's remembered percentage in Model A would fall below 60%. Justify the whole number of days after which the reminder should be sent.",3,[f"0.85ᵗ = 0.6 gives t = {tA60:.2f} (1)","Reminder must be before 60% is lost, so after 3 days (1)","R(3) = 61.4% ≥ 60% but R(4) = 52.2% < 60% (1)"],"C","After 3 days"),
  part("Comment","Comment on one limitation of using Model A for every learner.",2,["Individual differences, word difficulty, study method (1)","Model assumes constant decay rate per day (1)"],"C","Not all learners the same"),
 ])

# Q7 netball club tree
pT=0.8
both=0.8*0.9; one=0.8*0.1+0.2*0.5; atl=1-0.2*0.5; thu=0.8*0.9+0.2*0.5
cond=both/thu
PP("Extended Mathematics","D-REALLIFE","Statistics and probability","MEDIUM",
 context="A netball club has two training sessions a week, on Tuesday and Thursday. The probability that a member attends Tuesday is 0.8. If a member attends Tuesday, the probability they attend Thursday is 0.9. If a member does not attend Tuesday, the probability they attend Thursday is 0.5. The club has 40 members.",
 global_context=IR,
 parts=[
  part("Complete","Complete a probability tree diagram: state the probability of not attending Tuesday, and of not attending Thursday after attending Tuesday.",2,["0.2 (1)","0.1 (1)"],"D","0.2; 0.1"),
  part("Calculate","Find the probability that a member attends both sessions.",1,["0.8 × 0.9 = 0.72 (1)"],"D","0.72"),
  part("Calculate","Find the probability that a member attends exactly one session.",3,["Tue only 0.8 × 0.1 = 0.08 (1)","Thu only 0.2 × 0.5 = 0.10 (1)","0.18 (1)"],"D","0.18"),
  part("Calculate","Find the probability that a member attends at least one session.",2,["1 − 0.2 × 0.5 (1)","0.9 (1)"],"D","0.9"),
  part("Estimate","Estimate how many of the 40 members attend both sessions.",2,["40 × 0.72 (1)","28.8, about 29 members (1)"],"D","29"),
  part("Calculate","A member is known to have attended Thursday. Find the probability that they also attended Tuesday.",3,[f"P(Thursday) = 0.72 + 0.10 = {thu:.2f} (1)","0.72 ÷ 0.82 (1)",f"{cond:.3f} (1)"],"D",f"{cond:.3f}"),
  part("Justify","The coach says attending Thursday is independent of attending Tuesday. Justify whether this is true.",3,["P(Thu) = 0.82 (1)","P(Thu | Tue) = 0.9 (1)","0.9 ≠ 0.82, so not independent (1)"],"C","Not independent"),
 ])

# Q8 social media followers
F=lambda n:1200*1.06**n
cross=next(n for n in range(1,200) if F(n)>2000+45*n)
n3000=math.log(3000/1200)/math.log(1.06)
PP("Extended Mathematics","D-REALLIFE","Sequences and series","MEDIUM",
 context="A fashion creator has 1200 followers on a video platform. Her follower count grows by 6% each week. A second creator, who focuses on traditional dress, starts with 2000 followers and gains 45 new followers each week.",
 global_context=PC,
 parts=[
  part("Calculate","Calculate the first creator's followers after 1 week and after 2 weeks.",2,["1272 (1)",f"{F(2):.2f}, so about 1348 (1)"],"D","1272; 1348"),
  part("Write down","Write an expression for the first creator's followers after n weeks.",1,["1200 × 1.06ⁿ (1)"],"D","1200 × 1.06ⁿ"),
  part("Calculate","Calculate her followers after 12 weeks, to the nearest whole number.",2,["1200 × 1.06¹² (1)",f"{F(12):.0f} (1)"],"D",f"{F(12):.0f}"),
  part("Calculate","Calculate the percentage increase in her followers over the first 12 weeks, to 3 significant figures.",2,[f"({F(12):.0f} − 1200) ÷ 1200 (1)",f"{(F(12)/1200-1)*100:.3g}% (1)"],"D",f"{(F(12)/1200-1)*100:.3g}%"),
  part("Determine","Determine the number of whole weeks until the first creator has at least 3000 followers.",3,["1200 × 1.06ⁿ ≥ 3000 (1)",f"n ≥ {n3000:.2f} (1)","16 weeks (1)"],"D","16 weeks"),
  part("Determine","Find the first week in which the first creator has more followers than the second creator.",3,["Second: 2000 + 45n (1)",f"n = {cross-1}: {F(cross-1):.0f} vs {2000+45*(cross-1)} (1)",f"n = {cross}: {F(cross):.0f} > {2000+45*cross}; week {cross} (1)"],"D",f"week {cross}"),
  part("Justify","Justify which model, geometric or arithmetic, is more likely to predict follower counts well over three years.",3,["Chooses either model with reasoning (1)","Exponential growth of 6% a week becomes unrealistic (over 3 years it predicts millions) (1)","Neither is perfect: growth likely slows as the audience saturates (1)"],"C","Neither fits long term"),
 ])

# Q13 box plot classes
PP("Extended Mathematics","D-REALLIFE","Statistics and probability","MEDIUM",
 context="Two Year 10 classes of 32 students took the same Spanish vocabulary test out of 30. The five-number summaries are:\nClass P | min 8 | Q1 14 | median 18 | Q3 23 | max 30\nClass Q | min 4 | Q1 15 | median 19 | Q3 21 | max 28\nAn outlier is a value more than 1.5 × IQR below Q1 or above Q3.",
 global_context=PC,
 parts=[
  part("Calculate","Find the interquartile range of each class.",2,["P: 23 − 14 = 9 (1)","Q: 21 − 15 = 6 (1)"],"D","P 9; Q 6"),
  part("Calculate","Find the range of each class.",1,["P 22, Q 24 (1)"],"D","22; 24"),
  part("Determine","Use the outlier rule to decide whether Class Q's lowest mark of 4 is an outlier. Show the lower fence.",3,["1.5 × 6 = 9 (1)","Lower fence 15 − 9 = 6 (1)","4 < 6, so it is an outlier (1)"],"D","Yes, outlier"),
  part("Estimate","Estimate the number of students in Class P who scored more than 23.",1,["One quarter of 32 = 8 (1)"],"D","8"),
  part("Compare","Compare the middle 50% of the marks in the two classes.",3,["Class Q has the higher median 19 vs 18 (1)","Class Q's IQR is smaller (1)","So Class Q's middle half is higher and more consistent (1)"],"C","Q higher, more consistent"),
  part("Justify","The teacher will give a prize for the class that performed more consistently. Justify the class she should choose, and say what effect the outlier has on your answer.",3,["Class Q by IQR (1)","Range of Q (24) is larger than P (22) because of the outlier (1)","IQR is unaffected by the outlier, so a better measure here (1)"],"C","Class Q"),
  part("Explain","Explain why a teacher should use the median rather than the mean to describe Class Q's typical mark.",2,["Mean is affected by the outlier 4 (1)","Median is resistant to extreme values (1)"],"C","Median resistant to outliers"),
 ])

# Q16 mural
r=2.4
rect=4.8*2.5; semi=0.5*math.pi*r*r; total=rect+semi
litres=total*2/8
trim=4.8+2.5+2.5+math.pi*r
scale_w=480/20; scale_h=250/20
opts={"3×1 L + 1×2.5 L":3*13.5+28.9,"2×2.5 L + 1×1 L":2*28.9+13.5,"3×2.5 L":3*28.9,"6×1 L":6*13.5}
print(litres,opts)
PP("Extended Mathematics","D-REALLIFE","Geometry and trigonometry","MEDIUM",
 context="Students paint a mural of a local dance tradition on a wall panel. The panel is a rectangle 4.8 m wide and 2.5 m high, with a semicircle of diameter 4.8 m on top. Paint covers 8 m² per litre for one coat and two coats are needed. Paint is sold in 1 litre tins at 13.50 dollars and 2.5 litre tins at 28.90 dollars. A decorative trim will run round the whole outline of the panel.",
 global_context=PC,
 parts=[
  part("Calculate","Calculate the area of the rectangular part.",1,["4.8 × 2.5 = 12 m² (1)"],"D","12 m²"),
  part("Calculate","Calculate the area of the semicircle, to 3 significant figures.",2,["½ × π × 2.4² (1)",f"{semi:.3g} m² (1)"],"D",f"{semi:.3g} m²"),
  part("Calculate","Calculate the total area of the panel, to 3 significant figures.",1,[f"{total:.3g} m² (1)"],"D",f"{total:.3g} m²"),
  part("Calculate","Calculate the volume of paint needed for two coats, to 3 significant figures.",2,[f"{total:.2f} × 2 (1)",f"÷ 8 = {litres:.2f} L (1)"],"D",f"{litres:.3g} L"),
  part("Justify","Justify the cheapest combination of tins that gives at least this volume of paint. Compare at least three combinations.",4,[f"Needs at least {litres:.2f} L (1)","Compares three valid combinations with costs, e.g. 3 × 2.5 L = 86.70; 2 × 2.5 L + 1 L = 71.30 (1)","3 × 1 L + 1 × 2.5 L = 5.5 L costs 69.40 (1)","Cheapest 69.40 dollars with 1 × 2.5 L and 3 × 1 L (1)"],"C","69.40 dollars"),
  part("Calculate","Calculate the length of trim needed to go along the two vertical sides and the curved top (not the base), to 3 significant figures.",3,["Two vertical sides 5.0 m (1)","Arc π × 2.4 = 7.54 m (1)",f"Total {2.5+2.5+math.pi*2.4:.3g} m (1)"],"D",f"{2.5+2.5+math.pi*2.4:.3g} m"),
  part("Calculate","The students draw a scale plan of the panel at 1 : 20. Calculate the width and height of the rectangular part on the plan, in cm.",2,["480 ÷ 20 = 24 cm (1)","250 ÷ 20 = 12.5 cm (1)"],"D","24 cm by 12.5 cm"),
 ])
