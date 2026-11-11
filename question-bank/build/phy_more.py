import math
from common import *
S = "Physics"

def q(topic, sub, diff, marks, text, ms, ans, cmd, crit="A", qt="STRUCTURED", calc=False):
    add(S, topic, sub, diff, marks, text, ms, ans, qtype=qt, command=cmd, criterion=crit, calc=calc)

F_ = "Forces and motion"
q(F_, "Density", "EASY", 3, "A block has mass 480 g and dimensions 8.0 cm × 5.0 cm × 3.0 cm. Calculate its density in g/cm³.", ["BP1 (1): V = 120 cm³", "BP2 (1): ρ = m/V = 480/120", "BP3 (1): 4.0 g/cm³"], "4.0 g/cm³", ["Calculate"])
q(F_, "Density", "HARD", 5, "A student finds the density of an irregular stone using a balance and a measuring cylinder containing 50 cm³ of water. The stone has mass 132 g and the water level rises to 100 cm³.\n(a) Calculate the density. [3]\n(b) Describe one way to improve the accuracy of the volume measurement. [2]",
  ["(a) BP1 (1): V = 50 cm³", "BP2 (1): 132/50", "BP3 (1): 2.64 g/cm³", "(b) BP1 (1): use a displacement (eureka) can / smaller measuring cylinder", "BP2 (1): read at eye level at the bottom of the meniscus"], "2.64 g/cm³", ["Calculate", "Describe"], "B")
q(F_, "Hooke's law", "MEDIUM", 4, "A spring has original length 12 cm. A force of 6.0 N extends it to 15 cm (within its limit of proportionality).\n(a) Calculate the spring constant in N/cm. [2]\n(b) Calculate the length when the force is 10 N. [2]",
  ["(a) BP1 (1): extension 3 cm", "BP2 (1): k = 6/3 = 2.0 N/cm", "(b) BP1 (1): extension = 10/2 = 5 cm", "BP2 (1): length 17 cm"], "(a) 2.0 N/cm  (b) 17 cm", ["Calculate"])
q(F_, "Momentum", "MEDIUM", 4, "A 1500 kg car moving at 12 m/s collides with and sticks to a stationary 900 kg car. Calculate their common velocity.",
  ["BP1 (1): momentum before = 1500 × 12 = 18 000", "BP2 (1): total mass 2400 kg", "BP3 (1): v = 18 000/2400", "BP4 (1): 7.5 m/s"], "7.5 m/s", ["Calculate"])
q(F_, "Scalar and vector", "EASY", 3, "State whether each is a scalar or vector: (a) speed (b) velocity (c) mass (d) force.", ["BP1 (1): speed scalar", "BP2 (1): velocity vector", "BP3 (1): mass scalar, force vector (all four for 3 marks; two correct for 1)"], "scalar, vector, scalar, vector", ["State"], qt="SHORT")
q(F_, "Terminal velocity", "HARD", 5, "Describe and explain the motion of a skydiver from jumping out of a plane until reaching terminal velocity.",
  ["BP1 (1): initially weight is greater than air resistance", "BP2 (1): resultant force downward so accelerates", "BP3 (1): as speed increases air resistance increases", "BP4 (1): resultant force decreases", "BP5 (1): when forces are balanced there is no acceleration - constant (terminal) velocity"], "see mark scheme", ["Describe", "Explain"], "C")
q(F_, "Stopping distance", "MEDIUM", 4, "A driver's thinking distance is 9 m at 15 m/s. Calculate the reaction time and explain how alcohol affects the stopping distance.",
  ["BP1 (1): t = d/v = 9/15", "BP2 (1): 0.6 s", "BP3 (1): alcohol increases reaction time", "BP4 (1): thinking distance, hence stopping distance, increases"], "0.6 s", ["Calculate", "Explain"], "D")
q(F_, "Centre of mass and stability", "MEDIUM", 3, "Explain why a double-decker bus with a low centre of mass is less likely to topple than one with a high centre of mass.",
  ["BP1 (1): bus topples when line of action of weight falls outside the base", "BP2 (1): low centre of mass requires larger tilt", "BP3 (1): wider tilt angle before toppling"], "see mark scheme", ["Explain"], "C")
q(F_, "Circular motion", "HARD", 4, "A 0.50 kg ball on a string moves in a horizontal circle of radius 0.80 m at 4.0 m/s. Calculate the centripetal force and state its direction.",
  ["BP1 (1): F = mv²/r", "BP2 (1): 0.50 × 16 / 0.80", "BP3 (1): 10 N", "BP4 (1): towards the centre"], "10 N towards centre", ["Calculate", "State"])

E_ = "Energy and work"
q(E_, "Conservation of energy", "MEDIUM", 4, "A roller coaster car of mass 400 kg starts from rest at a height of 25 m. Ignoring friction, calculate its speed at a point 5 m high (g = 10 N/kg).",
  ["BP1 (1): loss in GPE = 400 × 10 × 20 = 80 000 J", "BP2 (1): ½mv² = 80 000", "BP3 (1): v² = 400", "BP4 (1): 20 m/s"], "20 m/s", ["Calculate"])
q(E_, "Energy transfers", "EASY", 3, "Name the main energy transfers when a battery-powered toy car moves.", ["BP1 (1): chemical → electrical", "BP2 (1): electrical → kinetic", "BP3 (1): some thermal and sound (wasted)"], "chemical→electrical→kinetic", ["Name"], qt="SHORT")
q(E_, "Renewable resources", "MEDIUM", 4, "Describe how a hydroelectric power station produces electricity and state one environmental drawback.",
  ["BP1 (1): water stored at height has GPE", "BP2 (1): released water turns a turbine", "BP3 (1): generator produces electricity", "BP4 (1): drawback - flooding habitats/ecosystems"], "see mark scheme", ["Describe", "State"], "C")
q(E_, "Power", "HARD", 5, "A 75 kg student runs up stairs of vertical height 6.0 m in 8.0 s (g = 10 N/kg).\n(a) Calculate the power developed. [3]\n(b) The student's body used 18 000 J of chemical energy. Calculate the efficiency. [2]",
  ["(a) BP1 (1): work = 75 × 10 × 6.0 = 4500 J", "BP2 (1): P = 4500/8.0", "BP3 (1): 562.5 W (≈ 560 W)", "(b) BP1 (1): efficiency = 4500/18 000", "BP2 (1): 25%"], "(a) 562.5 W (≈ 560 W)  (b) 25%", ["Calculate"])

T_ = "Thermal physics"
q(T_, "Gas laws", "HARD", 4, "A gas in a sealed syringe has volume 60 cm³ at pressure 100 kPa. The volume is compressed to 24 cm³ at constant temperature. Calculate the new pressure.",
  ["BP1 (1): p₁V₁ = p₂V₂", "BP2 (1): 100 × 60 = p₂ × 24", "BP3 (1): p₂ = 250", "BP4 (1): kPa"], "250 kPa", ["Calculate"])
q(T_, "Latent heat", "HARD", 4, "Calculate the energy needed to melt 0.50 kg of ice at 0°C (specific latent heat of fusion = 3.3 × 10⁵ J/kg).",
  ["BP1 (1): Q = mL", "BP2 (1): 0.50 × 3.3×10⁵", "BP3 (1): 1.65 × 10⁵ J", "BP4 (1): units"], "1.65 × 10⁵ J", ["Calculate"])
q(T_, "Thermal expansion", "EASY", 3, "Explain why railway tracks have small gaps between sections.", ["BP1 (1): metal expands when heated", "BP2 (1): particles vibrate more and move further apart", "BP3 (1): gaps prevent buckling"], "see mark scheme", ["Explain"], "C", qt="SHORT")
q(T_, "Cooling curves", "MEDIUM", 4, "A liquid cools from 80°C to 20°C. Its temperature stays constant at 54°C for several minutes. Explain this.",
  ["BP1 (1): the liquid is freezing/changing state", "BP2 (1): energy is released as particles form bonds", "BP3 (1): energy released balances energy lost to surroundings", "BP4 (1): temperature constant until fully solid"], "see mark scheme", ["Explain"], "C")

W_ = "Waves, light and sound"
q(W_, "Lenses", "MEDIUM", 4, "An object is placed 30 cm from a converging lens of focal length 10 cm. State two properties of the image and use ray tracing to describe how its position is found.",
  ["BP1 (1): real", "BP2 (1): inverted and diminished", "BP3 (1): ray parallel to axis refracts through focal point", "BP4 (1): ray through the centre is undeviated; intersection gives the image"], "real, inverted, diminished", ["State", "Describe"])
q(W_, "Total internal reflection", "HARD", 5, "The critical angle of glass is 42°.\n(a) State two conditions for total internal reflection. [2]\n(b) A ray inside the glass hits the glass–air boundary at 50°. State what happens. [1]\n(c) Give one use of total internal reflection. [2]",
  ["(a) BP1 (1): ray travels from denser to less dense medium", "BP2 (1): angle of incidence greater than critical angle", "(b) BP1 (1): total internal reflection", "(c) BP1 (1): optical fibres", "BP2 (1): endoscopes/prisms/reflectors"], "see mark scheme", ["State", "Give"])
q(W_, "Diffraction", "MEDIUM", 3, "Describe what happens to water waves passing through a gap when the gap is (a) much wider than the wavelength (b) about the same size as the wavelength.",
  ["(a) BP1 (1): little diffraction - waves continue straight", "(b) BP1 (1): waves spread out in semicircles", "BP2 (1): maximum diffraction"], "see mark scheme", ["Describe"])
q(W_, "Sound", "MEDIUM", 4, "State how the pitch and loudness of a sound relate to the frequency and amplitude of the wave, and calculate the period of a 250 Hz note.",
  ["BP1 (1): higher frequency = higher pitch", "BP2 (1): greater amplitude = louder", "BP3 (1): T = 1/f", "BP4 (1): 0.004 s"], "0.004 s", ["State", "Calculate"])
q(W_, "Seismic waves", "HARD", 3, "P-waves travel through the Earth's core but S-waves do not. State what this shows about the outer core.",
  ["BP1 (1): S-waves cannot travel through liquids", "BP2 (1): so the outer core is liquid", "BP3 (1): P-waves refract / slow in the liquid"], "outer core is liquid", ["State"], "C")

L_ = "Electricity and magnetism"
q(L_, "Charge and current", "EASY", 3, "A current of 0.50 A flows for 2 minutes. Calculate the charge that flows.", ["BP1 (1): Q = It", "BP2 (1): 0.50 × 120", "BP3 (1): 60 C"], "60 C", ["Calculate"])
q(L_, "Static electricity", "MEDIUM", 4, "A plastic rod is rubbed with a cloth and becomes negatively charged. Explain how, and why it attracts small pieces of paper.",
  ["BP1 (1): electrons are transferred from the cloth to the rod", "BP2 (1): rod gains extra electrons", "BP3 (1): charges in the paper are induced - near side positive", "BP4 (1): opposite charges attract"], "see mark scheme", ["Explain"], "C")
q(L_, "Transformers", "HARD", 5, "A step-down transformer has 1000 turns on the primary coil and 50 on the secondary. The primary voltage is 230 V.\n(a) Calculate the secondary voltage. [2]\n(b) Assuming 100% efficiency, the secondary current is 4.0 A. Calculate the primary current. [3]",
  ["(a) BP1 (1): Vs/Vp = Ns/Np", "BP2 (1): 230 × 50/1000 = 11.5 V", "(b) BP1 (1): Vp Ip = Vs Is", "BP2 (1): 230 × Ip = 11.5 × 4.0", "BP3 (1): 0.20 A"], "(a) 11.5 V  (b) 0.20 A", ["Calculate"])
q(L_, "Motor effect", "MEDIUM", 3, "State three ways to increase the speed of a simple DC motor.", ["BP1 (1): increase the current", "BP2 (1): stronger magnets", "BP3 (1): more turns on coil (any three, max 3)"], "see mark scheme", ["State"], qt="SHORT")
q(L_, "I-V characteristics", "HARD", 4, "Sketch and explain the I–V graph of a filament lamp.",
  ["BP1 (1): curve through the origin", "BP2 (1): gradient decreases as voltage increases", "BP3 (1): filament heats up", "BP4 (1): resistance increases with temperature"], "see mark scheme", ["Sketch", "Explain"], "C")
q(L_, "Electrical safety", "EASY", 3, "State the colours of the live, neutral and earth wires and the purpose of the earth wire.", ["BP1 (1): live - brown", "BP2 (1): neutral - blue, earth - green/yellow", "BP3 (1): earth wire carries fault current away"], "see mark scheme", ["State"], qt="SHORT")

A_ = "Atomic physics and space"
q(A_, "Nuclear equations", "HARD", 4, "Complete the equation: ²³⁸₉₂U → ?₉₀Th + ⁴₂He. Then state what type of decay it shows.",
  ["BP1 (1): mass number of Th is 234", "BP2 (1): ²³⁴₉₀Th", "BP3 (1): alpha decay", "BP4 (1): alpha particle = ⁴₂He"], "²³⁴₉₀Th; alpha decay", ["Complete", "State"])
q(A_, "Half-life experiment", "HARD", 7, "Describe an experiment to find the half-life of a radioactive source with a short half-life, including safety.",
  ["BP1 (1): measure background count first", "BP2 (1): record count rate at regular intervals", "BP3 (1): subtract background", "BP4 (1): plot count rate against time", "BP5 (1): time for count rate to halve; repeat for several halvings and average", "BP6 (1): handle with tongs/keep distance", "BP7 (1): store in lead container"], "see mark scheme", ["Describe"], "B")
q(A_, "Life cycle of stars", "MEDIUM", 4, "Describe the life cycle of a star much more massive than the Sun.",
  ["BP1 (1): nebula collapses to a protostar", "BP2 (1): main sequence star", "BP3 (1): red supergiant", "BP4 (1): supernova, leaving neutron star or black hole"], "see mark scheme", ["Describe"], "C")
q(A_, "Orbits", "MEDIUM", 3, "Explain why satellites in geostationary orbit always appear above the same point on Earth.", ["BP1 (1): orbit above equator", "BP2 (1): period equals 24 hours", "BP3 (1): moves in same direction as Earth's rotation"], "see mark scheme", ["Explain"])
q(A_, "Background radiation", "EASY", 3, "State three sources of background radiation.", ["BP1 (1): radon gas/rocks", "BP2 (1): cosmic rays", "BP3 (1): food/medical/nuclear power (any three)"], "see mark scheme", ["State"], qt="SHORT")
