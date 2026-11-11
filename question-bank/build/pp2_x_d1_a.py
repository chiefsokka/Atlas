import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part
IR = "identities and relationships"
PC = "personal and cultural expression"
f2 = lambda x: f"{x:.2f}"

# Q1 music streaming - EASY stats
cls = [(0,20,8),(20,40,15),(40,60,19),(60,80,12),(80,120,6)]
mids = [(a+b)/2 for a,b,_ in cls]
sfx = sum(m*c for m,(a,b,c) in zip(mids,cls)); mean = sfx/60
cum = []; t=0
for a,b,c in cls: t+=c; cum.append(t)
ge50 = 19/2 + 12 + 6
PP("Extended Mathematics","D-REALLIFE","Statistics and probability","EASY",
 context="A music streaming app tracks 60 randomly chosen listeners for one week. The table shows the number of songs s each listener played.\nSongs s | 0 ≤ s < 20 | 20 ≤ s < 40 | 40 ≤ s < 60 | 60 ≤ s < 80 | 80 ≤ s < 120\nListeners | 8 | 15 | 19 | 12 | 6",
 global_context=PC,
 parts=[
  part("Complete","Write down the cumulative frequencies for the five classes, in order.",2,["First three correct 8, 23, 42 (1)","54 and 60 (1)"],"D",f"{cum}"),
  part("Calculate","Calculate an estimate of the mean number of songs played per listener.",3,["Midpoints 10, 30, 50, 70, 100 (1)",f"Σfx = {sfx:.0f} (1)",f"{sfx:.0f} ÷ 60 = {mean:.2f} songs (1)"],"D",f"{mean:.2f}"),
  part("Estimate","Estimate how many listeners played at least 50 songs. Assume the listeners in each class are spread evenly.",2,["Half of the 40-60 class: 9.5 (1)","9.5 + 12 + 6 = 27.5, so about 28 listeners (1)"],"D","27.5 (about 28)"),
  part("Comment","The app's advert says, \"Most of our listeners play more than 50 songs a week.\" Comment on this claim using your answer to part (c).",3,["27.5 ÷ 60 (1)","about 45.8%, which is less than 50% (1)","Claim not supported by the sample (1)"],"C","Not supported: about 46% of listeners"),
  part("Determine","The app gives a 'Super Fan' badge to the top 10% of listeners. Determine the least number of songs that could qualify for the badge.",2,["10% of 60 = 6 listeners (1)","These 6 are exactly the 80 ≤ s < 120 class, so at least 80 songs (1)"],"D","80 songs"),
  part("Justify","The app wants to describe a 'typical' listener. Justify whether the mean or the median class is more suitable.",3,["Median class is 40 ≤ s < 60 (30th value, cumulative 23 then 42) (1)","Mean is pulled up by the wide top class 80-120 (1)","Valid conclusion in context; accept either with reasoning (1)"],"C","Median class 40-60 is more typical; mean pulled up by heavy listeners"),
 ])

# Q2 streaming plans - EASY algebra
cP = lambda n: 5+0.2*n
cQ = lambda n: 8+0.05*n
PP("Extended Mathematics","D-REALLIFE","Algebra","EASY",
 context="A music-download service offers three monthly plans. Plan P: fixed fee 5 dollars plus 0.20 dollars for each track downloaded. Plan Q: fixed fee 8 dollars plus 0.05 dollars per track. Plan R: unlimited tracks for a fixed 11 dollars. Let n be the number of tracks downloaded in a month.",
 global_context=PC,
 parts=[
  part("Write","Write down an expression for the monthly cost, in dollars, of Plan P and of Plan Q.",2,["P = 5 + 0.2n (1)","Q = 8 + 0.05n (1)"],"D","P = 5 + 0.2n; Q = 8 + 0.05n"),
  part("Calculate","Calculate the cost of Plan P for a month with 28 tracks.",1,[f"5 + 0.2 × 28 = {cP(28):.2f} dollars (1)"],"D",f"{cP(28):.2f} dollars"),
  part("Solve","Form and solve an equation to find the value of n for which Plans P and Q cost the same. Hence state the common cost.",3,["5 + 0.2n = 8 + 0.05n (1)","0.15n = 3, n = 20 (1)","Cost 9 dollars (1)"],"D","n = 20, 9 dollars"),
  part("Solve","Write and solve an inequality to find when Plan Q is cheaper than Plan P.",2,["8 + 0.05n < 5 + 0.2n (1)","n > 20 (1)"],"D","n > 20"),
  part("Determine","Plan R is cheapest compared with both other plans for n greater than a certain value. Determine this value of n.",3,["R < Q: 11 < 8 + 0.05n gives n > 60 (1)","R < P: 11 < 5 + 0.2n gives n > 30 (1)","R cheapest for n > 60 (1)"],"D","n > 60"),
  part("Justify","In three months Mara downloads 12, 26 and 31 tracks and keeps the same plan throughout. Justify which of Plans P, Q or R is cheapest for her.",3,[f"Total 69 tracks; P = 3 × 5 + 0.2 × 69 = {15+0.2*69:.2f} (1)",f"Q = 24 + 0.05 × 69 = {24+0.05*69:.2f}; R = 33 (1)","Q is cheapest (1)"],"C","Plan Q (27.45 dollars)"),
  part("Comment","Give one limitation of using these cost models to compare the plans.",2,["Assumes prices constant for every track (1)","Ignores discounts/taxes or changes in listening habits (1)"],"C","Constant price and fixed demand assumed"),
 ])

# Q3 festival tickets - EASY number
std=42; early=std*0.75; grp=std*0.85
rev = 1500*early + 2900*std + 600*grp
cost=160000; profit=rev-cost
extra = (1.2*cost - rev)/std
PP("Extended Mathematics","D-REALLIFE","Number","EASY",
 context="A lantern festival sold 5000 tickets. The standard ticket price was 42.00 dollars. 1500 early-bird tickets were sold at 25% off the standard price, 600 group tickets at 15% off, and the remaining tickets at the full price. The festival's costs were 160 000 dollars.",
 global_context=PC,
 parts=[
  part("Calculate","Calculate the price of an early-bird ticket.",1,[f"42 × 0.75 = {early:.2f} dollars (1)"],"D",f"{early:.2f}"),
  part("Show that","Show that the number of full-price tickets sold was 2900.",1,["5000 − 1500 − 600 = 2900 (1)"],"D","2900"),
  part("Calculate","Calculate the total income from ticket sales.",3,[f"Early 1500 × {early:.2f} = {1500*early:.0f} (1)",f"Group 600 × {grp:.2f} = {600*grp:.0f} (1)",f"Full 2900 × 42 = {2900*std:.0f}; total {rev:.0f} dollars (1)"],"D",f"{rev:.0f} dollars"),
  part("Calculate","Calculate the percentage of all tickets that were sold at a discount.",2,["(1500 + 600) ÷ 5000 (1)","42% (1)"],"D","42%"),
  part("Calculate","Calculate the profit as a percentage of the costs, to 3 significant figures.",3,[f"Profit {profit:.0f} (1)",f"{profit:.0f} ÷ 160000 × 100 (1)",f"{profit/cost*100:.1f}% = 19.0% (3 s.f.) (1)"],"D","19.0%"),
  part("Justify","The organisers' target was a profit of at least 20% of costs. Justify whether the target was met.",2,["19.0% is less than 20% (1)","Target not met (1)"],"C","Not met"),
  part("Determine","Determine how many more full-price tickets would have been needed to reach exactly 20% profit, to the nearest whole ticket (rounded up).",3,["Required income 1.2 × 160000 = 192000 (1)",f"Shortfall {192000-rev:.0f} (1)",f"{192000-rev:.0f} ÷ 42 = {extra:.1f}, so 37 tickets (1)"],"D","37 tickets"),
 ])

# Q5 art gallery scale - EASY geometry
PP("Extended Mathematics","D-REALLIFE","Geometry and trigonometry","EASY",
 context="A gallery prints an enlarged poster of a painting for an exhibition on local art. The original canvas measures 90 cm by 60 cm. The poster is an enlargement with scale factor 2.5. Printing the original size costs 1.62 dollars. The poster will be framed with a flat border 6 cm wide on every side and hung in an alcove 2.4 m wide and 1.7 m high.",
 global_context=PC,
 parts=[
  part("Calculate","Calculate the dimensions of the poster.",2,["90 × 2.5 = 225 cm (1)","60 × 2.5 = 150 cm (1)"],"D","225 cm by 150 cm"),
  part("Determine","Determine the ratio of the area of the poster to the area of the original canvas.",3,["Original area 5400 cm² (1)","Poster area 33750 cm² (1)","Ratio 6.25 : 1 (1)"],"D","6.25 : 1"),
  part("Calculate","Printing cost is proportional to area. Calculate the cost of printing the poster, to the nearest cent.",2,["1.62 × 6.25 (1)","10.13 dollars (1)"],"D","10.13 dollars"),
  part("Calculate","Calculate the perimeter of the outer edge of the framed poster.",3,["Outer width 237 cm (1)","Outer height 162 cm (1)","Perimeter 2(237 + 162) = 798 cm (1)"],"D","798 cm"),
  part("Justify","Justify whether the framed poster fits in the alcove.",3,["Alcove is 240 cm × 170 cm (1)","237 < 240 and 162 < 170 (1)","Fits with 3 cm spare width and 8 cm spare height (1)"],"C","Yes, it fits"),
  part("Explain","Explain why doubling the scale factor does not simply double the printing cost.",2,["Cost depends on area (1)","Area scales by the square of the scale factor, so cost × 4 (1)"],"C","Cost scales with k²"),
 ])

# Q9 fashion discounts - EASY number
PP("Extended Mathematics","D-REALLIFE","Number","EASY",
 context="A boutique in Lagos sells a hand-dyed jacket with a marked price of 120 dollars. During a sale the price is reduced by 30%. Loyalty-card holders then receive a further 15% off the sale price. The boutique buys each jacket from the dyer for 48 dollars.",
 global_context=PC,
 parts=[
  part("Calculate","Calculate the sale price of the jacket.",1,["120 × 0.7 = 84 dollars (1)"],"D","84 dollars"),
  part("Calculate","Calculate the price paid by a loyalty-card holder.",2,["84 × 0.85 (1)","71.40 dollars (1)"],"D","71.40 dollars"),
  part("Show that","Show that the two discounts together are not equivalent to a single 45% discount, and find the single equivalent percentage discount.",3,["Multiplier 0.7 × 0.85 (1)","= 0.595 (1)","Equivalent discount 40.5%, not 45% (1)"],"C","40.5%"),
  part("Calculate","A customer paid 63.75 dollars for a different item after only the 15% loyalty discount. Calculate the price before the discount.",2,["63.75 ÷ 0.85 (1)","75 dollars (1)"],"D","75 dollars"),
  part("Calculate","Calculate the percentage mark-up on cost of the boutique's marked price of 120 dollars.",2,["(120 − 48) ÷ 48 (1)","150% (1)"],"D","150%"),
  part("Justify","The manager insists on a profit of at least 40% of cost on every sale. Justify whether a loyalty-card sale of the jacket meets this rule.",3,["Profit 71.40 − 48 = 23.40 (1)","23.40 ÷ 48 = 48.75% (1)","48.75% > 40% so the rule is met (1)"],"C","Yes, 48.75%"),
  part("Calculate","Two loyalty-card customers each buy one jacket in the sale, and 5% sales tax is added to the combined price. Calculate the total they pay.",2,["2 × 71.40 = 142.80 (1)","142.80 × 1.05 = 149.94 dollars (1)"],"D","149.94 dollars"),
 ])

# Q10 family budget - EASY number
inc=4200
ang={"rent":150,"food":90,"transport":45,"savings":30,"other":45}
rent=inc*150/360; trans=inc*45/360; sav=inc*30/360; oth=inc*45/360
fuel=trans*0.6*0.12
new_sav=sav+0.2*oth
PP("Extended Mathematics","D-REALLIFE","Number","EASY",
 context="The Okoye family has a monthly income of 4200 dollars. They show their budget in a pie chart with these angles: rent 150°, food 90°, transport 45°, savings 30°, other 45°. The family is saving 5000 dollars for a trip to visit relatives abroad. Fuel is 60% of the transport budget.",
 global_context=IR,
 parts=[
  part("Calculate","Calculate the amount spent on rent each month.",2,["150 ÷ 360 × 4200 (1)","1750 dollars (1)"],"D","1750 dollars"),
  part("Calculate","Write the percentage of income spent on food.",1,["90 ÷ 360 = 25% (1)"],"D","25%"),
  part("Calculate","The price of fuel rises by 12%. Calculate the increase in the monthly transport cost.",3,[f"Transport budget {trans:.0f} dollars (1)",f"Fuel {trans*0.6:.0f} dollars (1)",f"12% of fuel = {fuel:.2f} dollars (1)"],"D",f"{fuel:.2f} dollars"),
  part("Calculate","Calculate how many whole months of saving are needed to reach 5000 dollars at the current savings amount.",2,[f"Savings {sav:.0f} dollars a month; 5000 ÷ {sav:.0f} = {5000/sav:.2f} (1)","15 months (1)"],"D","15 months"),
  part("Calculate","The family cuts the 'other' budget by 20% and moves the money into savings. Calculate the new number of months needed.",3,[f"20% of {oth:.0f} = {0.2*oth:.0f} (1)",f"New savings {new_sav:.0f} dollars (1)",f"5000 ÷ {new_sav:.0f} = {5000/new_sav:.2f}, so 11 months (1)"],"D","11 months"),
  part("Calculate","Calculate the angle for savings in a new pie chart after this change (income unchanged).",2,[f"{new_sav:.0f} ÷ 4200 × 360 (1)",f"{new_sav/4200*360:.0f}° (1)"],"D",f"{new_sav/4200*360:.0f}°"),
  part("Justify","The family wants to go within one year. Justify whether the change allows this.",2,["11 months ≤ 12 months (1)","Yes, with one month spare (1)"],"C","Yes"),
 ])
