import math
from common import *
S = "Physics"
g = 10

# ---- Forces and motion ----
T = "Forces and motion"
add(S, T, "Speed", "EASY", 2, "A cyclist travels 4.5 km in 15 minutes. Calculate her average speed in m/s.",
    ["BP1 (1): 4500 m ÷ 900 s", "BP2 (1): 5 m/s"], "5 m/s", command=["Calculate"], criterion="A", qtype="SHORT")
add(S, T, "Speed", "MEDIUM", 4, "A car accelerates uniformly from 8 m/s to 26 m/s in 6.0 s.\n(a) Calculate the acceleration. [2]\n(b) Calculate the distance travelled in this time. [2]",
    ["(a) BP1 (1): a = (26 − 8)/6", "BP2 (1): 3.0 m/s²", f"(b) BP1 (1): s = ½(8 + 26) × 6", "BP2 (1): 102 m"], "(a) 3.0 m/s²  (b) 102 m", command=["Calculate"], criterion="A")
add(S, T, "Newton's laws", "EASY", 3, "A 1200 kg car experiences a resultant force of 3000 N.\n(a) Calculate its acceleration. [2]\n(b) State the direction of the acceleration. [1]",
    ["(a) BP1 (1): a = F/m = 3000/1200", "BP2 (1): 2.5 m/s²", "(b) BP1 (1): same direction as the resultant force"], "(a) 2.5 m/s²  (b) same as force", command=["Calculate", "State"], criterion="A")
add(S, T, "Newton's laws", "MEDIUM", 4, "A parachutist of mass 70 kg falls at a constant speed.\n(a) State the size of the air resistance. Assume g = 10 N/kg. [2]\n(b) The parachute opens and the air resistance becomes 1100 N. Calculate the initial acceleration and state its direction. [2]",
    ["(a) BP1 (1): balanced forces (constant speed)", "BP2 (1): equals weight = 700 N", "(b) BP1 (1): resultant = 1100 − 700 = 400 N, a = 400/70 = 5.7 m/s²", "BP2 (1): upward"], "(a) 700 N  (b) 5.7 m/s² upward", command=["State", "Calculate"], criterion="A")
add(S, T, "Motion graphs", "MEDIUM", 5, "A speed–time graph for a lift is: 0–4 s straight line from 0 to 2.0 m/s, 4–12 s constant 2.0 m/s, 12–15 s straight line down to 0.\n(a) Calculate the acceleration during the first 4 s. [2]\n(b) Calculate the total distance travelled. [3]",
    ["(a) BP1 (1): a = 2.0/4", "BP2 (1): 0.5 m/s²", "(b) BP1 (1): area of trapezium: ½(8 + 15) × 2.0", "BP2 (1): 23 m", "BP3 (1): trapezium: parallel sides 8 s and 15 s identified"], "(a) 0.5 m/s²  (b) 23 m", command=["Calculate"], criterion="A")
add(S, T, "Moments", "MEDIUM", 4, "A uniform 2.0 m plank is pivoted at its centre. A 300 N child sits 0.8 m left of the pivot. Where must a 240 N child sit on the right for it to balance?",
    ["BP1 (1): clockwise moment = anticlockwise moment", "BP2 (1): 300 × 0.8 = 240 × d", "BP3 (1): d = 1.0 m", "BP4 (1): on the opposite side"], "1.0 m right of pivot", command=["Calculate"], criterion="A")
add(S, T, "Pressure", "MEDIUM", 3, "A box weighing 600 N rests on a floor. Its base is 0.5 m by 0.4 m. Calculate the pressure it exerts.",
    ["BP1 (1): area 0.2 m²", "BP2 (1): p = F/A = 600/0.2", "BP3 (1): 3000 Pa"], "3000 Pa", command=["Calculate"], criterion="A")
add(S, T, "Investigating motion", "HARD", 8, "A student investigates how the mass of a trolley affects its acceleration down a ramp, using light gates and a timer.\n(a) State the independent, dependent and one control variable. [3]\n(b) Describe a method that would give reliable data. [3]\n(c) The results show acceleration is roughly the same for all masses. Explain this using forces. [2]",
    ["(a) BP1 (1): IV = mass of trolley", "BP2 (1): DV = acceleration (or time between gates)", "BP3 (1): CV = ramp angle / surface / distance between gates (any one)",
     "(b) BP1 (1): at least five masses added in equal steps", "BP2 (1): repeat each and average", "BP3 (1): release from the same point with the same method",
     "(c) BP1 (1): the force down the slope is proportional to mass", "BP2 (1): so acceleration = F/m stays the same when both scale equally"],
    "see mark scheme", command=["State", "Describe", "Explain"], criterion="B")

# ---- Energy ----
T = "Energy and work"
add(S, T, "Kinetic and gravitational energy", "EASY", 2, "A 2.0 kg ball is moving at 6.0 m/s. Calculate its kinetic energy.",
    ["BP1 (1): ½ × 2.0 × 6.0²", "BP2 (1): 36 J"], "36 J", command=["Calculate"], criterion="A", qtype="SHORT")
add(S, T, "Kinetic and gravitational energy", "MEDIUM", 4, "A 0.5 kg ball is dropped from 20 m. Ignore air resistance (g = 10 N/kg).\n(a) Calculate its gravitational potential energy at the start. [2]\n(b) Calculate its speed just before it hits the ground. [2]",
    ["(a) BP1 (1): mgh = 0.5 × 10 × 20", "BP2 (1): 100 J", "(b) BP1 (1): ½mv² = 100", f"BP2 (1): v = √400 = 20 m/s"], "(a) 100 J  (b) 20 m/s", command=["Calculate"], criterion="A")
add(S, T, "Work and power", "MEDIUM", 4, "A motor lifts a 40 kg load through 12 m in 8.0 s (g = 10 N/kg).\n(a) Calculate the work done. [2]\n(b) Calculate the power output. [2]",
    ["(a) BP1 (1): 40 × 10 × 12", "BP2 (1): 4800 J", "(b) BP1 (1): 4800/8.0", "BP2 (1): 600 W"], "(a) 4800 J  (b) 600 W", command=["Calculate"], criterion="A")
add(S, T, "Efficiency", "MEDIUM", 3, "A kettle takes 240 kJ of electrical energy and transfers 204 kJ to the water. Calculate its efficiency and state where the remainder goes.",
    ["BP1 (1): 204/240 × 100", "BP2 (1): 85%", "BP3 (1): wasted as heat to surroundings/kettle"], "85%", command=["Calculate", "State"], criterion="A")
add(S, T, "Energy resources", "MEDIUM", 4, "Evaluate the use of solar panels compared with a coal power station to generate electricity for a town.",
    ["BP1 (1): solar - renewable, no CO₂ during operation", "BP2 (1): solar - depends on weather/daylight, needs storage", "BP3 (1): coal - reliable, high output on demand", "BP4 (1): coal - non-renewable, pollution and CO₂ - reasoned conclusion"], "balanced evaluation", command=["Evaluate"], criterion="C")

# ---- Thermal ----
T = "Thermal physics"
Q = 2.0 * 4200 * 35
add(S, T, "Specific heat capacity", "MEDIUM", 3, "How much energy is needed to heat 2.0 kg of water from 15°C to 50°C? (c = 4200 J/kg°C)",
    ["BP1 (1): Q = mcΔθ = 2.0 × 4200 × 35", f"BP2 (1): {fmt(Q)} J"], f"{fmt(Q)} J", command=["Calculate"], criterion="A")
add(S, T, "Specific heat capacity", "HARD", 6, "A student heats a 0.80 kg aluminium block with a 60 W heater. The temperature rises from 20°C to 45°C in 5.0 minutes.\n(a) Calculate the energy supplied. [2]\n(b) Calculate the specific heat capacity of aluminium from the data. [2]\n(c) The accepted value is 900 J/kg°C. Suggest two reasons for any difference. [2]",
    ["(a) BP1 (1): E = Pt = 60 × 300", "BP2 (1): 18 000 J", "(b) BP1 (1): c = E/(mΔθ) = 18000/(0.80 × 25)", "BP2 (1): 900 J/kg°C", "(c) BP1 (1): energy lost to surroundings", "BP2 (1): block not insulated / thermometer not in good contact"],
    "(a) 18 000 J  (b) 900 J/kg°C", command=["Calculate", "Suggest"], criterion="B")
add(S, T, "States of matter", "EASY", 3, "Describe the arrangement and movement of particles in a gas.",
    ["BP1 (1): far apart", "BP2 (1): random motion", "BP3 (1): move fast / high energy / collide with walls"], "far apart, random, fast", command=["Describe"], criterion="A", qtype="SHORT")
add(S, T, "Heat transfer", "MEDIUM", 4, "Explain why a metal spoon in hot soup feels hotter than a plastic spoon, and why the soup cools faster in a wide shallow bowl than a deep narrow one.",
    ["BP1 (1): metal is a good conductor", "BP2 (1): vibrating particles/free electrons transfer energy quickly", "BP3 (1): wider surface area exposed", "BP4 (1): more evaporation/convection loss"], "see mark scheme", command=["Explain"], criterion="C")

# ---- Waves ----
T = "Waves, light and sound"
add(S, T, "Wave equation", "EASY", 3, "A wave has frequency 50 Hz and wavelength 6.0 m. Calculate its speed.",
    ["BP1 (1): v = fλ", "BP2 (1): 50 × 6.0", "BP3 (1): 300 m/s"], "300 m/s", command=["Calculate"], criterion="A", qtype="SHORT")
add(S, T, "Wave equation", "MEDIUM", 4, "Sound travels at 340 m/s in air. A student hears an echo 1.5 s after clapping in front of a wall. How far away is the wall?",
    ["BP1 (1): total distance = 340 × 1.5", "BP2 (1): 510 m", "BP3 (1): divide by 2", "BP4 (1): 255 m"], "255 m", command=["Calculate"], criterion="D")
add(S, T, "Reflection and refraction", "MEDIUM", 4, "A ray of light enters a glass block at 40° to the normal and refracts to 25°.\n(a) Calculate the refractive index of the glass. [2]\n(b) State what happens to the speed of light inside the glass. [1]\n(c) State the angle of reflection if the ray had instead reflected at the surface. [1]",
    ["(a) BP1 (1): n = sin 40°/sin 25°", f"BP2 (1): {fmt(math.sin(math.radians(40))/math.sin(math.radians(25)), dp=2)}", "(b) BP1 (1): it decreases", "(c) BP1 (1): 40°"], f"(a) {fmt(math.sin(math.radians(40))/math.sin(math.radians(25)), dp=2)}", calc=True, command=["Calculate", "State"], criterion="A")
add(S, T, "Electromagnetic spectrum", "EASY", 3, "List the following in order of increasing wavelength: radio, X-ray, visible light, microwave.",
    ["BP1 (1): X-ray", "BP2 (1): visible light, microwave", "BP3 (1): radio last"], "X-ray, visible, microwave, radio", command=["List"], criterion="A", qtype="SHORT")
add(S, T, "Waves investigation", "HARD", 8, "A student wants to find how the length of a stretched string affects the frequency of the note it produces.\n(a) Identify the IV, DV and two controlled variables. [4]\n(b) Describe how the frequency can be measured. [2]\n(c) The student plots frequency against 1/length and obtains a straight line through the origin. State the relationship between frequency and length. [2]",
    ["(a) BP1 (1): IV = string length", "BP2 (1): DV = frequency", "BP3 (1): CV = tension", "BP4 (1): CV = type/thickness of string", "(b) BP1 (1): use a signal generator / microphone and oscilloscope or phone app", "BP2 (1): read the frequency from the screen/period of trace", "(c) BP1 (1): frequency is inversely proportional to length", "BP2 (1): f ∝ 1/L"],
    "f ∝ 1/L", command=["Identify", "Describe", "State"], criterion="B")

# ---- Electricity ----
T = "Electricity and magnetism"
add(S, T, "Ohm's law", "EASY", 2, "A resistor has a voltage of 12 V and a current of 0.40 A. Calculate its resistance.",
    ["BP1 (1): R = V/I = 12/0.40", "BP2 (1): 30 Ω"], "30 Ω", command=["Calculate"], criterion="A", qtype="SHORT")
add(S, T, "Series and parallel", "MEDIUM", 5, "Two resistors of 6 Ω and 12 Ω are connected in parallel across a 12 V supply.\n(a) Calculate the combined resistance. [2]\n(b) Calculate the total current. [2]\n(c) State the voltage across the 6 Ω resistor. [1]",
    ["(a) BP1 (1): 1/R = 1/6 + 1/12 = 3/12", "BP2 (1): 4 Ω", "(b) BP1 (1): I = 12/4", "BP2 (1): 3 A", "(c) BP1 (1): 12 V"], "(a) 4 Ω  (b) 3 A  (c) 12 V", command=["Calculate", "State"], criterion="A")
add(S, T, "Electrical power", "MEDIUM", 4, "A 2.0 kW heater runs for 3 hours on a 230 V supply.\n(a) Calculate the current. [2]\n(b) Calculate the energy used in kWh and the cost at $0.18 per kWh. [2]",
    ["(a) BP1 (1): I = P/V = 2000/230", f"BP2 (1): {fmt(2000/230, dp=1)} A", "(b) BP1 (1): 2.0 × 3 = 6 kWh", "BP2 (1): $1.08"], f"(a) {fmt(2000/230, dp=1)} A  (b) 6 kWh, $1.08", command=["Calculate"], criterion="D")
add(S, T, "Circuits", "MEDIUM", 3, "Explain why a household circuit has a fuse and why it is fitted in the live wire.",
    ["BP1 (1): fuse melts if current is too high", "BP2 (1): breaks the circuit and prevents overheating/fire", "BP3 (1): live wire carries the dangerous voltage so appliance is isolated"], "see mark scheme", command=["Explain"], criterion="C")
add(S, T, "Magnetism", "EASY", 3, "State two differences between a permanent magnet and an electromagnet.",
    ["BP1 (1): electromagnet can be switched on/off", "BP2 (1): strength can be changed with current/turns/core", "BP3 (1): permanent magnet has constant strength (max 2 marks)"], "see mark scheme", command=["State"], criterion="A", qtype="SHORT")
add(S, T, "Electromagnetic induction", "HARD", 4, "A bar magnet is pushed into a coil connected to a galvanometer. State and explain what happens (a) when the magnet is moved in quickly (b) when the magnet is held still inside the coil.",
    ["(a) BP1 (1): the needle deflects", "BP2 (1): changing magnetic field induces a voltage", "(b) BP1 (1): no deflection", "BP2 (1): no change in field so no induced voltage"], "see mark scheme", command=["State", "Explain"], criterion="C")
add(S, T, "Investigating resistance", "HARD", 8, "A student investigates how the length of a wire affects its resistance.\n(a) State the IV, DV and two CVs. [4]\n(b) Describe how resistance is calculated from measurements. [2]\n(c) State and justify the expected shape of the graph of resistance against length. [2]",
    ["(a) BP1 (1): IV = length", "BP2 (1): DV = resistance (or current/voltage)", "BP3 (1): CV = wire material", "BP4 (1): CV = cross-sectional area / temperature", "(b) BP1 (1): measure V and I with voltmeter and ammeter", "BP2 (1): R = V/I", "(c) BP1 (1): straight line through the origin", "BP2 (1): resistance is directly proportional to length"],
    "R ∝ L", command=["State", "Describe", "Justify"], criterion="B")

# ---- Atomic & Space ----
T = "Atomic physics and space"
add(S, T, "Atomic structure", "EASY", 3, "An atom of carbon-14 has 6 protons. State the number of neutrons and electrons in a neutral atom.",
    ["BP1 (1): neutrons 14 − 6 = 8", "BP2 (1): electrons 6", "BP3 (1): neutral so equal to protons"], "8 neutrons, 6 electrons", command=["State"], criterion="A", qtype="SHORT")
add(S, T, "Radioactive decay", "MEDIUM", 4, "A sample has a half-life of 6 hours and an initial activity of 640 counts/min. Calculate the activity after 24 hours.",
    ["BP1 (1): 24/6 = 4 half-lives", "BP2 (1): 640 ÷ 2⁴", "BP3 (1): 40 counts/min", "BP4 (1): method of halving shown"], "40 counts/min", command=["Calculate"], criterion="A")
add(S, T, "Radioactive decay", "MEDIUM", 3, "Compare alpha, beta and gamma radiation in terms of penetration.",
    ["BP1 (1): alpha stopped by paper/skin", "BP2 (1): beta stopped by thin aluminium", "BP3 (1): gamma reduced by thick lead/concrete"], "see mark scheme", command=["Compare"], criterion="C")
add(S, T, "Nuclear energy", "HARD", 5, "Evaluate the use of nuclear fission to generate electricity.",
    ["BP1 (1): advantage - no CO₂ during operation", "BP2 (1): advantage - large energy from small fuel", "BP3 (1): disadvantage - radioactive waste", "BP4 (1): disadvantage - accident risk", "BP5 (1): reasoned judgement"], "balanced evaluation", command=["Evaluate"], criterion="C")
add(S, T, "The solar system", "EASY", 3, "State two reasons why a year on Mercury is shorter than a year on Earth.",
    ["BP1 (1): Mercury is closer to the Sun", "BP2 (1): shorter orbit distance", "BP3 (1): higher orbital speed (max 2 marks)"], "closer, shorter orbit", command=["State"], criterion="A", qtype="SHORT")
add(S, T, "The universe", "MEDIUM", 4, "Describe the evidence from red-shift that the universe is expanding.",
    ["BP1 (1): light from distant galaxies shifted to longer wavelengths", "BP2 (1): galaxies moving away", "BP3 (1): further galaxies have larger red-shift", "BP4 (1): so faster recession - universe expanding"], "see mark scheme", command=["Describe"], criterion="C")

# ---- MCQ bank ----
def mcq(topic, sub, diff, q, opts, ans, why):
    add(S, topic, sub, diff, 1, q, [f"BP1 (1): {ans}"], ans, qtype="MCQ", options=opts, explanation=why, criterion="A", command=["Select"])
mcq("Forces and motion", "Newton's laws", "EASY", "Which unit is used to measure force?", ["A. kg", "B. N", "C. J", "D. W"], "B", "The newton (N) is the unit of force.")
mcq("Energy and work", "Power", "EASY", "Power is defined as", ["A. force × distance", "B. work done ÷ time", "C. energy × time", "D. mass × acceleration"], "B", "P = W/t.")
mcq("Waves, light and sound", "Sound", "EASY", "Sound cannot travel through", ["A. water", "B. steel", "C. a vacuum", "D. air"], "C", "Sound needs particles.")
mcq("Electricity and magnetism", "Circuits", "MEDIUM", "Three identical bulbs are in series. One bulb is removed. What happens to the other two?", ["A. brighter", "B. same", "C. go out", "D. dimmer"], "C", "The circuit is broken.")
mcq("Thermal physics", "Heat transfer", "MEDIUM", "Which method of heat transfer cannot occur in a vacuum?", ["A. radiation", "B. conduction", "C. infrared", "D. none of these"], "B", "Conduction needs particles.")
mcq("Atomic physics and space", "Radioactive decay", "MEDIUM", "A radioactive source has a half-life of 3 days. What fraction remains after 9 days?", ["A. 1/2", "B. 1/4", "C. 1/6", "D. 1/8"], "D", "3 half-lives → 1/2³ = 1/8.")
mcq("Forces and motion", "Moments", "MEDIUM", "Increasing the distance from the pivot at which a force is applied will", ["A. decrease the moment", "B. increase the moment", "C. not change the moment", "D. make the force zero"], "B", "Moment = force × distance.")
mcq("Energy and work", "Efficiency", "HARD", "A machine takes in 500 J and has an efficiency of 0.60. How much useful energy does it give out?", ["A. 200 J", "B. 300 J", "C. 500 J", "D. 833 J"], "B", "0.60 × 500 = 300 J.")
