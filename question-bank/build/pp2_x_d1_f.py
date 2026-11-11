import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part
IR = "identities and relationships"
PC = "personal and cultural expression"

# Q31 skate bowl
y=lambda x:0.125*x*x-x
w1=2*math.sqrt(8)
PP("Extended Mathematics","D-REALLIFE","Functions and graphs","MEDIUM",
 context="A town's skate club designs a bowl for its new park. The cross-section of the bowl is modelled by y = 0.125x² − x for 0 ≤ x ≤ 8, where x is the horizontal distance in metres from the left edge and y is the height in metres relative to ground level (negative y is below ground).\nx | 0 | 2 | 4 | 6 | 8\ny | ? | ? | ? | ? | ?\nThe club's safety rule says that the average gradient between any two points 1 m apart horizontally must not exceed 0.8 in size.",
 global_context=PC,
 parts=[
  part("Complete","Complete the table of values.",2,["0 and −1.5 (1)","−2, −1.5 and 0 (1)"],"D","0, −1.5, −2, −1.5, 0"),
  part("State","State the equation of the line of symmetry of the bowl and the greatest depth below ground.",2,["x = 4 (1)","2 m (1)"],"D","x = 4; 2 m"),
  part("Solve","A skater is 1.5 m below ground level. Solve 0.125x² − x = −1.5 to find the possible values of x.",3,["x² − 8x + 12 = 0 (1)","(x − 2)(x − 6) = 0 (1)","x = 2 or x = 6 (1)"],"D","x = 2 or 6"),
  part("Calculate","Find the width of the bowl at a depth of 1 m below ground, to 3 significant figures.",3,["x² − 8x + 8 = 0 (1)",f"x = 4 ± 2√2, i.e. {4-math.sqrt(8):.2f} and {4+math.sqrt(8):.2f} (1)",f"Width {w1:.3g} m (1)"],"D",f"{w1:.3g} m"),
  part("Calculate","Calculate the average gradient of the bowl between x = 0 and x = 1.",2,["y(1) = −0.875 (1)","Gradient −0.875 (1)"],"D","−0.875"),
  part("Justify","Justify whether the design meets the club's safety rule between x = 0 and x = 1.",3,["Size of gradient 0.875 (1)","0.875 > 0.8 (1)","Fails the rule near the edges; slope is steepest there (1)"],"C","Does not meet rule"),
  part("Suggest","Suggest how the equation could be changed so the bowl meets the rule, and explain why.",2,["Reduce the coefficient of x² or make the bowl wider (1)","This makes the sides less steep (1)"],"C","Make the bowl wider"),
 ])

# Q32 archery
pr={10:0.15,7:0.35,4:0.30,0:0.20}
ev=sum(k*v for k,v in pr.items())
p3=0.15**3; atl=1-0.85**3
two14=2*0.15*0.30
PP("Extended Mathematics","D-REALLIFE","Statistics and probability","MEDIUM",
 context="At an archery club, an archer's arrow scores 10 for the bullseye, 7 for the inner ring, 4 for the outer ring and 0 for a miss. For one arrow the probabilities are: bullseye 0.15, inner ring 0.35, outer ring 0.30. The arrows are independent. A round has 12 arrows and the archer needs a total of at least 60 to qualify for a regional competition.",
 global_context=IR,
 parts=[
  part("Calculate","Find the probability that an arrow misses.",1,["1 − 0.80 = 0.2 (1)"],"D","0.2"),
  part("Calculate","Calculate the expected score for one arrow.",3,["10 × 0.15 = 1.5 and 7 × 0.35 = 2.45 (1)","4 × 0.30 = 1.2 (1)",f"Expected score {ev:.2f} (1)"],"D",f"{ev:.2f}"),
  part("Calculate","Find the probability that three arrows in a row are all bullseyes.",2,["0.15³ (1)","0.003375 (1)"],"D","0.003375"),
  part("Calculate","Find the probability that at least one of three arrows is a bullseye.",2,["1 − 0.85³ (1)",f"{atl:.4f} (1)"],"D",f"{atl:.4f}"),
  part("Calculate","Find the probability that the first two arrows score exactly 14 points in total.",3,["10 + 4 or 4 + 10 (1)","2 × 0.15 × 0.30 (1)",f"{two14:.2f} (1)"],"D",f"{two14:.2f}"),
  part("Justify","Use the expected score per arrow to justify whether the archer should be expected to qualify.",3,[f"Expected for 12 arrows 12 × {ev:.2f} = {12*ev:.1f} (1)","61.8 ≥ 60 (1)","Expected to qualify, but only narrowly, so not certain (1)"],"C","Expected, narrowly"),
  part("Comment","Comment on one limitation of assuming the arrows are independent with fixed probabilities.",2,["Fatigue, wind or confidence change performance during a round (1)","Probabilities may vary from arrow to arrow (1)"],"C","Conditions change"),
 ])

# Q36 engagement formula
E=lambda L,C,S,F:100*(L+2*C+3*S)/F
PP("Extended Mathematics","D-REALLIFE","Algebra","MEDIUM",
 context="A social media manager rates how well a post connects with followers using the engagement score E = 100(L + 2C + 3S) ÷ F, where L is the number of likes, C the number of comments, S the number of shares and F the number of followers. She is promoting a youth theatre group's page.",
 global_context=PC,
 parts=[
  part("Calculate","A post has L = 420, C = 65, S = 30 and F = 5200. Calculate E, to 2 decimal places.",2,["L + 2C + 3S = 420 + 130 + 90 = 640 (1)",f"E = {E(420,65,30,5200):.2f} (1)"],"D",f"{E(420,65,30,5200):.2f}"),
  part("Rearrange","Rearrange the formula to make L the subject.",3,["EF = 100(L + 2C + 3S) (1)","EF/100 − 2C − 3S = L (1)","L = EF/100 − 2C − 3S (1)"],"D","L = EF/100 − 2C − 3S"),
  part("Calculate","A target is E = 15 with F = 5200, C = 70 and S = 40. Calculate the number of likes needed.",2,["L = 15 × 5200 ÷ 100 − 140 − 120 (1)","L = 520 (1)"],"D","520"),
  part("Rearrange","Rearrange the formula to make F the subject.",2,["F × E = 100(L + 2C + 3S) (1)","F = 100(L + 2C + 3S) ÷ E (1)"],"D","F = 100(L + 2C + 3S) ÷ E"),
  part("Calculate","A post has L = 300, C = 40 and S = 20. Find the greatest number of followers the page can have for the post to reach E ≥ 10.",2,["L + 2C + 3S = 440, F ≤ 100 × 440 ÷ 10 (1)","F ≤ 4400 (1)"],"D","4400"),
  part("Explain","Explain, using the formula, why E falls when the number of followers grows but likes, comments and shares stay the same.",2,["F is in the denominator (1)","Dividing by a larger F gives a smaller E (inverse relationship) (1)"],"C","E inversely proportional to F"),
  part("Justify","Justify whether E is a fair way to compare a page with 800 followers to one with 50 000 followers.",3,["Percentage-style measure adjusts for page size (1)","Small pages often have close-knit audiences so higher E, large pages reach more people in total (1)","Conclusion: fair for rate, not for total reach (1)"],"C","Fair for rate, not reach"),
 ])

# Q38 electricity tariff
def tier(u):
    c=12
    c+=0.14*min(u,200)
    if u>200: c+=0.20*(min(u,500)-200)
    if u>500: c+=0.28*(u-500)
    return c
u96=96/0.2
x=40/0.07
PP("Extended Mathematics","D-REALLIFE","Functions and graphs","MEDIUM",
 context="A family's electricity bill C dollars for u units (kWh) in a month uses a tiered tariff: a fixed charge of 12 dollars, plus 0.14 dollars per unit for the first 200 units, 0.20 dollars per unit for the next 300 units (units 201 to 500) and 0.28 dollars per unit for every unit above 500. A rival company offers a flat rate of 0.21 dollars per unit with no fixed charge.",
 global_context=IR,
 parts=[
  part("Calculate","Calculate the bill for 150 units.",2,["12 + 0.14 × 150 (1)",f"{tier(150):.2f} dollars (1)"],"D",f"{tier(150):.2f}"),
  part("Calculate","Calculate the bill for 420 units.",3,["First 200 units cost 28 (1)","Next 220 units cost 44 (1)",f"12 + 28 + 44 = {tier(420):.2f} dollars (1)"],"D",f"{tier(420):.2f}"),
  part("Calculate","Calculate the bill for 650 units.",3,["12 + 28 + 60 (1)","150 units at 0.28 = 42 (1)",f"{tier(650):.2f} dollars (1)"],"D",f"{tier(650):.2f}"),
  part("Show that","Show that, for 200 < u ≤ 500, the bill is C = 0.2u.",2,["C = 12 + 28 + 0.2(u − 200) (1)","= 40 + 0.2u − 40 = 0.2u (1)"],"D","C = 0.2u"),
  part("Calculate","One month's bill was 96 dollars. Find the number of units used.",2,["0.2u = 96 (1)","u = 480 (1)"],"D","480"),
  part("Justify","Justify which company is cheaper for a family that normally uses between 300 and 450 units a month.",3,["Tiered: C = 0.2u (1)","Rival: 0.21u, which is greater for every u > 0 (1)","So the tiered tariff is cheaper in this range (1)"],"C","Tiered tariff"),
  part("Calculate","Find the number of units above 500 at which the two companies charge the same, to the nearest unit.",3,["Tiered for u > 500: C = 0.28u − 40 (1)","0.28u − 40 = 0.21u (1)",f"u = {x:.1f}, so 571 units (1)"],"D","571 units"),
 ])

# Q43 jewellery stall
PP("Extended Mathematics","D-REALLIFE","Algebra","MEDIUM",
 context="A student sells hand-made beaded bracelets at a cultural fair. The stall costs 240 dollars to hire and each bracelet costs 6.50 dollars to make. She sells each bracelet for 15.50 dollars. Let n be the number of bracelets made and sold.",
 global_context=PC,
 parts=[
  part("Write down","Write expressions for the total cost C and the total income R, in dollars.",2,["C = 240 + 6.5n (1)","R = 15.5n (1)"],"D","C = 240 + 6.5n; R = 15.5n"),
  part("Solve","Find the least whole number of bracelets she must sell to make a profit.",3,["15.5n > 240 + 6.5n (1)","9n > 240, n > 26.67 (1)","27 bracelets (1)"],"D","27"),
  part("Calculate","Calculate her profit if she sells 80 bracelets.",2,["Income 1240, cost 760 (1)","Profit 480 dollars (1)"],"D","480 dollars"),
  part("Solve","She wants a profit of at least 600 dollars. Find the least whole number of bracelets she must sell.",3,["9n − 240 ≥ 600 (1)","n ≥ 93.33 (1)","94 bracelets (1)"],"D","94"),
  part("Calculate","She considers lowering the price to 12 dollars. Find the least whole number she must then sell to make a profit.",2,["5.5n > 240 gives n > 43.6 (1)","44 bracelets (1)"],"D","44"),
  part("Justify","She expects to sell 60 at 15.50 dollars or 100 at 12 dollars. Justify which price gives the greater profit and comment on the risk.",3,["Profit at 15.50: 60 × 9 − 240 = 300 (1)","Profit at 12: 100 × 5.5 − 240 = 310 (1)","12 dollars is slightly higher but depends on selling 100; a small gain for a larger risk (1)"],"C","12 dollars gives 310 vs 300"),
  part("Comment","Comment on one limitation of the cost and income model.",2,["Assumes every bracelet made is sold (1)","Ignores her time and unexpected costs (1)"],"C","Assumes all sold"),
 ])

# Q44 cricket club
t1=[12,18,25,28,30,33,36,40,44,50,58]
assert sum(t1)==374
tot2=14*21.5; comb=(374+tot2)/25
newm=(tot2+52)/15
PP("Extended Mathematics","D-REALLIFE","Statistics and probability","MEDIUM",
 context="A cricket club has two teams. The 11 players in the first team scored these season totals of runs: 12, 18, 25, 28, 30, 33, 36, 40, 44, 50, 58. The 14 players in the second team had a mean season total of 21.5 runs. The captain wants to compare the teams.",
 global_context=IR,
 parts=[
  part("Calculate","Calculate the mean number of runs for the first team.",2,["Sum 374 (1)","374 ÷ 11 = 34 runs (1)"],"D","34"),
  part("State","State the median and the range for the first team.",2,["Median 33 (1)","Range 58 − 12 = 46 (1)"],"D","33; 46"),
  part("Calculate","Calculate the total runs for the second team and the mean for all 25 players.",3,["14 × 21.5 = 301 (1)","374 + 301 = 675 (1)","675 ÷ 25 = 27 (1)"],"D","301; 27"),
  part("Explain","Explain why the mean for all 25 players is not (34 + 21.5) ÷ 2.",2,["(34 + 21.5) ÷ 2 = 27.75 (1)","The teams have different numbers of players, so a weighted mean is needed (1)"],"C","Weighted mean needed"),
  part("Calculate","A new player with a season total of 52 runs joins the second team. Find the new mean for that team, to 2 decimal places.",2,["(301 + 52) ÷ 15 (1)",f"{newm:.2f} (1)"],"D",f"{newm:.2f}"),
  part("Comment","The captain says the first team is twice as good as the second team. Comment using the means.",3,["Ratio 34 ÷ 21.5 (1)","= 1.58 (1)","Not twice; first team about 58% higher, and mean is only one measure of quality (1)"],"C","Not twice"),
  part("Justify","The 58 in the first team is replaced by 100. Justify whether the mean or the median is more affected.",2,["Mean becomes 416 ÷ 11 = 37.8, the median stays 33 (1)","Mean is more affected by an extreme value (1)"],"C","Mean more affected"),
 ])
