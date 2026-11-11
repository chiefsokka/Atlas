import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part
IR = "identities and relationships"
PC = "personal and cultural expression"
d=math.degrees; rad=math.radians

# Q17 pottery
k=1.5
V2=1200*k**3; SA2=650*k**2; gl2=3.20*k**2
cl2=380*k**3*1.8
kt=(2700/1200)**(1/3); ht=18*kt
PP("Extended Mathematics","D-REALLIFE","Geometry and trigonometry","HARD",
 context="A potter makes ceramic vases for a heritage crafts market. The small vase is 18 cm tall, holds 1200 cm³ and has an outer surface area of 650 cm². The large vase is mathematically similar and 27 cm tall. Glazing the small vase uses 3.20 dollars of glaze. The clay in the wall of the small vase has volume 380 cm³ and the clay has density 1.8 g/cm³.",
 global_context=PC,
 parts=[
  part("Calculate","Calculate the linear scale factor from the small vase to the large vase.",1,["27 ÷ 18 = 1.5 (1)"],"D","1.5"),
  part("Calculate","Calculate the volume the large vase holds.",2,["1200 × 1.5³ (1)",f"{V2:.0f} cm³ (1)"],"D",f"{V2:.0f} cm³"),
  part("Calculate","Calculate the outer surface area of the large vase.",2,["650 × 1.5² (1)",f"{SA2:.1f} cm² (1)"],"D",f"{SA2:.1f} cm²"),
  part("Calculate","Glaze use is proportional to surface area. Calculate the cost of glaze for the large vase.",2,["3.20 × 2.25 (1)",f"{gl2:.2f} dollars (1)"],"D",f"{gl2:.2f}"),
  part("Calculate","Calculate the mass of clay in the large vase, in kg to 3 significant figures.",3,["Clay volume 380 × 1.5³ = 1282.5 cm³ (1)","Mass 1282.5 × 1.8 = 2308.5 g (1)",f"{cl2/1000:.3g} kg (1)"],"D",f"{cl2/1000:.3g} kg"),
  part("Calculate","A customer wants a similar vase that holds exactly 2.7 litres. Calculate its height, to 3 significant figures.",3,["k³ = 2700 ÷ 1200 = 2.25 (1)",f"k = {kt:.4f} (1)",f"Height {ht:.3g} cm (1)"],"D",f"{ht:.3g} cm"),
  part("Justify","The small vase sells for 28 dollars. Justify whether the large vase should be priced in proportion to its height (42), surface area (63) or volume (94.50 dollars), given that glaze and clay are the main costs.",3,["Chooses surface area or volume or a combination with reasoning (1)","Clay cost scales with volume (×3.375), glaze with area (×2.25), so the height rule under-prices it (1)","A fair price lies between 63 and 94.50 dollars (1)"],"C","Between area and volume pricing"),
 ])

# Q23 photography
cam=1.6; bot=2.0; top=8.0
def ang(x): return d(math.atan((top-cam)/x))-d(math.atan((bot-cam)/x))
aT=d(math.atan(6.4/12)); aB=d(math.atan(0.4/12))
PP("Extended Mathematics","D-REALLIFE","Geometry and trigonometry","HARD",
 context="A photographer wants a whole street mural in one frame. The mural's bottom edge is 2.0 m above the pavement and its top edge is 8.0 m above the pavement. The camera lens is 1.6 m above the pavement and the camera is a horizontal distance of 12 m from the wall. The camera's lens can capture a vertical angle of view of at most 30°.",
 global_context=PC,
 parts=[
  part("Calculate","Calculate the angle of elevation of the top edge of the mural from the camera, to 1 decimal place.",2,["tan θ = 6.4 ÷ 12 (1)",f"θ = {aT:.1f}° (1)"],"D",f"{aT:.1f}°"),
  part("Calculate","Calculate the angle of elevation of the bottom edge of the mural from the camera, to 1 decimal place.",2,["tan θ = 0.4 ÷ 12 (1)",f"θ = {aB:.1f}° (1)"],"D",f"{aB:.1f}°"),
  part("Calculate","Hence find the angle the mural fills in the photograph at 12 m.",1,[f"{aT:.2f} − {aB:.2f} = {ang(12):.1f}° (1)"],"D",f"{ang(12):.1f}°"),
  part("Calculate","Calculate the straight-line distance from the camera to the top edge of the mural, to 3 significant figures.",2,["√(12² + 6.4²) (1)",f"{math.hypot(12,6.4):.3g} m (1)"],"D",f"{math.hypot(12,6.4):.3g} m"),
  part("Show that","The photographer moves closer. Show that at 10 m the mural no longer fits the lens, but at 11 m it does.",4,["At 10 m: angles atan(0.64) = 32.6° and atan(0.04) = 2.3° (1)",f"Angle {ang(10):.1f}° > 30° (1)","At 11 m: 30.2° and 2.1° (1)",f"Angle {ang(11):.1f}° < 30° (1)"],"D","10 m: 30.3°, 11 m: 28.1°"),
  part("Explain","Explain why the angle that the mural fills becomes smaller as the camera moves further from the wall.",2,["Heights stay the same while the horizontal distance increases (1)","Tangent of each angle decreases, so the two angles come closer together (1)"],"C","Angles decrease"),
  part("Comment","Comment on one reason why the real camera position may differ from this model.",2,["Pavement may slope or have obstacles (1)","Camera tilt and lens distortion are ignored (1)"],"C","Assumptions about ground and lens"),
 ])

# Q25 fashion returns
tab={"Dresses":(240,72),"Jeans":(320,48),"Jackets":(240,60)}
tot=800; ret=180
exp=1000*(0.3*0.3+0.4*0.15+0.3*0.25)
two=ret/tot*(ret-1)/(tot-1)
PP("Extended Mathematics","D-REALLIFE","Statistics and probability","HARD",
 context="An online clothing store records orders and returns last month.\nCategory | Orders | Returned\nDresses | 240 | 72\nJeans | 320 | 48\nJackets | 240 | 60\nTotal | 800 | 180\nThe store pays 6.40 dollars in handling for every returned item.",
 global_context=PC,
 parts=[
  part("Complete","Complete the number of items not returned for each category and in total.",2,["168, 272, 180 (1)","Total 620 (1)"],"D","168, 272, 180; 620"),
  part("Calculate","An order is chosen at random. Find the probability that it was returned.",1,["180 ÷ 800 = 0.225 (1)"],"D","0.225"),
  part("Calculate","A returned item is chosen at random. Find the probability that it is a jacket.",2,["60 ÷ 180 (1)","1/3 (1)"],"D","1/3"),
  part("Determine","Determine whether being a dress order and being returned are independent events.",3,["P(returned | dress) = 72 ÷ 240 = 0.3 (1)","P(returned) = 0.225 (1)","0.3 ≠ 0.225, so not independent (1)"],"D","Not independent"),
  part("Estimate","Next month the store expects 1000 orders: 30% dresses, 40% jeans and 30% jackets, with the same return rates as last month. Estimate the number of returned items.",3,["Return rates 0.3, 0.15, 0.25 (1)","1000 × (0.3 × 0.3 + 0.4 × 0.15 + 0.3 × 0.25) (1)",f"{exp:.0f} items (1)"],"D",f"{exp:.0f}"),
  part("Calculate","Two different orders from last month are chosen at random. Find the probability that both were returned, to 3 significant figures.",3,["180/800 × 179/799 (1)",f"= {two:.5f} (1)",f"{two:.3g} (1)"],"D",f"{two:.3g}"),
  part("Justify","The manager wants to reduce handling costs and can improve only one category's size guide. Justify which category she should focus on, using costs.",3,["Dresses cost 72 × 6.40 = 460.80 (1)","Jackets 384.00 and jeans 307.20 (1)","Dresses: highest cost and highest return rate 30% (1)"],"C","Dresses"),
 ])

# Q28 woven pattern
u=lambda n:2*n*n-2*n+1
PP("Extended Mathematics","D-REALLIFE","Sequences and series","HARD",
 context="A weaver makes a mat with a diamond motif. Stage 1 is 1 coloured square, stage 2 is 5 squares, stage 3 is 13 squares and stage 4 is 25 squares: each stage adds a ring of squares around the previous diamond. Each coloured square needs 0.4 m of thread.",
 global_context=PC,
 parts=[
  part("Write down","Write down the number of coloured squares in stages 5 and 6.",2,["41 (1)","61 (1)"],"D","41; 61"),
  part("Show that","Show that the sequence 1, 5, 13, 25, 41 has a constant second difference of 4.",2,["First differences 4, 8, 12, 16 (1)","Second differences all 4 (1)"],"D","Second difference 4"),
  part("Find","Find a formula for the number of squares in stage n.",3,["Quadratic with a = 2 (1)","Uses terms to find b and c (1)","2n² − 2n + 1 (1)"],"D","2n² − 2n + 1"),
  part("Calculate","Calculate the number of squares in stage 15.",1,[f"{u(15)} (1)"],"D",f"{u(15)}"),
  part("Solve","A stage has 313 coloured squares. Solve an equation to find which stage this is.",3,["2n² − 2n + 1 = 313 (1)","n² − n − 156 = 0 (1)","(n − 13)(n + 12) = 0, so n = 13 (1)"],"D","n = 13"),
  part("Calculate","Calculate the thread needed for the stage 10 motif.",2,[f"{u(10)} squares (1)",f"{u(10)} × 0.4 = {u(10)*0.4:.1f} m (1)"],"D",f"{u(10)*0.4:.1f} m"),
  part("Justify","A customer asks for a motif with exactly 1000 coloured squares. Justify whether this is possible.",3,["2n² − 2n + 1 = 1000 gives 2n(n − 1) = 999 (1)","Left side is even and 999 is odd (1)","So no whole stage has 1000 squares; not possible (1)"],"C","Not possible"),
  part("Calculate","The weaver makes one sample patch for each of stages 1 to 5. Calculate the total number of coloured squares across the five patches.",2,["1 + 5 + 13 + 25 + 41 (1)","85 (1)"],"D","85"),
 ])

# Q29 podcast
S=lambda t:400*2**(t/6)
t10k=6*math.log2(25); t50k=6*math.log2(125)
cross=next(t for t in range(1,100) if S(t)>1000+150*t)
PP("Extended Mathematics","D-REALLIFE","Functions and graphs","HARD",
 context="A podcast about regional folk music has 400 subscribers at the start and the number doubles every 6 months. The number of subscribers after t months is modelled by S = 400 × 2^(t/6). A second podcast starts with 1000 subscribers and gains 150 per month.",
 global_context=PC,
 parts=[
  part("Calculate","Find the number of subscribers at t = 6 and t = 12.",2,["800 (1)","1600 (1)"],"D","800; 1600"),
  part("Calculate","Calculate the number of subscribers at t = 15, to the nearest whole number.",2,["400 × 2^2.5 (1)",f"{S(15):.0f} (1)"],"D",f"{S(15):.0f}"),
  part("Solve","Find the number of months for the first podcast to reach 10 000 subscribers, to 1 decimal place.",3,["2^(t/6) = 25 (1)","t = 6 × log₂25 or 6 ln 25 ÷ ln 2 (1)",f"t = {t10k:.1f} months (1)"],"D",f"{t10k:.1f}"),
  part("Calculate","Show that the monthly growth factor is 2^(1/6) and find the monthly percentage growth to 3 significant figures.",2,["2^(1/6) = 1.1225 (1)","12.2% per month (1)"],"D","12.2%"),
  part("Determine","Find the first whole month in which the first podcast has more subscribers than the second.",3,["Second: 1000 + 150t (1)",f"t = {cross-1}: {S(cross-1):.0f} vs {1000+150*(cross-1)} (1)",f"t = {cross}: {S(cross):.0f} > {1000+150*cross} (1)"],"D",f"month {cross}"),
  part("Calculate","The platform's server can only support 50 000 subscribers. Find after how many months the first podcast would reach this, to 1 decimal place.",2,["2^(t/6) = 125 (1)",f"t = {t50k:.1f} months (1)"],"D",f"{t50k:.1f} months"),
  part("Justify","Justify whether the model S = 400 × 2^(t/6) is suitable for predicting subscribers beyond 3 years.",3,["After 36 months S = 25 600 (1)","The model has no upper limit; population interested in folk music is finite (1)","Growth would slow (logistic); model only suitable for the early stage (1)"],"C","Not suitable long term"),
 ])
