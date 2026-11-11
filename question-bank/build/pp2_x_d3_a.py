import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp2_x_d3_h import *

def run():
    # Q1 battery
    c0=480; y1=c0*.96; y3=c0*.96**3; lost=(1-.96**3)*100
    v4=c0*.96**4; v5=c0*.96**5; lin3=c0-3*19.2
    Q("Number","EASY",f"An e-scooter battery has a capacity of 480 Wh when new. Its maker says the battery loses 4% of its current capacity at the end of every year of use. The scooter needs a capacity of at least 400 Wh for the daily commute of a courier.",[
      P("Calculate","Calculate the battery capacity after one year.",[f"480 × 0.96 = {y1:.1f} Wh"],"D",f"{y1:.1f} Wh"),
      P("Calculate","Calculate the capacity after 3 years. Give your answer to 1 decimal place.",["480 × 0.96³ (1)",f"{y3:.1f} Wh (1)"],"D",f"{y3:.1f} Wh"),
      P("Calculate","Calculate the total percentage of its original capacity that the battery has lost after 3 years. Give your answer to 3 significant figures.",[f"Remaining fraction {0.96**3:.6f} (1)",f"Loss = {lost:.3g}% (1)"],"D",f"{lost:.3g}%"),
      P("Determine","Determine the first whole year in which the capacity falls below 400 Wh. Show the capacities you checked.",[f"After 4 years {v4:.1f} Wh (still above 400) (1)",f"After 5 years {v5:.1f} Wh (below 400) (1)","So year 5 (1)"],"D","Year 5"),
      P("Calculate","A second model says the battery loses 4% of its ORIGINAL capacity each year (19.2 Wh per year). Calculate the capacity after 3 years under this model and state which model gives the larger value.",[f"480 − 3 × 19.2 = {lin3:.1f} Wh (2)","The 4% of current capacity (compound) model is larger (1)"],"C",f"{lin3:.1f} Wh; compound model larger ({y3:.1f} Wh)"),
      P("Comment","The maker claims that after 25 years the battery will have lost all its capacity. Comment on this claim using the compound model.",["Under the model 480 × 0.96^25 is about 173 Wh, never zero (1)","Claim not supported by the model (1)"],"C","Not supported: about 173 Wh remains"),
      P("Suggest","Suggest one real factor, not included in the model, that affects how fast the battery loses capacity.",["Temperature, number of charge cycles, fast charging, depth of discharge (any one, 2 if explained)(2)"],"D","e.g. number of charge cycles"),
    ])
    # Q2 3D printer filament
    r=0.0875; L=33000; V=math.pi*r*r*L; M=V*1.24; prints=int(M//(42*1.08)); waste=0.08*42/1000
    cost=24.5/(M/(42*1.08))
    Q("Number","MEDIUM","A maker space buys a spool of 3D printer filament. The filament is a cylinder of diameter 1.75 mm and total length 330 m. The plastic has density 1.24 g/cm³. A printed phone stand uses 42 g of plastic, and a further 8% of that mass is wasted as support material and test lines.",[
      P("Write down","Write down the radius of the filament in centimetres.",["0.0875 cm"],"D","0.0875 cm"),
      P("Calculate","Calculate the volume of the whole spool of filament in cm³, to 3 significant figures.",["Length 33 000 cm (1)","V = π × 0.0875² × 33 000 (1)",f"{s3(V)} cm³ (1)"],"D",f"{s3(V)} cm³"),
      P("Calculate","Calculate the mass of the spool in grams, to 3 significant figures.",[f"{V:.1f} × 1.24 (1)",f"{s3(M)} g (1)"],"D",f"{s3(M)} g"),
      P("Calculate","Calculate the number of complete phone stands that can be printed from one spool, including the waste.",["Mass per stand with waste 42 × 1.08 = 45.36 g (1)",f"{M:.1f} ÷ 45.36 = {M/45.36:.2f} (1)",f"{prints} stands (1)"],"D",f"{prints} stands"),
      P("Write down","Write the mass of waste per stand in kilograms in standard form.",[f"0.08 × 42 = 3.36 g = 3.36 × 10⁻³ kg (2)"],"D","3.36 × 10⁻³ kg"),
      P("Justify","The spool costs $24.50. A shop sells the same stand for $1.90. Justify whether printing is cheaper per stand.",[f"Cost per stand 24.50 ÷ {M/45.36:.2f} = ${cost:.2f} (1)","Compare with $1.90: printing is cheaper (1)","Statement that only material cost is counted / ECF (1)"],"C",f"Printing, ${cost:.2f} < $1.90 per stand"),
      P("State","State one assumption made in your calculations.",["Filament is perfectly cylindrical / no gaps; density uniform; accept any sensible assumption"],"D","e.g. uniform diameter"),
    ])
    # Q3 network speeds
    mbs=940/8; t1=2400/mbs; t2=2400/(mbs*.85); ratio=940/150; tfilm=18000/(mbs*.85)
    films=1500//18
    Q("Number","EASY","A household in a new fibre-optic district is offered a plan with a rated download speed of 940 megabits per second (Mbps). Because of network overheads, the actual speed is 85% of the rated speed. Use 1 byte = 8 bits, so 8 Mbps = 1 megabyte per second (MB/s), and 1 GB = 1000 MB.",[
      P("Calculate","Calculate the rated speed in MB/s.",[f"940 ÷ 8 = {mbs} MB/s"],"D",f"{mbs} MB/s"),
      P("Calculate","Calculate the time, to 1 decimal place, to download a 2.4 GB update at the rated speed.",["2400 ÷ 117.5 (1)",f"{t1:.1f} s (1)"],"D",f"{t1:.1f} s"),
      P("Calculate","Find the time to download the same update at the actual speed. Give your answer to 1 decimal place.",[f"Actual speed 117.5 × 0.85 = {mbs*.85:.3f} MB/s (1)",f"{t2:.1f} s (1)"],"D",f"{t2:.1f} s"),
      P("Calculate","A 150 Mbps mobile plan is rated for the same overheads. Calculate how many times faster the fibre plan is. Give your answer to 3 significant figures.",["940 ÷ 150 (1)",f"{ratio:.3g} times (1)"],"D",f"{ratio:.3g}"),
      P("Calculate","A 4K film is 18 GB. Calculate the download time on the fibre plan at actual speed, in minutes, to 3 significant figures.",["18 000 MB ÷ 99.875 MB/s (1)",f"{tfilm:.1f} s (1)",f"{tfilm/60:.3g} minutes (1)"],"D",f"{tfilm/60:.3g} min"),
      P("Calculate","The plan has a monthly cap of 1.5 TB (1 TB = 1000 GB). Calculate the greatest whole number of 18 GB films that can be downloaded in a month.",[f"1500 ÷ 18 = {1500/18:.2f} (1)",f"{films} films (1)"],"D",f"{films}"),
      P("Comment","A family downloads 4 of these films every day for 30 days. Comment on whether they stay within the cap.",["4 × 30 × 18 = 2160 GB (1)","2160 > 1500, exceeds cap by 660 GB (1)","Conclusion stated (1)"],"C","No: 2160 GB exceeds 1500 GB"),
      P("Suggest","Suggest one reason the measured speed may be lower in the evening.",["Many users share the network / congestion (any sensible)"],"D","Network congestion"),
    ])
    # Q4 rocket
    ve=3200; m0=5.4e5; mf=1.2e5
    R=m0/mf; dv=ve*math.log(R); Rn=math.exp(9400/ve); m0n=Rn*mf; ff=1-1/Rn
    dv2=ve*math.log((2*4.2e5+1.2e5)/1.2e5)
    Q("Number","HARD","The rocket equation links the change in speed Δv (m/s) of a rocket to the speed ve of its exhaust and its mass ratio R = m0 ÷ mf, where m0 is the mass at lift-off and mf the mass after the fuel is burned: Δv = ve × ln R (ln is the natural logarithm key on a calculator). A test rocket has ve = 3200 m/s, m0 = 5.4 × 10⁵ kg and mf = 1.2 × 10⁵ kg.",[
      P("Calculate","Calculate the mass ratio R.",["5.4×10⁵ ÷ 1.2×10⁵ = 4.5"],"D","4.5"),
      P("Calculate","Calculate Δv, to the nearest m/s.",["3200 × ln 4.5 (1)",f"{dv:.0f} m/s (1)"],"D",f"{dv:.0f} m/s"),
      P("Write down","Write the mass of fuel burned in standard form.",["5.4×10⁵ − 1.2×10⁵ = 4.2 × 10⁵ kg"],"D","4.2 × 10⁵ kg"),
      P("Calculate","To reach orbit, a rocket with this exhaust speed needs Δv = 9400 m/s. Calculate the mass ratio needed, to 3 significant figures.",["ln R = 9400 ÷ 3200 = 2.9375 (1)","R = e^2.9375 (1)",f"R = {Rn:.3g} (1)"],"D",f"R = {Rn:.3g}"),
      P("Calculate","A rocket has mf = 1.2 × 10⁵ kg and the mass ratio you found in (d). Calculate its lift-off mass in kg, to 3 significant figures in standard form.",[f"{Rn:.3f} × 1.2×10⁵ (1)",f"{m0n:.3g} kg i.e. {m0n/1e6:.3g} × 10⁶ kg (1)"],"D",f"{m0n/1e6:.3g} × 10⁶ kg"),
      P("Calculate","Calculate the percentage of the lift-off mass that is fuel in part (e), to 3 significant figures.",["1 − 1/R (1)",f"{ff*100:.3g}% (1)"],"D",f"{ff*100:.3g}%"),
      P("Evaluate","An engineer claims that doubling the fuel mass of the test rocket doubles its Δv. Evaluate this claim using calculations.",[f"New m0 = 5.4×10⁵ + 4.2×10⁵ = 9.6×10⁵ kg, R = 8 (1)",f"New Δv = 3200 × ln 8 = {ve*math.log(8):.0f} m/s (1)",f"Double the original would be {2*dv:.0f} m/s (1)","Claim false: Δv rises by less than double (logarithmic relationship) (1)"],"C","False: about 6650 m/s, not 9630 m/s"),
    ])
    # Q5 vaccine
    Q("Number","MEDIUM","A rural clinic receives 2400 vials of a vaccine. Each vial contains 5 doses. In transport, 6.5% of the vials spoil because the cold chain fails and cannot be used. Each person needs 2 doses, and 15 300 people in the area are eligible.",[
      P("Calculate","Calculate the number of doses in the delivery before any spoilage.",["2400 × 5 = 12 000"],"D","12 000 doses"),
      P("Calculate","Calculate the number of vials that spoil.",["0.065 × 2400 = 156"],"D","156 vials"),
      P("Calculate","Calculate the number of usable doses.",["2400 − 156 = 2244 vials (1)","2244 × 5 = 11 220 (1)"],"D","11 220 doses"),
      P("Calculate","Calculate the percentage of the eligible population that can be fully vaccinated with the usable doses. Give your answer to 3 significant figures.",["11 220 ÷ 2 = 5610 people (1)","5610 ÷ 15 300 (1)","36.7% (1)"],"D","36.7%"),
      P("Calculate","The clinic wants to fully vaccinate all 15 300 people and expects the same 6.5% spoilage. Calculate the least number of vials it must order in total, and how many more than 2400 that is.",["Doses needed 30 600, vials needed 6120 usable (1)","6120 ÷ 0.935 = 6545.45 (1)","Order 6546 vials (1)","4146 more vials (1)"],"D","6546 vials; 4146 more"),
      P("Calculate","Six nurses each give 45 injections per hour and work 8 hours a day. Calculate how many days are needed to give 11 220 doses.",["6 × 45 × 8 = 2160 per day (1)","11 220 ÷ 2160 = 5.19 (1)","6 days (1)"],"D","6 days"),
      P("State","State one assumption made in part (f).",["Nurses work at a constant rate / no breaks / no queueing / all doses given"],"C","Constant injection rate"),
    ])
    # Q6 solar loan
    i=0.052/12; A=18500*(1+i)**96; I=A-18500; pay=18500/1640; S=18500*(1+.059*8)
    n2=math.log(2)/math.log(1+i)
    Q("Number","HARD","A village co-operative borrows $18 500 to install a solar-panel system. The bank charges 5.2% per year compound interest, applied monthly. The panels will reduce the village's electricity bill by $1640 every year. A rival lender offers the same loan at 5.9% per year simple interest.",[
      P("Write down","Write down the monthly interest rate as a decimal, to 5 significant figures.",["0.052 ÷ 12 = 0.0043333"],"D","0.0043333"),
      P("Calculate","Calculate the amount owed after 8 years if nothing is repaid in that time. Give your answer to the nearest dollar.",["18 500 × (1 + 0.052/12) (1)","Power 96 (1)",f"${A:,.0f} (1)"],"D",f"${A:,.0f}"),
      P("Calculate","Calculate the interest charged over the 8 years.",[f"{A:,.0f} − 18 500 = ${I:,.0f} (accept ECF)"],"D",f"${I:,.0f}"),
      P("Calculate","Ignoring interest, calculate how many years of savings are needed to cover the cost. Give your answer to 3 significant figures.",["18 500 ÷ 1640 (1)",f"{pay:.3g} years (1)"],"D",f"{pay:.3g} years"),
      P("Justify","Justify which lender is cheaper if nothing is repaid for 8 years.",[f"Simple interest total 18 500 × (1 + 0.059 × 8) = ${S:,.0f} (2)",f"Compound ${A:,.0f} is lower than ${S:,.0f} (1)","Rival (simple) lender costs more, so the first bank is cheaper (1)"],"C","The bank with 5.2% compound"),
      P("Determine","Use trial and improvement or logarithms to find after how many whole years the amount owed to the bank first exceeds double the loan.",[f"Need (1.00433…)^(12n) > 2 (1)",f"12n > {math.log(2)/math.log(1+i):.1f} i.e. n > {n2/12:.2f} (1)","n = 14 years (1)"],"D","14 years"),
      P("Comment","Comment on one limit of using these figures to decide between the lenders.",["Real loans are repaid in instalments, so owed amount is lower (1)","Savings may change / interest rates may change (1)"],"C","Instalments and changing savings"),
    ])
    # Q7 robots simple
    Q("Algebra","EASY","A warehouse can hire one of two robot arms. Robot A costs $1200 to set up plus $35 per hour of use. Robot B costs $400 to set up plus $60 per hour of use. The warehouse manager has a budget of $2500.",[
      P("Write down","Write an expression for the total cost $C of using Robot A for h hours.",["C = 1200 + 35h"],"D","C = 1200 + 35h"),
      P("Calculate","Calculate the cost of using Robot A for 40 hours.",["1200 + 35 × 40 = 2600"],"D","$2600"),
      P("Write down","Write an expression for the total cost $C of using Robot B for h hours.",["C = 400 + 60h"],"D","C = 400 + 60h"),
      P("Solve","Find the number of hours for which the two robots cost the same.",["1200 + 35h = 400 + 60h (1)","800 = 25h (1)","h = 32 hours (1)"],"D","32 hours"),
      P("Determine","Find the greatest whole number of hours each robot can be used within the $2500 budget.",["A: 35h ≤ 1300, h ≤ 37.1 so 37 (1)","B: 60h ≤ 2100, h = 35 (1)"],"D","A 37 h; B 35 h"),
      P("Interpret","State what the number 35 means in the context of Robot A's cost.",["The cost per hour of use / gradient of the cost graph"],"D","Cost per hour of using Robot A"),
      P("Justify","The manager needs a robot for 50 hours. Justify which robot to hire.",["A: 1200 + 1750 = 2950 (1)","B: 400 + 3000 = 3400 (1)","A is cheaper by $450 (1)"],"C","Robot A"),
    ])
    # Q8 drones
    Q("Algebra","MEDIUM","A parcel firm tests two types of drone. In one test, 3 Alpha drones and 2 Beta drones together carried 21 kg. In a second test, 2 Alpha drones and 5 Beta drones together carried 36 kg. Each Alpha drone carries a kg and each Beta drone carries b kg in every flight. An Alpha trip costs $2.40 and a Beta trip costs $4.50.",[
      P("Write down","Write two equations for a and b.",["3a + 2b = 21 (1)","2a + 5b = 36 (1)"],"D","3a+2b=21; 2a+5b=36"),
      P("Solve","Solve the equations to find a and b.",["Eliminate one variable (1)","a = 3 (1)","b = 6 (1)"],"D","a = 3, b = 6"),
      P("Calculate","A fleet has 7 Alpha drones and n Beta drones. It must carry at least 100 kg. Write an inequality and find the least whole value of n.",["21 + 6n ≥ 100 (1)","n ≥ 13.17 (1)","n = 14 (1)"],"D","n = 14"),
      P("Show that","Show that the cost per kilogram is lower for the Beta drone.",["Alpha 2.40 ÷ 3 = $0.80 per kg (1)","Beta 4.50 ÷ 6 = $0.75 per kg (1)"],"D","Beta $0.75 < Alpha $0.80"),
      P("Justify","The firm must deliver one very light 2 kg package. Justify which drone it should use.",["Beta capacity is wasted, cost per trip is lower for Alpha ($2.40 < $4.50) (2)"],"C","Alpha"),
      P("Rearrange","The total load is W = 3x + 6y, where x is the number of Alpha and y the number of Beta drones. Make y the subject.",["6y = W − 3x (1)","y = (W − 3x) ÷ 6 (1)"],"D","y = (W − 3x)/6"),
      P("Calculate","Use your answer to (f) to find y when W = 60 and x = 8.",["(60 − 24) ÷ 6 (1)","y = 6 (1)"],"D","6"),
    ])
    # Q9 LP
    Q("Algebra","HARD","A factory assembles x temperature sensors and y motion sensors per day. A temperature sensor needs 15 minutes of assembly and 6 minutes of testing. A motion sensor needs 25 minutes of assembly and 4 minutes of testing. Each day there are 1800 minutes available for assembly and 504 minutes for testing. Profit is $9 per temperature sensor and $14 per motion sensor.",[
      P("Write down","Write two inequalities, in x and y, for the assembly and testing time limits.",["15x + 25y ≤ 1800 (1)","6x + 4y ≤ 504 (1)"],"D","15x+25y≤1800; 6x+4y≤504"),
      P("Show that","Show that producing 60 temperature and 30 motion sensors is possible in one day.",["15×60 + 25×30 = 1650 ≤ 1800 (1)","6×60 + 4×30 = 480 ≤ 504 (1)"],"D","Both limits satisfied"),
      P("Solve","Solve 15x + 25y = 1800 and 6x + 4y = 504 simultaneously.",["Method for elimination/substitution (1)","x = 60 (1)","y = 36 (1)"],"D","(60, 36)"),
      P("Calculate","The corner points of the feasible region are (0, 0), (84, 0), (0, 72) and your point from (c). Calculate the daily profit at each of the three non-zero corners and state the greatest.",["P = 9x + 14y (1)","(84, 0): $756 (1)","(0, 72): $1008 and (60, 36): $1044 (1)","Greatest $1044 at (60, 36) (1)"],"D","$1044 at (60, 36)"),
      P("Justify","Justify why the maximum profit is found at a corner point of the feasible region.",["Profit is a linear function, so it changes steadily across the region (1)","Largest value is at an extreme point (corner) (1)"],"C","Linear function reaches its maximum at a vertex"),
      P("Determine","The profit on a motion sensor falls to $9.50. Decide whether the best production plan changes.",["(0, 72): $684 (1)","(60, 36): $882 and (84, 0): $756, best is still (60, 36) (1)"],"D","No change"),
      P("State","State one practical reason why the factory may not run the plan found in (d).",["Sensors must be whole numbers (met); demand limit; staff absence; supply shortages (any, with a reason)(2)"],"C","Limited demand for one sensor type"),
    ])
    # Q10 medical pump
    Q("Algebra","EASY","A hospital uses an infusion pump to deliver medicine through a drip. The pump delivers V mL in t hours at a rate R = V ÷ t mL per hour. The pump has a maximum rate of 120 mL per hour. The dose of the medicine for a patient of mass m kg is D = 0.2m + 3 milligrams.",[
      P("Calculate","Calculate the rate when 240 mL is delivered in 8 hours.",["240 ÷ 8 = 30 mL/h"],"D","30 mL/h"),
      P("Rearrange","Rearrange R = V ÷ t to make t the subject, and use it to find the time to deliver 450 mL at 75 mL/h.",["t = V ÷ R (1)","450 ÷ 75 = 6 hours (1)"],"D","t = V/R; 6 h"),
      P("Calculate","Calculate the dose for a patient of mass 65 kg.",["0.2 × 65 + 3 = 16 mg"],"D","16 mg"),
      P("Solve","A patient receives a dose of 19 mg. Find the patient's mass.",["0.2m + 3 = 19 (1)","m = 80 kg (1)"],"D","80 kg"),
      P("Calculate","The 16 mg dose is mixed in 50 mL of liquid. Calculate the concentration in mg per mL.",["16 ÷ 50 (1)","0.32 mg/mL (1)"],"D","0.32 mg/mL"),
      P("Calculate","Write an inequality for the volume V that can be delivered in t hours, and find the greatest volume in 3.5 hours.",["V ≤ 120t (1)","120 × 3.5 (1)","420 mL (1)"],"D","V ≤ 120t; 420 mL"),
      P("Justify","A nurse sets the pump to deliver 150 mL in 1.2 hours. Justify whether this setting is allowed.",["150 ÷ 1.2 = 125 mL/h (1)","125 > 120, exceeds maximum (1)","Not allowed (1)"],"C","Not allowed: 125 > 120"),
    ])
    # Q11 solar farm quadratics
    Q("Algebra","MEDIUM","A research team lays a rectangular array of solar panels. The array has length (2x + 3) metres and width (x + 5) metres. Each panel measures 1.1 m by 0.5 m. A fence of cost $14 per metre will go around the array.",[
      P("Expand","Expand and simplify an expression for the area of the array.",["2x² + 10x + 3x + 15 (1)","2x² + 13x + 15 (1)"],"D","2x² + 13x + 15"),
      P("Write down","Write a simplified expression for the perimeter.",["2(2x + 3 + x + 5) (1)","6x + 16 (1)"],"D","6x + 16"),
      P("Solve","The area of the array is 165 m². Form and solve an equation by factorising to find x.",["2x² + 13x − 150 = 0 (1)","(2x + 25)(x − 6) = 0 (1)","x = 6 (reject −12.5) (1)"],"D","x = 6"),
      P("Write down","Write down the length and width of the array.",["15 m by 11 m"],"D","15 m × 11 m"),
      P("Calculate","Calculate the number of panels needed to cover the whole area exactly.",["Panel area 0.55 m² (1)","165 ÷ 0.55 = 300 (1)"],"D","300 panels"),
      P("Calculate","Calculate the cost of the fence.",["Perimeter 52 m (1)","52 × 14 = $728 (1)"],"D","$728"),
      P("Show that","A designer says: doubling x doubles the area. Show that this is false when x = 6.",["x = 12: 27 × 17 = 459 m² (1)","2 × 165 = 330, not 459 (1)","Area depends on x² so it grows faster (1)"],"C","459 ≠ 330"),
    ])
    # Q12 AI params
    P0=120; Pt=lambda t:P0*2**(t/1.5)
    a=2**(1/1.5)
    t1000=1.5*math.log2(1000/120)
    Q("Functions and graphs","HARD","An AI research lab models the number of parameters P (in millions) of its largest language model t years after 2020 by P = 120 × 2^(t ÷ 1.5). The lab pays $0.35 per million parameters for each training run.",[
      P("State","State the number of parameters in 2020.",["120 million"],"D","120 million"),
      P("Calculate","Calculate P when t = 3.",["120 × 2² = 480"],"D","480 million"),
      P("Calculate","Show that P doubles every 1.5 years.",["P(t + 1.5) = 120 × 2^(t/1.5 + 1) = 2P(t) (1)"],"C","Shown"),
      P("Solve","Find the value of t when P = 7680.",["2^(t/1.5) = 64 (1)","t ÷ 1.5 = 6 (1)","t = 9 (1)"],"D","t = 9"),
      P("Solve","Find t when P = 1000 million. Give your answer to 3 significant figures (use trial and improvement or logarithms).",["2^(t/1.5) = 8.33 (1)","t = 1.5 × log₂(8.33) (1)",f"t = {t1000:.3g} years (1)"],"D",f"{t1000:.3g}"),
      P("Calculate","Write the model in the form P = 120 × a^t, giving a to 3 significant figures, and state the yearly percentage growth.",[f"a = 2^(1/1.5) = {a:.3g} (1)",f"Growth {100*(a-1):.1f}% per year (2)"],"D",f"a = {a:.3g}; {100*(a-1):.1f}% per year"),
      P("Calculate","Calculate the cost of one training run when t = 6.",["P = 1920 (1)","1920 × 0.35 = $672 (1)"],"D","$672"),
      P("Comment","Comment on whether this model could remain valid for 30 years.",["P would be about 120 × 2^20 = 1.26 × 10⁸ million (1)","Limits of data, energy, chips mean exponential growth cannot continue (1)","Valid only for a limited period (1)"],"C","Not valid long term"),
    ])
    # Q13 sensor
    Q("Algebra","EASY","A temperature sensor outputs a voltage V (volts) that is linear in temperature T (°C). At 0 °C it outputs 0.5 V and at 100 °C it outputs 2.5 V. The sensor board can accept a maximum of 3.3 V.",[
      P("Calculate","Calculate the gradient of the line relating V and T.",["(2.5 − 0.5) ÷ 100 (1)","0.02 V per °C (1)"],"D","0.02"),
      P("Write down","Write the equation of the line in the form V = mT + c.",["V = 0.02T + 0.5"],"D","V = 0.02T + 0.5"),
      P("Calculate","Find the voltage at 35 °C.",["0.02 × 35 + 0.5 = 1.2 V"],"D","1.2 V"),
      P("Calculate","Find the temperature when the sensor outputs 1.9 V.",["0.02T = 1.4 (1)","T = 70 °C (1)"],"D","70 °C"),
      P("Calculate","Find the highest temperature the board can measure.",["0.02T + 0.5 = 3.3 (1)","T = 140 °C (1)"],"D","140 °C"),
      P("Solve","A second sensor follows V = 0.018T + 0.62. Find the temperature at which both sensors output the same voltage.",["0.02T + 0.5 = 0.018T + 0.62 (1)","0.002T = 0.12 (1)","T = 60 °C (1)"],"D","60 °C"),
      P("Comment","Comment on whether the linear model is valid at 150 °C.",["Output would be 3.5 V > 3.3 V maximum (1)","Board saturates/limits, so model invalid beyond 140 °C (1)","Real sensors may become non-linear at extremes (1)"],"C","Not valid"),
    ])
    # Q14 3D print speed
    k=150*60
    Q("Algebra","MEDIUM","A 3D printer prints a model in a time T minutes that is inversely proportional to its print speed v mm/s. At 60 mm/s the model takes 150 minutes. The printer uses 0.35 kW of power and electricity costs $0.18 per kWh. Print quality drops if the speed is above 110 mm/s.",[
      P("Calculate","Find the constant k in T = k ÷ v.",["k = 150 × 60 (1)","k = 9000 (1)"],"D","9000"),
      P("Calculate","Calculate the printing time at 90 mm/s.",["9000 ÷ 90 = 100 minutes"],"D","100 min"),
      P("Calculate","Find the speed needed to print in 75 minutes.",["75 = 9000 ÷ v (1)","v = 120 mm/s (1)"],"D","120 mm/s"),
      P("Calculate","Calculate the shortest print time with good quality.",["9000 ÷ 110 (1)",f"{9000/110:.1f} min (1)"],"D",f"{9000/110:.1f} min"),
      P("Calculate","Calculate the electricity cost of the 150 minute print, to the nearest cent.",["0.35 × 2.5 h = 0.875 kWh (1)","× 0.18 = $0.1575 (1)","$0.16 (1)"],"D","$0.16"),
      P("State","State the shape of the graph of T against v.",["Reciprocal curve (hyperbola)"],"D","Reciprocal curve"),
      P("Justify","Setting A prints at 60 mm/s. Setting B prints at 100 mm/s but 12% of prints fail and must be reprinted. Justify which setting gives the shorter expected time per successful print.",["B time 90 min (1)",f"Expected 90 ÷ 0.88 = {90/0.88:.1f} min (2)","Compare with 150 min: B is shorter (1)"],"C","Setting B, about 102 min"),
    ])
    # Q15 wifi
    d=lambda S,k: math.sqrt(k/S)
    Q("Functions and graphs","HARD","The signal strength S (in units) of a Wi-Fi router at distance d metres is S = 4000 ÷ d². A second, stronger router follows S = 9000 ÷ d². A device needs a signal strength of at least 8 units to work reliably.",[
      P("Calculate","Calculate S for the first router at d = 5 m.",["4000 ÷ 25 = 160"],"D","160"),
      P("Calculate","Calculate S for the first router at d = 20 m.",["4000 ÷ 400 = 10"],"D","10"),
      P("Rearrange","Make d the subject of S = 4000 ÷ d².",["d² = 4000 ÷ S (1)","d = √(4000 ÷ S) (1)"],"D","d = √(4000/S)"),
      P("Calculate","Find the greatest distance at which the first router works reliably, to 3 significant figures.",["√(4000 ÷ 8) = √500 (1)","22.4 m (1)"],"D","22.4 m"),
      P("Show that","Show that doubling the distance divides S by 4.",["4000 ÷ (2d)² = 4000 ÷ 4d² (1)","= S ÷ 4 (1)"],"C","Shown"),
      P("Calculate","The second router is much stronger. Find its greatest reliable distance, to 3 significant figures.",["√(9000 ÷ 8) = √1125 (1)","33.5 m (1)"],"D","33.5 m"),
      P("Show that","The two routers are 40 m apart. A point x m from the first router, on the line between them, has equal signal from both routers when 4000 ÷ x² = 9000 ÷ (40 − x)². Show that x = 16 satisfies this.",["4000 ÷ 256 = 15.625 (1)","9000 ÷ 576 = 15.625 (1)","Equal, so x = 16 (1)"],"D","Both 15.625"),
      P("Justify","A device sits 30 m from the first router and 10 m from the second. Justify whether it works reliably using the signal from the stronger router.",["Second router: 9000 ÷ 100 = 90 (1)","90 ≥ 8 (1)","Works reliably (1)"],"C","Yes"),
    ])
