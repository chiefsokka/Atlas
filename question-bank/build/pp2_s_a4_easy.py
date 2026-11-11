from pp2_s_a4_lib import *

# E1 lighthouse
d = [48,52,45,60,52,38,55]
s = sorted(d); mean = sum(d)/7; need = 51*8 - sum(d)
assert mean == 50
PP(SUB,"A-SET",TOP,"EASY",
 context=f"A rural lighthouse museum on the Orkney coast counts its visitors each day for one week: {', '.join(map(str,d))}. The curator wants to describe a typical day and the spread of the numbers.",
 parts=[
  part("Write down","Write down the mode of the visitor numbers.",1,["52 (1)"],"A","52"),
  part("Find","Find the median number of visitors.",2,[f"Ordered list {', '.join(map(str,s))} (1)",f"Middle value {med(d):.0f} (1)"],"A","52"),
  part("Calculate","Calculate the mean number of visitors per day.",2,[f"Sum {sum(d)} ÷ 7 (1)",f"{mean:.0f} (1)"],"A","50"),
  part("Calculate",f"On the eighth day the mean for all eight days becomes 51. Calculate the number of visitors on the eighth day.",2,[f"8 × 51 = {51*8} (1)",f"{51*8} − {sum(d)} = {need} (1)"],"A",str(need)),
 ])

# E2 chess club coin and spinner
PP(SUB,"A-SET",TOP,"EASY",
 context="At a chess club raffle a player tosses a fair coin (H or T) and spins a fair four-sided spinner numbered 1 to 4. The sample space is shown. Coin H: H1, __, H3, __ ; Coin T: T1, T2, __, T4. Each column is the spinner result 1, 2, 3, 4 in order.",
 parts=[
  part("Complete","Write down the three missing outcomes in the sample space.",2,["H2 and H4 (1)","T3 (1)"],"A","H2, H4, T3"),
  part("Write down","Write down the probability of getting Heads and an even number.",1,["2/8 = 1/4 (1)"],"A","1/4"),
  part("Calculate","Calculate the probability of getting Tails or the number 3.",2,["Outcomes T1, T2, T3, T4, H3 = 5 (1)","5/8 (1)"],"A","5/8"),
  part("Calculate","A prize is won with Heads and a number greater than 2. Out of 200 plays, estimate how many prizes are won.",2,["P = 2/8 = 1/4 (1)","200 × 1/4 = 50 (1)"],"A","50"),
 ])

# E3 Venn orchestra / choir
PP(SUB,"A-SET",TOP,"EASY",
 context="In a class of 30 students at a music school, 14 play in the orchestra (O) and 11 sing in the choir (C). Five students do both. The rest do neither.",
 parts=[
  part("Complete","Find the number of students in each region of the Venn diagram: orchestra only, choir only and neither.",2,["Orchestra only 14 − 5 = 9 and choir only 11 − 5 = 6 (1)","Neither 30 − (9 + 5 + 6) = 10 (1)"],"A","9, 6, 10"),
  part("Write down","A student is chosen at random. Write down the probability that the student is in the orchestra only.",1,["9/30 = 3/10 (1)"],"A","3/10"),
  part(["Select","Justify"],"Select the set notation for students who are in the choir but not in the orchestra. A: C ∩ O   B: C ∩ O′   C: C ∪ O′   D: C′ ∩ O. Justify your choice.",2,["B selected (1)","C ∩ O′ means in C and not in O (1)"],"C","B"),
  part("Calculate","Calculate the probability that a student chosen at random does neither activity.",1,["10/30 = 1/3 (1)"],"A","1/3"),
 ])

# E4 two-way table commute
PP(SUB,"A-SET",TOP,"EASY",
 context="A coastal school surveys how Year 9 and Year 10 pupils travel to school. Table (Bus | Walk | Cycle | Total): Year 9: 34 | 21 | 5 | __ ; Year 10: 28 | 30 | 12 | __ ; Total: __ | 51 | 17 | __.",
 parts=[
  part("Complete","Complete the table by finding the three missing totals for Year 9, Year 10 and Bus.",2,["Year 9 = 60 and Year 10 = 70 (1)","Bus = 62 (1)"],"A","60, 70, 62"),
  part("Write down","Write down the total number of pupils surveyed.",1,["130 (1)"],"A","130"),
  part("Calculate","One pupil is chosen at random. Calculate the probability that the pupil walks.",2,["51/130 (1)","≈ 0.392 (1) accept 51/130"],"A","51/130"),
  part("Calculate","Calculate the percentage of Year 10 pupils who cycle. Give your answer to 1 decimal place.",2,["12 ÷ 70 (1)","17.1% (1)"],"A","17.1%"),
 ])

# E5 drawing pin
PP(SUB,"A-SET",TOP,"EASY",
 context="A physics technician tests a new brass drawing pin. She drops it 200 times onto a table. It lands point up 124 times and point down the other times.",
 parts=[
  part("Calculate","Calculate the relative frequency of landing point up.",1,["124/200 = 0.62 (1)"],"A","0.62"),
  part("Write down","Write down the relative frequency of landing point down.",1,["0.38 (1)"],"A","0.38"),
  part("Estimate","Estimate how many times the pin lands point up in 500 drops.",2,["500 × 0.62 (1)","310 (1)"],"A","310"),
  part(["Select","Justify"],"A student says the experiment would give a better estimate with more drops. Select the answer. A: true   B: false. Justify your choice.",2,["A selected (1)","More trials make the relative frequency closer to the true probability (1)"],"C","A"),
 ])

# E6 seeds tree
PP(SUB,"A-SET",TOP,"EASY",
 context="A gardener at a botanic garden plants two bean seeds in a pot. Each seed germinates (G) with probability 0.8, independently of the other seed. A tree diagram is drawn with two stages.",
 parts=[
  part("Write down","Write down the probability that a seed does not germinate.",1,["0.2 (1)"],"A","0.2"),
  part("Calculate","Calculate the probability that both seeds germinate.",2,["0.8 × 0.8 (1)","0.64 (1)"],"A","0.64"),
  part("Calculate","Calculate the probability that exactly one seed germinates.",2,["0.8 × 0.2 + 0.2 × 0.8 (1)","0.32 (1)"],"A","0.32"),
  part("Calculate","Calculate the probability that neither seed germinates.",1,["0.2 × 0.2 = 0.04 (1)"],"A","0.04"),
 ])

# E7 scatter ice cream
PP(SUB,"A-SET",TOP,"EASY",
 context="A kiosk on a lakeside promenade records the midday temperature, x °C, and the number of cones sold, y. The scatter graph shows points close to the line of best fit y = 6x − 55 for temperatures between 14 °C and 30 °C.",
 parts=[
  part(["Select","Justify"],"Select the type of correlation. A: positive   B: negative   C: none. Justify your choice.",2,["A selected (1)","Sales rise as the temperature rises (1)"],"C","A: positive"),
  part("Calculate","Use the line of best fit to estimate the cones sold at 25 °C.",2,["6 × 25 − 55 (1)","95 (1)"],"A","95"),
  part("Interpret","State what the gradient 6 means in this context.",1,["Each 1 °C rise gives about 6 more cones sold (1)"],"A","6 more cones per °C"),
  part(["Select","Justify"],"A student uses the line to predict sales at 5 °C. Select the best comment. A: reliable   B: unreliable. Justify.",2,["B selected (1)","5 °C is outside the data range so extrapolation; the line gives −25 which is impossible (1)"],"C","B"),
 ])

# E8 goals frequency
fq = {0:4,1:7,2:6,3:3,4:2}
n = sum(fq.values()); tot = sum(k*v for k,v in fq.items())
PP(SUB,"A-SET",TOP,"EASY",
 context="A school football league records the goals scored by one team in each match of a season. Goals 0 | 1 | 2 | 3 | 4 and Frequency (matches) 4 | 7 | 6 | 3 | 2.",
 parts=[
  part("Calculate","Calculate the total number of matches played.",1,[f"{n} (1)"],"A",str(n)),
  part("Write down","Write down the modal number of goals.",1,["1 (1)"],"A","1"),
  part("Calculate","Calculate the mean number of goals per match.",3,[f"Total goals = {tot} (1)",f"{tot} ÷ {n} (1)",f"{tot/n:.2f} (1)"],"A",f"{tot/n:.2f}"),
  part("Calculate","Calculate the probability that in a match chosen at random the team scored at least 3 goals.",2,["3 + 2 = 5 matches (1)",f"5/{n} = {fr(F(5,n))} (1)"],"A",fr(F(5,n))),
 ])

# E9 box plot buses
PP(SUB,"A-SET",TOP,"EASY",
 context="A box plot shows delays in minutes of 120 buses on one commuter route in Leeds. The five values are: minimum 0, lower quartile 2, median 5, upper quartile 9, maximum 16.",
 parts=[
  part("Calculate","Calculate the range of the delays.",1,["16 − 0 = 16 minutes (1)"],"A","16"),
  part("Calculate","Calculate the interquartile range.",2,["9 − 2 (1)","7 minutes (1)"],"A","7"),
  part("Write down","Write down the percentage of buses with a delay of more than 9 minutes.",1,["25% (1)"],"A","25%"),
  part("Calculate","Calculate how many of the 120 buses were delayed by 5 minutes or less.",2,["Half the buses (1)","60 (1)"],"A","60"),
 ])

# E10 cumulative frequency marathon
fs=[6,19,31,24,15,5]; cum=[sum(fs[:i+1]) for i in range(6)]
PP(SUB,"A-SET",TOP,"EASY",
 context="The finishing times t (minutes) of 100 runners in a city marathon are grouped. Class 150<t≤180: 6 runners; 180<t≤210: 19; 210<t≤240: 31; 240<t≤270: 24; 270<t≤300: 15; 300<t≤330: 5.",
 parts=[
  part("Complete","Complete the cumulative frequency column for the six upper class boundaries 180, 210, 240, 270, 300, 330.",2,[f"First three values {cum[0]}, {cum[1]}, {cum[2]} (1)",f"Last three values {cum[3]}, {cum[4]}, {cum[5]} (1)"],"A",", ".join(map(str,cum))),
  part("Write down","Write down the number of runners who finished in 270 minutes or less.",1,[f"{cum[3]} (1)"],"A",str(cum[3])),
  part("Write down","Write down the class that contains the median time. Justify your answer.",2,["210 < t ≤ 240 (1)","The 50th runner lies between cumulative 25 and 56 (1)"],"C","210<t≤240"),
  part("Write down","Write down the modal class.",1,["210 < t ≤ 240 (1)"],"A","210<t≤240"),
 ])

# E11 mean missing value
PP(SUB,"A-SET",TOP,"EASY",
 context="A robotics club awards points each week. Over five weeks the points were 7, 9, x, 6 and 8, and the mean was 7.6.",
 parts=[
  part("Calculate","Calculate the total points over the five weeks.",1,["5 × 7.6 = 38 (1)"],"A","38"),
  part("Calculate","Find the value of x.",2,["7 + 9 + 6 + 8 = 30 (1)","x = 8 (1)"],"A","8"),
  part("Find","Find the points in week 6 if the mean of all six weeks is 7.5.",2,["6 × 7.5 = 45 (1)","45 − 38 = 7 (1)"],"A","7"),
  part("Write down","Write down the median of the first five weeks.",1,["6, 7, 8, 8, 9 so median 8 (1)"],"A","8"),
 ])

# E12 lost property gloves
PP(SUB,"A-SET",TOP,"EASY",
 context="A lost property box at a swimming pool contains 20 single gloves: 8 black, 5 grey, 3 red and 4 green. A volunteer picks one glove at random and puts it back.",
 parts=[
  part("Write down","Write down the probability that the glove is grey.",1,["5/20 = 1/4 (1)"],"A","1/4"),
  part("Calculate","Calculate the probability that the glove is black or red.",2,["8 + 3 = 11 (1)","11/20 (1)"],"A","11/20"),
  part("Calculate","Calculate the probability that the glove is not green.",1,["1 − 4/20 = 4/5 (1)"],"A","4/5"),
  part("Estimate","The volunteer repeats this 80 times. Estimate how many times a grey glove is picked.",2,["80 × 1/4 (1)","20 (1)"],"A","20"),
 ])

# E13 stem and leaf
vals=[12,15,17,21,23,23,26,28,31,34,34,34,40,47]
PP(SUB,"A-SET",TOP,"EASY",
 context="Waiting times in minutes for a ride at a funfair are shown in a stem-and-leaf diagram. Stem 1: 2 5 7 ; Stem 2: 1 3 3 6 8 ; Stem 3: 1 4 4 4 ; Stem 4: 0 7. Key: 1 | 2 means 12 minutes.",
 parts=[
  part("Write down","Write down the number of waiting times recorded.",1,[f"{len(vals)} (1)"],"A",str(len(vals))),
  part("Write down","Write down the mode.",1,["34 (1)"],"A","34"),
  part("Find","Find the median waiting time.",2,["Middle of the 7th and 8th values 26 and 28 (1)","27 minutes (1)"],"A","27"),
  part("Calculate","Calculate the range.",1,["47 − 12 = 35 (1)"],"A","35 minutes"),
 ])
assert med(vals)==27

# E14 grouped library loans
cl=[("0–4",9),("5–9",14),("10–14",11),("15–19",4),("20–24",2)]
mids=[2,7,12,17,22]; N=sum(f for _,f in cl); est=sum(m*f for m,(_,f) in zip(mids,cl))
PP(SUB,"A-SET",TOP,"EASY",
 context="A town library records how many books 40 members borrowed last month. Books borrowed 0–4: 9 members; 5–9: 14; 10–14: 11; 15–19: 4; 20–24: 2.",
 parts=[
  part("Write down","Write down the modal class.",1,["5–9 (1)"],"A","5–9"),
  part("Write down","Write down the class containing the median.",2,["Median is the 20th–21st value (1)","5–9 since cumulative 9 then 23 (1)"],"A","5–9"),
  part("Estimate","Estimate the mean number of books borrowed, using midpoints 2, 7, 12, 17 and 22.",3,["Midpoint × frequency products (1)",f"Sum = {est} (1)",f"{est} ÷ {N} = {est/N:.1f} (1)"],"A",f"{est/N:.1f}"),
 ])
assert N==40

# E15 weather rain
PP(SUB,"A-SET",TOP,"EASY",
 context="A weather station in Cape Town records rainy days. In June, 18 of 30 days were rainy. In July, 20 of 31 days were rainy. In August, 12 of 31 days were rainy.",
 parts=[
  part("Calculate","Calculate the relative frequency of a rainy day in June.",1,["18/30 = 0.6 (1)"],"A","0.6"),
  part("Calculate","Calculate the relative frequency of a rainy day over all three months. Give your answer to 2 decimal places.",2,["50/92 (1)","0.54 (1)"],"A","0.54"),
  part("Estimate","Use your answer to part (b) to estimate the number of rainy days in a 30-day period next June.",1,["30 × 0.54 ≈ 16 (1) accept 16.3"],"A","about 16"),
  part(["Select","Justify"],"Select which would give a better estimate of the probability of rain on a day in winter. A: June data only   B: all three months. Justify.",2,["B selected (1)","More data gives a more reliable estimate (1)"],"C","B"),
 ])
