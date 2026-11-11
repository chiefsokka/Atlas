import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write
S = "Integrated Sciences"
def A(cmd, text, marks, ms, ans):
    return part(cmd, text, marks, ms, "A", ans)
def PQ(topic, diff, context, parts, gc=None):
    PP(S, "A-CONTEXT", topic, diff, context, parts, global_context=gc)
def sf(x, n):
    return f"{x:.{n}g}"

# 1 Bionic hand
V, I = 7.4, 0.50
P = V*I; E = P*60
PQ("Science, health and society", "EASY",
 "A prosthetic 'bionic' hand is fitted to a cyclist who lost her hand in an accident. Sensors on the skin of her forearm detect tiny electrical signals from the muscles and a small motor closes the fingers. The hand is powered by a 7.4 V battery and the motor draws a current of 0.50 A. The fingers are made from a titanium alloy.",
 [A("State", "State the name of the cells that carry electrical impulses from the brain to the muscles.", 1, ["Neurones (accept nerve cells, motor neurones)"], "Neurones"),
  A("Select", "Select the tissue that contracts to move the fingers of a natural hand.\nA nerve tissue  B muscle tissue  C bone tissue  D skin tissue", 1, ["B (muscle tissue)"], "B"),
  A("Calculate", "Calculate the power of the motor. Use P = V × I.", 2, ["Substitution 7.4 × 0.50 (1)", f"{P:.1f} W (1)"], f"{P:.1f} W"),
  A("Calculate", "Calculate the energy transferred by the motor in 60 seconds. Use E = P × t.", 2, [f"Substitution {P:.1f} × 60 (1) (accept ECF)", f"{E:.0f} J (1)"], f"{E:.0f} J"),
  A("Explain", "Titanium is a metal that conducts electricity well. Explain this in terms of its bonding.", 2, ["Metals have a lattice of positive ions in a sea of delocalised electrons (1)", "The delocalised electrons are free to move and carry charge (1)"], "Delocalised electrons move through the metal lattice"),
  A("Suggest", "Suggest one reason why a titanium alloy is a better choice than steel for the fingers.", 2, ["Lower density / lighter for the same strength (1)", "so the hand is less tiring to wear (accept: resists corrosion from sweat, so it lasts longer) (1)"], "Light and corrosion resistant")])

# 2 Arctic
e0 = 2.0e6; e2 = e0*0.1*0.1
PQ("Ecosystems and the environment", "MEDIUM",
 "At an Arctic research station scientists study this food chain: phytoplankton → zooplankton → Arctic cod → ringed seal → polar bear. The phytoplankton in one area store 2.0 × 10⁶ kJ of energy. Assume 10% of the energy is passed on at each step. The station is heated and its walls contain layers of trapped air. Its diesel generator releases carbon dioxide.",
 [A("Identify", "Identify the producer in the food chain.", 1, ["Phytoplankton"], "Phytoplankton"),
  A("State", "State the trophic level of the ringed seal.", 1, ["Fourth trophic level (accept tertiary consumer)"], "Fourth / tertiary consumer"),
  A("Calculate", "Calculate the energy available to the Arctic cod.", 2, ["2.0 × 10⁶ × 0.10 × 0.10 (1)", f"{e2:.0f} kJ = 2.0 × 10⁴ kJ (1)"], "2.0 × 10⁴ kJ"),
  A("Explain", "Explain why food chains rarely have more than five trophic levels.", 2, ["Energy is lost at each level as heat from respiration, movement and uneaten parts (1)", "So too little energy remains to support more levels (1)"], "Energy is lost at every step"),
  A("Explain", "Polar bears contain much more mercury per gram than zooplankton. Explain why.", 2, ["Mercury is not excreted or broken down, so it builds up in the body (1)", "Each consumer eats many organisms, so concentration increases along the chain (bioaccumulation) (1)"], "Bioaccumulation"),
  A("Suggest", "Suggest why trapped air layers in the station walls reduce heat loss.", 2, ["Air is a poor conductor (good insulator) (1)", "Trapped air cannot move, so convection is reduced (1)"], "Trapped air insulates"),
  A("State", "State one effect of the carbon dioxide from the generator on Arctic sea ice.", 1, ["Enhances the greenhouse effect, causing warming and melting of ice"], "Warming / melting")])

# 3 Pool
vol_m3 = 25*10*2.0; dm3 = vol_m3*1000; mg = dm3*2.0; g = mg/1000
PQ("Chemical change", "MEDIUM",
 "A public swimming pool measures 25 m × 10 m × 2.0 m. The manager adds chlorine so that the water contains 2.0 mg of free chlorine per dm³ (1 m³ = 1000 dm³). Chlorine, Cl₂, reacts with water to form chloric(I) acid, which kills microorganisms. A water test shows the pool has a pH of 6.5, but the safe range is 7.2 to 7.8. The pump circulates the full volume of water every 6.0 hours.",
 [A("State", "State the type of bonding in a chlorine molecule, Cl₂.", 1, ["Covalent"], "Covalent"),
  A(["Select", "Justify"], "Select the substance that should be added to raise the pH.\nA sodium carbonate  B hydrochloric acid  C sulfuric acid  D chlorine\nJustify your choice.", 2, ["A (1)", "It is alkaline / a base so it neutralises acid in the water (1)"], "A, alkaline"),
  A("Calculate", "Calculate the mass of chlorine, in grams, needed in the pool.", 3, [f"Volume = {vol_m3:.0f} m³ = {dm3:.0f} dm³ (1)", f"Mass = {dm3:.0f} × 2.0 = {mg:.0f} mg (1)", f"{g:.0f} g (1.0 kg)"], f"{g:.0f} g"),
  A("Explain", "Explain how chlorine in the water protects swimmers' health.", 2, ["Kills bacteria and other pathogens (1)", "Preventing diseases spreading between swimmers, e.g. stomach infections (1)"], "Kills pathogens"),
  A("Calculate", "Calculate the average flow rate of the pump in m³ per hour.", 2, ["500 ÷ 6.0 (1)", f"{vol_m3/6:.1f} m³/h (1)"], f"{vol_m3/6:.1f} m³/h"),
  A("Suggest", "Suggest two safety precautions when storing chlorine tablets.", 2, ["Any two: ventilated place; sealed, labelled container; away from acids and flammable materials; away from children; wear gloves and goggles when handling (2)"], "Two valid precautions")])

# 4 LED
t_h = 4*365; saved = (60-9)/1000*t_h; cost = saved*0.12
PQ("Energy", "EASY",
 "A school replaces a 60 W filament lamp with a 9 W LED lamp that gives the same amount of light. In the filament lamp only 10% of the electrical energy is transferred as light. The filament is made of tungsten and the bulb is filled with argon gas. The lamp is used for 4 hours every day for 365 days. Electricity costs $0.12 per kWh.",
 [A("State", "State the form of the wasted energy from a filament lamp.", 1, ["Thermal (heat) energy"], "Thermal energy"),
  A("Calculate", "Calculate the useful (light) power output of the filament lamp.", 2, ["10% of 60 W (1)", "6.0 W (1)"], "6.0 W"),
  A("Calculate", "Calculate the efficiency of the LED lamp as a percentage. Give your answer to 2 significant figures.", 2, ["6.0 ÷ 9.0 × 100 (1)", "67% (1)"], "67%"),
  A("Calculate", "Calculate the energy saved in one year by using the LED lamp instead of the filament lamp, in kWh.", 3, ["Power difference 51 W = 0.051 kW (1)", f"Time = {t_h} h (1)", f"{saved:.1f} kWh (1)"], f"{saved:.1f} kWh"),
  A("Calculate", "Calculate the money saved in one year.", 1, [f"${cost:.2f}"], f"${cost:.2f}"),
  A("Explain", "Tungsten is used for the filament and argon is used in the bulb. Explain why each is suitable.", 2, ["Tungsten has a very high melting point so it does not melt when white-hot (1)", "Argon is unreactive so the filament does not oxidise / burn away (1)"], "High melting point; inert gas"),
  A("Suggest", "Bright blue-rich LED light in the evening can delay sleep. Suggest why.", 2, ["It reduces production of the hormone melatonin (1)", "which signals the body that it is time to sleep (1)"], "Suppresses melatonin")])

# 5 Laser wound
c=3.00e8; lam=532e-9; f=c/lam
PQ("Waves, light and electricity", "HARD",
 "A surgeon uses a green laser of wavelength 532 nm to seal small bleeding blood vessels in a wound. The speed of light is 3.00 × 10⁸ m/s. Afterwards the wound is cleaned with 3% hydrogen peroxide solution, which fizzes as the enzyme catalase in the tissue breaks it down. Everyone in the operating room wears laser safety goggles.",
 [A("Select", "Select the type of wave that light is.\nA longitudinal  B transverse  C sound  D mechanical", 1, ["B"], "B"),
  A("Calculate", "Calculate the frequency of the laser light. Use v = f × λ. Give your answer to 3 significant figures.", 3, ["Wavelength converted to 5.32 × 10⁻⁷ m (1)", "f = 3.00 × 10⁸ ÷ 5.32 × 10⁻⁷ (1)", f"{sf(f,3)} Hz (1)"], f"{sf(f,3)} Hz"),
  A("Explain", "Explain how the laser seals a blood vessel.", 2, ["Blood absorbs the light energy, which is transferred as thermal energy (1)", "Heat makes the blood proteins denature and clot, sealing the vessel (1)"], "Absorbed light heats and clots blood"),
  A("Describe", "Describe how the body naturally stops bleeding from a cut.", 3, ["Platelets stick to the wound / gather at the cut (1)", "Fibrin threads form from fibrinogen creating a mesh (1)", "Which traps red blood cells and forms a clot / scab (1)"], "Platelets and fibrin form a clot"),
  A("Write", "Write a balanced symbol equation for the breakdown of hydrogen peroxide.", 2, ["Reactants and products correct: H₂O₂ → H₂O + O₂ (1)", "Balanced: 2H₂O₂ → 2H₂O + O₂ (1)"], "2H₂O₂ → 2H₂O + O₂"),
  A("State", "State the test for oxygen and the positive result.", 1, ["A glowing splint relights"], "Glowing splint relights"),
  A("Explain", "Explain why laser safety goggles are essential.", 2, ["The laser beam is intense / concentrated energy (1)", "The eye lens focuses it onto the retina, damaging light-sensitive cells (1)"], "Retina damage")])

# 6 Desalination
area=2.0; Ipow=600; tt=8*3600; Etot=area*Ipow*tt; eff=0.30; Eu=Etot*eff; Lv=2.26e6; m=Eu/Lv
PQ("Matter and the particle model", "HARD",
 "A coastal village tests a solar still. Seawater in a shallow black tray of area 2.0 m² is covered by a sloping glass sheet. Sunlight of average intensity 600 W/m² shines on the tray for 8.0 hours. Only 30% of the energy absorbed is used to evaporate water. The specific latent heat of vaporisation of water is 2.26 × 10⁶ J/kg. The pure water condenses on the glass and runs into a channel.",
 [A("Describe", "Describe, using the particle model, what happens during evaporation and condensation in the still.", 2, ["Evaporation: particles gain kinetic energy and escape from the liquid surface as vapour (1)", "Condensation: particles lose energy on the cooler glass and form liquid (1)"], "Particles gain energy and escape; lose energy and re-form liquid"),
  A("State", "State why the collected water contains no salt.", 1, ["The salt does not evaporate (it is left behind)"], "Salt stays in tray"),
  A("Calculate", "Calculate the energy absorbed by the tray in 8.0 hours. Use energy = intensity × area × time.", 2, ["600 × 2.0 × (8.0 × 3600) (1)", f"{Etot:.3g} J (3.46 × 10⁷ J) (1)"], f"{Etot:.3g} J"),
  A("Calculate", "Calculate the mass of pure water collected. Use E = m × L.", 3, [f"Useful energy = 30% × {Etot:.3g} = {Eu:.3g} J (1)", "m = E ÷ L = 1.04 × 10⁷ ÷ 2.26 × 10⁶ (1)", f"{m:.2f} kg (1)"], f"{m:.2f} kg"),
  A("Describe", "Describe the result of adding silver nitrate solution to seawater and to the collected water.", 2, ["Seawater gives a white precipitate (silver chloride) (1)", "Collected water gives no precipitate / stays clear (1)"], "White precipitate in seawater only"),
  A("Explain", "Explain why drinking seawater can make a person dehydrated.", 2, ["Seawater is more concentrated (less water) than body fluids (1)", "Water moves out of cells by osmosis, so cells lose water (1)"], "Osmosis out of cells")])

# 7 Volcano
v=6.0; d=48; t=d/v
PQ("Earth and space", "MEDIUM",
 "Scientists monitor a volcano using seismometers and gas sensors. A seismometer 48 km from the vent records the P-waves of a tremor. P-waves travel through the crust at 6.0 km/s. Gas sensors on the crater rim detect rising levels of sulfur dioxide, SO₂. Years after an eruption, lichens and mosses begin to grow on the cooled lava.",
 [A("State", "State what a seismometer detects.", 1, ["Vibrations of the ground / seismic waves"], "Ground vibrations"),
  A("Calculate", "Calculate the time taken by the P-wave to reach the seismometer. Use time = distance ÷ speed.", 2, ["48 ÷ 6.0 (1)", f"{t:.1f} s (1)"], f"{t:.1f} s"),
  A("State", "State the pH range of acid rain.", 1, ["Below 5.6 (accept less than 7 / below 5)"], "Below 5.6"),
  A("Explain", "Explain how sulfur dioxide from a volcano can cause acid rain.", 2, ["SO₂ dissolves in water in the clouds / reacts with water and oxygen (1)", "forming sulfurous or sulfuric acid that falls as rain (1)"], "SO₂ dissolves forming acid"),
  A("Name", "Name the process by which communities of organisms gradually colonise new bare rock.", 1, ["Succession (ecological succession)"], "Succession"),
  A("Explain", "Explain why lichens are usually the first organisms to colonise bare lava.", 2, ["They can survive without soil and with little water (1)", "They break down rock and add organic matter when they die, forming soil for later plants (1)"], "Pioneer species"),
  A("Explain", "Basalt lava cools quickly at the surface and forms rock with very small crystals. Explain why the crystals are small.", 2, ["Rapid cooling gives little time (1)", "for large crystals to grow (1)"], "Fast cooling, little time to grow"),
  A("Suggest", "Suggest two precautions for scientists collecting gas samples near the crater.", 2, ["Two from: gas mask / respirator; heat-resistant clothing; monitor wind direction; work in pairs, escape plan; helmet (2)"], "Two valid precautions")])

# 8 Electric bus
cap=280; use=1.4; rng=cap/use; mass=13500; vv=15; KE=0.5*mass*vv**2; rec=0.6*KE
PQ("Energy", "HARD",
 "A city replaces diesel buses with electric buses. Each bus has a battery of capacity 280 kWh and uses 1.4 kWh per km. A fully loaded bus has a mass of 13 500 kg and travels at 15 m/s. When braking, a regenerative system recovers 60% of the kinetic energy and stores it in the battery. Diesel engines can release carbon monoxide through incomplete combustion. The battery contains lithium (atomic number 3).",
 [A("Calculate", "Calculate the maximum distance the bus can travel on one full charge.", 2, ["280 ÷ 1.4 (1)", f"{rng:.0f} km (1)"], f"{rng:.0f} km"),
  A("Calculate", "Calculate the kinetic energy of the bus at 15 m/s. Use KE = ½mv². Give your answer to 3 significant figures.", 3, ["Substitution ½ × 13 500 × 15² (1)", f"{KE:.0f} J (1)", f"{sf(KE,3)} J (1)"], f"{sf(KE,3)} J"),
  A("Calculate", "Calculate the energy recovered when the bus stops.", 2, ["60% of KE (1)", f"{sf(rec,3)} J (1) (ECF)"], f"{sf(rec,3)} J"),
  A("Explain", "Explain why carbon monoxide is harmful to people.", 2, ["It binds to haemoglobin in red blood cells (1)", "more strongly than oxygen, so less oxygen is carried to tissues (1)"], "Binds haemoglobin, reduces oxygen transport"),
  A("State", "State the electron arrangement of a lithium atom and the charge on a lithium ion.", 2, ["2,1 (1)", "1+ (1)"], "2,1; Li⁺"),
  A("Suggest", "Suggest two reasons why an electric bus may not be completely emission free.", 2, ["Electricity may be generated by burning fossil fuels (1)", "Manufacturing the battery / mining lithium uses energy and causes pollution; tyre and brake dust (1)"], "Power station and manufacture emissions")])

# 9 Bread
Mr_g=6*12+12+6*16; mol=90/Mr_g; co2=mol*2*44
PQ("Chemical change", "MEDIUM",
 "A baker mixes flour, water, sugar and yeast and leaves the dough at 35 °C for an hour. The yeast respires anaerobically, using glucose (C₆H₁₂O₆) and producing ethanol and a gas that makes the dough rise. The dough is then baked at 220 °C. In the bakery the dough is stored at 5 °C when not in use. Relative atomic masses: C = 12, H = 1, O = 16.",
 [A("Name", "Name the gas that makes the dough rise.", 1, ["Carbon dioxide"], "Carbon dioxide"),
  A("Write", "Write a balanced symbol equation for the anaerobic respiration of glucose in yeast.", 2, ["Correct formulae C₆H₁₂O₆ → C₂H₅OH + CO₂ (1)", "Balanced: C₆H₁₂O₆ → 2C₂H₅OH + 2CO₂ (1)"], "C₆H₁₂O₆ → 2C₂H₅OH + 2CO₂"),
  A("Calculate", "Calculate the mass of carbon dioxide produced when 90 g of glucose is used up.", 3, ["Mr glucose = 180, moles = 90 ÷ 180 = 0.50 mol (1)", "Moles CO₂ = 2 × 0.50 = 1.0 mol (1)", f"Mass = 1.0 × 44 = {co2:.0f} g (1)"], f"{co2:.0f} g"),
  A("Explain", "Explain why the dough rises very slowly at 5 °C and not at all if heated to 70 °C.", 3, ["At 5 °C enzyme and substrate particles have low kinetic energy, so fewer collisions (1)", "At 70 °C the enzymes denature (1)", "The active site changes shape so the substrate no longer fits (1)"], "Low KE at 5 °C; denatured at 70 °C"),
  A("Explain", "The centre of the loaf is cooler than the crust at the end of baking. Explain why.", 2, ["Bread (with trapped air) is a poor conductor (1)", "so energy conducts slowly from the crust to the centre (1)"], "Poor conductor"),
  A("Explain", "Ethanol (boiling point 78 °C) is lost during baking. Explain this using the particle model.", 2, ["Oven temperature is above the boiling point so particles gain kinetic energy (1)", "and escape as vapour (1)"], "Particles escape as vapour")])

# 10 Sanctuary
s=120/6.0
PQ("Ecosystems and the environment", "EASY",
 "A wildlife sanctuary protects the following feeding relationships. Grass is eaten by zebra, gazelles and locusts. Lions eat zebra and gazelles. Cheetahs eat only gazelles. Locusts are eaten by lizards, and lizards are eaten by eagles. Bones of the animals contain calcium phosphate. A cheetah chases a gazelle over 120 m in 6.0 s.",
 [A("Write", "Write a food chain containing four organisms.", 2, ["Correct organisms in order of consumption, e.g. grass → locust → lizard → eagle (1)", "Arrows point in the direction of energy flow (1)"], "grass → locust → lizard → eagle"),
  A("Select", "Select the secondary consumer.\nA grass  B zebra  C lion  D locust", 1, ["C"], "C"),
  A("Suggest", "A disease kills most of the gazelles. Suggest the effect on the cheetah population and explain why.", 2, ["Cheetah numbers decrease (1)", "Gazelles are their only food source (1)"], "Decrease; lose food"),
  A("Suggest", "Suggest what would happen to the amount of grass after the gazelles die, and why.", 2, ["Grass would increase (accept: increase slightly) (1)", "Fewer herbivores eating it (1)"], "Increase"),
  A("Calculate", "Calculate the average speed of the cheetah.", 2, ["120 ÷ 6.0 (1)", f"{s:.0f} m/s (1)"], f"{s:.0f} m/s"),
  A("Explain", "Calcium phosphate is an ionic compound. Explain how an ionic bond forms.", 2, ["Electrons are transferred from a metal atom to a non-metal atom, forming positive and negative ions (1)", "Oppositely charged ions attract by electrostatic forces (1)"], "Electron transfer, electrostatic attraction")])

# 11 Cochlear implant
lamb=340/2000
PQ("Waves, light and electricity", "MEDIUM",
 "A child with severe hearing loss receives a cochlear implant. A microphone picks up sound, and a processor sends electrical signals along fine platinum wires to the cochlea. The implant's power cell is a zinc-air battery in which zinc reacts with oxygen to form zinc oxide, ZnO. A typical speech sound has a frequency of 2000 Hz, and sound travels in air at 340 m/s.",
 [A("Name", "Name the part of the ear containing hair cells that convert vibrations into nerve impulses.", 1, ["Cochlea"], "Cochlea"),
  A("Select", "Select the correct order in which sound vibrations pass through the ear.\nA eardrum → ossicles → oval window  B ossicles → eardrum → oval window  C oval window → ossicles → eardrum  D eardrum → oval window → ossicles", 1, ["A"], "A"),
  A("Calculate", "Calculate the wavelength of the sound in air. Use v = f × λ.", 2, ["λ = 340 ÷ 2000 (1)", f"{lamb:.2f} m (1)"], f"{lamb:.2f} m"),
  A("State", "State why sound cannot travel through a vacuum.", 1, ["There are no particles to vibrate / pass on the vibrations"], "No particles"),
  A("Write", "Write a balanced symbol equation for zinc reacting with oxygen to form zinc oxide.", 2, ["Correct formulae (1)", "2Zn + O₂ → 2ZnO balanced (1)"], "2Zn + O₂ → 2ZnO"),
  A("Justify", "Justify why platinum is used for the electrode wires.", 2, ["It is a good electrical conductor (1)", "It is unreactive so it does not corrode in body fluids (1)"], "Conductive and unreactive"),
  A("Suggest", "Suggest one way a person could protect their remaining hearing at a loud concert.", 1, ["Wear ear plugs / earmuffs; stand away from speakers; take breaks"], "Ear protection")])

# 12 Fitness
m_=55; h=4.0; W=m_*10*h; Pw=W/10
PQ("Living systems", "EASY",
 "A student wears a fitness tracker that shows her heart rate rising from 70 beats per minute at rest to 130 beats per minute when she runs up a staircase. The staircase has a vertical height of 4.0 m and she takes 10 s. Her mass is 55 kg and g = 10 N/kg. The tracker has a lithium-ion battery.",
 [A("State", "State why her heart rate increases during exercise.", 1, ["To supply more oxygen and glucose to the muscles (and remove carbon dioxide) faster"], "More oxygen/glucose delivered"),
  A("Write", "Write the word equation for aerobic respiration.", 2, ["glucose + oxygen (1)", "→ carbon dioxide + water (1)"], "glucose + oxygen → carbon dioxide + water"),
  A("Calculate", "Calculate the work done against gravity. Use W = m × g × h.", 2, ["55 × 10 × 4.0 (1)", f"{W:.0f} J (1)"], f"{W:.0f} J"),
  A("Calculate", "Calculate her power. Use P = W ÷ t.", 2, ["2200 ÷ 10 (1) (ECF)", f"{Pw:.0f} W (1)"], f"{Pw:.0f} W"),
  A("State", "State the type of respiration that produces lactic acid in muscles.", 1, ["Anaerobic respiration"], "Anaerobic"),
  A("State", "State what is meant by an ion.", 1, ["A charged particle formed when an atom gains or loses electrons"], "Charged atom/particle")])

# 13 Dialysis
Mr_u=12+16+2*(14+2); conc=0.45; vb=5.0; mu=conc*vb; mo=mu/Mr_u; tm=5000/300
PQ("Living systems", "HARD",
 "A patient with kidney failure has blood dialysis. Blood flows past a partially permeable membrane with dialysis fluid on the other side. The fluid is replaced continuously. Urea, CO(NH₂)₂, passes from blood to fluid. The patient's blood volume is 5.0 dm³ with urea at 0.45 g/dm³. The machine pumps blood at 300 cm³ per minute. Relative atomic masses: C = 12, O = 16, N = 14, H = 1.",
 [A("Name", "Name the organ that normally removes urea from the blood.", 1, ["Kidney"], "Kidney"),
  A("Explain", "Explain how urea moves from the blood into the dialysis fluid and why the fluid is replaced continuously.", 3, ["Urea diffuses from high concentration in blood to low concentration in the fluid (1)", "through the partially permeable membrane (1)", "Replacing fluid maintains a steep concentration gradient (1)"], "Diffusion; gradient maintained"),
  A("Calculate", "Calculate the relative formula mass of urea.", 2, ["12 + 16 + 2 × (14 + 2) (1)", f"{Mr_u} (1)"], f"{Mr_u}"),
  A("Calculate", "Calculate the mass of urea in the patient's blood.", 2, ["0.45 × 5.0 (1)", f"{mu:.2f} g (1)"], f"{mu:.2f} g"),
  A("Calculate", "Calculate the number of moles of urea in the blood. Give your answer to 3 significant figures.", 2, ["moles = mass ÷ Mr = 2.25 ÷ 60 (1) (ECF)", f"{sf(mo,3)} mol (1)"], f"{sf(mo,3)} mol"),
  A("Calculate", "Calculate the time for the whole blood volume to pass through the machine once, in minutes.", 2, ["5.0 dm³ = 5000 cm³; 5000 ÷ 300 (1)", f"{tm:.1f} min (1)"], f"{tm:.1f} min"),
  A("Suggest", "Suggest why the dialysis fluid contains glucose at the same concentration as in blood.", 2, ["So no net diffusion of glucose out of the blood (1)", "so the patient does not lose useful glucose (1)"], "Prevents glucose loss")])

# 14 Greenhouse
mp=2200; nm=mp/44; mco2=nm*3*44; MrN=14*2+4+48; pcN=28/MrN*100
PQ("Living systems", "HARD",
 "A greenhouse grows tomatoes under red and blue LED lamps. To raise carbon dioxide levels, a propane burner is run: C₃H₈ + 5O₂ → 3CO₂ + 4H₂O. The farmer adds ammonium nitrate, NH₄NO₃, fertiliser to the soil. The glass roof lets sunlight in and keeps the greenhouse warm at night. Relative atomic masses: H = 1, C = 12, N = 14, O = 16.",
 [A("Write", "Write the word equation for photosynthesis.", 2, ["carbon dioxide + water (1)", "→ glucose + oxygen (1) (accept light energy / chlorophyll above arrow)"], "CO₂ + water → glucose + oxygen"),
  A("Explain", "Explain why increasing the carbon dioxide concentration increases plant growth only up to a point.", 2, ["Carbon dioxide is a limiting factor so more allows more glucose to be made (1)", "Beyond a point another factor (light, temperature, water) becomes limiting (1)"], "Limiting factors"),
  A("Calculate", "The burner uses 2.2 kg of propane (Mr = 44). Calculate the mass of carbon dioxide produced.", 3, ["Moles propane = 2200 ÷ 44 = 50 mol (1)", "Moles CO₂ = 3 × 50 = 150 mol (1)", f"Mass = 150 × 44 = {mco2:.0f} g = {mco2/1000:.1f} kg (1)"], f"{mco2/1000:.1f} kg"),
  A("Explain", "Explain why the grower uses red and blue LEDs rather than green LEDs.", 2, ["Chlorophyll absorbs red and blue light strongly (1)", "Green light is mostly reflected so little is used for photosynthesis (1)"], "Chlorophyll absorbs red/blue"),
  A("Calculate", "Calculate the percentage by mass of nitrogen in ammonium nitrate.", 2, ["Mr = 80, N = 28 (1)", f"{pcN:.0f}% (1)"], f"{pcN:.0f}%"),
  A("Explain", "Explain how the glass roof keeps the greenhouse warm.", 2, ["Short-wavelength radiation from the Sun passes through the glass and is absorbed (1)", "Re-emitted infrared radiation cannot pass out through the glass, and warm air is trapped (1)"], "Greenhouse effect")])

# 15 Sand filter
dens=150/60
PQ("Matter and the particle model", "EASY",
 "In a village, muddy river water is cleaned by pouring it through a layer of sand in a bucket. A student finds that 150 g of the sand displaces 60 cm³ of water. Cholera is spread by contaminated water. Sand is mostly silicon dioxide, which has a very high melting point.",
 [A("Select", "Select the process that removes sand from water.\nA distillation  B filtration  C evaporation  D chromatography", 1, ["B"], "B"),
  A("State", "State why dissolved salts are not removed by the sand filter.", 1, ["Dissolved particles are smaller than the gaps (pores) so pass through"], "Particles too small"),
  A("Calculate", "Calculate the density of the sand. Use density = mass ÷ volume.", 2, ["150 ÷ 60 (1)", f"{dens:.1f} g/cm³ (1)"], f"{dens:.1f} g/cm³"),
  A("Identify", "Cholera is caused by a pathogen. Identify the type of pathogen.", 1, ["Bacterium (bacteria)"], "Bacterium"),
  A("Suggest", "Suggest why boiling the water makes it safer to drink.", 2, ["High temperature denatures proteins / enzymes of the microorganisms (1)", "killing them (1)"], "Heat kills microorganisms"),
  A("Explain", "Explain why silicon dioxide has a very high melting point.", 2, ["Giant covalent structure with many strong covalent bonds (1)", "A large amount of energy is needed to break them (1)"], "Strong covalent bonds throughout")])

# 16 Crash
a=20/0.15; F=1200*a; Mna=23+3*14; mol_na=65/Mna; vn2=mol_na*1.5*24
PQ("Forces and motion", "HARD",
 "In a crash test, a car of mass 1200 kg travelling at 20 m/s is brought to rest in 0.15 s. The front of the car crumples. The driver's airbag is inflated by the decomposition of sodium azide: 2NaN₃ → 2Na + 3N₂. The airbag contains 65 g of sodium azide (Mr = 65). One mole of gas occupies 24 dm³ at room temperature and pressure.",
 [A("Calculate", "Calculate the deceleration of the car. Give your answer to 3 significant figures.", 2, ["a = Δv ÷ t = 20 ÷ 0.15 (1)", f"{sf(a,3)} m/s² (1)"], f"{sf(a,3)} m/s²"),
  A("Calculate", "Calculate the average force on the car. Use F = m × a.", 2, ["1200 × 133.3 (1) (ECF)", f"{sf(F,3)} N (1)"], f"{sf(F,3)} N"),
  A("Explain", "Explain how crumple zones reduce injuries.", 2, ["They increase the time taken to stop (1)", "so deceleration and force on the occupants are smaller (1)"], "Longer stopping time, smaller force"),
  A("Calculate", "Calculate the volume of nitrogen gas formed from 65 g of sodium azide.", 3, ["Moles NaN₃ = 65 ÷ 65 = 1.0 mol (1)", "Moles N₂ = 1.5 × 1.0 = 1.5 mol (1)", f"Volume = 1.5 × 24 = {vn2:.0f} dm³ (1)"], f"{vn2:.0f} dm³"),
  A("Explain", "Explain why nitrogen is a suitable gas for filling an airbag.", 1, ["Unreactive and non-toxic (accept: makes up most of air, harmless)"], "Unreactive, non-toxic"),
  A("Suggest", "The brain is surrounded by cerebrospinal fluid inside the skull. Suggest how this fluid reduces brain injury in a collision.", 2, ["It acts as a cushion / absorbs shock (1)", "spreading the force over the brain's surface (1)"], "Cushions the brain")])

# 17 Altitude
m=80; hh=800; Ep=m*10*hh; Pa=Ep/(4*3600)
PQ("Energy", "MEDIUM",
 "A mountaineer of mass 80 kg climbs 800 m vertically from base camp in 4.0 hours (g = 10 N/kg). At altitude the air contains fewer oxygen particles per cubic metre. In the tent she cooks on a butane stove: 2C₄H₁₀ + 13O₂ → 8CO₂ + 10H₂O. Water in her pan boils at 85 °C instead of 100 °C.",
 [A("Describe", "Describe one way the body adapts to low oxygen over several weeks at altitude.", 2, ["More red blood cells are made (1)", "to carry more oxygen (1)"], "More red blood cells"),
  A("Calculate", "Calculate the gain in gravitational potential energy. Use E = m × g × h.", 2, ["80 × 10 × 800 (1)", f"{Ep:.0f} J (1)"], f"{Ep:.0f} J"),
  A("Calculate", "Calculate the average power of the climb. Give your answer to 3 significant figures.", 2, ["640 000 ÷ (4.0 × 3600) (1)", f"{sf(Pa,3)} W (1)"], f"{sf(Pa,3)} W"),
  A("Complete", "Complete the equation: 2C₄H₁₀ + ___O₂ → 8CO₂ + ___H₂O. Write the two missing numbers.", 2, ["13 (1)", "10 (1)"], "13 and 10"),
  A("Explain", "Explain why using the stove in a sealed tent is dangerous.", 2, ["Oxygen runs low so incomplete combustion occurs, producing carbon monoxide (1)", "Carbon monoxide is poisonous (1)"], "Carbon monoxide poisoning"),
  A("Suggest", "Using the particle model, suggest why water boils at a lower temperature at altitude, and the effect on cooking time.", 2, ["Lower air pressure means particles escape the liquid more easily (1)", "Food cooks more slowly because the water is cooler (1)"], "Lower pressure; slower cooking")])

# 18 Peanut
Q=0.100*4200*33; ePer=Q/0.80
PQ("Energy", "MEDIUM",
 "A student burns a 0.80 g piece of peanut under a test tube containing 100 g of water. The water temperature rises from 20 °C to 53 °C. The specific heat capacity of water is 4200 J/kg°C. The label on the peanut packet says it contains 25 kJ of energy per gram. Peanuts contain fats and proteins.",
 [A("Name", "Name the instrument used to measure the temperature of the water.", 1, ["Thermometer"], "Thermometer"),
  A("Calculate", "Calculate the energy transferred to the water. Use Q = m × c × ΔT (mass in kg).", 3, ["Mass 0.100 kg and ΔT = 33 °C (1)", "Q = 0.100 × 4200 × 33 (1)", f"{Q:.0f} J (1.39 × 10⁴ J)"], f"{Q:.0f} J"),
  A("Calculate", "Calculate the energy per gram of peanut from the experiment, in kJ/g.", 2, ["13 860 ÷ 0.80 (1) (ECF)", f"{ePer/1000:.1f} kJ/g (1)"], f"{ePer/1000:.1f} kJ/g"),
  A("Suggest", "The result is lower than the label. Suggest two reasons.", 2, ["Two from: heat lost to the surroundings; heat absorbed by the test tube; incomplete combustion; peanut not fully burned (2)"], "Heat loss, incomplete burning"),
  A("Describe", "Describe the emulsion test for fats and the positive result.", 2, ["Shake the sample with ethanol, then add to water (1)", "A cloudy white emulsion forms (1)"], "Cloudy white emulsion"),
  A("State", "State the test for carbon dioxide produced by burning.", 1, ["Limewater turns milky / cloudy"], "Limewater turns milky")])

# 19 Silver bandage
mag=15/0.050
PQ("Science, health and society", "MEDIUM",
 "A hospital tests wound dressings containing silver nanoparticles with a diameter of 50 nm (1 nm = 10⁻⁹ m). Silver ions, Ag⁺, kill bacteria. Doctors worry about antibiotic resistance, such as MRSA. A microscope image of one nanoparticle cluster measures 15 mm across, while the real cluster is 0.050 mm across. Silver has atomic number 47.",
 [A("Describe", "Describe how antibiotic resistance develops in a bacterial population.", 3, ["Random mutation produces a resistant bacterium (1)", "The antibiotic kills non-resistant bacteria; resistant ones survive and reproduce (1)", "The resistance allele is passed on so resistant bacteria become common (1)"], "Natural selection"),
  A("State", "State the number of electrons in an Ag⁺ ion.", 1, ["46"], "46"),
  A("Write", "Write 50 nm in metres, in standard form.", 2, ["50 × 10⁻⁹ (1)", "5.0 × 10⁻⁸ m (1)"], "5.0 × 10⁻⁸ m"),
  A("Calculate", "Calculate the magnification of the microscope image.", 2, ["image ÷ actual = 15 ÷ 0.050 (1)", f"×{mag:.0f} (1)"], f"×{mag:.0f}"),
  A("Explain", "Explain why silver conducts electricity and can be hammered into shape.", 2, ["Delocalised electrons move through the metal and carry charge (1)", "Layers of positive ions can slide over each other (1)"], "Metallic bonding"),
  A("Suggest", "Suggest one environmental risk of widespread use of silver nanoparticles.", 1, ["Washed into rivers, killing beneficial bacteria or aquatic organisms"], "Harm to aquatic life")])

# 20 Turtles
mean=(66+72+72)/3
PQ("Scientific inquiry and measurement", "EASY",
 "Conservationists measure the temperature of sand around sea turtle nests on a beach. The sex of the hatchlings depends on nest temperature. Data: Sand temperature (°C) | Female hatchlings (%): 27 | 5; 28 | 15; 29 | 40; 30 | 70; 31 | 92; 32 | 100. In three nests at 30 °C the percentages of females were 66, 72 and 72. Eggshells are mostly calcium carbonate.",
 [A("Identify", "Identify the independent variable.", 1, ["Sand (nest) temperature"], "Sand temperature"),
  A("Describe", "Describe the trend in the data.", 2, ["As temperature increases, percentage of females increases (1)", "reaching 100% at 32 °C / increases fastest between 29 and 30 °C (1)"], "Higher temperature, more females"),
  A("Determine", "Determine the temperature at which about 50% of hatchlings are female.", 2, ["Between 29 °C (40%) and 30 °C (70%) (1)", "About 29.3 °C (accept 29.3 to 29.5) (1)"], "About 29.3 °C"),
  A("Calculate", "Calculate the mean percentage of females for the three nests at 30 °C.", 2, ["(66 + 72 + 72) ÷ 3 (1)", f"{mean:.0f}% (1)"], f"{mean:.0f}%"),
  A("Suggest", "Suggest why nests in dark sand are usually warmer than nests in pale sand.", 2, ["Dark surfaces absorb more radiation (1)", "pale surfaces reflect more (1)"], "Dark absorbs more radiation"),
  A("State", "State the gas released when calcium carbonate reacts with an acid.", 1, ["Carbon dioxide"], "Carbon dioxide"),
  A("Suggest", "Suggest how global warming could threaten the survival of the turtle population.", 2, ["More nests become warm, producing mostly females (1)", "Too few males to fertilise eggs, so reproduction falls (1)"], "Skewed sex ratio")])

# 21 River
sp=20.0/16.0; mdo=(4.2+4.5+4.4)/3
PQ("Scientific inquiry and measurement", "EASY",
 "A student team studies a river below a sewage outfall. They time a floating cork travelling 20.0 m in 16.0 s. A probe shows pH 5.5. Three readings of dissolved oxygen downstream were 4.2, 4.5 and 4.4 mg/dm³, compared with 9 mg/dm³ upstream. Fish numbers are lower downstream. Warm water holds less dissolved gas.",
 [A("Calculate", "Calculate the speed of the river.", 2, ["20.0 ÷ 16.0 (1)", f"{sp:.2f} m/s (1)"], f"{sp:.2f} m/s"),
  A("Suggest", "Suggest one way to make the speed measurement more reliable.", 1, ["Repeat several times and calculate a mean"], "Repeat and average"),
  A("Select", "Select the best instrument to measure pH.\nA pH probe  B thermometer  C ammeter  D measuring cylinder", 1, ["A"], "A"),
  A("State", "State whether pH 5.5 is acidic, neutral or alkaline.", 1, ["Acidic"], "Acidic"),
  A("Calculate", "Calculate the mean dissolved oxygen. Give your answer to 2 significant figures.", 2, ["(4.2 + 4.5 + 4.4) ÷ 3 (1)", f"{sf(mdo,2)} mg/dm³ (1)"], f"{sf(mdo,2)} mg/dm³"),
  A("Explain", "Explain why dissolved oxygen is lower downstream of the sewage outfall.", 3, ["Sewage provides food for bacteria which multiply (1)", "They use oxygen in aerobic respiration (1)", "So less oxygen remains for fish (1)"], "Bacteria use oxygen"),
  A("State", "State why a warm summer day would reduce dissolved oxygen.", 1, ["Gases are less soluble at higher temperature"], "Lower solubility when warm")])

# 22 Satellite
r=6771e3; T=92.4*60; C=2*math.pi*r; vs=C/T; ht=(6771-6371)*1000; tr=ht/3.00e8
PQ("Earth and space", "HARD",
 "An Earth-observation satellite orbits at a distance of 6771 km from the centre of the Earth in a circular path, taking 92.4 minutes per orbit. Its images show where forests are being cleared. The satellite's solar panels contain silicon. Radio signals travel at 3.00 × 10⁸ m/s. Earth's radius is 6371 km.",
 [A("Calculate", "Calculate the circumference of the orbit, in metres. Use C = 2πr. Give your answer to 3 significant figures.", 2, ["2 × π × 6.771 × 10⁶ (1)", f"{sf(C,3)} m (1)"], f"{sf(C,3)} m"),
  A("Calculate", "Convert the orbit time into seconds.", 1, [f"{T:.0f} s"], f"{T:.0f} s"),
  A("Calculate", "Calculate the speed of the satellite. Give your answer to 3 significant figures.", 2, ["speed = distance ÷ time (1)", f"{sf(vs,3)} m/s (1)"], f"{sf(vs,3)} m/s"),
  A("Explain", "Explain how clearing forests affects carbon dioxide levels in the atmosphere.", 2, ["Fewer trees so less carbon dioxide taken in by photosynthesis (1)", "Burning or decay of trees releases carbon dioxide (1)"], "Less photosynthesis, more release"),
  A("State", "Silicon is in Group 4. State the number of outer electrons in a silicon atom.", 1, ["4"], "4"),
  A("Calculate", "Calculate the time for a radio signal to travel from the satellite to a ground station directly below. Give your answer in seconds to 3 significant figures.", 2, ["Height = 6771 − 6371 = 400 km = 4.00 × 10⁵ m (1)", f"t = d ÷ v = {sf(tr,3)} s (1)"], f"{sf(tr,3)} s")])

# 23 Mars
w=60*3.7
PQ("Earth and space", "EASY",
 "Engineers plan a greenhouse on Mars. Mars's gravitational field strength is 3.7 N/kg, compared with 10 N/kg on Earth. The Martian atmosphere is 95% carbon dioxide and very thin. Surface ice can turn straight to vapour. The red soil contains iron(III) oxide. An astronaut of mass 60 kg will work in the greenhouse.",
 [A("State", "State the name of the force that gives an object weight.", 1, ["Gravity (gravitational force)"], "Gravity"),
  A("Calculate", "Calculate the astronaut's weight on Mars. Use W = m × g.", 2, ["60 × 3.7 (1)", f"{w:.0f} N (1)"], f"{w:.0f} N"),
  A("State", "State the astronaut's mass on Mars.", 1, ["60 kg (mass does not change)"], "60 kg"),
  A("Name", "Name the process by which plants could use the carbon dioxide to make food.", 1, ["Photosynthesis"], "Photosynthesis"),
  A("Name", "Name the change of state from solid ice directly to vapour.", 1, ["Sublimation"], "Sublimation"),
  A("State", "State two substances needed for iron to rust.", 2, ["Oxygen (1)", "Water (1)"], "Oxygen and water"),
  A("Suggest", "Mars's axis is tilted by about 25°, similar to Earth's. Suggest what this causes on Mars.", 1, ["Seasons"], "Seasons")])

# 24 Fireworks
dist=340*3.0
PQ("Chemical change", "MEDIUM",
 "At a firework display, strontium compounds make red flames and copper compounds make blue-green flames. A spectator sees a flash and hears the bang 3.0 s later. The speed of sound in air is 340 m/s. The fireworks contain gunpowder (potassium nitrate, charcoal and sulfur) which releases sulfur dioxide gas when it burns.",
 [A("Select", "Select the colour strontium gives in a flame test.\nA lilac  B yellow  C red  D green", 1, ["C"], "C"),
  A("Explain", "Strontium is in Group 2. State the charge on a strontium ion and explain how it forms.", 2, ["2+ (1)", "The atom loses two outer electrons (1)"], "Sr²⁺ by losing 2 electrons"),
  A("Explain", "Explain how a metal ion in the flame gives out coloured light.", 2, ["Electrons absorb energy and move to higher energy levels (1)", "They fall back, releasing energy as light of a specific colour (1)"], "Electron transitions release light"),
  A("Calculate", "Calculate the distance from the spectator to the firework.", 2, ["340 × 3.0 (1)", f"{dist:.0f} m (1)"], f"{dist:.0f} m"),
  A("Explain", "Explain why the flash is seen before the bang is heard.", 1, ["Light travels much faster than sound"], "Light faster than sound"),
  A("Suggest", "Suggest two safety precautions for people setting off fireworks.", 2, ["Two from: wear goggles; wear gloves / flame-resistant clothing; light with a long fuse and stand back; keep spectators at a safe distance; ear protection (2)"], "Two valid precautions"),
  A("State", "State one effect of sulfur dioxide on the respiratory system.", 1, ["It irritates the airways and lungs, triggering coughing or asthma attacks"], "Irritates airways")])

# 25 Battery recycling
Ep2=3*3.7*2.0*1800
PQ("Chemical change", "MEDIUM",
 "A recycling plant recovers metals from old batteries. Four metals reacted with dilute acid as follows. Magnesium | vigorous fizzing; Zinc | steady fizzing; Iron | slow bubbles; Copper | no reaction. A battery pack contains three 3.7 V cells connected in series. Iron is added to blue copper(II) sulfate solution in the plant. Batteries contain toxic metals.",
 [A("State", "State the order of reactivity from most to least reactive, and name the least reactive metal.", 2, ["magnesium > zinc > iron > copper (1)", "Least reactive is copper (1)"], "Mg > Zn > Fe > Cu"),
  A("Predict", "Predict whether iron will displace copper from copper(II) sulfate solution and give a reason.", 2, ["Yes (1)", "Iron is more reactive than copper (1)"], "Yes; iron more reactive"),
  A("Describe", "Write the word equation for the reaction and describe two observations.", 3, ["iron + copper sulfate → iron sulfate + copper (1)", "Brown / orange solid forms (1)", "Blue solution fades to pale green (1)"], "Displacement"),
  A("Calculate", "Calculate the pack voltage and the energy transferred when a current of 2.0 A flows for 30 minutes. Use E = V × I × t.", 3, ["V = 3 × 3.7 = 11.1 V (1)", "E = 11.1 × 2.0 × 1800 (1)", f"{sf(Ep2,3)} J (1)"], f"11.1 V; {sf(Ep2,3)} J"),
  A("Explain", "Explain how toxic metals from dumped batteries could harm organisms in a food chain.", 2, ["They leach into soil and water and are taken up by organisms (1)", "They build up in the bodies of consumers (bioaccumulate) (1)"], "Bioaccumulation")])

# 26 Coral
Qc=1.0e6*4200*2.0
PQ("Ecosystems and the environment", "HARD",
 "Coral reefs depend on microscopic algae that live in coral tissue, photosynthesising and passing sugars to the coral. When seawater warms, corals expel the algae and turn white. Carbon dioxide dissolving in seawater forms carbonic acid. In an aquarium, the pH is lowered from 8.1 to 7.1. Coral skeletons are made of calcium carbonate. A lagoon contains 1.0 × 10⁶ kg of water; specific heat capacity 4200 J/kg°C.",
 [A("Name", "Name the type of relationship between coral and algae.", 1, ["Mutualism"], "Mutualism"),
  A("Explain", "Explain why corals turn white during warm periods.", 2, ["Algae are expelled (1)", "so the coral loses its colour and its food supply (1)"], "Algae expelled"),
  A("State", "State how the pH change from 8.1 to 7.1 affects the acidity, giving the factor.", 2, ["More acidic (1)", "10 times more acidic (1)"], "10 times more acidic"),
  A("Write", "Write a balanced symbol equation for calcium carbonate reacting with hydrochloric acid.", 2, ["CaCO₃ + HCl → CaCl₂ + H₂O + CO₂ (formulae) (1)", "CaCO₃ + 2HCl → CaCl₂ + H₂O + CO₂ (balanced) (1)"], "CaCO₃ + 2HCl → CaCl₂ + H₂O + CO₂"),
  A("Calculate", "Calculate the energy needed to raise the temperature of the lagoon water by 2.0 °C.", 2, ["1.0 × 10⁶ × 4200 × 2.0 (1)", f"{Qc:.1e} J (8.4 × 10⁹ J) (1)"], "8.4 × 10⁹ J"),
  A("Explain", "Explain why the sea warms more slowly than land.", 1, ["Water has a high specific heat capacity"], "High specific heat capacity"),
  A("Suggest", "Suggest two actions to reduce damage to coral reefs.", 2, ["Two from: reduce carbon dioxide emissions; control pollution and fertiliser run-off; marine protected areas; limit tourism / anchoring (2)"], "Two valid actions")])

# 27 Bees
per=1/230*1000; tb=3500/7.0
PQ("Ecosystems and the environment", "MEDIUM",
 "A beekeeper notices fewer bees visiting an apple orchard after a neonicotinoid pesticide is sprayed. A bee beats its wings 230 times per second and flies at 7.0 m/s to flowers 3.5 km away. Inside the hive the temperature is kept near 35 °C by the bees shivering their flight muscles. Nectar contains sugars.",
 [A("Describe", "Describe pollination.", 2, ["Transfer of pollen from the anther (1)", "to the stigma of a flower of the same species (1)"], "Pollen anther to stigma"),
  A("Suggest", "Suggest how the fall in bee numbers may affect the apple harvest.", 2, ["Fewer flowers are pollinated (1)", "so fewer fruits and seeds form (1)"], "Lower yield"),
  A("Calculate", "Calculate the time for one wing beat, in milliseconds, to 2 significant figures.", 2, ["1 ÷ 230 (1)", f"{per:.1f} ms (1)"], f"{per:.1f} ms"),
  A("Calculate", "Calculate the time for the flight to the flowers, in seconds.", 2, ["3500 ÷ 7.0 (1)", f"{tb:.0f} s (1)"], f"{tb:.0f} s"),
  A("Explain", "Describe the energy transfers when bees shiver to warm the hive.", 2, ["Chemical energy in sugar (1)", "to kinetic energy of muscles, then thermal energy (1)"], "Chemical → kinetic → thermal"),
  A("Describe", "Describe the test for reducing sugars in nectar.", 2, ["Add Benedict's solution and heat (1)", "Blue changes to a brick-red precipitate (1)"], "Benedict's test")])

# 28 Bioplastic
dd=15/12
PQ("Science, health and society", "EASY",
 "A company makes shopping bags from a bioplastic made from cornstarch instead of from crude oil. A 15 g sample of the bioplastic has a volume of 12 cm³. The bioplastic can be broken down in compost. Water has a density of 1.0 g/cm³.",
 [A("State", "State what is meant by a polymer.", 1, ["A large molecule made of many repeating small units (monomers)"], "Long chain of monomers"),
  A("Describe", "Describe the test for starch and its positive result.", 2, ["Add iodine solution (1)", "Turns from brown/orange to blue-black (1)"], "Iodine, blue-black"),
  A("Name", "Name the type of organism that breaks down the bioplastic in compost.", 1, ["Decomposers (bacteria and fungi)"], "Decomposers"),
  A("Calculate", "Calculate the density of the bioplastic and state whether it floats on water.", 3, ["15 ÷ 12 (1)", f"{dd:.2f} g/cm³ (1)", "Greater than 1.0 so it sinks (1)"], f"{dd:.2f} g/cm³; sinks"),
  A("State", "State one advantage of bioplastic over oil-based plastic.", 1, ["Renewable resource / biodegradable / reduces fossil fuel use"], "Renewable or biodegradable"),
  A("Suggest", "Suggest one disadvantage of growing crops for bioplastic.", 1, ["Uses farmland needed for food / uses fertilisers and water"], "Competes with food")])

# 29 Antacid
Mr_m=24+2*(16+1); mol_m=0.50/Mr_m; mol_hcl=2*mol_m; vol=mol_hcl/0.10*1000
PQ("Chemical change", "HARD",
 "An antacid tablet contains 0.50 g of magnesium hydroxide, Mg(OH)₂, to neutralise excess stomach acid, hydrochloric acid: Mg(OH)₂ + 2HCl → MgCl₂ + 2H₂O. Stomach acid has a concentration of 0.10 mol/dm³. The enzyme pepsin works in the stomach. A doctor examines the stomach with an endoscope that uses optical fibres. Relative atomic masses: Mg = 24, O = 16, H = 1.",
 [A("State", "State the approximate pH of stomach acid.", 1, ["1 to 2 (accept 1 to 3)"], "pH 1-2"),
  A("Explain", "Explain why pepsin works in the stomach but not in the small intestine.", 2, ["Pepsin has an optimum acidic pH (1)", "The alkaline small intestine denatures it (1)"], "Optimum acidic pH"),
  A("Calculate", "Calculate the relative formula mass of Mg(OH)₂.", 2, ["24 + 2 × (16 + 1) (1)", f"{Mr_m} (1)"], f"{Mr_m}"),
  A("Calculate", "Calculate the moles of Mg(OH)₂ in the tablet. Give your answer to 3 significant figures.", 2, ["0.50 ÷ 58 (1)", f"{sf(mol_m,3)} mol (1)"], f"{sf(mol_m,3)} mol"),
  A("Calculate", "Calculate the moles of hydrochloric acid neutralised.", 1, [f"{sf(mol_hcl,3)} mol (2 × moles Mg(OH)₂) (ECF)"], f"{sf(mol_hcl,3)} mol"),
  A("Calculate", "Calculate the volume of stomach acid neutralised, in cm³. Use volume = moles ÷ concentration. Give your answer to 3 significant figures.", 2, ["0.01724 ÷ 0.10 = 0.1724 dm³ (1)", f"{sf(vol,3)} cm³ (1)"], f"{sf(vol,3)} cm³"),
  A("State", "Light passes along the optical fibres without escaping. State the name of this effect and the condition needed.", 2, ["Total internal reflection (1)", "Angle of incidence greater than the critical angle (1)"], "Total internal reflection")])

# 30 Camera trap
R=4.5/0.30
PQ("Waves, light and electricity", "EASY",
 "Rangers set a camera trap with a passive infrared sensor that detects warm animals at night. The trap runs on three 1.5 V alkaline cells connected in series. The current in the circuit is 0.30 A. The wires are made of copper. Leopards, which hunt at night, have a reflective layer behind the retina.",
 [A("State", "State the type of radiation emitted by warm animals that the sensor detects.", 1, ["Infrared"], "Infrared"),
  A("Select", "Select the radiation with the longest wavelength.\nA visible light  B infrared  C ultraviolet  D gamma rays", 1, ["B"], "B"),
  A("Calculate", "State the total voltage of the three cells in series.", 1, ["4.5 V"], "4.5 V"),
  A("Calculate", "Calculate the resistance of the circuit. Use R = V ÷ I.", 2, ["4.5 ÷ 0.30 (1) (ECF)", f"{R:.0f} Ω (1)"], f"{R:.0f} Ω"),
  A("Explain", "Explain why copper is used for the wires.", 2, ["Copper has delocalised electrons that are free to move (1)", "so it is a good conductor; it is also ductile (1)"], "Delocalised electrons"),
  A("Explain", "Explain how the reflective layer helps a leopard see in dim light.", 2, ["Light not absorbed on first pass is reflected back through the retina (1)", "giving light-sensitive cells a second chance to detect it (1)"], "Reflects light back")])

# 31 Chromatography
RfA=2.0/8.0; RfB=5.6/8.0
PQ("Matter and the particle model", "MEDIUM",
 "Researchers extract chemicals from a rainforest leaf and separate them by paper chromatography using ethanol as the solvent. The solvent front moved 8.0 cm from the baseline. Spot A moved 2.0 cm and spot B moved 5.6 cm. A known pure compound Q has an Rf value of 0.70. The leaf's green pigment, chlorophyll, also separates.",
 [A("State", "State why the baseline is drawn in pencil.", 1, ["Pencil does not dissolve / run in the solvent"], "Pencil does not dissolve"),
  A("Calculate", "Calculate the Rf value of spot A. Use Rf = distance moved by spot ÷ distance moved by solvent.", 2, ["2.0 ÷ 8.0 (1)", f"{RfA:.2f} (1)"], f"{RfA:.2f}"),
  A("Calculate", "Calculate the Rf value of spot B and state whether B could be compound Q.", 2, [f"5.6 ÷ 8.0 = {RfB:.2f} (1)", "Yes, same Rf as Q (1)"], f"{RfB:.2f}; yes"),
  A("Explain", "Explain why different chemicals travel different distances.", 2, ["They differ in solubility in the solvent (1)", "and in attraction to the paper (1)"], "Solubility and attraction"),
  A("State", "State how a chromatogram shows that a substance is pure.", 1, ["It gives only one spot"], "One spot"),
  A("Explain", "Explain how ethanol can be separated from the extract by distillation.", 2, ["Heat to 78 °C so ethanol evaporates (1)", "Vapour is cooled in a condenser and collected as liquid; the extract stays behind (1)"], "Evaporate then condense"),
  A("Name", "Name the process in which chlorophyll absorbs light in leaves.", 1, ["Photosynthesis"], "Photosynthesis")])

# 32 Vent
p=1030*10*2500; Fv=p*0.040
PQ("Forces and motion", "HARD",
 "A research submersible dives to a hydrothermal vent 2500 m below the sea surface. Seawater density is 1030 kg/m³ and g = 10 N/kg. The vent water is at 350 °C but stays liquid. Bacteria at the vent oxidise hydrogen sulfide, H₂S, for energy, and tube worms live with them. A circular window of area 0.040 m² is in the hull. The hull is made of titanium.",
 [A("Calculate", "Calculate the pressure at 2500 m. Use p = ρ × g × h. Give your answer to 3 significant figures.", 3, ["Substitution 1030 × 10 × 2500 (1)", "25 750 000 Pa (1)", f"{sf(p,3)} Pa (1)"], f"{sf(p,3)} Pa"),
  A("Calculate", "Calculate the force on the window. Use F = p × A.", 2, ["25 750 000 × 0.040 (1) (ECF)", f"{sf(Fv,3)} N (1)"], f"{sf(Fv,3)} N"),
  A("Explain", "Explain why the water at 350 °C does not boil.", 2, ["Very high pressure (1)", "raises the boiling point above 350 °C (1)"], "High pressure raises boiling point"),
  A("Explain", "Explain why the bacteria cannot use photosynthesis.", 1, ["No sunlight reaches this depth"], "No light"),
  A("Describe", "Describe the role of the bacteria in the food chain.", 2, ["They are producers (1)", "They use chemical energy to make organic compounds that feed tube worms (1)"], "Chemosynthetic producers"),
  A("Complete", "Balance: ___H₂S + O₂ → ___S + ___H₂O. Write the three numbers.", 2, ["2, 2 (1)", "and 2 (1) (2H₂S + O₂ → 2S + 2H₂O)"], "2, 2, 2"),
  A("Suggest", "Suggest two reasons why titanium is used for the submersible hull.", 2, ["Strong enough to resist pressure (1)", "Resists corrosion by seawater / low density (1)"], "Strong, corrosion resistant")])

# 33 Cheetah
ac=25/3.0; dd2=0.5*25*3.0; Fn=50*ac
PQ("Forces and motion", "EASY",
 "A cheetah of mass 50 kg accelerates from rest to 25 m/s in 3.0 s while chasing a gazelle. Its muscles work very hard and produce lactic acid. After the chase it pants heavily. Its body temperature rises quickly.",
 [A("Calculate", "Calculate the cheetah's acceleration. Use a = (v − u) ÷ t.", 2, ["25 ÷ 3.0 (1)", f"{ac:.2f} m/s² (1)"], f"{ac:.2f} m/s²"),
  A("Calculate", "Calculate the distance covered while accelerating, using average speed × time.", 2, ["Average speed 12.5 m/s (1)", f"{dd2:.1f} m (1)"], f"{dd2:.1f} m"),
  A("Calculate", "Calculate the resultant force on the cheetah. Use F = m × a. Give your answer to 3 significant figures.", 2, ["50 × 8.33 (1)", f"{sf(Fn,3)} N (1)"], f"{sf(Fn,3)} N"),
  A("Explain", "Explain why muscles use anaerobic respiration during the sprint.", 2, ["Oxygen demand is greater than supply (1)", "So glucose is partly broken down without oxygen, producing lactic acid (1)"], "Oxygen supply too low"),
  A("State", "State why the cheetah pants after the chase.", 1, ["To take in extra oxygen to break down lactic acid (repay oxygen debt) / to lose heat"], "Repay oxygen debt"),
  A("State", "State the colour universal indicator turns in lactic acid.", 1, ["Red or orange (accept yellow)"], "Red / orange"),
  A("Suggest", "Suggest why the cheetah cannot keep sprinting for long.", 1, ["Overheating and lactic acid build-up / exhaustion of energy"], "Overheating, lactic acid")])

# 34 Inhaler
V2=15*600/100
PQ("Living systems", "HARD",
 "A pressurised asthma inhaler contains salbutamol and a liquid propellant in a 15 cm³ aluminium canister at a pressure of 600 kPa. When sprayed, the gas is released at atmospheric pressure, 100 kPa, at constant temperature. During an asthma attack, the airways narrow. Salbutamol relaxes the smooth muscle in airway walls. The canister feels cold after spraying.",
 [A("Describe", "Describe how oxygen moves from the alveoli to the blood.", 3, ["Oxygen diffuses from high concentration in alveoli to low in blood (1)", "across the thin alveolar wall and capillary wall (1)", "Large surface area and rich blood supply keep the gradient steep (1)"], "Diffusion across thin walls"),
  A("Explain", "Explain why a person having an asthma attack becomes breathless.", 2, ["Narrowed airways reduce the amount of air reaching the alveoli (1)", "so less oxygen enters the blood (1)"], "Less air reaches alveoli"),
  A("Calculate", "Calculate the volume the gas occupies at 100 kPa. Use p₁V₁ = p₂V₂.", 3, ["600 × 15 = 100 × V (1)", "V = 9000 ÷ 100 (1)", f"{V2:.0f} cm³ (1)"], f"{V2:.0f} cm³"),
  A("Explain", "Explain, using the particle model, how a gas exerts pressure on the canister wall.", 2, ["Gas particles move randomly and collide with walls (1)", "Each collision exerts a force; many collisions give pressure (1)"], "Particle collisions with wall"),
  A("Explain", "Explain why the canister feels cold when it is sprayed.", 2, ["Liquid propellant evaporates, taking energy from its surroundings (1)", "The canister's energy decreases so its temperature falls (1)"], "Evaporation cools"),
  A("Explain", "Explain why aluminium canisters resist corrosion.", 2, ["A thin layer of aluminium oxide forms on the surface (1)", "It is unreactive and prevents further reaction with air (1)"], "Oxide layer protects")])

# 35 Solar cooker
Qs=1.5*4200*60; ts=Qs/250
PQ("Energy", "MEDIUM",
 "A family in a sunny region uses a solar cooker: a curved reflector of aluminium foil focuses sunlight onto a black pot containing 1.5 kg of water at 20 °C. The water is heated to 80 °C to pasteurise it. The cooker delivers 250 W to the water. The specific heat capacity of water is 4200 J/kg°C.",
 [A("Select", "Select the best surface for the pot to absorb thermal radiation.\nA shiny silver  B matt black  C white  D shiny black", 1, ["B"], "B"),
  A("State", "State the role of the foil reflector.", 1, ["Reflects and concentrates sunlight onto the pot"], "Reflect sunlight"),
  A("Calculate", "Calculate the energy needed to heat the water. Use Q = m × c × ΔT.", 3, ["Temperature change 60 °C (1)", "1.5 × 4200 × 60 (1)", f"{sf(Qs,3)} J (1)"], f"{sf(Qs,3)} J"),
  A("Calculate", "Calculate the time taken to heat the water. Use time = energy ÷ power. Give your answer to 3 significant figures.", 2, ["378 000 ÷ 250 (1) (ECF)", f"{sf(ts,3)} s (1)"], f"{sf(ts,3)} s"),
  A("Explain", "Explain how heating to 80 °C makes the water safer to drink.", 2, ["Heat denatures the proteins / enzymes of pathogens (1)", "killing them (1)"], "Denatures pathogen proteins"),
  A("Explain", "Explain why aluminium does not corrode quickly in air.", 2, ["It forms a thin layer of aluminium oxide (1)", "which protects the metal underneath (1)"], "Protective oxide layer")])

# 36 Electrophoresis
Pe=100*0.025; Ee=Pe*45*60
PQ("Living systems", "HARD",
 "A forensic team compares DNA from a crime scene with a suspect using gel electrophoresis. DNA fragments, which carry a negative charge, are placed in a gel and a voltage of 100 V is applied across a tank containing a buffer solution of dissolved ions. The current is 25 mA (0.025 A) and the run lasts 45 minutes. A child's DNA pattern has bands matching each parent.",
 [A("Name", "Name the part of a cell that contains DNA.", 1, ["Nucleus"], "Nucleus"),
  A("Explain", "Explain why half of a child's DNA bands match the mother and half match the father.", 2, ["Gametes carry half the genetic material (1)", "Fertilisation combines one set from each parent (1)"], "Gametes haploid"),
  A("Explain", "State which electrode the DNA moves towards and explain why.", 2, ["Positive electrode (1)", "Opposite charges attract (1)"], "Positive electrode"),
  A("Explain", "Smaller fragments travel further through the gel. Explain why.", 2, ["Smaller fragments move more easily through the pores in the gel (1)", "Larger fragments are slowed more (1)"], "Smaller move faster"),
  A("Calculate", "Calculate the power supplied. Use P = V × I.", 2, ["100 × 0.025 (1)", f"{Pe:.1f} W (1)"], f"{Pe:.1f} W"),
  A("Calculate", "Calculate the energy transferred in 45 minutes. Use E = P × t.", 2, ["45 × 60 = 2700 s (1)", f"{Ee:.0f} J (1)"], f"{Ee:.0f} J"),
  A("Explain", "Explain why a solution of dissolved ions conducts electricity.", 2, ["Ions are charged particles (1)", "free to move in solution and carry charge (1)"], "Mobile ions"),
  A("Suggest", "Suggest two safety precautions when using a mains-powered electrophoresis tank.", 2, ["Two from: switch off before touching tank; keep lid on; dry hands and bench; insulated leads; keep liquids away from sockets (2)"], "Two valid precautions")])

write("pp-integrated-sciences-a.json")
