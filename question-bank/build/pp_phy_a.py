import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write

def I_(x):
    return int(round(x))

def sf(x, n):
    if x == 0:
        return "0"
    d = n - 1 - math.floor(math.log10(abs(x)))
    v = round(x, d)
    return f"{v:.{max(d, 0)}f}"

def sci(x, n):
    e = math.floor(math.log10(abs(x)))
    m = x / 10 ** e
    return f"{m:.{n-1}f} × 10^{e}"

FM, EN, TH, WV, EM, AT = ("Forces and motion", "Energy and work", "Thermal physics",
                          "Waves, light and sound", "Electricity and magnetism", "Atomic physics and space")
g = 9.8

# ---------------- FORCES AND MOTION ----------------
# 1 crumple zone EASY
m, v, t = 1200, 15, 0.15
a = v / t; F = m * a
PP("Physics", "A-CONTEXT", FM, "EASY", calc=True,
   context="A safety engineer crash-tests a family car of mass 1200 kg. The car travels at a constant 15 m/s towards a solid concrete wall and comes to rest 0.15 s after its front bumper first touches the wall. The front of the car is built as a crumple zone, a section designed to collapse during a crash.",
   parts=[
     part("Select", "Select the statement that describes the motion of the car during the 0.15 s impact. A It moves at constant speed. B It speeds up. C It decelerates. D It moves backwards at constant speed.", 1,
          ["C (decelerates, speed falls from 15 m/s to 0 m/s)"], "A", "C"),
     part("Calculate", "Calculate the average deceleration of the car. Use a = (v − u) ÷ t.", 2,
          [f"Change in speed 15 m/s divided by 0.15 s (1)", f"a = {sf(a,3)} m/s² (accept −100; ECF for wrong substitution) (1)"], "A", f"{sf(a,3)} m/s²"),
     part("Calculate", "Calculate the average resultant force on the car during the impact. Use F = ma.", 2,
          [f"F = 1200 × {sf(a,3)} (1)", f"F = {I_(round(F))} N (accept 1.2 × 10^5 N; ECF from (b)) (1)"], "A", f"{I_(round(F))} N"),
     part("Explain", "Explain how a crumple zone reduces the risk of injury to the passengers.", 3,
          ["Crumple zone collapses so the car takes longer to stop / impact time increased (1)",
           "So the deceleration (rate of change of momentum) is smaller (1)",
           "So the average force on the passengers is smaller (F = ma or F = change in momentum ÷ time) (1)"], "A",
          "Longer stopping time, smaller deceleration, smaller force on passengers"),
   ])

# 2 ski slope MEDIUM
mass = 65; w = mass * g; down = 190; fr = 70; net = down - fr; a = net / mass
vv = a * 6.0; s = 0.5 * a * 36
PP("Physics", "A-CONTEXT", FM, "MEDIUM", calc=True,
   context="A skier of mass 65 kg starts from rest at the top of a straight, steady slope. Diagram: the skier is drawn as a dot on a slope that falls to the right. The component of the skier's weight acting down the slope is 190 N. Friction and air resistance together act against the motion. Take g = 9.8 N/kg.",
   parts=[
     part("Calculate", "Calculate the weight of the skier. Use W = mg.", 2,
          ["W = 65 × 9.8 (1)", f"W = {I_(w)} N (accept 640 N) (1)"], "A", f"{I_(w)} N"),
     part("Annotate", "Describe where on the diagram an arrow for the friction and air resistance should be drawn, its direction and how its length compares with the 190 N arrow.", 2,
          ["Starts at the dot (skier) and points up the slope (opposite to the motion) (1)", "Shorter than the 190 N arrow (70 N < 190 N) (1)"], "A",
          "From dot, up the slope, shorter arrow"),
     part("Calculate", "The friction and air resistance together equal 70 N. Calculate the resultant force on the skier along the slope.", 1,
          [f"{down} − {fr} = {net} N down the slope (1)"], "A", f"{net} N"),
     part("Calculate", "Calculate the acceleration of the skier. Give your answer to 2 significant figures.", 2,
          [f"a = F ÷ m = {net} ÷ 65 (1)", f"a = {sf(a,2)} m/s² (1)"], "A", f"{sf(a,2)} m/s²"),
     part("Calculate", "Calculate the skier's speed after 6.0 s, assuming the acceleration stays constant. Give your answer to 2 significant figures.", 2,
          [f"v = at = {a:.3f} × 6.0 (1)", f"v = {sf(vv,2)} m/s (accept 11; ECF) (1)"], "A", f"{sf(vv,2)} m/s"),
     part("Suggest", "In practice the acceleration of a skier becomes smaller as the skier gains speed. Suggest why.", 2,
          ["Air resistance (drag) increases as speed increases (1)", "So the resultant force (and therefore the acceleration) decreases (1)"], "A",
          "Drag grows with speed so resultant force falls"),
   ])

# 3 probe parachute HARD
mp = 320; gt = 1.35; wt = mp * gt; we = mp * g; ke = 0.5 * mp * 4.0 ** 2
PP("Physics", "A-CONTEXT", FM, "HARD", calc=True,
   context="A space probe of mass 320 kg is released from an orbiter and falls through the atmosphere of Saturn's moon Titan, where the gravitational field strength is 1.35 N/kg. At 80 m/s the probe opens a large parachute. It then slows down and finally falls at a steady (terminal) speed of 4.0 m/s until it lands.",
   parts=[
     part("Calculate", "Calculate the weight of the probe on Titan.", 2,
          ["W = mg = 320 × 1.35 (1)", f"W = {I_(wt)} N (1)"], "A", f"{I_(wt)} N"),
     part("Select", "Select the speed–time graph that best shows the motion after the parachute opens. A A straight line that rises steadily from 0 to 80 m/s. B A curve that starts at 80 m/s, falls steeply at first and then levels off at 4.0 m/s. C A horizontal line at 80 m/s. D A curve that rises from 0 and levels off at 80 m/s.", 1,
          ["B"], "A", "B"),
     part("Justify", "Justify your choice in part (b) using the forces on the probe.", 2,
          ["When the parachute opens the drag is greater than the weight, so there is a resultant upward force and the probe decelerates (1)",
           "As speed falls the drag decreases until it equals the weight; the forces balance and the speed becomes constant (1)"], "A", "Drag > weight then balanced"),
     part("State", "State the size of the drag force on the probe when it falls at 4.0 m/s.", 1,
          [f"{I_(wt)} N (equal to the weight, ECF from (a))"], "A", f"{I_(wt)} N"),
     part("Calculate", "Calculate the kinetic energy of the probe as it lands at 4.0 m/s. Use KE = ½mv² and give your answer to 2 significant figures.", 2,
          ["KE = ½ × 320 × 4.0² (1)", f"KE = {sf(ke,2)} J (1)"], "A", f"{sf(ke,2)} J"),
     part("Suggest", "A student says that if the same probe landed on Earth its mass would be 320 kg but its weight would be different. Suggest whether the student is correct, with a value for the weight on Earth (g = 9.8 N/kg).", 2,
          ["Correct: mass is unchanged because it is the amount of matter (1)", f"Weight on Earth = 320 × 9.8 = {I_(we)} N, larger than on Titan (1)"], "A",
          f"Correct; weight on Earth {I_(we)} N"),
     part("Suggest", "Suggest and explain how a smaller parachute would change the terminal speed of the probe.", 2,
          ["Smaller area gives less drag at any given speed (1)", "So a higher speed is needed before drag equals the weight: terminal speed is higher (1)"], "A",
          "Higher terminal speed"),
   ])

# 4 hydraulic lift EASY
Wc = 1500 * g; Al = 0.080; As = 0.0020
P = Wc / Al; Fs = P * As; d = As * 0.40 / Al
PP("Physics", "A-CONTEXT", FM, "EASY", calc=True,
   context="A garage uses a hydraulic lift to raise cars. Diagram: a narrow cylinder with a small piston of area 0.0020 m² is joined by a pipe to a wide cylinder with a large piston of area 0.080 m². Both cylinders and the pipe are filled with oil. A car of mass 1500 kg stands on the large piston. Take g = 9.8 N/kg.",
   parts=[
     part("State", "State the SI unit of pressure.", 1, ["pascal (Pa) (accept N/m²)"], "A", "pascal"),
     part("Calculate", "Calculate the smallest force that must be applied to the small piston to lift the car. Use p = F ÷ A. Give your answer to 2 significant figures.", 3,
          [f"Weight of car = 1500 × 9.8 = {I_(Wc)} N and pressure = {I_(Wc)} ÷ 0.080 = {I_(P)} Pa (1)",
           f"F = pressure × area = {I_(P)} × 0.0020 (1)", f"F = {sf(Fs,2)} N (1)"], "A", f"{sf(Fs,2)} N"),
     part("Explain", "Explain why oil is used in the cylinders rather than a gas.", 2,
          ["A liquid cannot be compressed (1)", "So the pressure is transmitted straight to the large piston and the push is not wasted compressing the fluid (1)"], "A", "Liquids incompressible"),
     part("Calculate", "The small piston is pushed down 0.40 m. Calculate how far the large piston rises. The volume of oil moved is the same on both sides.", 2,
          ["Volume moved = 0.0020 × 0.40 = 0.00080 m³ (1)", f"Rise = 0.00080 ÷ 0.080 = {sf(d,2)} m (1)"], "A", f"{sf(d,2)} m"),
   ])

# 5 cyclist stopping MEDIUM
u = 8.0; rt = 0.60; ad = 4.0; aw = 2.5
td = u * rt; bd = u ** 2 / (2 * ad); tot = td + bd
bw = u ** 2 / (2 * aw); totw = td + bw
PP("Physics", "A-CONTEXT", FM, "MEDIUM", calc=True,
   context="A cyclist riding at a constant 8.0 m/s sees a fallen branch on a straight road. The cyclist's reaction time is 0.60 s. After reacting, the brakes slow the bicycle at a constant 4.0 m/s² on a dry road. Stopping distance is the sum of thinking distance and braking distance.",
   parts=[
     part("State", "State what is meant by thinking distance.", 1, ["Distance travelled during the reaction time before the brakes start to act"], "A", "Distance in reaction time"),
     part("Calculate", "Calculate the thinking distance.", 2, ["d = speed × time = 8.0 × 0.60 (1)", f"d = {sf(td,2)} m (1)"], "A", f"{sf(td,2)} m"),
     part("Calculate", "Calculate the braking distance. Use v² = u² + 2as with a final speed v of 0 m/s (a = −4.0 m/s²).", 2,
          ["0 = 8.0² + 2 × (−4.0) × s, so s = 64 ÷ 8.0 (1)", f"s = {sf(bd,2)} m (1)"], "A", f"{sf(bd,2)} m"),
     part("Calculate", "Calculate the total stopping distance on the dry road. Give your answer to 2 significant figures.", 1,
          [f"{td:.1f} + {bd:.1f} = {sf(tot,2)} m (ECF)"], "A", f"{sf(tot,2)} m"),
     part("Explain", "Explain two factors that would increase the stopping distance of the cyclist.", 2,
          ["Tired, distracted or higher speed increases reaction time or speed, so thinking distance increases (1)",
           "Wet or icy road (or worn brakes) reduces friction so the deceleration is smaller and braking distance increases (1)"], "A", "Reaction time; reduced friction"),
     part("Evaluate", f"The branch is 14 m ahead and the road is wet, so the deceleration is only {aw} m/s². Determine whether the cyclist can stop before reaching the branch.", 2,
          [f"Braking distance = 64 ÷ 5.0 = {sf(bw,3)} m; total = {sf(totw,3)} m (1)", f"{sf(totw,3)} m is greater than 14 m, so the cyclist cannot stop in time (1)"], "A",
          f"No, stopping distance {sf(totw,3)} m > 14 m"),
   ])

# 6 wagons momentum HARD
mA, vA, mB = 12000, 1.5, 8000
pA = mA * vA; vc = pA / (mA + mB); k0 = 0.5 * mA * vA ** 2; k1 = 0.5 * (mA + mB) * vc ** 2; lost = k0 - k1
PP("Physics", "A-CONTEXT", FM, "HARD", calc=True,
   context="In a railway shunting yard a goods wagon A of mass 12 000 kg rolls at 1.5 m/s along a straight, level track towards a stationary wagon B of mass 8 000 kg. When they meet, the couplings lock and the two wagons move off together. Friction with the track can be ignored.",
   parts=[
     part("State", "State the principle of conservation of momentum.", 1,
          ["In a closed system (no external forces) the total momentum before a collision equals the total momentum after"], "A", "Total momentum conserved"),
     part("Calculate", "Calculate the momentum of wagon A before the collision. Use p = mv.", 2,
          ["p = 12 000 × 1.5 (1)", f"p = {I_(pA)} kg m/s (1)"], "A", f"{I_(pA)} kg m/s"),
     part("Calculate", "Calculate the speed of the two wagons together after the collision.", 2,
          [f"Total momentum after = {I_(pA)} = (12 000 + 8 000) × v (1)", f"v = {sf(vc,2)} m/s (1)"], "A", f"{sf(vc,2)} m/s"),
     part("Calculate", "Calculate the kinetic energy lost in the collision. Use KE = ½mv².", 3,
          [f"KE before = ½ × 12 000 × 1.5² = {I_(k0)} J (1)", f"KE after = ½ × 20 000 × {vc:.2f}² = {I_(k1)} J (1)", f"Energy lost = {I_(lost)} J (1)"], "A", f"{I_(lost)} J"),
     part("Explain", "Explain where the lost kinetic energy has gone.", 2,
          ["Transferred to thermal energy (heating of the couplings and buffers) and to deformation of the metal (1)", "Also transferred to the surroundings as sound (the clang) (1)"], "A", "Heat, sound, deformation"),
   ])

# ---------------- ENERGY AND WORK ----------------
# 7 wind turbine EASY
ke = 0.5 * 4500 * 8.0 ** 2; eff = 36000 / ke * 100
PP("Physics", "A-CONTEXT", EN, "EASY", calc=True,
   context="A wind turbine on a hill farm turns in a steady wind. Every second, 4500 kg of air moving at 8.0 m/s passes through the blades. The generator connected to the blades delivers 36 kW of electrical power to the grid.",
   parts=[
     part("State", "State the energy store that the moving air has.", 1, ["Kinetic energy"], "A", "Kinetic"),
     part("Describe", "Describe the energy transfers that take place from the moving air to the electricity grid, including the wasted energy.", 3,
          ["Kinetic energy of the wind to kinetic energy of the rotating blades (1)", "Generator transfers this to electrical energy (1)", "Some energy is wasted as thermal energy and sound (friction in the bearings, resistance in wires) (1)"], "A", "Kinetic to kinetic to electrical, with waste"),
     part("Calculate", "Calculate the kinetic energy of the air passing through the blades each second. Use KE = ½mv².", 2,
          ["KE = ½ × 4500 × 8.0² (1)", f"KE = {I_(ke)} J (accept 1.4 × 10^5 J) (1)"], "A", f"{I_(ke)} J"),
     part("Calculate", "Calculate the efficiency of the turbine. Use efficiency = useful power out ÷ power in × 100%.", 2,
          [f"Power in = {I_(ke)} W; efficiency = 36 000 ÷ {I_(ke)} (1)", f"Efficiency = {sf(eff,2)}% (1)"], "A", f"{sf(eff,2)}%"),
     part("Suggest", "Suggest one advantage and one disadvantage of generating electricity from wind.", 2,
          ["Advantage: renewable / no carbon dioxide emitted while generating / no fuel cost (1)", "Disadvantage: depends on the wind (unreliable) / visual and noise impact / low power per turbine (1)"], "A", "Renewable but unreliable"),
   ])

# 8 solar farm MEDIUM
area = 2.0e4; I = 800; effs = 0.18
pin = area * I; pout = pin * effs; E = pout / 1000 * 5.0; homes = E / 12
PP("Physics", "A-CONTEXT", EN, "MEDIUM", calc=True,
   context="A solar farm in a desert region has solar panels with a total area of 2.0 × 10⁴ m². On a clear day the sunlight reaching the panels has an intensity of 800 W/m² for 5.0 hours. The panels are 18% efficient. An average home in the region uses 12 kWh of electrical energy per day.",
   parts=[
     part("Select", "Select the type of energy resource that sunlight is. A non-renewable B renewable C fossil fuel D nuclear", 1, ["B (renewable)"], "A", "B"),
     part("Calculate", "Calculate the power of the sunlight falling on the panels. Use power = intensity × area.", 2,
          ["P = 800 × 2.0 × 10⁴ (1)", f"P = {sci(pin,2)} W (1)"], "A", f"{sci(pin,2)} W"),
     part("Calculate", "Calculate the useful electrical power output of the farm in megawatts (MW).", 2,
          [f"Useful power = 0.18 × {pin:.2e} W (1)", f"= {sf(pout/1e6,2)} MW (accept 2.9 MW; ECF) (1)"], "A", f"{sf(pout/1e6,2)} MW"),
     part("Calculate", "Calculate the electrical energy generated in the 5.0 hours, in kilowatt-hours. Use energy = power × time and give your answer to 2 significant figures.", 2,
          [f"Power = {pout/1000:.0f} kW; E = {pout/1000:.0f} × 5.0 (1)", f"E = {sci(E,2)} kWh (1)"], "A", f"{sci(E,2)} kWh"),
     part("Calculate", "Calculate the number of homes whose daily electricity use this energy could supply.", 2,
          ["Homes = total energy ÷ energy per home = 14 400 ÷ 12 (1)", f"= {I_(round(homes))} homes (ECF) (1)"], "A", f"{I_(round(homes))} homes"),
     part("Suggest", "Suggest why the farm cannot supply these homes at night and suggest one way to overcome this.", 2,
          ["No sunlight at night so no electricity is generated (1)", "Store surplus energy in batteries (or pumped storage) / connect to another source via the grid (1)"], "A", "No sunlight; use storage"),
   ])

# 9 roller coaster HARD
mc = 450; h = 32
gpe = mc * g * h; vid = math.sqrt(2 * g * h); kb = 0.5 * mc * 22 ** 2; el = gpe - kb
PP("Physics", "A-CONTEXT", EN, "HARD", calc=True,
   context="A roller-coaster car and its passengers have a total mass of 450 kg. A motor pulls the car to the top of the first hill, which is 32 m above the ground, and the car is then released from rest. A speed sensor shows that at the bottom of the hill, at ground level, the car travels at 22 m/s. Take g = 9.8 N/kg.",
   parts=[
     part("Calculate", "Calculate the gravitational potential energy gained by the car at the top of the hill. Use GPE = mgh and give your answer to 2 significant figures.", 2,
          ["GPE = 450 × 9.8 × 32 (1)", f"GPE = {sci(gpe,2)} J (1)"], "A", f"{sci(gpe,2)} J"),
     part("State", "State the main energy transfer as the car runs down the hill.", 1, ["Gravitational potential energy to kinetic energy"], "A", "GPE to KE"),
     part("Calculate", "Calculate the speed the car would have at the bottom if no energy were wasted.", 3,
          ["Equate: ½mv² = mgh (1)", "v = √(2gh) = √(2 × 9.8 × 32) (1)", f"v = {sf(vid,2)} m/s (1)"], "A", f"{sf(vid,2)} m/s"),
     part("Calculate", "Calculate the actual kinetic energy of the car at the bottom, using the measured speed of 22 m/s. Give your answer to 2 significant figures.", 2,
          ["KE = ½ × 450 × 22² (1)", f"KE = {sci(kb,2)} J (1)"], "A", f"{sci(kb,2)} J"),
     part("Calculate", "Calculate the energy wasted on the way down. Give your answer to 2 significant figures.", 1,
          [f"{gpe:.0f} − {kb:.0f} = {sci(el,2)} J (ECF from earlier parts)"], "A", f"{sci(el,2)} J"),
     part("Suggest", "Suggest what happens to the wasted energy and suggest one way the designer could reduce it.", 2,
          ["Transferred as thermal energy and sound to the track, wheels and air by friction and air resistance (1)", "Reduce by lubricating wheels or making the car more streamlined (1)"], "A", "Heat and sound; lubricate or streamline"),
   ])

# 10 pumped storage HARD
flow = 1800; hh = 120
pgen_in = flow * g * hh; gen_out = 1.70e6; eg = gen_out / pgen_in * 100
pump_in = 2.80e6; ep = pgen_in / pump_in * 100; rt_ = gen_out / pump_in * 100
PP("Physics", "A-CONTEXT", EN, "HARD", calc=True,
   context="A pumped-storage station has an upper reservoir 120 m above its turbines. At times of high demand water flows down through the turbines at 1800 kg every second and the generators deliver 1.70 MW of electrical power. At night, using surplus electricity, pumps raise the same 1800 kg every second back up the 120 m while drawing 2.80 MW. Take g = 9.8 N/kg.",
   parts=[
     part("State", "State the form of energy that is stored in the water in the upper reservoir.", 1, ["Gravitational potential energy"], "A", "GPE"),
     part("Calculate", "Calculate the power available from the falling water. Use power = mgh ÷ t with m ÷ t = 1800 kg/s.", 2,
          ["P = 1800 × 9.8 × 120 (1)", f"P = {sci(pgen_in,2)} W (accept {sf(pgen_in/1e6,2)} MW) (1)"], "A", f"{sci(pgen_in,2)} W"),
     part("Calculate", "Calculate the efficiency of the generating stage.", 2,
          [f"Efficiency = useful power out ÷ power in = 1.70 × 10⁶ ÷ {pgen_in:.3e} (1)", f"= {sf(eg,2)}% (1)"], "A", f"{sf(eg,2)}%"),
     part("Calculate", "Calculate the efficiency of the pumping stage.", 2,
          [f"Useful power = {pgen_in:.3e} W; efficiency = {pgen_in:.3e} ÷ 2.80 × 10⁶ (1)", f"= {sf(ep,2)}% (1)"], "A", f"{sf(ep,2)}%"),
     part("Calculate", "Hence calculate the overall efficiency of storing electricity (electricity drawn by pumps compared with electricity delivered by the generators for the same mass of water).", 2,
          ["Overall = 1.70 × 10⁶ ÷ 2.80 × 10⁶ (1)", f"= {sf(rt_,2)}% (accept product of the two efficiencies) (1)"], "A", f"{sf(rt_,2)}%"),
     part("Justify", "Justify why operators use pumped storage even though more energy is used than is returned.", 2,
          ["Surplus electricity (e.g. from wind or solar at night) would otherwise be wasted / cheap (1)", "Water can be released quickly to meet peak demand when it is most needed (1)"], "A", "Uses surplus; meets peak demand"),
   ])

# 11 e-bike EASY
Ejk = 0.50e3 * 3600
PP("Physics", "A-CONTEXT", EN, "EASY", calc=True,
   context="A delivery rider uses an electric bike. The battery stores 0.50 kWh of energy when fully charged. While the rider cruises, the motor takes electrical power at the rate of 250 W and the bike travels at a steady 20 km/h. Electricity costs $0.30 per kWh.",
   parts=[
     part("State", "State the quantity that is measured in kilowatt-hours.", 1, ["Energy"], "A", "Energy"),
     part("Calculate", "Calculate how long a full battery will run the motor at 250 W. Use time = energy ÷ power.", 2,
          ["Energy 500 Wh (or 0.50 kWh) and power 250 W (0.25 kW); t = 500 ÷ 250 (1)", "t = 2.0 hours (1)"], "A", "2.0 h"),
     part("Calculate", "Calculate the distance the bike can travel on a full battery.", 1, ["d = 20 × 2.0 = 40 km (ECF)"], "A", "40 km"),
     part("Calculate", "Calculate the cost of fully recharging the battery.", 2,
          ["Cost = 0.50 × 0.30 (1)", "$0.15 (1)"], "A", "$0.15"),
     part("Calculate", "Convert 0.50 kWh to joules.", 2,
          ["0.50 kWh = 500 W × 3600 s (1)", f"= {sci(Ejk,2)} J (1)"], "A", f"{sci(Ejk,2)} J"),
   ])

# 12 crane MEDIUM
mb = 800; hb = 25; tb = 40
Wb = mb * g; Wd = Wb * hb; Pu = Wd / tb; effc = Pu / 7000 * 100
PP("Physics", "A-CONTEXT", EN, "MEDIUM", calc=True,
   context="A tower crane on a building site lifts a steel beam of mass 800 kg through a height of 25 m in 40 s at a steady speed. The crane's electric motor takes in 7000 W of electrical power while it is lifting. Take g = 9.8 N/kg.",
   parts=[
     part("State", "State what is meant by work done.", 1, ["The energy transferred when a force moves an object (force × distance moved in the direction of the force)"], "A", "Energy transferred by a force"),
     part("Calculate", "Calculate the upward force the crane cable must exert to lift the beam at a steady speed.", 2,
          ["Force equals the weight: F = mg = 800 × 9.8 (1)", f"F = {I_(Wb)} N (1)"], "A", f"{I_(Wb)} N"),
     part("Calculate", "Calculate the work done on the beam. Use W = Fd and give your answer to 2 significant figures.", 2,
          [f"W = {I_(Wb)} × 25 (1)", f"W = {sci(Wd,2)} J (1)"], "A", f"{sci(Wd,2)} J"),
     part("Calculate", "Calculate the useful power of the crane.", 2,
          ["P = W ÷ t = 196 000 ÷ 40 (1)", f"P = {I_(Pu)} W (1)"], "A", f"{I_(Pu)} W"),
     part("Calculate", "Calculate the efficiency of the crane.", 2,
          ["Efficiency = useful power ÷ input power = 4900 ÷ 7000 (1)", f"= {sf(effc,2)}% (1)"], "A", f"{sf(effc,2)}%"),
     part("Describe", "Describe where the remaining energy from the motor goes.", 1, ["Wasted as thermal energy and sound (friction in the motor and cable pulleys, resistance in wires)"], "A", "Heat and sound"),
   ])

# ---------------- THERMAL PHYSICS ----------------
# 13 kettle EASY
Qk = 1.5 * 4200 * 80; tk = Qk / 2000; effk = Qk / (2000 * 290) * 100
PP("Physics", "A-CONTEXT", TH, "EASY", calc=True,
   context="An electric kettle has a power rating of 2000 W. It is filled with 1.5 kg of water at 20 °C. The specific heat capacity of water is 4200 J/kg°C. In a test the water takes 290 s to reach 100 °C.",
   parts=[
     part("State", "State the energy store of the water that increases as it is heated.", 1, ["Thermal (internal) energy"], "A", "Thermal energy"),
     part("Calculate", "Calculate the energy needed to heat the water from 20 °C to 100 °C. Use Q = mcΔT.", 2,
          ["Q = 1.5 × 4200 × 80 (1)", f"Q = {I_(Qk)} J (accept 5.0 × 10⁵ J) (1)"], "A", f"{I_(Qk)} J"),
     part("Calculate", "Calculate the time the kettle would take if all of the 2000 W went into the water.", 2,
          [f"t = E ÷ P = {I_(Qk)} ÷ 2000 (1)", f"t = {I_(tk)} s (1)"], "A", f"{I_(tk)} s"),
     part("Calculate", "Calculate the efficiency of the kettle in the test.", 2,
          [f"Energy supplied = 2000 × 290 = 580 000 J; efficiency = {I_(Qk)} ÷ 580 000 (1)", f"= {sf(effk,2)}% (1)"], "A", f"{sf(effk,2)}%"),
     part("Suggest", "Suggest two ways in which energy is lost from the kettle in the test.", 2,
          ["Heating the kettle body / element itself (1)", "Thermal energy lost to the surroundings by conduction, convection or radiation, and as evaporated steam (1)"], "A", "Heating kettle; loss to air"),
   ])

# 14 double glazing MEDIUM
red = (540 - 210) / 540 * 100
PP("Physics", "A-CONTEXT", TH, "MEDIUM", calc=True,
   context="A housing company tests three types of window of equal area on a cold day. Table: Window | Heat lost per hour (kJ) | Single glass pane | 540 | Double glazing, air between panes | 210 | Double glazing, argon gas between panes | 180. In the double-glazed windows the two panes are 12 mm apart.",
   parts=[
     part("Calculate", "Calculate the percentage reduction in heat loss when single glazing is replaced by double glazing with air. Give your answer to 2 significant figures.", 2,
          ["(540 − 210) ÷ 540 × 100 (1)", f"= {sf(red,2)}% (1)"], "A", f"{sf(red,2)}%"),
     part("Select", "Select the best reason why the gap between the panes reduces heat loss. A Air is a good conductor of heat. B Trapped air is a poor conductor and the gap is too thin for convection currents. C Air reflects all infrared radiation. D The panes are heated by the air.", 1,
          ["B"], "A", "B"),
     part("Explain", "Explain, using particles, how thermal energy passes through a single pane of glass.", 2,
          ["Particles on the warm side vibrate more strongly (1)", "They pass energy to neighbouring particles by collisions, so energy is conducted through the glass (1)"], "A", "Conduction by vibrating particles"),
     part("Explain", "Explain why the manufacturer does not make the gap between the panes much wider than 12 mm.", 2,
          ["A wide gap allows convection currents to form in the gas (1)", "These carry thermal energy across the gap, so heat loss increases (1)"], "A", "Convection in wide gap"),
     part("Justify", "The argon-filled window costs more. Justify whether homeowners in a very cold region should choose it.", 2,
          ["Argon window loses 30 kJ less each hour than air-filled (a further 14% reduction) (1)", "In a very cold region heating bills are high so the saving over time may justify the cost (accept a reasoned opposite conclusion with cost data) (1)"], "A", "Reasoned choice using data"),
   ])

# 15 vacuum flask EASY
Qf = 0.40 * 4200 * 6; rate = Qf / (3 * 3600)
PP("Physics", "A-CONTEXT", TH, "EASY", calc=True,
   context="A vacuum flask keeps drinks hot. Diagram: a double-walled glass bottle with a vacuum between the walls. The inner surfaces facing the vacuum are coated with shiny silver. The bottle is held in a plastic case and closed by a tight plastic stopper. A flask holding 0.40 kg of tea at 85 °C is left for 3.0 hours and the tea cools to 79 °C. The specific heat capacity of tea is 4200 J/kg°C.",
   parts=[
     part("Select", "Select the process that can still transfer thermal energy across a vacuum. A conduction B convection C radiation D evaporation", 1, ["C (radiation)"], "A", "C"),
     part("Explain", "Explain why the glass walls are coated with shiny silver.", 2,
          ["Shiny surfaces are poor emitters and good reflectors of infrared radiation (1)", "So radiation is reflected back into the tea and heat loss by radiation is reduced (1)"], "A", "Reflect infrared"),
     part("Explain", "Explain why the stopper is made of plastic and fits tightly.", 2,
          ["Plastic is a poor conductor (insulator), reducing conduction (1)", "A tight fit stops convection and evaporation losses through the top (1)"], "A", "Insulator; stops convection"),
     part("Calculate", "Calculate the thermal energy lost by the tea in 3.0 hours. Give your answer to 2 significant figures.", 2,
          ["Q = 0.40 × 4200 × 6 (1)", f"Q = {sci(Qf,2)} J (1)"], "A", f"{sci(Qf,2)} J"),
     part("Calculate", "Calculate the average rate of energy loss in watts. Give your answer to 2 significant figures.", 2,
          ["P = E ÷ t = 10 080 ÷ (3.0 × 3600) (1)", f"P = {sf(rate,2)} W (ECF) (1)"], "A", f"{sf(rate,2)} W"),
   ])

# 16 scuba gas HARD
rho = 1000; hdp = 30; pw = rho * g * hdp; ptot = pw + 1.0e5; V2 = ptot * 2.0 / 1.0e5; Vcyl = 12 * 2.0e7 / 1.0e5
PP("Physics", "A-CONTEXT", TH, "HARD", calc=True,
   context="A scuba diver breathes air from a 12 litre cylinder filled to a pressure of 2.0 × 10⁷ Pa. Atmospheric pressure at the surface is 1.0 × 10⁵ Pa. Seawater has a density of 1000 kg/m³ and g = 9.8 N/kg. Assume the temperature of the gas stays constant. A small air bubble of volume 2.0 cm³ is released by the diver at a depth of 30 m.",
   parts=[
     part("Calculate", "Calculate the total pressure on the diver at a depth of 30 m. Use p = ρgh for the water and add the atmospheric pressure.", 3,
          ["Water pressure p = 1000 × 9.8 × 30 (1)", f"= {I_(pw)} Pa (1)", f"Total = {I_(pw)} + 100 000 = {sci(ptot,2)} Pa (1)"], "A", f"{sci(ptot,2)} Pa"),
     part("Calculate", "Calculate the volume of the bubble when it reaches the surface. Use p₁V₁ = p₂V₂ and give your answer to 2 significant figures.", 2,
          [f"V₂ = p₁V₁ ÷ p₂ = {ptot:.0f} × 2.0 ÷ 100 000 (1)", f"V₂ = {sf(V2,2)} cm³ (ECF) (1)"], "A", f"{sf(V2,2)} cm³"),
     part("Select", "Select the graph that shows how the pressure of a fixed mass of gas at constant temperature changes with volume. A A straight line through the origin. B A curve that falls steeply and then flattens, never touching either axis. C A horizontal line. D A straight line sloping upwards that does not pass through the origin.", 1, ["B"], "A", "B"),
     part("Explain", "Explain, using the particle model, why the pressure of a gas rises when it is squeezed into a smaller volume at constant temperature.", 2,
          ["Particles are closer together so they hit the walls more often (1)", "More collisions per second means a bigger average force per unit area, so higher pressure (1)"], "A", "More frequent collisions"),
     part("Explain", "Divers are taught never to hold their breath while swimming up to the surface. Explain why.", 2,
          ["As the diver rises, the pressure outside falls (1)", "The air in the lungs expands (p₁V₁ = p₂V₂) and could damage the lungs (1)"], "A", "Gas expands as pressure falls"),
     part("Calculate", "Calculate the volume that the air in the full cylinder would occupy at atmospheric pressure. Give your answer in litres to 2 significant figures.", 2,
          ["V = p₁V₁ ÷ p₂ = 2.0 × 10⁷ × 12 ÷ 1.0 × 10⁵ (1)", f"V = {sci(Vcyl,2)} litres (1)"], "A", f"{sci(Vcyl,2)} litres"),
   ])

# 17 latent heat cool box HARD
L = 3.3e5; Qm = 0.50 * L; Qd = 1.2 * 4200 * 20; mi = Qd / L; tleft = (Qm - Qd) / 8
PP("Physics", "A-CONTEXT", TH, "HARD", calc=True,
   context="A cool box holds 1.2 kg of drinks at 24 °C and a 0.50 kg ice pack at 0 °C. Heat also leaks in through the walls at a constant 8.0 W. Assume the drinks cool to 4 °C, that the drink's specific heat capacity is 4200 J/kg°C and the specific latent heat of fusion of ice is 3.3 × 10⁵ J/kg.",
   parts=[
     part("Describe", "Describe how the arrangement and movement of the particles change when the ice melts.", 2,
          ["Particles in a regular fixed pattern change to a random, close-packed arrangement (1)", "Particles move from vibrating about fixed positions to being able to slide past each other (1)"], "A", "Ordered to random; free to flow"),
     part("Explain", "Explain why the temperature of the ice pack stays at 0 °C while it is melting.", 1,
          ["The energy absorbed is used to break the bonds between particles (changing state) and not to raise their kinetic energy"], "A", "Energy breaks bonds"),
     part("Calculate", "Calculate the energy the ice pack absorbs when all 0.50 kg melts. Use Q = mL.", 2,
          ["Q = 0.50 × 3.3 × 10⁵ (1)", f"Q = {I_(Qm)} J (1)"], "A", f"{I_(Qm)} J"),
     part("Calculate", "Calculate the energy removed from the drinks when they cool from 24 °C to 4 °C.", 2,
          ["Q = mcΔT = 1.2 × 4200 × 20 (1)", f"Q = {I_(Qd)} J (1)"], "A", f"{I_(Qd)} J"),
     part("Calculate", "Hence calculate the mass of ice needed to cool the drinks. Give your answer to 2 significant figures.", 2,
          [f"m = Q ÷ L = {I_(Qd)} ÷ 3.3 × 10⁵ (1)", f"m = {sf(mi,2)} kg (1)"], "A", f"{sf(mi,2)} kg"),
     part("Calculate", "The rest of the melting energy absorbs the heat leaking in. Calculate for how many hours the box can stay at this temperature. Give your answer to 2 significant figures.", 2,
          [f"Spare energy = {I_(Qm)} − {I_(Qd)} = {I_(Qm-Qd)} J; t = {I_(Qm-Qd)} ÷ 8.0 = {I_(tleft)} s (1)", f"t = {sf(tleft/3600,2)} hours (1)"], "A", f"{sf(tleft/3600,2)} hours"),
   ])

# 18 solar water heater MEDIUM
pabs = 2.5 * 700 * 0.60; Qw = 80 * 4200 * 40; tw = Qw / pabs
PP("Physics", "A-CONTEXT", TH, "MEDIUM", calc=True,
   context="A rooftop solar water heater has a flat panel of area 2.5 m² containing copper pipes through which water flows. Sunlight of intensity 700 W/m² falls on the panel and 60% of that energy is transferred to the water. The tank holds 80 kg of water at 15 °C. The specific heat capacity of water is 4200 J/kg°C.",
   parts=[
     part("Select", "Select the best surface for the panel. A shiny silver B matt white C matt black D shiny yellow", 1, ["C (matt black)"], "A", "C"),
     part("Explain", "Explain your choice in part (a).", 2,
          ["Matt black surfaces are the best absorbers of radiation (1)", "So more of the sunlight is absorbed and less is reflected, increasing the temperature rise (1)"], "A", "Best absorber"),
     part("Describe", "Describe how thermal energy passes from the panel to the water in the tank, naming the processes involved.", 2,
          ["Conduction through the copper pipe walls into the water (1)", "Convection: warmer, less dense water rises and circulates, carrying energy into the tank (1)"], "A", "Conduction then convection"),
     part("Calculate", "Calculate the power transferred to the water.", 2,
          ["Power = 2.5 × 700 × 0.60 (1)", f"= {I_(pabs)} W (1)"], "A", f"{I_(pabs)} W"),
     part("Calculate", "Calculate how many hours of full sunlight are needed to heat the water in the tank to 55 °C. Give your answer to 2 significant figures.", 3,
          [f"Q = mcΔT = 80 × 4200 × 40 = {I_(Qw)} J (1)", f"t = Q ÷ P = {I_(Qw)} ÷ {I_(pabs)} = {I_(round(tw))} s (1)", f"t = {sf(tw/3600,2)} hours (1)"], "A", f"{sf(tw/3600,2)} hours"),
   ])

# ---------------- WAVES, LIGHT AND SOUND ----------------
# 19 hearing aid EASY
T = 0.0025; f = 1 / T; lam = 340 / f
PP("Physics", "A-CONTEXT", WV, "EASY", calc=True,
   context="A hearing aid picks up sound with a tiny microphone, amplifies it and plays it into the ear. A graph from the microphone shows a sound wave with a time period of 0.0025 s. The wave drawn on the screen has 4 complete waves with peaks 2 cm high. The speed of sound in air is 340 m/s.",
   parts=[
     part("Select", "The hearing aid makes the sound louder without changing its pitch. Select the wave that the speaker would produce. A Peaks taller than 2 cm, still 4 complete waves on the screen. B Peaks 2 cm high, 8 complete waves. C Peaks lower than 2 cm, still 4 complete waves. D Peaks taller than 2 cm, only 2 complete waves.", 1, ["A"], "A", "A"),
     part("Justify", "Justify your choice in part (a).", 1, ["Louder sound means larger amplitude (taller peaks); same pitch means the same frequency (same number of waves)"], "A", "Amplitude up, frequency same"),
     part("Calculate", "Calculate the frequency of the sound wave. Use f = 1 ÷ T.", 2,
          ["f = 1 ÷ 0.0025 (1)", f"f = {I_(f)} Hz (1)"], "A", f"{I_(f)} Hz"),
     part("Calculate", "Calculate the wavelength of the sound in air. Use v = fλ.", 2,
          [f"λ = v ÷ f = 340 ÷ {I_(f)} (1)", f"λ = {sf(lam,2)} m (1)"], "A", f"{sf(lam,2)} m"),
     part("Describe", "Describe how a sound wave travels through the air from a loudspeaker to the ear.", 2,
          ["The loudspeaker makes air particles vibrate backwards and forwards parallel to the direction of travel (1)", "This forms a pattern of compressions and rarefactions that carries energy along; the air itself does not travel (1)"], "A", "Longitudinal compressions and rarefactions"),
     part("State", "A person's hearing range is 20 Hz to 20 000 Hz. State whether a 25 kHz sound can be heard.", 1, ["No, it is above 20 000 Hz (ultrasound)"], "A", "No"),
   ])

# 20 ultrasound MEDIUM
vt = 1540; tt = 1.04e-4; dd = vt * tt / 2; lam2 = vt / 3.5e6
PP("Physics", "A-CONTEXT", WV, "MEDIUM", calc=True,
   context="During a pregnancy scan a probe placed on the abdomen sends short pulses of ultrasound of frequency 3.5 MHz into the body. The probe also detects the reflected pulses. A pulse that reflects from the baby's skull returns 1.04 × 10⁻⁴ s after it was sent. The speed of ultrasound in soft tissue is 1540 m/s.",
   parts=[
     part("State", "State what is meant by ultrasound.", 1, ["Sound with a frequency above 20 000 Hz (above the range of human hearing)"], "A", "Frequency above 20 kHz"),
     part("Describe", "Describe how the reflected pulses allow the scanner to build up an image.", 2,
          ["Pulses are partly reflected at boundaries between different tissues (1)", "The time delay gives the depth of each boundary and the strength of the echo gives brightness, producing a picture (1)"], "A", "Reflections at boundaries timed"),
     part("Calculate", "Calculate the depth of the skull below the probe. Give your answer in centimetres to 2 significant figures.", 3,
          ["The pulse travels to the skull and back, so use half the time (1)", "d = vt ÷ 2 = 1540 × 1.04 × 10⁻⁴ ÷ 2 (1)", f"d = {sf(dd*100,2)} cm (1)"], "A", f"{sf(dd*100,2)} cm"),
     part("Calculate", "Calculate the wavelength of the ultrasound in the tissue, in millimetres. Use v = fλ.", 2,
          ["λ = 1540 ÷ 3.5 × 10⁶ (1)", f"λ = {sf(lam2*1000,2)} mm (1)"], "A", f"{sf(lam2*1000,2)} mm"),
     part("Suggest", "A gel is spread on the skin before the probe is placed on it. Suggest why.", 2,
          ["Removes the air gap between the probe and skin (1)", "Air would reflect most of the ultrasound at the surface, so little would enter the body (1)"], "A", "Removes air gap"),
     part("Suggest", "Suggest why ultrasound is used for scanning unborn babies instead of X-rays.", 1, ["Ultrasound is non-ionising and does not damage cells; X-rays are ionising and can cause damage or mutations"], "A", "Non-ionising"),
   ])

# 21 optical fibre HARD
n = 1.50; crit = math.degrees(math.asin(1 / n)); r30 = math.degrees(math.asin(math.sin(math.radians(30)) / n))
PP("Physics", "A-CONTEXT", WV, "HARD", calc=True,
   context="An endoscope lets a doctor look inside the body through a bundle of thin glass fibres. Each fibre has a glass core of refractive index 1.50 surrounded by a cladding of lower refractive index. Diagram: light enters the end of a straight fibre and zig-zags along it, striking the core–cladding boundary at an angle of incidence of 55° each time.",
   parts=[
     part("State", "State two conditions needed for total internal reflection.", 2,
          ["Light travels from a more optically dense to a less dense medium (1)", "The angle of incidence is greater than the critical angle (1)"], "A", "Dense to less dense; i > critical"),
     part("Calculate", "Calculate the critical angle at a glass–air boundary for glass of refractive index 1.50. Use sin c = 1 ÷ n and give your answer to 3 significant figures.", 2,
          ["sin c = 1 ÷ 1.50 = 0.667 (1)", f"c = {sf(crit,3)}° (1)"], "A", f"{sf(crit,3)}°"),
     part("Justify", "Justify whether light striking the boundary at 55° is totally internally reflected, assuming the cladding behaves like air.", 2,
          [f"55° is greater than the critical angle of {sf(crit,3)}° (1)", "So the light is totally internally reflected and stays in the fibre (ECF) (1)"], "A", "Yes, 55° > critical angle"),
     part("Calculate", "A ray in air strikes the flat end of the fibre at an angle of incidence of 30°. Calculate the angle of refraction in the glass. Use n = sin i ÷ sin r and give your answer to 3 significant figures.", 2,
          ["sin r = sin 30° ÷ 1.50 = 0.333 (1)", f"r = {sf(r30,3)}° (1)"], "A", f"{sf(r30,3)}°"),
     part("Annotate", "Describe where on the diagram the angle of incidence at the core–cladding boundary should be labelled.", 1,
          ["Between the incident ray and the normal (a line drawn at 90° to the boundary) at the point where the ray hits the boundary"], "A", "Between ray and normal"),
     part("Suggest", "Suggest why a doctor needs thousands of thin fibres side by side, with their ends in the same arrangement at both ends, to see a clear picture.", 2,
          ["Each fibre carries light from one tiny part of the picture (1)", "Keeping the same arrangement at both ends reassembles the parts in the correct places to form the image (1)"], "A", "Each fibre carries one image point"),
   ])

# 22 earthquake MEDIUM
vP, vS = 6.0, 3.5; dist = 420
tP = dist / vP; tS = dist / vS; dt = tS - tP; d2 = 80 / (1 / vS - 1 / vP)
PP("Physics", "A-CONTEXT", WV, "MEDIUM", calc=True,
   context="An earthquake sends out two types of seismic body wave. P waves travel at 6.0 km/s and S waves at 3.5 km/s through the crust. A seismometer station records both waves. The station is 420 km from the earthquake's focus. Seismologists use the delay between the two waves to find the distance to the focus.",
   parts=[
     part("Select", "Select the wave that is longitudinal. A P waves B S waves C both D neither", 1, ["A (P waves)"], "A", "A"),
     part("Describe", "Describe how the particles of the rock move in an S wave compared with a P wave.", 2,
          ["In an S wave (transverse) particles move at right angles to the direction of travel (1)", "In a P wave (longitudinal) particles vibrate parallel to the direction of travel (1)"], "A", "S transverse; P longitudinal"),
     part("Calculate", "Calculate the time taken by each wave to reach the station. Use time = distance ÷ speed.", 2,
          [f"P: 420 ÷ 6.0 = {I_(tP)} s (1)", f"S: 420 ÷ 3.5 = {I_(tS)} s (1)"], "A", f"P {I_(tP)} s, S {I_(tS)} s"),
     part("Calculate", "Hence calculate the time delay between the arrival of the two waves.", 1, [f"{I_(tS)} − {I_(tP)} = {I_(dt)} s (ECF)"], "A", f"{I_(dt)} s"),
     part("Calculate", "At a second station the delay between the P and S waves is 80 s. Calculate the distance of this station from the focus. Give your answer to 3 significant figures.", 3,
          ["d ÷ 3.5 − d ÷ 6.0 = 80 (1)", "d × (0.2857 − 0.1667) = 80 (1)", f"d = {sf(d2,3)} km (1)"], "A", f"{sf(d2,3)} km"),
     part("Explain", "S waves are not detected on the opposite side of the Earth from an earthquake. Explain why.", 2,
          ["Part of the Earth's core is liquid (1)", "S waves cannot travel through liquids (transverse waves need a solid) (1)"], "A", "Liquid outer core"),
   ])

# 23 lightning EASY
dl = 340 * 6.0; tlight = dl / 3.0e8
PP("Physics", "A-CONTEXT", WV, "EASY", calc=True,
   context="During a thunderstorm a hiker on a hillside sees a flash of lightning. She counts 6.0 seconds before she hears the thunder. The speed of sound in air is 340 m/s and the speed of light is 3.0 × 10⁸ m/s. The hiker moves away from a tall tree and crouches low on the ground.",
   parts=[
     part("Explain", "Explain why the flash is seen before the thunder is heard.", 2,
          ["Light travels at 3.0 × 10⁸ m/s, much faster than sound at 340 m/s (1)", "Both are produced at the same moment, so the light arrives almost instantly and the sound later (1)"], "A", "Light is faster than sound"),
     part("Calculate", "Calculate the distance from the hiker to the lightning. Give your answer in kilometres to 2 significant figures.", 2,
          ["d = vt = 340 × 6.0 (1)", f"d = {sf(dl/1000,2)} km (1)"], "A", f"{sf(dl/1000,2)} km"),
     part("Calculate", "Calculate the time the light takes to reach the hiker. Give your answer in standard form to 2 significant figures.", 2,
          [f"t = d ÷ v = {I_(dl)} ÷ 3.0 × 10⁸ (1)", f"t = {sci(tlight,2)} s (1)"], "A", f"{sci(tlight,2)} s"),
     part("Suggest", "Suggest why tall buildings often have a metal lightning conductor fixed to the top and connected to the ground by a thick copper strip.", 2,
          ["Metal conducts, so the large current from a strike passes safely to earth (1)", "The charge does not pass through the building, avoiding fire or damage (1)"], "A", "Safe path to earth"),
     part("Describe", "Describe the energy transfers that take place in a lightning strike.", 2,
          ["Electrical energy (from the built-up charge) is transferred to light and sound (1)", "Also to thermal energy, heating the air to a very high temperature (1)"], "A", "Electrical to light, sound, heat"),
   ])

# 24 EM spectrum HARD
c = 3.0e8; l1 = c / 2.5e9; l2 = c / 5.0e9
PP("Physics", "A-CONTEXT", WV, "HARD", calc=True,
   context="A home Wi-Fi router sends signals at 2.5 GHz and 5.0 GHz. These are microwaves, part of the electromagnetic spectrum. A microwave oven in the kitchen operates at a similar frequency, and its door has a metal mesh with holes about 2 mm across. All electromagnetic waves travel through a vacuum at 3.0 × 10⁸ m/s.",
   parts=[
     part("Select", "Select the list that has the electromagnetic waves in order of increasing frequency. A radio, microwave, infrared, visible, ultraviolet, X-ray B microwave, radio, infrared, visible, X-ray, ultraviolet C X-ray, ultraviolet, visible, infrared, microwave, radio D visible, infrared, radio, ultraviolet, microwave, X-ray", 1, ["A"], "A", "A"),
     part("Calculate", "Calculate the wavelength of the 2.5 GHz signal. Use c = fλ and give your answer to 2 significant figures.", 2,
          ["λ = 3.0 × 10⁸ ÷ 2.5 × 10⁹ (1)", f"λ = {sf(l1,2)} m (1)"], "A", f"{sf(l1,2)} m"),
     part("Calculate", "Calculate the wavelength of the 5.0 GHz signal and state how it compares with the wavelength of the 2.5 GHz signal.", 2,
          [f"λ = 3.0 × 10⁸ ÷ 5.0 × 10⁹ = {sf(l2,2)} m (1)", "It is half as long (1)"], "A", f"{sf(l2,2)} m, half"),
     part("Explain", "The mesh holes are about 2 mm across. Explain why microwaves cannot escape through the door while you can still see the food through it.", 2,
          ["Microwave wavelength (about 0.12 m) is much larger than the holes, so the waves are reflected and do not pass through (1)", "Visible light wavelength (about 500 nm) is much smaller than the holes, so it passes through (1)"], "A", "Wavelength vs hole size"),
     part("Describe", "Describe how a microwave oven heats food.", 2,
          ["Microwaves are absorbed by water molecules (and fats) in the food (1)", "The molecules gain kinetic energy and vibrate faster, increasing the internal (thermal) energy of the food (1)"], "A", "Absorbed by water"),
     part("Suggest", "Suggest why exposure to microwaves from Wi-Fi is considered less harmful than exposure to X-rays.", 2,
          ["X-rays have a much higher frequency and carry more energy per photon (1)", "X-rays are ionising and can damage cells, whereas Wi-Fi microwaves are non-ionising (1)"], "A", "X-rays are ionising"),
   ])

# ---------------- ELECTRICITY AND MAGNETISM ----------------
# 25 defibrillator HARD
E = 200; tdef = 8.0e-3; V = 1500
Pd = E / tdef; Idef = Pd / V; Qd = Idef * tdef; Rd = V / Idef
PP("Physics", "A-CONTEXT", EM, "HARD", calc=True,
   context="A defibrillator is used on a person whose heart has stopped beating normally. When used on an adult, it delivers 200 J of electrical energy through two pads on the chest in a pulse lasting 8.0 ms. The potential difference across the pads is 1500 V. Before the shock the operator shouts \"Stand clear\", and gel is spread under the pads.",
   parts=[
     part("State", "State the SI unit of electric charge.", 1, ["coulomb (C)"], "A", "coulomb"),
     part("Calculate", "Calculate the power delivered during the pulse. Use P = E ÷ t.", 2,
          ["P = 200 ÷ 8.0 × 10⁻³ (1)", f"P = {I_(Pd)} W (accept 25 kW) (1)"], "A", f"{I_(Pd)} W"),
     part("Calculate", "Calculate the current in the pulse. Use P = IV and give your answer to 2 significant figures.", 2,
          [f"I = P ÷ V = {I_(Pd)} ÷ 1500 (1)", f"I = {sf(Idef,2)} A (1)"], "A", f"{sf(Idef,2)} A"),
     part("Calculate", "Calculate the charge that flows through the chest during the pulse. Use Q = It and give your answer to 2 significant figures.", 2,
          [f"Q = {Idef:.2f} × 8.0 × 10⁻³ (1)", f"Q = {sf(Qd,2)} C (accept 0.14 C if rounded current used) (1)"], "A", f"{sf(Qd,2)} C"),
     part("Calculate", "Calculate the electrical resistance of the path through the chest. Use V = IR and give your answer to 2 significant figures.", 2,
          [f"R = V ÷ I = 1500 ÷ {Idef:.1f} (1)", f"R = {sf(Rd,2)} Ω (accept 88 Ω if I = 17 A used) (1)"], "A", f"{sf(Rd,2)} Ω"),
     part("Suggest", "Suggest why the operator shouts \"Stand clear\" and why gel is spread under the pads.", 2,
          ["Anyone touching the patient could receive a dangerous current/shock (1)", "Gel improves contact so resistance is lower and current passes into the chest, reducing burns (1)"], "A", "Safety; better contact"),
   ])

# 26 fuse EASY
Ih = 1800 / 230
PP("Physics", "A-CONTEXT", EM, "EASY", calc=True,
   context="A hair dryer is rated at 1800 W and is connected to the 230 V mains supply by a plug with a fuse. The manufacturer can fit a 3 A, 5 A or 13 A fuse in the plug. Inside the dryer a heating element warms the air and a small motor turns a fan.",
   parts=[
     part("Calculate", "Calculate the current in the hair dryer when it is working normally. Use P = IV and give your answer to 2 significant figures.", 2,
          ["I = P ÷ V = 1800 ÷ 230 (1)", f"I = {sf(Ih,2)} A (1)"], "A", f"{sf(Ih,2)} A"),
     part("Select", "Select the fuse that should be fitted. A 3 A B 5 A C 13 A", 1, ["C (13 A)"], "A", "C"),
     part("Justify", "Justify your choice in part (b).", 2,
          [f"3 A and 5 A are below the normal current of {sf(Ih,2)} A, so they would blow every time the dryer is used (1)", "13 A is the smallest rating above the working current, so it will blow if a fault makes the current too large (1)"], "A", "Just above working current"),
     part("Explain", "Explain how a fuse protects the hair dryer and the user from a fault.", 2,
          ["If the current is too large the wire in the fuse heats up and melts (1)", "This breaks the circuit and stops the current flowing, preventing overheating or fire (1)"], "A", "Wire melts, breaks circuit"),
     part("Describe", "Describe the useful energy transfers in the hair dryer.", 2,
          ["Electrical energy to thermal energy in the heating element (1)", "Electrical energy to kinetic energy of the fan motor (some wasted as sound) (1)"], "A", "Electrical to heat and kinetic"),
   ])

# 27 series-parallel MEDIUM
R1 = 6.0; Rp = 1 / (1 / 12 + 1 / 4); Rt = R1 + Rp; It = 12 / Rt; Vp = It * Rp; i12 = Vp / 12; i4 = Vp / 4
PP("Physics", "A-CONTEXT", EM, "MEDIUM", calc=True,
   context="An electrician tests part of a lighting circuit. Diagram: a 12 V supply is connected in series with a 6.0 Ω resistor. The resistor is then connected in series to a parallel pair of lamps, one of resistance 12 Ω and one of resistance 4.0 Ω. An ammeter is placed next to the supply. The electrician then connects the complete circuit and records readings.",
   parts=[
     part("Select", "Select the correct statement about the current in a series circuit. A It is shared between the components. B It is the same at every point. C It is greater near the cell. D It is used up by the first component.", 1, ["B"], "A", "B"),
     part("Calculate", "Calculate the combined resistance of the two lamps in parallel. Use 1/R = 1/R₁ + 1/R₂.", 2,
          ["1/R = 1/12 + 1/4 = 1/3 (1)", f"R = {sf(Rp,2)} Ω (1)"], "A", f"{sf(Rp,2)} Ω"),
     part("Calculate", "Calculate the total resistance of the circuit and the reading on the ammeter. Give the current to 2 significant figures.", 3,
          [f"Total R = 6.0 + {Rp:.1f} = {Rt:.1f} Ω (1)", "I = V ÷ R = 12 ÷ 9.0 (1)", f"I = {sf(It,2)} A (1)"], "A", f"{Rt:.1f} Ω; {sf(It,2)} A"),
     part("Calculate", "Calculate the potential difference across the parallel pair of lamps.", 2,
          [f"V = IR = {It:.2f} × {Rp:.1f} (1)", f"V = {sf(Vp,2)} V (accept 12 − 8.0 = 4.0 V) (1)"], "A", f"{sf(Vp,2)} V"),
     part("Calculate", "Calculate the current in each lamp. Give your answers to 2 significant figures.", 2,
          [f"12 Ω lamp: {Vp:.1f} ÷ 12 = {sf(i12,2)} A (1)", f"4.0 Ω lamp: {Vp:.1f} ÷ 4.0 = {sf(i4,2)} A (1)"], "A", f"{sf(i12,2)} A and {sf(i4,2)} A"),
     part("Explain", "Explain why household lamps are connected in parallel rather than in series.", 2,
          ["Each lamp gets the full mains potential difference (1)", "If one lamp fails, the others stay on and each can be switched separately (1)"], "A", "Full voltage; independent"),
   ])

# 28 motor MEDIUM
Pm = 0.50 * 3.0; Pk = 0.90; em = Pk / Pm * 100
PP("Physics", "A-CONTEXT", EM, "MEDIUM", calc=True,
   context="A toy car is driven by a small d.c. motor. Diagram: a rectangular coil lies between a north pole on the left and a south pole on the right. A split-ring commutator connects the coil to a 3.0 V battery through two carbon brushes. At the moment shown, current flows up the page in the near side of the coil.",
   parts=[
     part("Select", "Select the name of the effect that makes the coil turn. A electromagnetic induction B motor effect C thermal expansion D electrolysis", 1, ["B (motor effect)"], "A", "B"),
     part("Annotate", "Use Fleming's left-hand rule to state the direction of the force on the near side of the coil, given that the magnetic field points from left to right across the page and the current points up the page.", 2,
          ["First finger (field) points left to right and second finger (current) points up the page (1)", "Thumb (force) points into the page (1)"], "A", "Into the page"),
     part("Describe", "Describe the job of the split-ring commutator.", 2,
          ["It reverses the direction of the current in the coil every half turn (1)", "So the force on each side of the coil keeps pushing in the same rotational direction and the coil keeps spinning (1)"], "A", "Reverses current each half turn"),
     part("State", "State two ways of making the motor turn faster.", 2,
          ["Increase the current (1)", "Use stronger magnets or more turns on the coil (1)"], "A", "More current, stronger field/turns"),
     part("Calculate", "The motor takes a current of 0.50 A from the 3.0 V battery and gives out 0.90 W of useful kinetic power. Calculate the efficiency of the motor.", 2,
          ["Input power = IV = 0.50 × 3.0 = 1.5 W; efficiency = 0.90 ÷ 1.5 (1)", f"Efficiency = {sf(em,2)}% (1)"], "A", f"{sf(em,2)}%"),
   ])

# 29 transformer HARD
Np = 4600; Vs = 5.0; Ns = Np * Vs / 230; Pout = 5.0 * 2.0; Ip = Pout / 230; Pin = Pout / 0.80
PP("Physics", "A-CONTEXT", EM, "HARD", calc=True,
   context="A phone charger contains a transformer that changes the 230 V mains supply to 5.0 V. The primary coil has 4600 turns of wire wound on a soft iron core. The charger delivers a current of 2.0 A at 5.0 V to the phone. In practice the transformer is not perfectly efficient and the charger gets warm.",
   parts=[
     part("State", "State the type of current that a transformer needs in its primary coil in order to work.", 1, ["Alternating current (a.c.)"], "A", "a.c."),
     part("Describe", "Describe how a transformer produces an output potential difference.", 3,
          ["Alternating current in the primary coil produces a changing magnetic field in the iron core (1)", "The changing field passes through the secondary coil and induces an alternating potential difference in it (1)", "The size depends on the ratio of the number of turns on the two coils (1)"], "A", "Changing field induces voltage"),
     part("Calculate", "Calculate the number of turns on the secondary coil and state whether the transformer is step-up or step-down. Use Vp ÷ Vs = Np ÷ Ns.", 2,
          [f"Ns = 4600 × 5.0 ÷ 230 = {I_(Ns)} turns (1)", "Step-down because Vs is less than Vp (1)"], "A", f"{I_(Ns)} turns, step-down"),
     part("Calculate", "Assuming the transformer is 100% efficient, calculate the current in the primary coil. Give your answer to 2 significant figures.", 3,
          [f"Output power = 5.0 × 2.0 = {I_(Pout)} W (1)", f"Ip = P ÷ Vp = {I_(Pout)} ÷ 230 (1)", f"Ip = {sf(Ip,2)} A (1)"], "A", f"{sf(Ip,2)} A"),
     part("Calculate", "The real transformer is 80% efficient. Calculate the electrical power it takes from the mains.", 2,
          ["Input power = output power ÷ efficiency = 10 ÷ 0.80 (1)", f"Input power = {sf(Pin,3)} W (1)"], "A", f"{sf(Pin,3)} W"),
     part("Explain", "Explain why the real transformer warms up.", 2,
          ["The coils have resistance, so current heats the wire (1)", "Changing magnetic field causes eddy currents in the core, and some flux leaks (energy wasted as thermal energy) (1)"], "A", "Wire heating and eddy currents"),
   ])

# 30 static petrol EASY
Qs = 2.0e-6 * 30
PP("Physics", "A-CONTEXT", EM, "EASY", calc=True,
   context="A petrol tanker delivers fuel to a filling station. As petrol rushes through the pipes it rubs against the pipe walls and the tanker can build up a static charge. Before unloading, the driver attaches a thick metal wire from the tanker to the ground. Petrol vapour in the air can be ignited by a spark.",
   parts=[
     part("State", "State the particles that move when an insulator becomes charged by friction.", 1, ["Electrons"], "A", "Electrons"),
     part("Explain", "Explain how a plastic rod becomes negatively charged when it is rubbed with a cloth.", 2,
          ["Electrons are transferred from the cloth to the rod by friction (1)", "The rod gains extra electrons, so it has a net negative charge (1)"], "A", "Gains electrons"),
     part("Explain", "Explain why the driver connects the tanker to the ground with a metal wire.", 2,
          ["The metal wire conducts, letting charge flow safely to earth so the tanker cannot build up a high potential difference (1)", "This prevents a spark that could ignite the petrol vapour (1)"], "A", "Earthing prevents sparks"),
     part("Suggest", "A driver gets a small shock touching the metal door of a car after sliding across the plastic seat. Suggest why this happens.", 2,
          ["Friction charges the driver (electrons transfer) (1)", "Charge flows through the driver to the metal door when touched, giving a shock (1)"], "A", "Charge flows to the door"),
     part("Calculate", "While the tanker is being filled, a current of 2.0 μA flows onto it for 30 s. Calculate the charge gained. Use Q = It.", 2,
          ["Q = 2.0 × 10⁻⁶ × 30 (1)", f"Q = {sci(Qs,2)} C (1)"], "A", f"{sci(Qs,2)} C"),
   ])

# ---------------- ATOMIC PHYSICS AND SPACE ----------------
# 31 radon MEDIUM
A0 = 400; hl = 3.8
a4 = A0 / 2 ** 4; t5 = 5 * hl
PP("Physics", "A-CONTEXT", AT, "MEDIUM", calc=True,
   context="Radon-222 is a radioactive gas that seeps from the ground into basements. It has a half-life of 3.8 days and decays by emitting an alpha particle to form polonium. A sealed basement has a radon activity of 400 Bq per cubic metre at the start of a test, and the radon is not replaced. The nucleus of radon-222 has atomic number 86.",
   parts=[
     part("State", "State what an alpha particle is.", 1, ["A helium nucleus (2 protons and 2 neutrons)"], "A", "Helium nucleus"),
     part("Determine", "Determine the mass number and atomic number of the polonium nucleus formed in the decay of radon-222.", 2,
          ["Mass number 222 − 4 = 218 (1)", "Atomic number 86 − 2 = 84 (1)"], "A", "218 and 84"),
     part("Explain", "Explain why radon is more dangerous when it is breathed in than when it is outside the body.", 2,
          ["Alpha particles are strongly ionising (1)", "Outside, they are stopped by skin or a few cm of air; inside the lungs they hit living tissue directly and can damage cells (1)"], "A", "Strong ionisation inside lungs"),
     part("Calculate", "Calculate the activity after 15.2 days.", 2,
          ["15.2 ÷ 3.8 = 4 half-lives (1)", f"400 ÷ 2⁴ = {I_(a4)} Bq per cubic metre (1)"], "A", f"{I_(a4)} Bq/m³"),
     part("Calculate", "Calculate how long it takes for the activity to fall to 12.5 Bq per cubic metre.", 2,
          ["400 → 200 → 100 → 50 → 25 → 12.5 gives 5 half-lives (1)", f"t = 5 × 3.8 = {sf(t5,3)} days (1)"], "A", f"{sf(t5,3)} days"),
     part("Suggest", "Suggest one way to reduce the radon concentration in a basement.", 1, ["Improve ventilation (air bricks, fans) / seal cracks in the floor"], "A", "Ventilation"),
   ])

# 32 smoke detector EASY
frac = 0.5 ** (10 / 432) * 100
PP("Physics", "A-CONTEXT", AT, "EASY", calc=True,
   context="A smoke detector contains a tiny sample of americium-241, which has a half-life of 432 years. The source emits radiation that ionises the air in a small chamber so that a small current flows. If smoke enters the chamber the current changes and an alarm sounds.",
   parts=[
     part("Select", "Select the type of radiation emitted by the americium source. A alpha B beta C gamma D X-rays", 1, ["A (alpha)"], "A", "A"),
     part("Justify", "Justify why this type of radiation is suitable and safe for use in a smoke detector.", 2,
          ["Alpha is strongly ionising, so it makes enough ions in the air to produce a current (1)", "It has a short range and is stopped by the case or a few cm of air, so it is safe for users (1)"], "A", "Strong ionisation; short range"),
     part("Describe", "Describe how the detector responds when smoke particles enter the chamber.", 2,
          ["Smoke particles absorb the alpha particles or attach to the ions (1)", "So fewer ions reach the electrodes, the current falls and the alarm is triggered (1)"], "A", "Current falls"),
     part("Explain", "Explain why a gamma source would be unsuitable.", 1, ["Gamma is weakly ionising so would make too few ions and it would pass through the case and out of the detector, a hazard"], "A", "Weakly ionising"),
     part("Explain", "Explain why a half-life of 432 years is suitable for a smoke detector.", 2,
          ["Half-life is very long compared to the detector's life (about 10 years) (1)", "So the activity stays almost constant and the detector keeps working without replacing the source (1)"], "A", "Long half-life"),
     part("Calculate", "Calculate the percentage of the original activity left after 10 years. Give your answer to 2 significant figures.", 2,
          ["Fraction = 0.5^(10 ÷ 432) (1)", f"= {sf(frac,2)}% (1)"], "A", f"{sf(frac,2)}%"),
   ])

# 33 Tc-99m HARD
a18 = 600 / 2 ** 3; nh = math.log2(20); t5p = 6.0 * nh
PP("Physics", "A-CONTEXT", AT, "HARD", calc=True,
   context="Doctors inject a radioactive tracer into a patient and image the body with a gamma camera. Table: Isotope | Radiation | Half-life | A Polonium-210 | alpha | 138 days | B Technetium-99m | gamma | 6.0 hours | C Strontium-90 | beta | 29 years | D Iodine-131 | beta and gamma | 8 days. A patient is injected with 600 MBq (megabecquerels) of the chosen isotope at 08:00.",
   parts=[
     part("State", "State what is meant by half-life.", 1, ["Time for the activity (or number of undecayed nuclei) of a sample to fall to half its original value"], "A", "Time to halve"),
     part("Select", "Select the isotope in the table that is most suitable as a tracer for imaging.", 1, ["B (technetium-99m)"], "A", "B"),
     part("Justify", "Justify your choice in part (b), including why one of the other isotopes is unsuitable.", 2,
          ["Emits gamma, which passes out of the body to be detected, and short half-life 6.0 h means the activity (and dose) falls quickly (1)", "Any one: alpha cannot leave the body and is very damaging (A); beta long half-life (C or D) leaves the patient radioactive for years or days (1)"], "A", "Gamma, short half-life"),
     part("Calculate", "Calculate the activity remaining 18 hours after injection (at 02:00 the next day).", 2,
          ["18 ÷ 6.0 = 3 half-lives (1)", f"600 ÷ 2³ = {I_(a18)} MBq (1)"], "A", f"{I_(a18)} MBq"),
     part("Describe", "Describe the shape of a graph of activity against time for this isotope.", 2,
          ["A curve that falls from 600 MBq and gets less steep (exponential decay) (1)", "The activity halves in each equal time interval of 6.0 hours and approaches but never reaches zero (1)"], "A", "Exponential decay curve"),
     part("Calculate", "Calculate how long it takes for the activity to fall to 5% of its original value. Give your answer in hours to 2 significant figures.", 3,
          ["Need fraction 0.05, i.e. 2ⁿ = 20 (1)", f"n = log 20 ÷ log 2 = {sf(nh,3)} half-lives (1)", f"t = {sf(nh,3)} × 6.0 = {sf(t5p,2)} hours (1)"], "A", f"{sf(t5p,2)} hours"),
   ])

# 34 orbit MEDIUM
r = 3.8e6; Tp = 7100; circ = 2 * math.pi * r; vo = circ / Tp; sg = 2.2e11 / 3.0e8
PP("Physics", "A-CONTEXT", AT, "MEDIUM", calc=True,
   context="A space probe orbits Mars in a circular path of radius 3.8 × 10⁶ m measured from the centre of the planet. It takes 7100 s to complete one orbit. The probe sends radio signals to Earth, which at this moment is 2.2 × 10¹¹ m away. Radio waves travel at 3.0 × 10⁸ m/s.",
   parts=[
     part("State", "State the force that keeps the probe in orbit around Mars.", 1, ["Gravitational attraction (force) of Mars on the probe"], "A", "Gravity"),
     part("Calculate", "Calculate the distance the probe travels in one orbit. Use circumference = 2πr and give your answer to 2 significant figures.", 2,
          ["2 × π × 3.8 × 10⁶ (1)", f"= {sci(circ,2)} m (1)"], "A", f"{sci(circ,2)} m"),
     part("Calculate", "Calculate the orbital speed of the probe in km/s to 2 significant figures.", 2,
          [f"v = distance ÷ time = {circ:.3e} ÷ 7100 (1)", f"v = {sf(vo/1000,2)} km/s (1)"], "A", f"{sf(vo/1000,2)} km/s"),
     part("Explain", "The probe orbits at constant speed but its velocity is changing. Explain why.", 2,
          ["Velocity is a vector with direction as well as size (1)", "The direction of motion keeps changing as it goes round, so the velocity changes (it is accelerating towards the centre) (1)"], "A", "Direction changes"),
     part("Suggest", "A second probe orbits at a larger radius. Suggest whether its orbital period is longer or shorter and give two reasons.", 2,
          ["Longer (1)", "Any two: weaker gravity so lower speed; longer circumference to travel; (1 for both reasons)"], "A", "Longer period"),
     part("Calculate", "Calculate how long a radio signal takes to reach Earth. Give your answer in minutes to 2 significant figures.", 2,
          [f"t = d ÷ v = 2.2 × 10¹¹ ÷ 3.0 × 10⁸ = {I_(sg)} s (1)", f"t = {sf(sg/60,2)} minutes (1)"], "A", f"{sf(sg/60,2)} minutes"),
   ])

# 35 star EASY
dly = 8.6 * 9.46e15; ts = 1.5e11 / 3.0e8
PP("Physics", "A-CONTEXT", AT, "EASY", calc=True,
   context="The Sun has been shining for about 4.6 billion years. Its energy comes from nuclear reactions in its core where hydrogen is turned into helium. The nearest bright star, Sirius, is 8.6 light-years away. One light-year is 9.46 × 10¹⁵ m. The Earth is 1.5 × 10¹¹ m from the Sun and light travels at 3.0 × 10⁸ m/s.",
   parts=[
     part("Select", "Select the process that powers the Sun. A nuclear fission B nuclear fusion C burning of fuel D radioactive decay", 1, ["B (nuclear fusion)"], "A", "B"),
     part("Describe", "Describe what happens to the nuclei in nuclear fusion.", 2,
          ["Light nuclei (hydrogen) join together to form a heavier nucleus (helium) (1)", "Some mass is converted to a large amount of energy released (1)"], "A", "Nuclei join, releasing energy"),
     part("Select", "Select the correct sequence for the future of the Sun. A main sequence, red giant, white dwarf B main sequence, supernova, black hole C red giant, main sequence, neutron star D white dwarf, red giant, main sequence", 1, ["A"], "A", "A"),
     part("State", "State the property of a star that decides whether it ends as a white dwarf or as a neutron star or black hole.", 1, ["Its mass"], "A", "Mass"),
     part("Calculate", "Calculate the distance to Sirius in metres. Give your answer to 2 significant figures.", 2,
          ["8.6 × 9.46 × 10¹⁵ (1)", f"= {sci(dly,2)} m (1)"], "A", f"{sci(dly,2)} m"),
     part("Calculate", "Calculate the time that light from the Sun takes to reach Earth, in minutes to 2 significant figures.", 2,
          [f"t = d ÷ v = 1.5 × 10¹¹ ÷ 3.0 × 10⁸ = {I_(ts)} s (1)", f"t = {sf(ts/60,2)} minutes (1)"], "A", f"{sf(ts/60,2)} minutes"),
   ])

# 36 redshift HARD
lab = 656; obs = 667; z = (obs - lab) / lab; vg = 3.0e8 * z; H0 = 2.3e-18; dgal = vg / H0
PP("Physics", "A-CONTEXT", AT, "HARD", calc=True,
   context="An astronomer studies the light from a distant galaxy. In the laboratory a hydrogen line has a wavelength of 656 nm. In the spectrum of the galaxy the same line is at 667 nm. Diagram: two spectra are drawn one above the other, each a coloured band with one dark line. Use c = 3.0 × 10⁸ m/s. Hubble's constant is H₀ = 2.3 × 10⁻¹⁸ per second, in v = H₀d.",
   parts=[
     part("Select", "Select what the shift of the line to a longer wavelength shows about the galaxy. A It is moving towards us. B It is moving away from us. C It is at rest. D It is hotter than the Sun.", 1, ["B"], "A", "B"),
     part("Annotate", "Describe where on the diagram the dark line in the galaxy's spectrum appears compared with the laboratory spectrum.", 2,
          ["Further towards the red end of the spectrum (1)", "Shifted to the right of the laboratory line if red is on the right (1)"], "A", "Shifted towards red"),
     part("Calculate", "Calculate the red-shift z = (observed wavelength − laboratory wavelength) ÷ laboratory wavelength. Give your answer to 2 significant figures.", 2,
          ["z = (667 − 656) ÷ 656 (1)", f"z = {sf(z,2)} (1)"], "A", f"{sf(z,2)}"),
     part("Calculate", "Use v = cz to calculate the speed of the galaxy. Give your answer in m/s to 2 significant figures.", 2,
          [f"v = 3.0 × 10⁸ × {z:.4f} (1)", f"v = {sci(vg,2)} m/s (1)"], "A", f"{sci(vg,2)} m/s"),
     part("Calculate", "Use v = H₀d to calculate the distance to the galaxy. Give your answer in metres to 2 significant figures.", 2,
          [f"d = v ÷ H₀ = {vg:.3e} ÷ 2.3 × 10⁻¹⁸ (1)", f"d = {sci(dgal,2)} m (1)"], "A", f"{sci(dgal,2)} m"),
     part("Explain", "Explain how the observation that most galaxies are red-shifted, and more distant galaxies show larger red-shifts, supports the Big Bang theory.", 3,
          ["Red-shift shows nearly all galaxies are moving away from us (1)", "Larger red-shift for more distant galaxies means the universe is expanding (1)", "So in the past everything was closer together and the universe began from a very small, hot, dense point (1)"], "A", "Expanding universe from a point"),
   ])

write("pp-physics-a.json")
