from pp2_s_a4_lib import *

# M1 samosa tray without replacement
pb=F(6,10)*F(5,9); po=2*F(6,10)*F(4,9)
PP(SUB,"A-SET",TOP,"MEDIUM",
 context="At a school bake sale a tray holds 10 samosas: 6 chicken (C) and 4 vegetable (V). A customer takes two samosas from the tray at random, one after the other, without looking and without putting any back.",
 parts=[
  part("Write down","After the first samosa taken is chicken, write down the probability that the second is also chicken.",1,["5/9 (1)"],"A","5/9"),
  part("Calculate","Calculate the probability that both samosas are chicken.",2,["6/10 × 5/9 (1)",f"{fr(pb)} (1)"],"A",fr(pb)),
  part("Calculate","Calculate the probability that the two samosas are different types.",2,["6/10 × 4/9 + 4/10 × 6/9 (1)",f"{fr(po)} (1)"],"A",fr(po)),
  part(["Select","Justify"],"Select the probability that at least one samosa is vegetarian. A: 1 − 2/3   B: 1 − 1/3   C: 4/10 + 3/9. Justify your choice.",2,["B selected (1)","At least one V is the complement of both chicken, 1 − 1/3 = 2/3 (1)"],"C","B = 2/3"),
 ])

# M2 airline meals two-way conditional
PP(SUB,"A-SET",TOP,"MEDIUM",
 context="An airline records the meal choices of 200 passengers on a long-haul flight. Table (Vegetarian | Non-vegetarian | Total): Economy: 36 | __ | 160 ; Business: 24 | 16 | __ ; Total: __ | __ | 200.",
 parts=[
  part("Complete","Complete the table by finding the four missing values.",2,["Economy non-vegetarian 124 and Business total 40 (1)","Vegetarian total 60 and non-vegetarian total 140 (1)"],"A","124, 40, 60, 140"),
  part("Calculate","A passenger is chosen at random. Find the probability that the passenger is vegetarian.",1,["60/200 = 3/10 (1)"],"A","3/10"),
  part("Calculate","Given that the passenger is vegetarian, find the probability that the passenger is in Business.",2,["24/60 (1)","2/5 (1)"],"A","2/5"),
  part(["Select","Justify"],"Select the correct statement. A: meal choice is independent of cabin   B: meal choice is not independent of cabin. Justify using probabilities.",2,["B selected (1)","P(vegetarian | Business) = 24/40 = 0.6 which differs from P(vegetarian) = 0.3 (1)"],"C","B"),
 ])

# M3 three-set Venn language club
reg=dict(F=8,S=6,G=5,FS=4,SG=3,FG=2,FSG=1); tot=40; nei=tot-sum(reg.values())
PP(SUB,"A-SET",TOP,"MEDIUM",
 context="A language club has 40 members who may study French (F), Spanish (S) and German (G). The Venn diagram regions contain: French only 8, Spanish only 6, German only 5, French and Spanish only 4, Spanish and German only 3, French and German only 2, all three languages 1.",
 parts=[
  part("Calculate","Calculate the number of members who study none of the three languages.",2,["8+6+5+4+3+2+1 = 29 (1)",f"40 − 29 = {nei} (1)"],"A",str(nei)),
  part("Calculate","One member is chosen at random. Find the probability that the member studies exactly two languages.",2,["4 + 3 + 2 = 9 (1)","9/40 (1)"],"A","9/40"),
  part("Calculate","Find the probability that a member studies Spanish given that the member studies German.",2,["n(G) = 5+3+2+1 = 11 (1)","n(S ∩ G) = 4 so 4/11 (1)"],"A","4/11"),
  part(["Select","Justify"],"Select the set notation for members who study Spanish and German but not French. A: S ∩ G   B: S ∩ G ∩ F′   C: S ∪ G ∪ F′. Justify your choice.",2,["B selected (1)","Spanish and German only means in S and G and not in F (1)"],"C","B"),
 ])

# M4 cumulative frequency interpolation cycling
b=[20,25,30,35,40,45]; cf=[6,22,50,70,78,80]
def interp(pos):
    for i in range(1,len(b)):
        if pos<=cf[i]:
            return b[i-1]+(pos-cf[i-1])/(cf[i]-cf[i-1])*(b[i]-b[i-1])
m=interp(40); q1=interp(20); q3=interp(60)
PP(SUB,"A-SET",TOP,"MEDIUM",
 context="Eighty riders complete a 20 km cycling time trial. The cumulative frequency table gives the number of riders who finished in no more than t minutes: t = 20: 6 ; 25: 22 ; 30: 50 ; 35: 70 ; 40: 78 ; 45: 80. Assume riders are spread evenly within each class.",
 parts=[
  part("Estimate","Estimate the median time by linear interpolation.",2,["40th rider lies in 25–30 class: 25 + (40 − 22)/28 × 5 (1)",f"{m:.1f} minutes (1) accept 28 to 28.5"],"A",f"{m:.1f}"),
  part("Estimate","Estimate the interquartile range.",3,[f"Q1 at 20th rider = {q1:.1f} (1)",f"Q3 at 60th rider = {q3:.1f} (1)",f"IQR = {q3-q1:.1f} minutes (1) accept 8 to 8.3"],"A",f"{q3-q1:.1f}"),
  part("Calculate","Calculate the percentage of riders who took more than 35 minutes.",2,["80 − 70 = 10 riders (1)","12.5% (1)"],"A","12.5%"),
 ])

# M5 taxi box plots
PP(SUB,"A-SET",TOP,"MEDIUM",
 context="Two taxi firms in Nairobi record passenger waiting times in minutes. Firm A: minimum 2, lower quartile 5, median 8, upper quartile 11, maximum 20. Firm B: minimum 1, lower quartile 6, median 7, upper quartile 9, maximum 14.",
 parts=[
  part("Calculate","Calculate the interquartile range for each firm.",2,["Firm A 11 − 5 = 6 (1)","Firm B 9 − 6 = 3 (1)"],"A","A 6, B 3"),
  part(["Select","Justify"],"Select the firm with the more consistent waiting times. A: Firm A   B: Firm B. Justify your choice using the interquartile range.",2,["B selected (1)","Smaller IQR 3 compared to 6 so less spread (1)"],"C","B"),
  part("Compare","Compare the median waiting times and state which firm is typically faster.",2,["Firm A median 8 and Firm B median 7 (1)","Firm B is typically 1 minute faster (1)"],"C","Firm B"),
  part("Calculate","Calculate the range for Firm A and for Firm B.",2,["A 18 (1)","B 13 (1)"],"A","18; 13"),
 ])

# M6 sunflower line through two points
PP(SUB,"A-SET",TOP,"MEDIUM",
 context="A farmer measures the height, h cm, of sunflower seedlings in a polytunnel d days after planting. A line of best fit passes through the points (2, 5) and (10, 21). The line is valid for d from 2 to 30.",
 parts=[
  part("Calculate","Calculate the gradient of the line of best fit.",2,["(21 − 5)/(10 − 2) (1)","2 (1)"],"A","2"),
  part("Find","Find the equation of the line in the form h = md + c.",2,["5 = 2(2) + c (1)","h = 2d + 1 (1)"],"A","h = 2d + 1"),
  part("Estimate","Use your equation to estimate the height after 7 days.",1,["15 cm (1)"],"A","15 cm"),
  part(["Select","Justify"],"A student uses the line to predict the height after 100 days. Select the comment. A: reliable   B: unreliable. Justify.",2,["B selected (1)","100 is far outside the valid range so growth will not stay linear (1)"],"C","B"),
 ])

# M7 combined mean
tA=24*62; tB=16*72; cm=(tA+tB)/40
PP(SUB,"A-SET",TOP,"MEDIUM",
 context="Two classes sit the same Mandarin vocabulary test. Class A has 24 students with a mean score of 62. Class B has 16 students with a mean score of 72.",
 parts=[
  part("Calculate","Calculate the total score of Class A.",1,[f"24 × 62 = {tA} (1)"],"A",str(tA)),
  part("Calculate","Calculate the mean score of all 40 students.",3,[f"Class B total {tB} (1)",f"({tA} + {tB}) ÷ 40 (1)",f"{cm:.0f} (1)"],"A",f"{cm:.0f}"),
  part(["Select","Justify"],"A late student scores 66 and joins the group. Select the effect on the mean. A: increases   B: decreases   C: unchanged. Justify.",2,["C selected (1)","66 equals the current mean of the 40 students so the mean does not change (1)"],"C","C"),
 ])

# M8 village house prices outlier
pr=[185,192,198,205,210,215,1500]
mean=sum(pr)/7; m6=sum(pr[:-1])/6
PP(SUB,"A-SET",TOP,"MEDIUM",
 context="Seven houses were sold in a Welsh village last year at these prices in thousands of pounds: 185, 192, 198, 205, 210, 215 and 1500 (a converted castle).",
 parts=[
  part("Calculate","Calculate the mean price. Give your answer to the nearest thousand pounds.",2,[f"Total {sum(pr)} ÷ 7 (1)",f"£{mean:.0f} thousand (1)"],"A",f"£{mean:.0f}000"),
  part("Write down","Write down the median price.",1,["£205 thousand (1)"],"A","£205000"),
  part(["Select","Justify"],"An estate agent wants to describe a typical house price. Select the better average. A: mean   B: median. Justify.",2,["B selected (1)","The 1500 outlier pulls the mean up so the median represents most houses (1)"],"C","B"),
  part("Calculate","Calculate the mean price if the castle is excluded.",2,[f"Total {sum(pr[:-1])} ÷ 6 (1)",f"£{m6:.1f} thousand (1)"],"A",f"£{m6:.1f}000"),
 ])

# M9 wheelchair basketball free throws
p=0.75
PP(SUB,"A-SET",TOP,"MEDIUM",
 context="In wheelchair basketball a player scores each free throw with probability 0.75. The throws are independent. The coach is analysing two throws taken in a row.",
 parts=[
  part("Write down","Write down the probability that the player misses a throw.",1,["0.25 (1)"],"A","0.25"),
  part("Calculate","Calculate the probability that both throws are scored.",2,["0.75 × 0.75 (1)","0.5625 (1)"],"A","0.5625"),
  part("Calculate","Calculate the probability that exactly one throw is scored.",2,["0.75 × 0.25 × 2 (1)","0.375 (1)"],"A","0.375"),
  part("Calculate","Find the probability that the player scores at least one of three throws.",2,["1 − 0.25³ (1)",f"{1-0.25**3:.6f} (1) accept 0.984"],"A","0.984"),
 ])

# M10 LED quality control
rf=7/250
PP(SUB,"A-SET",TOP,"MEDIUM",
 context="A solar-lamp factory in Pune tests a random sample of 250 LED modules from a batch of 5000 and finds 7 faulty modules. The production manager claims that the probability of a faulty module is 0.01.",
 parts=[
  part("Calculate","Calculate the relative frequency of a faulty module in the sample.",1,[f"7/250 = {rf:.3f} (1)"],"A","0.028"),
  part("Estimate","Estimate the number of faulty modules in the whole batch.",2,["5000 × 0.028 (1)","140 (1)"],"A","140"),
  part("Comment","Comment on the manager's claim using the sample result.",2,["Claim predicts 2.5 faulty in 250 but 7 found (1)","The sample suggests a higher probability so the claim is doubtful (1)"],"C","Claim doubtful"),
  part("Suggest","Suggest one way to make the estimate more reliable.",1,["Test a larger sample / repeat with several samples (1)"],"C","larger sample"),
 ])

# M11 stratified sampling
PP(SUB,"A-SET",TOP,"MEDIUM",
 context="A school has 480 pupils: 120 in Year 7, 150 in Year 8 and 210 in Year 9. The council wants a sample of 48 pupils for a survey about cycling lanes. A teacher suggests asking the first 48 pupils who arrive on bicycles.",
 parts=[
  part("Calculate","Write the sampling fraction as a simplified fraction.",1,["48/480 = 1/10 (1)"],"A","1/10"),
  part("Calculate","Find the number of pupils to sample from each year group for a stratified sample.",2,["12 from Year 7 and 15 from Year 8 (1)","21 from Year 9 (1)"],"A","12, 15, 21"),
  part(["Select","Justify"],"Select the best method. A: the teacher's suggestion   B: a stratified random sample. Justify.",2,["B selected (1)","Teacher's method is biased towards cyclists and is not representative of all year groups (1)"],"C","B"),
 ])

# M12 gym pool/sauna
pu=0.4+0.35-0.15
PP(SUB,"A-SET",TOP,"MEDIUM",
 context="A member of a gym is chosen at random. The probability that the member uses the pool (P) is 0.4, that the member uses the sauna (S) is 0.35, and that the member uses both is 0.15.",
 parts=[
  part("Calculate","Calculate the probability that the member uses the pool or the sauna.",2,["0.4 + 0.35 − 0.15 (1)",f"{pu:.2f} (1)"],"A","0.6"),
  part("Calculate","Calculate the probability that the member uses neither.",1,["1 − 0.6 = 0.4 (1)"],"A","0.4"),
  part("Calculate","Calculate the probability that the member uses the pool but not the sauna.",1,["0.4 − 0.15 = 0.25 (1)"],"A","0.25"),
  part(["Select","Justify"],"Select the correct statement. A: P and S are independent   B: P and S are not independent. Justify.",2,["B selected (1)","P(P) × P(S) = 0.14 which is not equal to 0.15 (1)"],"C","B"),
 ])

# M13 two dice difference
cnt={k:0 for k in range(6)}
for i in range(1,7):
    for j in range(1,7): cnt[abs(i-j)]+=1
PP(SUB,"A-SET",TOP,"MEDIUM",
 context="In a board game two fair six-sided dice are rolled and the positive difference between the scores is found. The first row of the sample space (second die 1 to 6) for first die 1 is: 0, 1, 2, 3, 4, 5. For first die 2: 1, 0, 1, 2, 3, 4. A player pays $1.50 to play and wins $8 if the difference is 4 or 5.",
 parts=[
  part("Complete","Write down the first-die-3 row of differences, with second die 1 to 6.",1,["2, 1, 0, 1, 2, 3 (1)"],"A","2,1,0,1,2,3"),
  part("Calculate","Find the probability that the difference is 0.",1,[f"6/36 = 1/6 (1)"],"A","1/6"),
  part("Calculate","Find the probability that the difference is 3 or more.",2,[f"Count {cnt[3]+cnt[4]+cnt[5]} outcomes (1)",f"{cnt[3]+cnt[4]+cnt[5]}/36 = 1/3 (1)"],"A","1/3"),
  part(["Calculate","Justify"],"Calculate the expected payout per play and decide whether the game favours the player or the organiser. Justify.",3,[f"P(win) = {cnt[4]+cnt[5]}/36 = 1/6 (1)","Expected payout 8 × 1/6 = $1.33 (1)","Less than $1.50 stake so the game favours the organiser (1)"],"C","Organiser"),
 ])

# M14 scatter practice score mean point
xs=[1,2,3,4,5,6]; ys=[45,52,58,66,71,80]
mx=sum(xs)/6; my=sum(ys)/6
PP(SUB,"A-SET",TOP,"MEDIUM",
 context="A steel-pan band director records the weekly practice hours, x, and the audition score, y, of six students: (1, 45), (2, 52), (3, 58), (4, 66), (5, 71), (6, 80). A line of best fit with gradient 7 passes through the mean point.",
 parts=[
  part("Calculate","Calculate the coordinates of the mean point.",2,[f"x̄ = {mx} (1)",f"ȳ = {my:.0f} (1)"],"A",f"({mx}, {my:.0f})"),
  part("Find","Find the equation of the line of best fit.",2,["y − 62 = 7(x − 3.5) (1)","y = 7x + 37.5 (1)"],"A","y = 7x + 37.5"),
  part("Estimate","Estimate the score for a student practising 4.5 hours.",1,["7 × 4.5 + 37.5 = 69 (1)"],"A","69"),
  part("Comment","A student says that practising more hours causes a higher score. Comment on this statement.",2,["Correlation shows a link only (1)","Other factors such as talent or prior experience could affect both (1)"],"C","correlation not causation"),
 ])
