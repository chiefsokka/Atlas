import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part
IR = "identities and relationships"
PC = "personal and cultural expression"

# Q18 football academy regression
PP("Extended Mathematics","D-REALLIFE","Statistics and probability","MEDIUM",
 context="A youth football academy records the weekly practice hours x outside team training and the score y (out of 100) in a skills test for eight players.\nx | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9\ny | 41 | 47 | 50 | 58 | 61 | 68 | 70 | 79\nA line of best fit calculated from the data is y = 5.2x + 30.6.",
 global_context=IR,
 parts=[
  part("Calculate","Calculate the mean of x and the mean of y.",2,["Mean x = 5.5 (1)","Mean y = 59.25 (1)"],"D","5.5; 59.25"),
  part("Show that","Show that the line of best fit passes close to the point (mean x, mean y).",2,["5.2 × 5.5 + 30.6 (1)","= 59.2, which is within 0.05 of 59.25 (1)"],"D","59.2 ≈ 59.25"),
  part("Interpret","Interpret the gradient 5.2 in the context of the academy.",2,["Each extra hour of weekly practice (1)","is associated with about 5.2 more points in the skills test (1)"],"C","5.2 points per hour"),
  part("Calculate","Use the line to predict the test score of a player who practises for 7 hours, and find the residual for the player in the table with x = 7.",2,["5.2 × 7 + 30.6 = 67.0 (1)","Residual 68 − 67 = +1 (1)"],"D","67.0; residual +1"),
  part("Calculate","Estimate the weekly practice hours needed for a score of 70, to 1 decimal place.",2,["5.2x + 30.6 = 70 (1)","x = 7.6 hours (1)"],"D","7.6 hours"),
  part("Comment","A parent uses the line to predict the score for 20 hours of weekly practice. Comment on the reliability of this prediction.",3,["Prediction 5.2 × 20 + 30.6 = 134.6 (1)","This is more than the maximum score of 100 (1)","Extrapolation far beyond the data (2 to 9 hours) is unreliable (1)"],"C","Unreliable extrapolation"),
  part("Justify","The academy claims that more practice causes higher test scores. Justify whether the data prove this.",3,["Strong positive correlation in the data (1)","Correlation does not prove causation (1)","Other factors such as age, talent or sleep may affect both; only eight players (1)"],"C","Not proved"),
 ])

# Q20 florist system
c=15; g=13
assert 4*c+6*g==138 and 6*c+3*g==129
tot=10*c+12*g; disc=tot*0.88
gmax=math.floor((250/0.88-150)/13)
PP("Extended Mathematics","D-REALLIFE","Algebra","MEDIUM",
 context="A family is decorating a hall for a wedding celebration. A florist quotes: 4 table centrepieces and 6 garlands cost 138 dollars; 6 table centrepieces and 3 garlands cost 129 dollars. Let c be the price of one centrepiece and g the price of one garland, both in dollars. The florist gives a 12% discount on orders above 250 dollars before discount.",
 global_context=IR,
 parts=[
  part("Write down","Write two equations for c and g.",2,["4c + 6g = 138 (1)","6c + 3g = 129 (1)"],"D","4c + 6g = 138; 6c + 3g = 129"),
  part("Solve","Solve the equations to find c and g.",4,["Eliminates one variable, e.g. doubling the second: 12c + 6g = 258 (1)","8c = 120 (1)","c = 15 (1)","g = 13 (1)"],"D","c = 15, g = 13"),
  part("Calculate","Calculate the cost, before discount, of 10 centrepieces and 12 garlands.",1,[f"150 + 156 = {tot} dollars (1)"],"D",f"{tot}"),
  part("Calculate","Calculate the cost of this order after the 12% discount.",2,["306 × 0.88 (1)",f"{disc:.2f} dollars (1)"],"D",f"{disc:.2f}"),
  part("Justify","The family's budget is 250 dollars. Justify whether they can afford 10 centrepieces and 12 garlands.",2,[f"{disc:.2f} > 250 (1)","Cannot afford it; 19.28 dollars over (1)"],"C","No"),
  part("Determine","With 10 centrepieces, find the greatest number of garlands they can buy within 250 dollars after the 12% discount.",3,["Before-discount cost allowed 250 ÷ 0.88 = 284.09 (1)","284.09 − 150 = 134.09, ÷ 13 = 10.3 (1)","10 garlands (1)"],"D","10 garlands"),
  part("Interpret","The two equations are drawn as straight lines on one graph. State what the point of intersection represents in this context.",2,["The point (15, 13) (1)","Prices at which both quotes are correct at the same time (1)"],"C","c = 15, g = 13"),
 ])

# Q27 busker
vals={(6,0):18*6,(20,0):18*20,(8,12):18*8+25*12,(6,12):18*6+25*12}
best=max(vals,key=vals.get)
print(vals,best)
PP("Extended Mathematics","D-REALLIFE","Algebra","MEDIUM",
 context="A street musician plays x hours a week at a market and y hours a week at a train station. At the market she earns 18 dollars per hour and at the station 25 dollars per hour. Her licence rules: she plays at most 20 hours in total, at least 6 hours at the market, and at most 12 hours at the station. She also pays 15 dollars a week for a permit.",
 global_context=PC,
 parts=[
  part("Write down","Write three inequalities, other than x ≥ 0 and y ≥ 0, that describe her rules.",3,["x + y ≤ 20 (1)","x ≥ 6 (1)","y ≤ 12 (1)"],"D","x + y ≤ 20; x ≥ 6; y ≤ 12"),
  part("Write down","Write an expression for her weekly earnings E before the permit.",1,["E = 18x + 25y (1)"],"D","E = 18x + 25y"),
  part("Determine","The feasible region has four vertices when y ≥ 0. List the vertices and calculate E at each.",5,["Vertices (6, 0), (20, 0), (8, 12), (6, 12) (2)","E = 108 at (6, 0) (1)","E = 360 at (20, 0) and 444 at (8, 12) (1)","E = 408 at (6, 12) (1)"],"D","(6,0)=108; (20,0)=360; (8,12)=444; (6,12)=408"),
  part("State","State the hours at each location that give her maximum earnings, and the maximum.",1,["8 hours at the market, 12 at the station, 444 dollars (1)"],"D","8 h and 12 h; 444 dollars"),
  part("Calculate","Calculate her maximum weekly profit after the permit.",1,["444 − 15 = 429 dollars (1)"],"D","429 dollars"),
  part("Justify","She considers playing all 20 hours at the market because it is closer to home. Justify whether this earns more.",2,["20 hours at the market earn 360 dollars (1)","360 < 444, so it earns less (1)"],"C","Earns less"),
  part("Comment","Comment on one reason why her real earnings may differ from this model.",2,["Tips vary by crowd, weather or day (1)","Model assumes a fixed hourly rate (1)"],"C","Earnings vary"),
 ])

# Q30 choir compound interest
bal=lambda n:8500*1.032**n
yrs=next(n for n in range(1,60) if bal(n)>=10000)
simple5=8500*(1+0.036*5); simple10=8500*(1+0.036*10)
real5=bal(5)/1.025**5
PP("Extended Mathematics","D-REALLIFE","Number","MEDIUM",
 context="A community choir has raised 8500 dollars for a trip to an international choral festival. Account A pays 3.2% compound interest per year. Account B pays 3.6% simple interest per year. The trip costs 10 000 dollars in total and will take place when the account reaches that amount. Inflation is 2.5% per year.",
 global_context=PC,
 parts=[
  part("Calculate","Calculate the balance in Account A after 1 year.",1,["8500 × 1.032 = 8772 dollars (1)"],"D","8772"),
  part("Calculate","Calculate the balance in Account A after 5 years, to the nearest dollar.",2,["8500 × 1.032⁵ (1)",f"{bal(5):.0f} dollars (1)"],"D",f"{bal(5):.0f}"),
  part("Calculate","Calculate the interest earned in Account A over the 5 years.",1,[f"{bal(5):.0f} − 8500 = {bal(5)-8500:.0f} dollars (1)"],"D",f"{bal(5)-8500:.0f}"),
  part("Determine","Find the least whole number of years for Account A to reach 10 000 dollars.",3,["8500 × 1.032ⁿ ≥ 10000 (1)",f"n = {yrs-1}: {bal(yrs-1):.0f}; n = {yrs}: {bal(yrs):.0f} (1)",f"{yrs} years (1)"],"D",f"{yrs} years"),
  part("Calculate","Calculate the balance in Account B after 5 years and after 10 years.",3,["Simple interest 8500 × 0.036 = 306 per year (1)",f"5 years: {simple5:.0f} (1)",f"10 years: {simple10:.0f} (1)"],"D",f"{simple5:.0f}; {simple10:.0f}"),
  part("Justify","Justify which account the choir should choose if the trip is in 5 years, and which if it is in 10 years.",3,[f"5 years: B ({simple5:.0f}) > A ({bal(5):.0f}) (1)",f"10 years: A ({bal(10):.0f}) > B ({simple10:.0f}) (1)","Compound interest overtakes simple interest over time, so choice depends on the date (1)"],"C","B for 5 years; A for 10 years"),
  part("Calculate","Account A's balance after 5 years is worth less in real terms because of inflation. Calculate its value in today's money, to the nearest dollar.",3,["Divides by 1.025⁵ (1)",f"{bal(5):.0f} ÷ {1.025**5:.4f} (1)",f"{real5:.0f} dollars (1)"],"D",f"{real5:.0f}"),
 ])
