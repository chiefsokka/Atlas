import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp2_x_d3_h import *
sd=lambda x: math.sin(math.radians(x)); cd=lambda x: math.cos(math.radians(x)); td=lambda x: math.tan(math.radians(x))
def run():
    # Q16 solar tilt
    h=1.7*sd(32); hor=1.7*cd(32); ang=math.degrees(math.asin(1.1/1.7)); pw=1.7*1*.21*1000
    Q("Geometry and trigonometry","EASY","A solar panel of length 1.7 m and width 1.0 m is mounted on a flat roof. A support leg lifts its upper edge so that the panel makes an angle of 32° with the roof. The panel converts 21% of the sunlight energy falling on it, and full sun delivers 1000 W per square metre of panel.",[
      P("Calculate","Calculate the height of the upper edge above the roof, to 2 decimal places.",["1.7 × sin 32° (1)",f"{h:.2f} m (1)"],"D",f"{h:.2f} m"),
      P("Calculate","Calculate the horizontal distance the panel covers along the roof, to 2 decimal places.",["1.7 × cos 32° (1)",f"{hor:.2f} m (1)"],"D",f"{hor:.2f} m"),
      P("Show that","Show that your answers to (a) and (b) are consistent with the panel length of 1.7 m.",[f"{h:.2f}² + {hor:.2f}² = {h*h+hor*hor:.2f} (1)",f"√{h*h+hor*hor:.2f} = 1.7 (1)"],"C","Pythagoras gives 1.7 m"),
      P("Calculate","The installer raises the upper edge to 1.1 m. Calculate the new angle of the panel with the roof, to 1 decimal place.",["sin θ = 1.1 ÷ 1.7 (1)",f"θ = {ang:.1f}° (1)"],"D",f"{ang:.1f}°"),
      P("Calculate","Calculate the power produced by one panel in full sun.",["Area 1.7 m² (1)","1.7 × 1000 × 0.21 = 357 W (1)"],"D","357 W"),
      P("Justify","A school needs 6 kW from panels in full sun. Justify whether 16 panels are enough.",["16 × 357 = 5712 W (1)","5712 < 6000 (1)","Not enough; 17 panels needed (1)"],"C","No: 17 needed"),
    ])
    # Q17 sensor stations
    bc=math.dist((6.4*sd(70),6.4*cd(70)),(8.1*sd(150),8.1*cd(150)))
    B=math.degrees(math.asin(8.1*sd(80)/bc)); area=.5*6.4*8.1*sd(80); brg=250-B
    tmin=bc/54*60
    Q("Geometry and trigonometry","MEDIUM","Three air-quality sensor stations A, B and C are placed around a reserve. Station B is 6.4 km from A on a bearing of 070°. Station C is 8.1 km from A on a bearing of 150°. A survey drone flies between stations at 54 km/h and its battery lasts 12 minutes.",[
      P("Calculate","Write down the size of angle BAC.",["150° − 70° = 80°"],"D","80°"),
      P("Calculate","Calculate the distance BC, to 3 significant figures.",["BC² = 6.4² + 8.1² − 2 × 6.4 × 8.1 × cos 80° (1)",f"BC² = {bc**2:.2f} (1)",f"BC = {bc:.3g} km (1)"],"D",f"{bc:.3g} km"),
      P("Calculate","Calculate angle ABC, to 1 decimal place.",["sin B ÷ 8.1 = sin 80° ÷ BC (1)",f"sin B = {8.1*sd(80)/bc:.4f} (1)",f"B = {B:.1f}° (1)"],"D",f"{B:.1f}°"),
      P("Calculate","Calculate the area of triangle ABC, to 3 significant figures.",["½ × 6.4 × 8.1 × sin 80° (1)",f"{area:.3g} km² (1)"],"D",f"{area:.3g} km²"),
      P("Calculate","The bearing of A from B is 250°. Calculate the bearing of C from B, to the nearest degree.",["Bearing of C = 250° − angle ABC (1)",f"250 − {B:.1f} (1)",f"{brg:.0f}° (1)"],"D",f"{brg:.0f}°"),
      P("Calculate","Calculate the time the drone needs to fly from B to C, in minutes to 3 significant figures.",[f"{bc:.2f} ÷ 54 × 60 = {tmin:.3g} min (2)"],"D",f"{tmin:.3g} min"),
      P("Justify","Justify whether the drone can fly from B to C and back to B on one battery.",[f"Round trip {2*tmin:.1f} min (1)","> 12 min (1)","Cannot; must recharge or land at C (1)"],"C","No"),
    ])
    # Q18 syringe
    V=math.pi*.9**2*6; V25=math.pi*.81*2.5; Vn=math.pi*.04**2*3.8; cs=2*math.pi*.9*6; mv=.35/(math.pi*.81); rr=math.sqrt(12/(math.pi*6))
    Q("Geometry and trigonometry","EASY","A medical device company designs a plastic syringe. The barrel is a cylinder of internal diameter 1.8 cm and length 6 cm. The needle is a thin cylinder of radius 0.04 cm and length 3.8 cm. Use 1 cm³ = 1 mL.",[
      P("Calculate","Calculate the volume of the barrel in mL, to 3 significant figures.",["π × 0.9² × 6 (1)",f"{V:.3g} mL (1)"],"D",f"{V:.3g} mL"),
      P("Calculate","The plunger is pushed 2.5 cm into the barrel. Calculate the volume of liquid pushed out.",["π × 0.9² × 2.5 (1)",f"{V25:.3g} mL (1)"],"D",f"{V25:.3g} mL"),
      P("Calculate","Calculate the volume of liquid left inside the needle when it is full, to 3 significant figures.",["π × 0.04² × 3.8 (1)",f"{Vn:.3g} cm³ (1)"],"D",f"{Vn:.3g} cm³"),
      P("Calculate","Calculate the curved surface area of the barrel, to 3 significant figures.",["2π × 0.9 × 6 (1)",f"{cs:.3g} cm² (1)"],"D",f"{cs:.3g} cm²"),
      P("Calculate","A nurse needs to deliver exactly 0.35 mL. Calculate how far the plunger must move, in mm to 2 significant figures.",["0.35 ÷ (π × 0.9²) (1)",f"{mv:.3f} cm (1)",f"{mv*10:.2g} mm (1)"],"D",f"{mv*10:.2g} mm"),
      P("Calculate","A 12 mL syringe keeps the length 6 cm. Calculate the diameter of its barrel, to 2 significant figures.",["12 = π r² × 6 (1)",f"r = {rr:.3f} cm (1)",f"diameter {2*rr:.2g} cm (1)"],"D",f"{2*rr:.2g} cm"),
      P("State","State one assumption made when calculating the liquid volumes.",["Barrel is a perfect cylinder / no air or liquid lost"],"D","Perfect cylinder"),
    ])
    # Q19 nose cone
    l=math.sqrt(900+36); csa=math.pi*6*l; vol=math.pi*36*30/3; k=8
    Q("Geometry and trigonometry","MEDIUM","A student club builds a model rocket whose nose cone is a solid cone of base radius 6 cm and vertical height 30 cm. The club then plans a full-size nose cone that is an exact enlargement of the model with scale factor 8. One litre of paint covers 6.5 m².",[
      P("Calculate","Calculate the slant height of the model cone, to 3 significant figures.",["√(30² + 6²) (1)",f"{l:.3g} cm (1)"],"D",f"{l:.3g} cm"),
      P("Calculate","Calculate the curved surface area of the model cone (πrl), to 3 significant figures.",["π × 6 × 30.59 (1)",f"{csa:.3g} cm² (1)"],"D",f"{csa:.3g} cm²"),
      P("Calculate","Calculate the volume of the model cone, to 3 significant figures.",["⅓ × π × 6² × 30 (1)",f"{vol:.3g} cm³ (1)"],"D",f"{vol:.3g} cm³"),
      P("Calculate","Calculate how many litres of paint the full-size cone needs for one coat of its curved surface. Give your answer to 2 significant figures.",["Area scale factor 8² = 64 (1)",f"Area {csa*64/1e4:.2f} m² (1)",f"{csa*64/1e4/6.5:.2f} litres, so {csa*64/1e4/6.5:.2g} litres (1)"],"D",f"{csa*64/1e4/6.5:.2g} litres"),
      P("Calculate","Calculate the volume of the full-size cone in m³, to 3 significant figures.",["Volume factor 8³ = 512 (1)",f"{vol*512/1e6:.3g} m³ (1)"],"D",f"{vol*512/1e6:.3g} m³"),
      P("Calculate","Calculate the angle between the axis and the slant edge of the cone, to 1 decimal place.",["tan θ = 6 ÷ 30 (1)",f"{math.degrees(math.atan(.2)):.1f}° (1)"],"D",f"{math.degrees(math.atan(.2)):.1f}°"),
      P("Explain","Explain why the full-size cone needs 64 times the paint but 512 times the material by volume.",["Area scales with the square of the scale factor (1)","Volume scales with the cube of the scale factor (1)"],"C","Area × k², volume × k³"),
    ])
    # Q20 mast
    TA=math.hypot(45,24); TB=math.hypot(45,32); angA=math.degrees(math.atan(45/24)); angB=math.degrees(math.atan(45/32))
    cosT=(TA**2+TB**2-40**2)/(2*TA*TB); T=math.degrees(math.acos(cosT)); ar=.5*TA*TB*math.sin(math.radians(T))
    wire=(TA+TB)*1.025
    Q("Geometry and trigonometry","HARD","A vertical radio mast OT of height 45 m stands on level ground with its base at O. A steel wire runs from the top T to point A on the ground, 24 m due north of O, and another wire runs from T to point B on the ground, 32 m due east of O. The wires need 2.5% extra length for the fixings, and wire costs $3.80 per metre.",[
      P("Calculate","Calculate the length of wire TA, to 3 significant figures.",["√(45² + 24²) (1)",f"{TA:.3g} m (1)"],"D",f"{TA:.3g} m"),
      P("Calculate","Calculate the angle wire TA makes with the ground, to 1 decimal place.",["tan θ = 45 ÷ 24 (1)",f"{angA:.1f}° (1)"],"D",f"{angA:.1f}°"),
      P("Calculate","Calculate the distance AB between the two ground points.",["√(24² + 32²) = 40 m"],"D","40 m"),
      P("Calculate","Calculate the length of wire TB, to 3 significant figures.",["√(45² + 32²) (1)",f"{TB:.3g} m (1)"],"D",f"{TB:.3g} m"),
      P("Calculate","Calculate the angle wire TB makes with the ground, to 1 decimal place.",["tan θ = 45 ÷ 32 (1)",f"{angB:.1f}° (1)"],"D",f"{angB:.1f}°"),
      P("Calculate","Calculate angle ATB, to 1 decimal place.",["cos T = (TA² + TB² − AB²) ÷ (2 × TA × TB) (1)",f"cos T = {cosT:.4f} (1)",f"{T:.1f}° (1)"],"D",f"{T:.1f}°"),
      P("Calculate","Calculate the area of triangle TAB, to 3 significant figures.",["½ × TA × TB × sin T (1)",f"{ar:.3g} m² (1)"],"D",f"{ar:.3g} m²"),
      P("Calculate","Calculate the cost of the two wires including the extra length, to the nearest dollar.",[f"({TA:.2f} + {TB:.2f}) × 1.025 = {wire:.1f} m (2)",f"× 3.80 = ${wire*3.8:.0f} (1)"],"D",f"${wire*3.8:.0f}"),
    ])
    # Q21 turbine model
    Q("Geometry and trigonometry","EASY","Engineers 3D print a model of a wind turbine blade at a scale of 1 : 25. The real blade is 54 m long and 3 m wide at its widest point. The model has a surface area of 0.35 m² and a volume of 1800 cm³. The real blade material has a density of 1.6 tonnes per m³.",[
      P("Calculate","Calculate the length of the model blade in metres.",["54 ÷ 25 = 2.16 m"],"D","2.16 m"),
      P("Calculate","Calculate the width of the model blade at its widest point in centimetres.",["300 ÷ 25 = 12 cm"],"D","12 cm"),
      P("Calculate","Calculate the surface area of the real blade, in m².",["Area factor 25² = 625 (1)","0.35 × 625 = 218.75 m² (1)"],"D","218.75 m²"),
      P("Calculate","Calculate the volume of the real blade in m³, to 3 significant figures.",["Volume factor 25³ = 15 625 (1)","1800 × 15 625 = 28 125 000 cm³ (1)","28.1 m³ (1)"],"D","28.1 m³"),
      P("Calculate","Calculate the mass of the real blade in tonnes.",["28.125 × 1.6 (1)","45 tonnes (1)"],"D","45 tonnes"),
      P("Calculate","The printer bed allows pieces up to 0.5 m long. Calculate how many pieces a 1 : 10 model of the blade must be split into.",["54 ÷ 10 = 5.4 m (1)","5.4 ÷ 0.5 = 10.8, so 11 pieces (1)"],"D","11 pieces"),
      P("Justify","A 1 : 10 model rather than 1 : 25 would use how many times as much plastic? Justify why cost rises faster than size.",["(25 ÷ 10)³ = 15.625 (1)","Volume scales with the cube of the length scale (1)","So material cost rises faster than length (1)"],"C","15.6 times"),
    ])
    # Q22 LiDAR
    As=120/360*math.pi*1600; arc=120/360*2*math.pi*40; per=arc+80; A2=200/360*math.pi*625; ch=2*40*sd(60); ang=2*math.degrees(math.atan(.9/40))
    Q("Geometry and trigonometry","MEDIUM","A self-driving car carries a LiDAR sensor that scans a circular sector in front of it. The sensor has a range of 40 m and a field of view of 120°. It rotates its scan 10 times every second. A second sensor type has a range of 25 m and a field of view of 200°.",[
      P("Calculate","Calculate the area of the sector scanned by the first sensor, to 3 significant figures.",["(120 ÷ 360) × π × 40² (1)",f"{As:.0f} m² = {s3(As)} m² (1)"],"D",f"{s3(As)} m²"),
      P("Calculate","Calculate the length of the outer arc of that sector, to 3 significant figures.",["(120 ÷ 360) × 2π × 40 (1)",f"{arc:.3g} m (1)"],"D",f"{arc:.3g} m"),
      P("Calculate","Calculate the perimeter of the sector.",["arc + 2 × 40 (1)",f"{per:.1f} m (1)"],"D",f"{per:.1f} m"),
      P("Compare","Calculate the area scanned by the second sensor and state which sensor scans the larger area.",[f"(200 ÷ 360) × π × 25² = {A2:.0f} m² (1)","First sensor scans the larger area (1)"],"C",f"{A2:.0f} m²; first sensor larger"),
      P("Calculate","Calculate the straight-line distance between the two ends of the outer arc of the first sensor, to 3 significant figures.",["2 × 40 × sin 60° (1)",f"{ch:.3g} m (1)"],"D",f"{ch:.3g} m"),
      P("Calculate","A car 1.8 m wide is 40 m directly ahead. Calculate the angle the car subtends at the sensor, to 2 decimal places.",["tan(θ/2) = 0.9 ÷ 40 (1)","θ = 2 × tan⁻¹(0.0225) (1)",f"{ang:.2f}° (1)"],"D",f"{ang:.2f}°"),
      P("Calculate","Calculate for how many seconds in each rotation a fixed object is inside the 120° field, if one full rotation takes 0.1 s.",["120 ÷ 360 = 1/3 (1)","0.0333 s (1)"],"D","0.0333 s"),
      P("Suggest","Suggest one reason the real range of the sensor may be shorter than 40 m.",["Rain, fog, dark or reflective surfaces, dust, sensor fault (any, explained)(2)"],"D","Rain or fog scatters the laser"),
    ])
    # Q23 drone triangulation
    hh=120/(1/td(28)-1/td(41)); x=hh/td(41); dB=math.hypot(hh,x)
    hh2=120/(1/td(28)-1/td(41.5)); 
    Q("Geometry and trigonometry","HARD","A drone hovers at a height h metres above level ground. Two observers, A and B, stand 120 m apart on the same straight line directly below the drone's path, with B closer to the drone. A measures an angle of elevation of 28° to the drone and B measures 41°. A drone-landing team wants to know the drone's height.",[
      P("Show that","Let x be the horizontal distance from B to the point below the drone. Show that x = h ÷ tan 41°.",["tan 41° = h ÷ x, so x = h ÷ tan 41° (1)"],"D","Shown"),
      P("Show that","Show that h × (1/tan 28° − 1/tan 41°) = 120.",["From A: tan 28° = h ÷ (x + 120) (1)","x + 120 = h ÷ tan 28° (1)","Substitute x: h/tan 28° − h/tan 41° = 120 (1)"],"D","Shown"),
      P("Calculate","Calculate h, to 3 significant figures.",["1/tan 28° = 1.8807; 1/tan 41° = 1.1504 (1)",f"h = 120 ÷ 0.7303 = {hh:.3g} m (1)"],"D",f"{hh:.3g} m"),
      P("Calculate","Calculate the horizontal distance from B to the point below the drone, to 3 significant figures.",[f"{hh:.1f} ÷ tan 41° = {x:.3g} m (2)"],"D",f"{x:.3g} m"),
      P("Calculate","Calculate the direct distance from B to the drone, to 3 significant figures.",["h ÷ sin 41° or Pythagoras (1)",f"{dB:.3g} m (1)"],"D",f"{dB:.3g} m"),
      P("Calculate","The drone descends vertically at 3.5 m/s. Calculate how long it takes to land, to the nearest second.",[f"{hh:.1f} ÷ 3.5 = {hh/3.5:.1f} (1)",f"{hh/3.5:.0f} s (1)"],"D",f"{hh/3.5:.0f} s"),
      P("Calculate","B's reading is uncertain by ±0.5°. Recalculate h using 41.5° for B (keep 28° for A) and find the change in h, to 3 significant figures.",["Use 1/tan 41.5° (1)",f"h = {hh2:.3g} m (1)",f"Change {abs(hh2-hh):.2g} m (1)"],"D",f"h = {hh2:.3g} m"),
      P("Comment","Comment on whether the team should trust the height as an exact value.",["Small angle error changes h by several metres (1)","So the value is an estimate; repeat measurements/average (1)"],"C","An estimate only"),
    ])
    # Q24 battery stats
    d=sorted([11.2,12.5,12.9,13.1,13.4,13.8,14.0,14.6,15.1,22.3])
    import statistics as st
    mean=sum(d)/10; med=(13.4+13.8)/2; q1=12.9; q3=14.6; iqr=q3-q1
    mean2=sum(d[:-1])/9
    Q("Statistics and probability","EASY","A smartphone company tests the battery life, in hours of video playback, of ten phones: 11.2, 12.5, 12.9, 13.1, 13.4, 13.8, 14.0, 14.6, 15.1, 22.3. The advertising team want to promise a typical battery life in its brochure.",[
      P("Calculate","Calculate the mean battery life.",["Total 142.9 (1)",f"{mean:.2f} hours (1)"],"D",f"{mean:.2f} h"),
      P("Write down","Write down the median.",["(13.4 + 13.8) ÷ 2 = 13.6 hours"],"D","13.6 h"),
      P("Write down","Write down the range.",["22.3 − 11.2 = 11.1 hours"],"D","11.1 h"),
      P("Calculate","Find the lower quartile, upper quartile and interquartile range.",["Q1 = 12.9 (1)","Q3 = 14.6 (1)","IQR = 1.7 (1)"],"D","12.9; 14.6; 1.7"),
      P("Determine","A value is an outlier if it is more than 1.5 × IQR above Q3. Determine whether 22.3 is an outlier.",["14.6 + 1.5 × 1.7 = 17.15 (1)","22.3 > 17.15, so an outlier (1)"],"D","Yes, outlier"),
      P("Calculate","Calculate the mean with 22.3 removed, to 2 decimal places.",["120.6 ÷ 9 (1)",f"{mean2:.2f} hours (1)"],"D",f"{mean2:.2f} h"),
      P("Justify","Justify which average, the mean or the median, the company should use in its brochure.",["Chooses median (1)","Mean (14.29) is pulled up by the outlier 22.3 (1)","Median 13.6 is closer to most phones' results (1)"],"C","Median"),
    ])
    # Q25 chatbot CF
    cum=[8,30,58,73,80]
    med=200+(40-30)/28*100; q1=100+(20-8)/22*100; q3=300+(60-58)/15*100
    Q("Statistics and probability","MEDIUM","A company records the response time of its AI chatbot for 80 queries. Response times are grouped, in milliseconds (ms). Interpolate linearly within classes when estimating.\nTime t (ms) | 0 < t ≤ 100 | 100 < t ≤ 200 | 200 < t ≤ 300 | 300 < t ≤ 400 | 400 < t ≤ 600\nFrequency | 8 | 22 | 28 | 15 | 7",[
      P("Complete","Write the cumulative frequencies for the five classes.",["8, 30, 58, 73, 80 (2)"],"D","8, 30, 58, 73, 80"),
      P("Estimate","Estimate the median response time, to 1 decimal place.",["40th value lies in 200–300 (1)","200 + (10 ÷ 28) × 100 (1)",f"{med:.1f} ms (1)"],"D",f"{med:.1f} ms"),
      P("Estimate","Estimate the interquartile range, to 1 decimal place.",["Q1 at 20th value: 100 + (12 ÷ 22) × 100 = 154.5 (1)","Q3 at 60th value: 300 + (2 ÷ 15) × 100 = 313.3 (1)",f"IQR = {q3-q1:.1f} ms (2)"],"D",f"{q3-q1:.1f} ms"),
      P("Calculate","Calculate the percentage of queries answered in 400 ms or less.",["73 ÷ 80 (1)","91.25% (1)"],"D","91.25%"),
      P("Justify","The company promises that at least 95% of responses take 400 ms or less. Justify whether the promise is met.",["91.25% < 95% (1)","Promise not met (1)"],"C","Not met"),
      P("Explain","Explain why your answers in (b) and (c) are only estimates.",["Data is grouped so exact values are unknown (1)"],"C","Grouped data"),
      P("Compare","A rival chatbot has a median of 210 ms and an IQR of 90 ms. Compare the two chatbots and state which is more consistent.",["Medians similar: rival is slightly faster (1)","Rival IQR smaller (90 < 158.8) (1)","Rival more consistent (1)"],"C","Rival more consistent"),
    ])
    # Q26 diag test
    pI=.02; pp=.95; fp=.04
    ill=pI*pp; tot=ill+.98*fp; post=ill/tot
    two=pI*pp*pp/(pI*pp*pp+.98*fp*fp)
    Q("Statistics and probability","HARD","A hospital screens people for a disease using a rapid diagnostic device. In the population, 2% of people have the disease. The device gives a positive result for 95% of people who have the disease and for 4% of people who do not have the disease.",[
      P("Calculate","Calculate the probability that a randomly chosen person has the disease and tests positive.",["0.02 × 0.95 = 0.019 (2)"],"D","0.019"),
      P("Calculate","Show that the probability of a positive result is 0.0582.",["0.98 × 0.04 = 0.0392 (1)","0.019 + 0.0392 (1)","0.0582 (1)"],"D","0.0582"),
      P("Calculate","Given a positive result, calculate the probability that the person has the disease. Give your answer to 3 significant figures.",["0.019 ÷ 0.0582 (2)",f"{post:.3g} (1)"],"D",f"{post:.3g}"),
      P("Calculate","5000 people are screened. Calculate the expected numbers of true positives and false positives, to the nearest whole number.",["True positives 5000 × 0.019 = 95 (1)","False positives 4900 × 0.04 = 196 (1)","(Total positives 291) (1)"],"D","95 and 196"),
      P("Comment","Comment on what your answer to (c) shows about relying on a single positive result.",["Only about one third of positives are truly ill (1)","Many false positives because the disease is rare (1)","A second confirmatory test is needed (1)"],"C","Most positives are false"),
      P("Calculate","A second, independent test is given to those who tested positive. Calculate the probability that a person who tests positive twice has the disease, to 3 significant figures.",["True: 0.02 × 0.95² = 0.01805 (1)","False: 0.98 × 0.04² = 0.001568 (1)","0.01805 ÷ (0.01805 + 0.001568) (1)",f"{two:.3g} (1)"],"D",f"{two:.3g}"),
    ])
    # Q27 turbine regression
    import numpy as np
    xs=[4,5,6,7,8,9,10,11]; ys=[38,61,92,118,149,171,205,226]
    m,c=np.polyfit(xs,ys,1); m2=round(float(m),1); c2=round(float(c),1)
    pred=m2*7.5+c2; res=171-(m2*9+c2); cut=-c2/m2
    Q("Statistics and probability","EASY",f"A wind farm records the wind speed x (m/s) and the power output y (kW) of one turbine at eight times of the day.\nWind speed x | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11\nPower y | 38 | 61 | 92 | 118 | 149 | 171 | 205 | 226\nThe line of best fit for the data is y = {m2}x {c2:+}.",[
      P("Describe","Describe the correlation between wind speed and power output.",["Strong positive (linear) correlation"],"D","Strong positive"),
      P("Calculate","Calculate the mean wind speed and the mean power.",["Mean x = 7.5 (1)","Mean y = 132.5 (1)"],"D","7.5 and 132.5"),
      P("Calculate","Use the line of best fit to predict the power at a wind speed of 7.5 m/s, and compare it with the mean power.",[f"{m2} × 7.5 {c2:+} = {pred:.1f} kW (1)","Close to mean 132.5, as the line passes through (mean x, mean y) (1)"],"D",f"{pred:.1f} kW"),
      P("Interpret","Interpret the gradient of the line in this context.",[f"Each extra 1 m/s of wind speed adds about {m2} kW of power (2)"],"D",f"{m2} kW per m/s"),
      P("Calculate","Calculate the residual (actual minus predicted) at 9 m/s, to 1 decimal place.",[f"Predicted {m2*9+c2:.1f} kW (1)",f"Residual {res:.1f} kW (1)"],"D",f"{res:.1f} kW"),
      P("Calculate","Find the wind speed at which the line predicts zero output, to 1 decimal place, and say what it might represent.",[f"x = {cut:.1f} m/s (1)","Approximate cut-in speed below which the turbine does not turn (1)"],"D",f"{cut:.1f} m/s"),
      P("Comment","Comment on using the line to predict the power at 25 m/s.",["Outside the data range (extrapolation) (1)","Turbines shut down at very high speeds and power is capped (1)","Prediction unreliable (1)"],"C","Unreliable extrapolation"),
    ])
    # Q28 Venn
    Q("Statistics and probability","MEDIUM","A company surveys 120 users of its smart-home app. Of these, 70 use the voice-control feature (V), 55 use the sensor-automation feature (S), 28 use both features and 23 use neither feature.",[
      P("Complete","Find the number of users who use only voice control and the number who use only sensor automation.",["70 − 28 = 42 (1)","55 − 28 = 27 (1)"],"D","42 and 27"),
      P("Calculate","Find the probability that a user chosen at random uses both features.",["28 ÷ 120 = 7/30 = 0.233"],"D","0.233"),
      P("Calculate","Find the probability that a user uses neither feature.",["23 ÷ 120 = 0.192"],"D","0.192"),
      P("Calculate","Find P(S given V).",["28 ÷ 70 (1)","0.4 (1)"],"D","0.4"),
      P("Determine","Determine whether using voice control and using sensor automation are independent.",["P(V) × P(S) = 70/120 × 55/120 = 0.267 (1)","P(V and S) = 0.233 (1)","Not equal, so not independent (1)"],"D","Not independent"),
      P("Calculate","Two users are chosen at random without replacement. Find the probability that both use only voice control. Give your answer to 3 significant figures.",["42/120 × 41/119 (2)","0.121 (1)"],"D","0.121"),
      P("Comment","A marketer says: most voice-control users also use sensor automation. Comment on this claim.",["40% of voice users also use S (1)","40% < 50% (1)","Claim not supported (1)"],"C","Not supported"),
    ])
    # Q29 QC
    q=.97
    p0=q**12; p1=12*.03*q**11; pa=p0+p1; r2=.985**12; pa2=r2+12*.015*.985**11
    sav=(1-pa)*350-(1-pa2)*350
    Q("Statistics and probability","HARD","A firm makes motion sensors in batches of 12. Each sensor is independently defective with probability 0.03. A batch is accepted if it has at most one defective sensor. A rejected batch costs the firm $350 to rework. The firm is considering a process upgrade that would cut the defect probability to 0.015 and add $9 to the cost of each batch.",[
      P("Write down","Write down the probability that a sensor is not defective.",["0.97"],"D","0.97"),
      P("Calculate","Calculate the probability that a batch has no defective sensors, to 3 significant figures.",["0.97¹² (1)",f"{p0:.3g} (1)"],"D",f"{p0:.3g}"),
      P("Calculate","Calculate the probability that a batch has at least one defective sensor.",["1 − 0.694 (1)",f"{1-p0:.3g} (1)"],"D",f"{1-p0:.3g}"),
      P("Calculate","Calculate the expected number of defective sensors in 2400 sensors.",["2400 × 0.03 = 72"],"D","72"),
      P("Calculate","Calculate the probability that a batch has exactly one defective sensor, to 3 significant figures.",["12 ways (1)","12 × 0.03 × 0.97¹¹ (1)",f"{p1:.3g} (1)"],"D",f"{p1:.3g}"),
      P("Calculate","Calculate the probability that a batch is accepted, to 3 significant figures.",["P(0) + P(1) (1)",f"{pa:.3g} (1)"],"D",f"{pa:.3g}"),
      P("Calculate","After the upgrade, calculate the probability that a batch is accepted, to 3 significant figures.",["0.985¹² + 12 × 0.015 × 0.985¹¹ (1)",f"{pa2:.3g} (1)"],"D",f"{pa2:.3g}"),
      P("Justify","Justify whether the upgrade saves money per batch, using expected rework cost.",[f"Before: {1-pa:.4f} × 350 = ${(1-pa)*350:.2f} (1)",f"After: {1-pa2:.4f} × 350 = ${(1-pa2)*350:.2f} (1)",f"Saving ${sav:.2f} (accept 12.3-12.4) is more than $9 (1)"],"C","Yes, saves about $12.4 > $9"),
    ])
    # Q30 vaccination
    Q("Statistics and probability","EASY","A health department publishes the vaccination coverage in a town of 60 000 people after the first three months of a rollout.\nAge group | 12–17 | 18–39 | 40–59 | 60 and over\nPopulation | 8400 | 21 500 | 18 200 | 11 900\nVaccinated | 5880 | 16 340 | 15 470 | 10 948\nThe department's target is that 85% of the whole population is vaccinated.",[
      P("Calculate","Calculate the percentage of the 12–17 group who are vaccinated.",["5880 ÷ 8400 = 70%"],"D","70%"),
      P("Calculate","Calculate the total number vaccinated.",["5880 + 16 340 + 15 470 + 10 948 = 48 638"],"D","48 638"),
      P("Calculate","Calculate the overall percentage of the town vaccinated, to 3 significant figures.",["48 638 ÷ 60 000 (1)","81.1% (1)"],"D","81.1%"),
      P("Calculate","A vaccinated person is chosen at random. Find the probability they are aged 18–39, to 3 significant figures.",["16 340 ÷ 48 638 (1)","0.336 (1)"],"D","0.336"),
      P("Calculate","Calculate the sector angle for the 40–59 group in a pie chart of the vaccinated people, to the nearest degree.",["15 470 ÷ 48 638 × 360 (1)","114° (1)"],"D","114°"),
      P("Calculate","Calculate how many more people must be vaccinated to reach the target.",["0.85 × 60 000 = 51 000 (1)","51 000 − 48 638 = 2362 (1)"],"D","2362"),
      P("Suggest","Identify the age group with the lowest coverage and suggest one way the department could raise it.",["12–17 (70%) (1)","School-based clinics / campaigns, parental information (1)"],"C","12–17; school clinics"),
    ])
