from d4_common import *
import itertools

# M14 container packing
L,Wd,H=12.0,2.35,2.39; box=(0.6,0.4,0.3)
vol=L*Wd*H; bv=0.6*0.4*0.3
best=0;bo=None
for p in set(itertools.permutations(box)):
    n=int(L/p[0]+1e-9)*int(Wd/p[1]+1e-9)*int(H/p[2]+1e-9)
    if n>best: best=n;bo=p
eff=best*bv/vol*100; per=3200/best
Q("Geometry and trigonometry","MEDIUM",GS,
"A social enterprise in Surabaya exports refurbished mobile phones in cardboard boxes. Each box is a cuboid measuring 0.6 m by 0.4 m by 0.3 m. The boxes are packed into a shipping container whose inside is a cuboid 12.0 m long, 2.35 m wide and 2.39 m high. Hiring the container costs 3 200 US dollars.",
[P("Calculate","Calculate the volume of one box and the inside volume of the container, correct to 3 significant figures.",3,["0.6 × 0.4 × 0.3 = 0.072 m³ (1)","12 × 2.35 × 2.39 (1)",f"{vol:.3g} m³ (1)"],"D",f"0.072 m³; {vol:.3g} m³"),
 P("Calculate","Calculate the greatest number of boxes that could fit if there were no wasted space.",2,[f"{vol:.2f} ÷ 0.072 (1)",f"{int(vol/bv)} boxes (1)"],"D",f"{int(vol/bv)}"),
 P("Calculate","The boxes are placed with the 0.6 m side along the 12 m length, the 0.4 m side across the 2.35 m width and the 0.3 m side along the 2.39 m height. Calculate how many boxes fit, and explain why the answer is less than your answer to part (b).",4,["12 ÷ 0.6 = 20 (1)","2.35 ÷ 0.4 = 5.875, so 5 (1)","2.39 ÷ 0.3 = 7.97, so 7; 20 × 5 × 7 = 700 (1)","Only whole boxes fit, so there is wasted space (1)"],"D","700"),
 P("Calculate","Calculate the percentage of the container volume filled by 700 boxes, correct to 1 decimal place.",2,[f"700 × 0.072 = 50.4 m³ (1)",f"{50.4/vol*100:.1f}% (1)"],"D",f"{50.4/vol*100:.1f}%"),
 P("Calculate","Calculate the shipping cost per box when 700 boxes are packed, correct to the nearest cent.",2,["3 200 ÷ 700 (1)",f"{3200/700:.2f} USD (1)"],"D",f"{3200/700:.2f} USD"),
 P("Justify","Another student suggests packing with the 0.4 m side along the length. Justify whether this gives more boxes than 700, by calculating at least one other arrangement.",3,["12 ÷ 0.4 = 30, 2.35 ÷ 0.6 = 3, 2.39 ÷ 0.3 = 7: 630 boxes (1)","Another arrangement, e.g. 12 ÷ 0.3 = 40, 2.35 ÷ 0.4 = 5, 2.39 ÷ 0.6 = 3: 600 (1)","Neither exceeds 700; the 700-box arrangement is the best checked (1)"],"C","No: 630 < 700")])

# M15 inverse proportion
Tt=lambda p:24/p
Q("Functions and graphs","MEDIUM",FD,
"After a flood in Mozambique, a relief team uses identical pumps to fill a storage tank with clean water for a camp. Three pumps working together fill the tank in 8 hours. The time T hours to fill the tank is inversely proportional to the number of pumps p. Each pump uses 1.80 US dollars of fuel for every hour it runs.",
[P("Calculate","Show that T = 24 ÷ p.",2,["T = k ÷ p, with T = 8 when p = 3 (1)","k = 24 (1)"],"D","T = 24/p"),
 P("Calculate","Calculate the time taken by 5 pumps, as hours and minutes.",2,["24 ÷ 5 = 4.8 h (1)","4 hours 48 minutes (1)"],"D","4 h 48 min"),
 P("Calculate","Find the least number of pumps needed to fill the tank in no more than 2.5 hours.",2,["24 ÷ p ≤ 2.5, p ≥ 9.6 (1)","10 pumps (1)"],"D","10"),
 P("Show that","Show that the total fuel cost to fill the tank is 43.20 USD whatever the number of pumps used.",3,["Cost = 1.80 × p × T (1)","1.80 × p × 24 ÷ p (1)","= 43.20 USD, independent of p (1)"],"D","43.20 USD"),
 P("Describe","Describe the shape of the graph of T against p, and what happens to T as p becomes very large.",2,["Decreasing curve (reciprocal / hyperbola) (1)","T approaches 0 but never reaches it (1)"],"D","Reciprocal curve"),
 P("Justify","The camp needs the tank filled within 3 hours, and only 8 pumps are available. Justify whether this is possible and which number of pumps to use.",3,["8 pumps take 3 hours exactly (1)","Meets the requirement (1)","Fuel cost is the same for any number of pumps, so using all 8 pumps is best (1)"],"C","8 pumps"),
 P("Evaluate","Evaluate one limitation of the model T = 24 ÷ p.",2,["Assumes pumps do not interfere / the water supply or pipe can deliver enough for many pumps (1)","In practice there is a limit to the flow, so very high p will not shorten T proportionally (1)"],"C","Limitation")])
