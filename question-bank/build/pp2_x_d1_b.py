import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part
IR = "identities and relationships"
PC = "personal and cultural expression"

# Q14 recipe scaling
rice=450*25/1000; stock=600*25/1000
bags=math.ceil(rice/5)
PP("Extended Mathematics","D-REALLIFE","Number","EASY",
 context="A community kitchen cooks jollof rice for a heritage-day lunch. The family recipe serves 6 people and uses 450 g of rice, 600 ml of stock and 2 tablespoons of oil. The kitchen must serve 150 people. Rice is sold in 5 kg bags at 6.40 dollars per bag. One tablespoon of oil is 15 ml.",
 global_context=PC,
 parts=[
  part("Write down","Write down the scale factor needed to change the recipe from 6 people to 150 people.",1,["150 ÷ 6 = 25 (1)"],"D","25"),
  part("Calculate","Calculate the mass of rice needed, in kilograms.",2,["450 × 25 = 11250 g (1)","11.25 kg (1)"],"D","11.25 kg"),
  part("Calculate","Calculate the volume of stock needed, in litres.",2,["600 × 25 = 15000 ml (1)","15 litres (1)"],"D","15 litres"),
  part("Calculate","Calculate the cost of the bags of rice that must be bought.",3,["11.25 ÷ 5 = 2.25 so 3 bags (1)","3 × 6.40 (1)","19.20 dollars (1)"],"D","19.20 dollars"),
  part("Justify","A volunteer says that 8 kg of rice is enough if the standard portions are kept. Justify whether she is correct and state the greatest number of people that 8 kg would serve.",3,["Portion is 450 ÷ 6 = 75 g (1)","8000 ÷ 75 = 106.7 so 106 people (1)","8 kg is not enough for 150 people (1)"],"C","Not enough; 106 people"),
  part("Calculate","The kitchen has a 1 litre bottle of oil. Calculate how much oil, in ml, is left after cooking for 150 people.",2,["2 × 25 = 50 tbsp = 750 ml (1)","1000 − 750 = 250 ml (1)"],"D","250 ml"),
  part("Explain","Explain one reason why scaling the recipe by direct proportion may not work perfectly for a very large pot.",2,["Cooking time or heat distribution changes in a larger pot (1)","Liquid evaporation does not scale in the same ratio (1)"],"C","Cooking conditions differ"),
 ])

# Q19 book club inequalities
need=520; read0=96
days=math.ceil((need-read0)/24)
p14=math.ceil((need-read0)/14)
PP("Extended Mathematics","D-REALLIFE","Algebra","EASY",
 context="Zara belongs to a book club that is reading a 520-page novel in translation. She has already read 96 pages. She reads 24 pages each day. The club meets in 14 days' time. Zara reads at a speed of 40 pages per hour.",
 global_context=IR,
 parts=[
  part("Write down","Write down an expression for the total number of pages Zara has read after d more days.",1,["96 + 24d (1)"],"D","96 + 24d"),
  part("Write down","Write an inequality in d that must hold for her to have finished the novel.",1,["96 + 24d ≥ 520 (1)"],"D","96 + 24d ≥ 520"),
  part("Solve","Solve your inequality and state the least whole number of days she needs.",2,["d ≥ 17.67 (1)","18 days (1)"],"D","18 days"),
  part("Determine","Zara wants to finish by the meeting in 14 days. Determine the least whole number of pages per day she must read.",3,["96 + 14p ≥ 520 (1)","p ≥ 30.29 (1)","31 pages per day (1)"],"D","31 pages"),
  part("Calculate","Calculate the time, in minutes, she needs to read 31 pages.",2,["31 ÷ 40 = 0.775 hours (1)","46.5 minutes (1)"],"D","46.5 minutes"),
  part("Justify","Zara can read for at most 45 minutes each day. Justify whether she can finish in 14 days at this speed.",3,["45 min = 30 pages per day (1)","96 + 14 × 30 = 516 (1)","516 < 520, so she cannot; 4 pages short (1)"],"C","No, 4 pages short"),
  part("Suggest","Suggest a change to Zara's plan, with a calculation, that would let her finish in 14 days.",3,["Identifies change such as 5 extra minutes a day or reading extra pages today (1)","Calculation: 31 pages needs 46.5 min so at least 47 min per day, or 4 extra pages once (1)","Consistent with the 520-page target (1)"],"C","Read 47 min daily"),
 ])

# Q21 orchestra seating
s1=lambda n:12+2*n
tot1=18*(s1(1)+s1(18))//2
tot2=20*(12+50)//2
prem=6*(s1(1)+s1(6))//2
PP("Extended Mathematics","D-REALLIFE","Sequences and series","EASY",
 context="A concert hall hosts a folk-music festival. Hall A has 18 rows of seats. The first row has 14 seats and each row has 2 more seats than the row in front. Hall B has 20 rows; its first row has 12 seats and its last row has 50 seats, with the same number of extra seats in each row.",
 global_context=PC,
 parts=[
  part("Write down","Write down the number of seats in rows 2 and 3 of Hall A.",1,["16 and 18 (1)"],"D","16, 18"),
  part("Find","Find an expression, in terms of n, for the number of seats in row n of Hall A.",2,["u_n = 14 + 2(n − 1) (1)","u_n = 2n + 12 (1)"],"D","2n + 12"),
  part("Calculate","Calculate the number of seats in the last row of Hall A.",1,["2 × 18 + 12 = 48 (1)"],"D","48"),
  part("Calculate","Calculate the total number of seats in Hall A.",3,["Uses S = n/2 (first + last) (1)","18/2 × (14 + 48) (1)",f"{tot1} seats (1)"],"D",f"{tot1}"),
  part("Show that","Show that the number of extra seats in each row of Hall B is also 2 and find the total number of seats in Hall B.",4,["50 = 12 + 19d (1)","d = 2 (1)","20/2 × (12 + 50) (1)",f"{tot2} seats (1)"],"D",f"d = 2; {tot2}"),
  part("Calculate","The front 6 rows of Hall A are premium. Calculate the number of premium seats.",2,["Row 6 has 24 seats (1)",f"6/2 × (14 + 24) = {prem} (1)"],"D",f"{prem}"),
  part("Justify","A sold-out concert needs 580 seats. Justify which hall, if either, can be used.",2,[f"Hall A has {tot1} < 580 (1)",f"Hall B has {tot2} ≥ 580, so only Hall B (1)"],"C","Hall B only"),
 ])

# Q22 streaming numbers standard form
data1=4.8e6*1.2; rev=4.8e6*0.0035; s2=4.8e6*1.25; tot=4.8e6+s2; data_total=tot*1.2
PP("Extended Mathematics","D-REALLIFE","Number","EASY",
 context="A documentary about traditional weaving was streamed 4.8 × 10⁶ times in its first week. Each stream used on average 1.2 gigabytes (GB) of data. The studio earns 0.0035 dollars in advertising for each stream. In week 2 the number of streams was 25% higher than in week 1. The studio's server contract allows 1.0 × 10⁷ GB of data transfer in the first two weeks.",
 global_context=PC,
 parts=[
  part("Calculate","Calculate the total data used in week 1. Give your answer in GB in the form a × 10ᵏ.",2,["4.8 × 10⁶ × 1.2 (1)","5.76 × 10⁶ GB (1)"],"D","5.76 × 10⁶ GB"),
  part("Calculate","Convert your answer to terabytes (1 TB = 1000 GB), in standard form.",1,["5.76 × 10³ TB (1)"],"D","5.76 × 10³ TB"),
  part("Calculate","Calculate the advertising income from week 1, in standard form.",2,["4.8 × 10⁶ × 0.0035 (1)","1.68 × 10⁴ dollars (1)"],"D","1.68 × 10⁴ dollars"),
  part("Calculate","Calculate the advertising income from week 2, in standard form.",2,["6.0 × 10⁶ × 0.0035 (1)","2.1 × 10⁴ dollars (1)"],"D","2.1 × 10⁴ dollars"),
  part("Calculate","Calculate the number of streams in week 2, in standard form.",2,["4.8 × 10⁶ × 1.25 (1)","6.0 × 10⁶ (1)"],"D","6.0 × 10⁶"),
  part("Justify","The studio advertises \"over 10 million streams in two weeks\". Justify whether this is true.",2,["Total 1.08 × 10⁷ (1)","This is more than 10⁷, so true (1)"],"C","True: 1.08 × 10⁷"),
  part("Determine","Determine by how much the data used in the two weeks exceeds the server contract. Give your answer in standard form to 3 significant figures.",3,["1.08 × 10⁷ × 1.2 = 1.296 × 10⁷ GB (1)","1.296 × 10⁷ − 1.0 × 10⁷ (1)","2.96 × 10⁶ GB (3 s.f.) (1)"],"D","2.96 × 10⁶ GB"),
  part("Explain","Explain why standard form is a useful way to present figures like these in a report.",2,["Handles very large numbers compactly (1)","Makes it easy to compare sizes by the power of 10 / avoids counting zeros (1)"],"C","Compact and easy to compare"),
 ])

# Q24 running club
v1=5.4/0.5; v3=6.6/0.5; avg=12/1.25; mov=12/1.0
PP("Extended Mathematics","D-REALLIFE","Functions and graphs","EASY",
 context="A running club member records a 75-minute training run on a distance-time graph. Section 1: from 0 to 30 minutes she runs at a constant speed and covers 5.4 km. Section 2: from 30 to 45 minutes she stops to stretch (the graph is horizontal). Section 3: from 45 to 75 minutes she runs at a constant speed and covers a further 6.6 km.",
 global_context=PC,
 parts=[
  part("Calculate","Calculate her speed in section 1, in km/h.",2,["5.4 ÷ 0.5 (1)",f"{v1:.1f} km/h (1)"],"D",f"{v1:.1f} km/h"),
  part("Calculate","Calculate her speed in section 3, in km/h.",2,["6.6 ÷ 0.5 (1)",f"{v3:.1f} km/h (1)"],"D",f"{v3:.1f} km/h"),
  part("Calculate","Calculate her average speed for the whole 75 minutes, including the stop.",3,["Total distance 12 km (1)","Total time 1.25 h (1)",f"{avg:.1f} km/h (1)"],"D",f"{avg:.1f} km/h"),
  part("Calculate","Calculate her average speed while she was actually running.",2,["Running time 60 min = 1 h (1)",f"{mov:.0f} km/h (1)"],"D",f"{mov:.0f} km/h"),
  part("Find","Let d be the distance in km and t the time in minutes (45 ≤ t ≤ 75). Find an equation for d in terms of t in section 3.",3,["Gradient 6.6 ÷ 30 = 0.22 km/min (1)","d = 5.4 + 0.22(t − 45) (1)","Simplified d = 0.22t − 4.5 (1)"],"D","d = 0.22t − 4.5"),
  part("Justify","The coach's target is an overall average speed of at least 10 km/h. Justify whether the run met the target and find the longest stop that would still have met it.",3,["9.6 < 10 so not met (1)","12 ÷ 10 = 1.2 h = 72 min in total (1)","Stop would need to be at most 12 minutes (1)"],"C","Not met; stop at most 12 min"),
 ])

# Q26 translation app
tab={"Spanish":(150,138),"Swahili":(120,102),"Korean":(130,91)}
inc={k:(a-b) for k,(a,b) in tab.items()}
tot_inc=sum(inc.values())
PP("Extended Mathematics","D-REALLIFE","Statistics and probability","EASY",
 context="A translation app for language learners is tested on 400 sentences. Language | Sentences tested | Translated correctly\nSpanish | 150 | 138\nSwahili | 120 | 102\nKorean | 130 | 91\nOne tested sentence is chosen at random.",
 global_context=PC,
 parts=[
  part("Complete","Complete the number of incorrectly translated sentences for each language and in total.",2,["Spanish 12, Swahili 18, Korean 39 (1)","Total 69 (1)"],"D","12, 18, 39; 69"),
  part("Calculate","Find the probability that the chosen sentence was translated correctly.",2,["331 ÷ 400 (1)","0.8275 (1)"],"D","0.8275"),
  part("Calculate","Find the probability that the sentence is Swahili and was translated incorrectly.",2,["18 ÷ 400 (1)","0.045 (1)"],"D","0.045"),
  part("Calculate","Given that the sentence was translated incorrectly, find the probability that it was Korean.",3,["Incorrect total 69 (1)","39 out of 69 (1)",f"{39/69:.3f} (1)"],"D",f"{39/69:.3f}"),
  part("Estimate","The app translates 2500 sentences a day. Estimate how many it translates incorrectly, using the test results.",2,["69 ÷ 400 × 2500 (1)","About 431 sentences (1)"],"D","431"),
  part("Justify","The company says its app is \"more than 85% accurate\". Justify whether the test data support this claim.",3,["Overall accuracy 82.75% (1)","82.75% < 85% (1)","Only Spanish (92%) and Swahili (85%, not above) are at or near; claim not supported overall (1)"],"C","Not supported"),
  part("Comment","Comment on one reason why a test of 400 sentences may not represent all use of the app.",2,["Sample may not match real use, e.g. sentence length, slang (1)","Small sample for languages with many dialects (1)"],"C","Sample not representative"),
 ])
