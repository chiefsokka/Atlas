import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from math import sqrt
from pp_common import PP, part as P, write

S = "Chemistry"
T = "A-CONTEXT"
TP = "Particles and separation"
TA = "Atomic structure and the periodic table"
TB = "Bonding and structure"
TR = "Chemical reactions and energy"
TS = "Acids, bases and salts"
TM = "Metals and reactivity"
TO = "Organic chemistry and the environment"
TC = "Chemical calculations"


def sf(x, n):
    from math import floor, log10
    if x == 0:
        return "0"
    d = n - int(floor(log10(abs(x)))) - 1
    r = round(x, d)
    return f"{r:.{max(d,0)}f}"


# ---------------- PARTICLES AND SEPARATION ----------------
PP(S, T, TP, "EASY",
   "A theatre uses dry ice (solid carbon dioxide) to make a low mist on stage. Pellets of dry ice are dropped into a tank of warm water. The pellets shrink without leaving any liquid behind, and a cold gas pours out and flows along the floor instead of rising. The temperature of dry ice is -78 °C.",
   [P("Select", "Select the diagram that best shows the particles in solid dry ice. A: particles far apart moving randomly in all directions. B: particles close together in a regular pattern, vibrating in place. C: particles close together in a random pattern, sliding past each other. D: single particles each far from any other.", 1, ["B"], "A", "B"),
    P("State", "State the name of the change of state from solid directly to gas.", 1, ["Sublimation"], "A", "Sublimation"),
    P("Explain", "Explain, in terms of particles, why the pellets get smaller when put in warm water.", 2, ["Particles gain energy from the warm water (1)", "Particles overcome the forces holding them together and escape as a gas (1)"], "A", "Energy from water lets particles break free as gas"),
    P("Describe", "Describe how the movement of carbon dioxide particles in the gas differs from their movement in the solid.", 2, ["In the solid particles only vibrate about fixed positions (1)", "In the gas particles move quickly and randomly in all directions (1)"], "A", "Vibrate vs random fast motion"),
    P("Suggest", "Suggest why the gas flows along the floor. The relative molecular mass of carbon dioxide is 44 and the average for air is about 29.", 2, ["Carbon dioxide has a greater mass/density than air (1)", "So it sinks/flows below the lighter air (1)"], "A", "CO2 is denser than air")])

PP(S, T, TP, "MEDIUM",
   "A small island has no river. Its water plant makes drinking water by boiling sea water in a tank; the steam passes through a pipe cooled by cold sea water and the liquid is collected. Sea water contains 3.5 g of dissolved salts in every 100 g of solution. The plant boils 4000 kg of sea water each hour.",
   [P("Select", "Select the process that changes steam into liquid water. A: evaporation. B: condensation. C: sublimation. D: crystallisation.", 1, ["B"], "A", "B"),
    P("State", "State the name of the separation method used by the plant overall.", 1, ["Distillation (accept simple distillation)"], "A", "Distillation"),
    P("Explain", "The thermometer in the tank reads 102 °C while the sea water boils, not 100 °C. Explain this observation.", 2, ["Sea water is a mixture containing dissolved salts / not pure water (1)", "Dissolved substances raise the boiling point (1)"], "A", "Dissolved salt raises boiling point"),
    P("Calculate", "Calculate the mass of dissolved salts left behind each hour if all the water is boiled off.", 2, ["3.5/100 × 4000 (1)", "140 kg (1)"], "A", f"{3.5/100*4000:.0f} kg"),
    P("Explain", "Explain why the salt cannot be removed from sea water by filtration.", 2, ["The salt is dissolved (1)", "Its particles are smaller than the holes in the filter paper, so they pass through (1)"], "A", "Dissolved particles pass through filter"),
    P("Suggest", "The leftover very salty water is returned to the sea. Suggest one environmental problem this could cause.", 2, ["Local sea water becomes saltier / more concentrated (1)", "Harms marine organisms unable to tolerate high salinity (1)"], "A", "Raised salinity harms marine life")], calc=True)

_r = sqrt(36.5 / 17)
_d = _r / (1 + _r) * 100
PP(S, T, TP, "HARD",
   "In a demonstration a horizontal glass tube 100 cm long is sealed at both ends. At one end is a cotton wool plug soaked in concentrated ammonia solution (releasing NH3 gas); at the other end a plug soaked in concentrated hydrochloric acid (releasing HCl gas). After a few minutes a white ring of ammonium chloride forms inside the tube, closer to the hydrochloric acid end. Ar: H 1, N 14, Cl 35.5.",
   [P("Write", "Write the balanced symbol equation, including state symbols, for the formation of the white solid from the two gases.", 2, ["NH3 + HCl → NH4Cl (1)", "State symbols (g), (g), (s) (1)"], "A", "NH3(g) + HCl(g) → NH4Cl(s)"),
    P("State", "State the name of the process by which the gases move along the tube.", 1, ["Diffusion"], "A", "Diffusion"),
    P("Calculate", "Calculate the relative molecular mass of ammonia and of hydrogen chloride.", 2, ["NH3 = 17 (1)", "HCl = 36.5 (1)"], "A", "17 and 36.5"),
    P("Explain", "Explain why the ring forms closer to the hydrochloric acid end.", 3, ["HCl particles have a greater mass than NH3 particles (1)", "At the same temperature they move more slowly / diffuse more slowly (1)", "So ammonia travels further in the same time before the gases meet (1)"], "A", "Heavier HCl diffuses more slowly"),
    P("Explain", "The experiment is repeated in a warmer room. Predict and explain the effect on the time taken for the ring to appear.", 2, ["The ring appears sooner / time decreases (1)", "Particles have more kinetic energy and move faster (1)"], "A", "Faster at higher temperature"),
    P("Calculate", f"The rate of diffusion of a gas is proportional to 1/√(relative molecular mass). Calculate the distance of the ring from the ammonia end of the tube. Give your answer to 3 significant figures.", 3, [f"Rate ratio NH3 : HCl = √(36.5/17) = {sf(_r,3)} (1)", f"Fraction of tube from ammonia end = {sf(_r,3)}/(1 + {sf(_r,3)}) (1)", f"{sf(_d,3)} cm (1) (accept 59.4)"], "A", f"{sf(_d,3)} cm")], calc=True)

PP(S, T, TP, "MEDIUM",
   "A food inspector tests a green sweet coating for banned dyes. A pencil line is drawn on chromatography paper. Spots of the sweet's dye and of three known dyes W, X and Y are placed on the line and the paper is stood in a solvent. The solvent front stops 9.0 cm above the pencil line. Distance moved from the line: dye W 3.6 cm; dye X 5.4 cm; dye Y 6.3 cm; the sweet's dye gives two spots, at 3.6 cm and 6.3 cm.",
   [P("State", "State why the start line is drawn in pencil rather than ink.", 1, ["Ink would dissolve/run in the solvent and interfere with the results (pencil does not)"], "A", "Ink would run"),
    P("Calculate", "Calculate the Rf value of dye X.", 2, ["Rf = distance moved by spot / distance moved by solvent = 5.4/9.0 (1)", f"{5.4/9.0:.2f} (1)"], "A", f"{5.4/9.0:.2f}"),
    P("Identify", "Identify which of the known dyes are present in the sweet coating.", 1, ["W and Y (both needed)"], "A", "W and Y"),
    P("Justify", "Justify the conclusion that the green coating is a mixture.", 2, ["It separated into two spots (1)", "Meaning at least two different substances are present (1)"], "A", "Two spots so mixture"),
    P("Explain", "Explain why different dyes travel different distances up the paper.", 3, ["Dyes differ in solubility in the solvent (1)", "and in how strongly they are attracted to the paper (1)", "More soluble / less strongly attracted dyes travel further (1)"], "A", "Different solubility and attraction"),
    P("Suggest", "Suggest why the solvent level must start below the pencil line.", 1, ["Otherwise the dye spots would dissolve into the solvent in the container"], "A", "Spots would wash off")], calc=True)

# ---------------- ATOMIC STRUCTURE ----------------
PP(S, T, TA, "EASY",
   "Many phones use lithium-ion batteries. Lithium (symbol Li) has atomic number 3. The common isotope has mass number 7 and a rarer isotope has mass number 6.",
   [P("State", "State the number of protons, neutrons and electrons in a neutral atom of lithium-7.", 3, ["3 protons (1)", "4 neutrons (1)", "3 electrons (1)"], "A", "3, 4, 3"),
    P("State", "State the electron arrangement of a lithium atom.", 1, ["2,1"], "A", "2,1"),
    P("Select", "Select the description of a Li⁺ ion. A: 3 protons and 2 electrons. B: 3 protons and 4 electrons. C: 2 protons and 2 electrons. D: 4 protons and 3 electrons.", 1, ["A"], "A", "A"),
    P("Explain", "Explain why lithium-6 and lithium-7 are isotopes with the same chemical properties.", 3, ["Same number of protons / same atomic number (1)", "Different numbers of neutrons (1)", "Same electron arrangement / same outer electrons, which control chemical properties (1)"], "A", "Same protons, different neutrons, same electrons"),
    P("State", "State why lithium is placed in Group 1 of the periodic table.", 1, ["Its atoms have one electron in the outer shell"], "A", "One outer electron")])

PP(S, T, TA, "MEDIUM",
   "A fireworks designer uses compounds of Group 1 metals for coloured flames. Flame colours of the chlorides: lithium (atomic number 3) red; sodium (11) yellow-orange; potassium (19) lilac. The metals themselves react with water more vigorously down the group.",
   [P("State", "State the electron arrangements of a sodium atom and a potassium atom.", 2, ["Sodium 2,8,1 (1)", "Potassium 2,8,8,1 (1)"], "A", "2,8,1 and 2,8,8,1"),
    P("Select", "Select the reason the three metals have similar chemical properties. A: same number of electron shells. B: same number of outer-shell electrons. C: same number of protons. D: same mass number.", 1, ["B"], "A", "B"),
    P("Explain", "Explain why potassium reacts more vigorously with water than sodium.", 3, ["Potassium's outer electron is further from the nucleus / more shells (1)", "More shielding, so weaker attraction to the nucleus (1)", "The outer electron is lost more easily (1)"], "A", "Outer electron lost more easily"),
    P("Write", "Write a balanced symbol equation for the reaction of sodium with water.", 2, ["Correct formulae Na, H2O, NaOH, H2 (1)", "2Na + 2H2O → 2NaOH + H2 balanced (1)"], "A", "2Na + 2H2O → 2NaOH + H2"),
    P("Suggest", "Suggest why a flame test cannot easily show that a sample contains both sodium and potassium compounds.", 2, ["The sodium flame colour is very intense (1)", "It hides/masks the lilac colour of potassium (1)"], "A", "Sodium yellow masks lilac")])

_ar = (35 * 75.8 + 37 * 24.2) / 100
PP(S, T, TA, "HARD",
   "Swimming pools are disinfected with chlorine compounds. Chlorine has two stable isotopes: chlorine-35 (75.8% of atoms) and chlorine-37 (24.2% of atoms). Chlorine has atomic number 17 and is in Group 7, above bromine.",
   [P("State", "State the number of protons, neutrons and electrons in a neutral atom of chlorine-37.", 3, ["17 protons (1)", "20 neutrons (1)", "17 electrons (1)"], "A", "17, 20, 17"),
    P("Calculate", "Calculate the relative atomic mass of chlorine. Give your answer to 3 significant figures.", 3, ["Weighted mean: (mass × abundance) summed / 100 (1)", "(35 × 75.8 + 37 × 24.2)/100 (1)", f"{sf(_ar,3)} (1)"], "A", sf(_ar, 3)),
    P("State", "State the electron arrangement of a chloride ion and explain why it is stable.", 2, ["2,8,8 (1)", "Full outer shell (1)"], "A", "2,8,8 full outer shell"),
    P("Explain", "Explain why chlorine is more reactive than bromine.", 3, ["Chlorine atom is smaller / has fewer shells (1)", "Incoming electron is closer to the nucleus with less shielding, so more strongly attracted (1)", "Chlorine gains an electron more easily (1)"], "A", "Smaller atom attracts electron more"),
    P("Predict", "Predict one observation when chlorine gas is bubbled into potassium bromide solution and write the word equation.", 2, ["Solution turns orange/brown (1)", "chlorine + potassium bromide → potassium chloride + bromine (1)"], "A", "Orange solution; displacement")], calc=True)

PP(S, T, TA, "EASY",
   "A shop sign is a glass tube filled with neon gas that glows red when electricity passes through it. Neon is in Group 18 (the noble gases) with atomic number 10. Argon (atomic number 18) is used in light bulbs to stop the hot filament burning away. Boiling points: helium -269 °C; neon -246 °C; argon -186 °C; krypton -153 °C.",
   [P("State", "State the electron arrangement of neon.", 1, ["2,8"], "A", "2,8"),
    P("Select", "Select why the noble gases are unreactive. A: they have a full outer shell. B: they have one outer electron. C: they are all gases. D: they have a high mass.", 1, ["A"], "A", "A"),
    P("Explain", "Explain why argon stops the filament burning away.", 2, ["Argon is unreactive / inert (1)", "So there is no oxygen to react with the hot filament (1)"], "A", "Inert, excludes oxygen"),
    P("Describe", "Describe the pattern in boiling points down Group 18.", 2, ["Boiling point increases (1)", "as you go down the group (1)"], "A", "Increases down group"),
    P("Predict", "Predict the state of krypton at -100 °C. Give a reason.", 2, ["Gas (1)", "-100 °C is above its boiling point of -153 °C (1)"], "A", "Gas")])

# ---------------- BONDING ----------------
PP(S, T, TB, "MEDIUM",
   "A cook compares table salt (sodium chloride) with sugar. A student tests both. Data: sodium chloride: melting point 801 °C; does not conduct when solid; conducts when molten or dissolved. Sugar: decomposes at about 186 °C; does not conduct when solid; does not conduct when dissolved.",
   [P("Identify", "Identify the type of bonding in sodium chloride.", 1, ["Ionic"], "A", "Ionic"),
    P("Describe", "Describe, in terms of electrons, how sodium and chlorine atoms form ions.", 3, ["Sodium atom loses one electron (1)", "to form Na⁺ (1)", "A chlorine atom gains that electron to form Cl⁻ (1)"], "A", "Na loses e-, Cl gains e-"),
    P("Explain", "Explain why sodium chloride has a high melting point.", 2, ["Strong electrostatic attraction between oppositely charged ions in the lattice (1)", "A lot of energy is needed to overcome these forces (1)"], "A", "Strong ionic lattice"),
    P("Explain", "Explain why sodium chloride conducts when molten but not when solid.", 2, ["Molten: ions are free to move and carry charge (1)", "Solid: ions are fixed in the lattice (1)"], "A", "Mobile ions only when molten"),
    P("Select", "Select the best description of sugar. A: ions in a giant lattice. B: small molecules joined by covalent bonds with weak forces between molecules. C: delocalised electrons around positive ions. D: a giant covalent structure.", 1, ["B"], "A", "B"),
    P("Explain", "Explain why dissolved sugar does not conduct electricity.", 1, ["It has no ions / free charged particles"], "A", "No ions")])

PP(S, T, TB, "HARD",
   "A drilling company uses drill bits tipped with diamond, while the engineer's pencil contains graphite. Both are forms of carbon with melting points above 3500 °C. In diamond each carbon atom bonds to four others. In graphite each carbon bonds to three others in flat layers, with weak forces between the layers. Graphite conducts electricity; diamond does not.",
   [P("State", "State the term for different forms of the same element in the same physical state.", 1, ["Allotropes"], "A", "Allotropes"),
    P("Select", "Select the bonding between carbon atoms in diamond. A: ionic. B: metallic. C: covalent. D: hydrogen bonding.", 1, ["C"], "A", "C"),
    P("Explain", "Explain why diamond has a very high melting point.", 2, ["Giant structure with many strong covalent bonds (1)", "A large amount of energy is needed to break them (1)"], "A", "Giant covalent lattice"),
    P("Explain", "Explain why graphite conducts electricity.", 3, ["Each carbon uses only 3 of its 4 outer electrons in bonding (1)", "The fourth electron is delocalised (1)", "These can move along the layers, carrying charge (1)"], "A", "Delocalised electrons"),
    P("Explain", "Explain why graphite is soft enough to be used in pencils.", 2, ["Only weak forces between layers (1)", "Layers slide over each other / flake off onto paper (1)"], "A", "Layers slide"),
    P("Explain", "Carbon dioxide also contains carbon-oxygen covalent bonds but melts at -78 °C (sublimes). Explain why it is so different from diamond.", 2, ["Carbon dioxide is made of simple molecules with weak forces between them (1)", "Little energy is needed to separate molecules (no covalent bonds broken) (1)"], "A", "Simple molecular")])

PP(S, T, TB, "EASY",
   "A bus runs on hydrogen. In its fuel cell, hydrogen (H₂) reacts with oxygen to make water (H₂O). Hydrogen has atomic number 1 and oxygen has atomic number 8. Both molecules are held together by covalent bonds.",
   [P("State", "State the electron arrangement of oxygen.", 1, ["2,6"], "A", "2,6"),
    P("Select", "Select the description that best shows the bonding in a water molecule. A: oxygen shares one pair of electrons with each of two hydrogen atoms and has two non-bonding pairs. B: oxygen gives an electron to each hydrogen atom, forming positive and negative ions. C: oxygen shares two pairs with one hydrogen atom and the other hydrogen is not bonded. D: three atoms in a row with no non-bonding pairs.", 1, ["A"], "A", "A"),
    P("State", "State what is meant by a covalent bond.", 1, ["A shared pair of electrons between two atoms (non-metals)"], "A", "Shared pair of electrons"),
    P("Explain", "Hydrogen boils at -253 °C. Explain why its boiling point is so low.", 2, ["Hydrogen is made of simple molecules (1)", "Weak forces between molecules are easily overcome (1)"], "A", "Weak intermolecular forces"),
    P("Write", "Write the balanced symbol equation for hydrogen reacting with oxygen to form water.", 2, ["Correct formulae H2, O2, H2O (1)", "2H2 + O2 → 2H2O (1)"], "A", "2H2 + O2 → 2H2O"),
    P("Suggest", "Suggest one environmental benefit of the bus having water as its only exhaust product.", 1, ["No carbon dioxide / greenhouse gas or air pollutants emitted at the point of use"], "D", "No CO2 at exhaust")])

PP(S, T, TB, "HARD",
   "Bicycle makers use aluminium alloys for frames. Pure aluminium is soft and bends easily, but an alloy of aluminium with about 5% magnesium is much stronger. Pure aluminium conducts electricity well. Aluminium atoms are smaller than magnesium atoms.",
   [P("State", "State what is meant by an alloy.", 1, ["A mixture of a metal with one or more other elements"], "A", "Mixture of a metal with other elements"),
    P("Describe", "Describe the bonding in pure aluminium.", 2, ["Lattice of positive ions (1)", "in a sea of delocalised electrons, with strong electrostatic attraction (1)"], "A", "Metallic bonding"),
    P("Explain", "Explain why pure aluminium conducts electricity.", 2, ["Delocalised electrons are free to move (1)", "and carry charge through the metal (1)"], "A", "Mobile electrons"),
    P("Explain", "Explain why pure aluminium is malleable.", 2, ["Layers of ions can slide over each other (1)", "The delocalised electrons keep the metal bonded together (1)"], "A", "Layers slide"),
    P("Explain", "Explain why the alloy is harder than pure aluminium.", 3, ["Magnesium atoms are a different size (1)", "They distort the regular layers (1)", "So layers cannot slide easily (1)"], "A", "Different sized atoms stop layers sliding"),
    P("Select", "Select the structure of the alloy. A: identical atoms in regular layers. B: regular layers with some larger atoms mixed in. C: separate molecules. D: ions in a lattice without free electrons.", 1, ["B"], "A", "B")])

# ---------------- REACTIONS AND ENERGY ----------------
PP(S, T, TR, "EASY",
   "An athlete uses an instant cold pack. Inside the pack a bag of water is surrounded by solid ammonium nitrate. When the bag is squeezed it bursts and the ammonium nitrate dissolves. A student records the temperature of the pack: Time /s: 0, 30, 60, 90, 120. Temperature /°C: 21.0, 12.0, 8.0, 9.0, 10.5. The water and salt were mixed at 0 s.",
   [P("Calculate", "Calculate the largest temperature drop.", 1, ["21.0 - 8.0 = 13.0 °C"], "A", "13.0 °C"),
    P("State", "State whether dissolving ammonium nitrate is exothermic or endothermic. Give evidence from the data.", 2, ["Endothermic (1)", "Temperature fell / energy taken in from surroundings (1)"], "A", "Endothermic; temperature fell"),
    P("Select", "Select the energy profile for this change. A: products at lower energy than reactants. B: products at higher energy than reactants. C: products and reactants at the same energy. D: energy falls then stays level.", 1, ["B"], "A", "B"),
    P("Explain", "Explain why the temperature rises after 60 s.", 2, ["The surroundings are warmer than the pack (1)", "Energy transfers from surroundings into the pack (1)"], "A", "Gains energy from surroundings"),
    P("State", "State one everyday example of an exothermic reaction.", 1, ["Combustion of fuel / hand warmer / respiration / neutralisation (any one)"], "A", "Burning fuel"),
    P("Suggest", "The test is repeated in a metal can instead of an insulated cup. Suggest how the lowest temperature would change and why.", 2, ["It would not fall as low / be higher (1)", "Metal conducts energy in from the surroundings quickly (1)"], "C", "Higher; metal conducts energy in")], calc=True)

_t = {10: 120, 20: 62, 30: 31, 40: 16}
PP(S, T, TR, "MEDIUM",
   "A pharmacy student times how long a fizzing antacid tablet takes to finish reacting in 200 cm³ of water. The tablet releases carbon dioxide. Results (water temperature /°C: time for fizzing to stop /s): 10: 120; 20: 62; 30: 31; 40: 16.",
   [P("Describe", "Describe the relationship between temperature and the time taken.", 2, ["As temperature increases the time decreases (1)", "Time roughly halves for each 10 °C rise (1)"], "B", "Time halves per 10 °C"),
    P("Calculate", "Calculate the average rate of reaction at 30 °C in 1/s, using rate = 1/time. Give your answer to 2 significant figures.", 2, ["1/31 (1)", f"{sf(1/31,2)} /s (1)"], "A", f"{sf(1/31,2)} /s"),
    P("Explain", "Explain, using collision theory, why a higher temperature increases the rate.", 3, ["Particles gain kinetic energy and move faster (1)", "More frequent collisions (1)", "A greater proportion of collisions have at least the activation energy (1)"], "A", "More frequent, more energetic collisions"),
    P("Predict", "The tablet is crushed to a powder and added to water at 20 °C. Predict the time and explain.", 3, ["Less than 62 s (1)", "Larger surface area (1)", "More particles exposed, so more collisions per second (1)"], "A", "Shorter; larger surface area"),
    P("State", "State how the carbon dioxide gas can be identified.", 1, ["Bubble through limewater, which turns milky/cloudy"], "A", "Limewater turns milky")], calc=True)

_vol = [0, 36, 60, 74, 80, 80]
_n = 0.080 / 24
_m = 2 * _n * 34.0
PP(S, T, TR, "HARD",
   "Hair salons use hydrogen peroxide solution (H₂O₂) as a bleach. It decomposes slowly into water and oxygen, and faster when manganese(IV) oxide is added. A student adds 0.50 g of manganese(IV) oxide to 50 cm³ of the solution and measures the oxygen collected. Time /s: 0, 20, 40, 60, 80, 100. Volume of O₂ /cm³: 0, 36, 60, 74, 80, 80. Mr of H₂O₂ = 34.0; 1 mol of gas occupies 24 dm³ at room temperature.",
   [P("Write", "Write the balanced symbol equation for the decomposition of hydrogen peroxide.", 2, ["Correct formulae H2O2, H2O, O2 (1)", "2H2O2 → 2H2O + O2 (1)"], "A", "2H2O2 → 2H2O + O2"),
    P("Calculate", "Calculate the mean rate of reaction in the first 20 s in cm³/s.", 2, ["36/20 (1)", "1.8 cm³/s (1)"], "C", "1.8 cm³/s"),
    P("Explain", "Explain why the rate decreases over time and why the volume stays at 80 cm³ after 80 s.", 3, ["Concentration of hydrogen peroxide falls (1)", "Fewer collisions per second (1)", "All the hydrogen peroxide has been used up, so the reaction has finished (1)"], "A", "Reactant used up"),
    P("Calculate", "Calculate the number of moles of oxygen in 80 cm³.", 2, ["80 cm³ = 0.080 dm³; 0.080/24 (1)", f"{_n:.5f} mol (accept 0.0033) (1)"], "C", f"{_n:.4f} mol"),
    P("Calculate", "Hence calculate the mass of hydrogen peroxide in the 50 cm³ sample. Give your answer to 3 significant figures.", 3, ["Mole ratio H2O2 : O2 = 2 : 1 (1)", f"Moles H2O2 = {2*_n:.5f} (1)", f"Mass = {2*_n:.5f} × 34.0 = {sf(_m,3)} g (1) (ECF)"], "C", f"{sf(_m,3)} g"),
    P("Explain", "Explain how manganese(IV) oxide increases the rate and state what happens to its mass.", 3, ["Provides an alternative pathway with lower activation energy (1)", "More particles have enough energy to react / more successful collisions (1)", "Its mass is unchanged (not used up) (1)"], "A", "Catalyst; lower Ea; mass unchanged")], calc=True)

_brk = 4 * 413 + 2 * 498
_frm = 2 * 805 + 4 * 464
_dh = _brk - _frm
PP(S, T, TR, "MEDIUM",
   "A camping stove burns methane: CH₄ + 2O₂ → CO₂ + 2H₂O (all gases). Average bond energies in kJ/mol: C-H 413; O=O 498; C=O 805; O-H 464. The structure of methane has four C-H bonds, of carbon dioxide two C=O bonds, and of water two O-H bonds per molecule. Ar: C 12, H 1.",
   [P("State", "State whether breaking bonds is exothermic or endothermic.", 1, ["Endothermic"], "A", "Endothermic"),
    P("Calculate", "Calculate the total energy needed to break all the bonds in 1 mol of CH₄ and 2 mol of O₂.", 2, ["4 × 413 + 2 × 498 (1)", f"{_brk} kJ (1)"], "A", f"{_brk} kJ"),
    P("Calculate", "Calculate the total energy released when the bonds in the products form.", 2, ["2 × 805 + 4 × 464 (1)", f"{_frm} kJ (1)"], "A", f"{_frm} kJ"),
    P("Calculate", "Hence calculate the energy change for the reaction in kJ/mol.", 2, [f"{_brk} - {_frm} (1)", f"{_dh} kJ/mol (negative sign needed) (1) (ECF)"], "A", f"{_dh} kJ/mol"),
    P("Explain", "Explain how the sign of your answer shows that the reaction is exothermic.", 1, ["Negative: more energy released forming bonds than taken in breaking bonds"], "A", "More released than absorbed"),
    P("Calculate", f"Calculate the energy released when 8.0 g of methane burns.", 2, ["8.0/16 = 0.50 mol (1)", f"0.50 × {abs(_dh)} = {0.5*abs(_dh):.0f} kJ (1)"], "A", f"{0.5*abs(_dh):.0f} kJ")], calc=True)

_o = 1.00 - 0.60
PP(S, T, TR, "EASY",
   "A boat flare contains magnesium powder. A student burns 0.60 g of magnesium ribbon in a crucible with the lid slightly open and finds the white ash, magnesium oxide, has a mass of 1.00 g. Ar: Mg 24, O 16.",
   [P("Write", "Write the word equation for the reaction.", 1, ["magnesium + oxygen → magnesium oxide"], "A", "magnesium + oxygen → magnesium oxide"),
    P("Write", "Write the balanced symbol equation.", 2, ["Correct formulae Mg, O2, MgO (1)", "2Mg + O2 → 2MgO (1)"], "A", "2Mg + O2 → 2MgO"),
    P("Calculate", "Calculate the mass of oxygen that combined with the magnesium.", 1, [f"{_o:.2f} g"], "A", f"{_o:.2f} g"),
    P("Explain", "Explain why the ash has a greater mass than the magnesium, even though mass is conserved in reactions.", 2, ["Oxygen from the air joined with the magnesium (1)", "The mass of products equals the mass of both reactants (magnesium + oxygen) (1)"], "A", "Oxygen from air added"),
    P("Select", "Select the type of reaction. A: oxidation. B: reduction. C: neutralisation. D: displacement.", 1, ["A"], "A", "A"),
    P("Show", "Show that the formula of magnesium oxide is MgO using the masses given.", 2, [f"Moles Mg = 0.60/24 = {0.60/24:.3f}; moles O = {_o:.2f}/16 = {_o/16:.3f} (1)", "Ratio 1 : 1 so MgO (1)"], "C", "0.025 mol each; 1:1")], calc=True)

_nn = 28000 / 28
_nh3 = 2 * _nn * 17 / 1000
PP(S, T, TR, "HARD",
   "A fertiliser factory makes ammonia by the Haber process: N₂(g) + 3H₂(g) ⇌ 2NH₃(g), energy change -92 kJ/mol. Typical conditions are 450 °C, 200 atmospheres and an iron catalyst. Ar: H 1, N 14.",
   [P("Select", "Select the effect of increasing pressure on the equilibrium yield of ammonia. A: decreases. B: increases. C: no change. D: decreases then increases.", 1, ["B"], "A", "B"),
    P("Explain", "Explain why high pressure increases the yield.", 2, ["There are fewer gas molecules on the right (2) than on the left (4) (1)", "Equilibrium shifts to the side with fewer molecules (1)"], "A", "Fewer molecules on product side"),
    P("Explain", "The forward reaction is exothermic. Explain why 450 °C is used although a lower temperature would give a higher yield.", 3, ["Lower temperature favours the exothermic forward reaction, giving more ammonia (1)", "But the rate would be too slow (1)", "450 °C is a compromise between yield and rate (1)"], "D", "Compromise of rate and yield"),
    P("Calculate", f"Calculate the maximum mass of ammonia that can be made from 28 kg of nitrogen.", 3, [f"Moles N2 = 28 000/28 = {_nn:.0f} (1)", f"Ratio 1 : 2, so {2*_nn:.0f} mol NH3 (1)", f"{2*_nn:.0f} × 17 = {_nh3:.0f} kg (1)"], "A", f"{_nh3:.0f} kg"),
    P("Calculate", "The factory actually makes 25.5 kg of ammonia from 28 kg of nitrogen. Calculate the percentage yield.", 2, ["25.5/34 × 100 (1)", f"{25.5/_nh3*100:.1f}% (1)"], "A", f"{25.5/_nh3*100:.1f}%"),
    P("Suggest", "Suggest one environmental problem caused by excessive use of ammonia-based fertilisers.", 2, ["Nitrates wash into rivers and lakes (1)", "Causing algal blooms, oxygen depletion and death of fish (eutrophication) (1)"], "D", "Eutrophication")], calc=True)

# ---------------- ACIDS BASES SALTS ----------------
PP(S, T, TS, "EASY",
   "Stomach acid contains hydrochloric acid and has a pH of about 1.5. A person with indigestion takes an antacid tablet containing magnesium hydroxide, Mg(OH)₂. A student tests the stomach acid with universal indicator.",
   [P("Select", "Select the colour of universal indicator in stomach acid. A: red. B: green. C: blue. D: purple.", 1, ["A"], "A", "A"),
    P("Name", "Name the salt formed when magnesium hydroxide reacts with hydrochloric acid.", 1, ["Magnesium chloride"], "A", "Magnesium chloride"),
    P("Write", "Write the balanced symbol equation for the reaction.", 2, ["Correct formulae Mg(OH)2, HCl, MgCl2, H2O (1)", "Mg(OH)2 + 2HCl → MgCl2 + 2H2O (1)"], "A", "Mg(OH)2 + 2HCl → MgCl2 + 2H2O"),
    P("State", "State the type of reaction between an acid and a base.", 1, ["Neutralisation"], "A", "Neutralisation"),
    P("Explain", "Explain why sodium hydroxide would be unsuitable as an antacid.", 2, ["Sodium hydroxide is a strong alkali / corrosive (1)", "It would damage the stomach lining / cause burns (1)"], "D", "Corrosive"),
    P("Suggest", "Suggest the pH of the stomach contents after the acid has been completely neutralised by the tablet.", 1, ["About 7 (accept 6 to 8)"], "A", "About 7")])

_na = 0.100 * 0.0240
_ca = _na / 0.0200
PP(S, T, TS, "MEDIUM",
   "A food technologist checks the acidity of a diluted cooking vinegar containing ethanoic acid, CH₃COOH. She finds that 20.0 cm³ of the diluted vinegar is neutralised by 24.0 cm³ of 0.100 mol/dm³ sodium hydroxide solution. Ar: C 12, H 1, O 16.",
   [P("Select", "Select the best apparatus to measure exactly 20.0 cm³ of vinegar. A: beaker. B: measuring cylinder. C: pipette. D: conical flask.", 1, ["C"], "B", "C"),
    P("Complete", "Complete the equation: CH₃COOH + NaOH → ______ + H₂O", 1, ["CH3COONa (sodium ethanoate)"], "A", "CH3COONa"),
    P("Calculate", "Calculate the number of moles of sodium hydroxide used.", 2, ["0.100 × 24.0/1000 (1)", f"{_na:.5f} mol (1)"], "C", f"{_na:.4f} mol"),
    P("Calculate", "Calculate the concentration of the ethanoic acid in mol/dm³.", 2, ["Mole ratio 1 : 1, so 0.00240 mol in 0.0200 dm³ (1)", f"{_ca:.3f} mol/dm³ (1)"], "C", f"{_ca:.3f} mol/dm³"),
    P("Calculate", "Calculate the concentration in g/dm³.", 2, ["Mr = 60 (1)", f"{_ca:.3f} × 60 = {_ca*60:.1f} g/dm³ (1)"], "C", f"{_ca*60:.1f} g/dm³"),
    P("Suggest", "Suggest why she repeats the titration until two results agree closely.", 2, ["To reduce the effect of random errors (1)", "To improve reliability of the mean titre (1)"], "C", "Reduce random error")], calc=True)

_ratio = 10 ** (2.9 - 1.0)
PP(S, T, TS, "HARD",
   "A farmer finds that her soil has a pH of 5.0, too acidic for wheat, and adds powdered limestone (calcium carbonate). In the school laboratory a student compares 0.1 mol/dm³ hydrochloric acid with 0.1 mol/dm³ ethanoic acid by reacting a 1 cm strip of magnesium with each. Hydrochloric acid: pH 1.0, magnesium disappears in 40 s. Ethanoic acid: pH 2.9, magnesium disappears in 210 s.",
   [P("Explain", "Explain why adding limestone raises the pH of the soil.", 2, ["Calcium carbonate is a base that neutralises the acid (1)", "Reducing the concentration of hydrogen ions (1)"], "A", "Neutralises acid"),
    P("Write", "Write the balanced symbol equation for calcium carbonate reacting with hydrochloric acid.", 2, ["Correct formulae (1)", "CaCO3 + 2HCl → CaCl2 + H2O + CO2 (1)"], "A", "CaCO3 + 2HCl → CaCl2 + H2O + CO2"),
    P("Explain", "Explain, in terms of ionisation, the difference between a strong acid and a weak acid.", 2, ["Strong acid is completely ionised in water (1)", "Weak acid is only partially ionised (1)"], "A", "Complete vs partial ionisation"),
    P("Explain", "Explain why ethanoic acid reacts more slowly with magnesium than hydrochloric acid of the same concentration.", 3, ["Ethanoic acid is only partially ionised (1)", "Lower concentration of hydrogen ions (higher pH 2.9 vs 1.0) (1)", "Fewer collisions between hydrogen ions and magnesium per second (1)"], "A", "Fewer H+ ions"),
    P("Calculate", "Each decrease of 1 pH unit means the hydrogen ion concentration is 10 times greater. Calculate how many times greater the hydrogen ion concentration is in the hydrochloric acid than in the ethanoic acid. Give your answer to 2 significant figures.", 3, ["pH difference = 2.9 - 1.0 = 1.9 (1)", "10^1.9 (1)", f"{sf(_ratio,2)} times (1)"], "C", f"{sf(_ratio,2)} times")], calc=True)

_nm = 4.0 / 79.5
_my = _nm * 249.6
PP(S, T, TS, "MEDIUM",
   "A gardening company makes copper(II) sulfate crystals for use as a fungicide. Excess copper(II) oxide powder is added to warm dilute sulfuric acid and stirred until no more dissolves. The mixture is filtered and the blue filtrate is partly evaporated, then left to crystallise. Ar: Cu 63.5, O 16.0. Mr of CuO = 79.5; Mr of CuSO₄·5H₂O = 249.6.",
   [P("Write", "Write the balanced symbol equation for the reaction of copper(II) oxide with sulfuric acid.", 2, ["Correct formulae CuO, H2SO4, CuSO4, H2O (1)", "CuO + H2SO4 → CuSO4 + H2O (1)"], "A", "CuO + H2SO4 → CuSO4 + H2O"),
    P("Explain", "Explain why an excess of copper(II) oxide is used.", 2, ["To make sure all the acid reacts (1)", "The excess is insoluble and is removed by filtering, so the product is not contaminated with acid (1)"], "A", "Ensures all acid used"),
    P("State", "State what is left behind in the filter paper.", 1, ["Unreacted copper(II) oxide"], "A", "Copper(II) oxide"),
    P("Explain", "Explain why the filtrate is only partly evaporated rather than boiled to dryness.", 2, ["Crystals form on cooling the saturated solution (1)", "Heating to dryness would drive off the water of crystallisation / give powder not crystals (1)"], "B", "Keep water of crystallisation"),
    P("Calculate", "Calculate the maximum mass of crystals that could be made from 4.0 g of copper(II) oxide. Give your answer to 3 significant figures.", 3, [f"Moles CuO = 4.0/79.5 = {_nm:.4f} (1)", "Ratio 1 : 1 with CuSO4·5H2O (1)", f"{_nm:.4f} × 249.6 = {sf(_my,3)} g (1)"], "A", f"{sf(_my,3)} g"),
    P("Select", "Select the best method to prepare an insoluble salt such as barium sulfate. A: reacting a metal with acid. B: titration. C: precipitation by mixing two solutions. D: evaporating sea water.", 1, ["C"], "A", "C")], calc=True)

# ---------------- METALS AND REACTIVITY ----------------
PP(S, T, TM, "EASY",
   "A class tests four metals W, X, Y and Z. Results with cold water: W slow bubbles; X no reaction; Y no reaction; Z vigorous fizzing, moves on the surface. Results with dilute hydrochloric acid: W fast bubbles; X slow bubbles; Y no reaction; Z explosive reaction. A clean iron nail is also placed in blue copper(II) sulfate solution.",
   [P("Place", "Place the four metals in order of reactivity, most reactive first.", 2, ["Z, W, X, Y in this order; award 1 if only one adjacent pair is swapped (2)"], "A", "Z, W, X, Y"),
    P("Identify", "Identify the gas produced when the metals react with acid.", 1, ["Hydrogen"], "A", "Hydrogen"),
    P("Describe", "Describe the test for this gas.", 1, ["Lit splint gives a squeaky pop"], "A", "Squeaky pop"),
    P("Explain", "After 20 minutes the nail is coated in a brown solid and the blue solution is paler. Explain these observations.", 2, ["Iron is more reactive than copper so displaces it from solution (1)", "Brown solid is copper; blue Cu²⁺ ions used up (1)"], "A", "Iron displaces copper"),
    P("Write", "Write the word equation for this reaction.", 1, ["iron + copper(II) sulfate → iron(II) sulfate + copper"], "A", "iron + copper sulfate → iron sulfate + copper"),
    P("Predict", "Predict whether metal Y would displace metal X from a solution of X's nitrate. Give a reason.", 2, ["No (1)", "Y is less reactive than X (1)"], "D", "No; less reactive")])

PP(S, T, TM, "MEDIUM",
   "A steel footbridge in a coastal town rusts quickly. A student places iron nails in four test tubes for a week. Tube 1: dry air with a drying agent. Tube 2: boiled water with a layer of oil on top. Tube 3: tap water open to the air. Tube 4: salt water open to the air. Only tubes 3 and 4 show rust, tube 4 the most.",
   [P("Select", "Select the conditions needed for iron to rust. A: oxygen only. B: water only. C: oxygen and water. D: carbon dioxide and water.", 1, ["C"], "A", "C"),
    P("Explain", "Explain why the nails in tubes 1 and 2 do not rust.", 2, ["Tube 1 has no water (1)", "Tube 2 has no oxygen (boiling removes dissolved oxygen, oil stops air entering) (1)"], "B", "No water; no oxygen"),
    P("Suggest", "Suggest why the nail in tube 4 rusts more than in tube 3.", 2, ["Dissolved salt makes the water a better conductor/electrolyte (1)", "Speeds up the oxidation of iron (1)"], "D", "Salt speeds rusting"),
    P("Write", "Write the half-equation for iron atoms being oxidised to Fe²⁺ ions.", 2, ["Fe → Fe2+ (1)", "+ 2e− (balanced) (1)"], "A", "Fe → Fe²⁺ + 2e⁻"),
    P("Explain", "Zinc blocks are fixed to the steel hull of a ship. Explain how this protects the steel.", 3, ["Zinc is more reactive than iron (1)", "Zinc loses electrons / is oxidised in preference to iron (1)", "The zinc corrodes instead, so the iron is protected even if the surface is scratched (1)"], "D", "Sacrificial protection")])

PP(S, T, TM, "HARD",
   "Aluminium for bicycle frames is extracted by electrolysis of aluminium oxide (Al₂O₃) dissolved in molten cryolite at about 950 °C, using carbon electrodes. Ar: Al 27.0, O 16.0.",
   [P("Explain", "Explain why the aluminium oxide must be molten or dissolved, not solid, for electrolysis to work.", 2, ["Ions are free to move (1)", "and carry charge between the electrodes (1)"], "A", "Ions free to move"),
    P("Select", "Select the half-equation at the cathode. A: Al → Al³⁺ + 3e⁻. B: Al³⁺ + 3e⁻ → Al. C: Al³⁺ → Al + 3e⁻. D: O²⁻ + 2e⁻ → O.", 1, ["B"], "A", "B"),
    P("Write", "Write the half-equation for the reaction at the anode, where oxygen gas forms.", 2, ["2O2− → O2 (1)", "+ 4e− (1)"], "A", "2O²⁻ → O₂ + 4e⁻"),
    P("Explain", "Explain why the carbon anodes need to be replaced regularly.", 2, ["Oxygen formed at the anode reacts with the hot carbon (1)", "forming carbon dioxide, so the anode burns away (1)"], "A", "Anode burns away"),
    P("Calculate", f"Calculate the maximum mass of aluminium produced from 1000 kg of aluminium oxide. Give your answer to 3 significant figures.", 3, [f"Mr Al2O3 = 102; moles = 1000/102 = {1000/102:.2f} kmol (1)", f"Ratio 1 : 2 so {2000/102:.2f} kmol Al (1)", f"× 27.0 = {sf(2000/102*27,3)} kg (1)"], "A", f"{sf(2000/102*27,3)} kg"),
    P("Suggest", "Aluminium smelters are often built near hydroelectric power stations. Suggest two reasons.", 2, ["Electrolysis needs very large amounts of electricity (1)", "Hydroelectric power is cheap and low in carbon dioxide emissions (1)"], "D", "Large cheap clean electricity")], calc=True)

PP(S, T, TM, "MEDIUM",
   "A student builds simple cells by connecting a copper strip in copper(II) sulfate solution to a strip of another metal in its own sulfate solution, using a salt bridge. The voltmeter readings are: lead 0.47 V; iron 0.78 V; zinc 1.10 V; magnesium 2.71 V. In every cell electrons flow through the wire from the other metal to the copper.",
   [P("Describe", "Describe the pattern between the voltage and the reactivity of the other metal.", 2, ["The more reactive the metal, the higher the voltage (1)", "Order of voltage matches the reactivity series (Pb < Fe < Zn < Mg) (1)"], "B", "More reactive gives higher voltage"),
    P("State", "In the zinc-copper cell, state which strip is the negative terminal.", 1, ["Zinc"], "A", "Zinc"),
    P("Explain", "Explain why the zinc strip gets thinner during use.", 2, ["Zinc atoms lose electrons to form Zn²⁺ ions (1)", "The ions go into solution so the strip dissolves (1)"], "A", "Zinc oxidised to ions"),
    P("Predict", "Predict the voltage of a cell made from magnesium and zinc strips. Show your working.", 2, ["2.71 - 1.10 (1)", "1.61 V (1)"], "C", "1.61 V"),
    P("Write", "Write the half-equation for the reaction at the copper strip.", 2, ["Cu2+ + 2e− (1)", "→ Cu (balanced) (1)"], "A", "Cu²⁺ + 2e⁻ → Cu"),
    P("Suggest", "Suggest the purpose of the salt bridge.", 1, ["Completes the circuit by allowing ions to move / balances charge"], "A", "Allows ion flow")])

# ---------------- ORGANIC & ENVIRONMENT ----------------
PP(S, T, TO, "EASY",
   "Crude oil is separated into fractions in a tower that is hot at the bottom and cooler at the top. Data (fraction: carbon atoms per molecule: boiling range /°C: use): petrol: 5-10: 40-170: car fuel; kerosene: 10-16: 170-250: jet fuel; diesel: 14-20: 250-350: lorry fuel; bitumen: more than 70: above 500: road surfaces.",
   [P("Select", "Select the fraction collected nearest the top of the tower. A: bitumen. B: diesel. C: kerosene. D: petrol.", 1, ["D"], "A", "D"),
    P("Describe", "Describe the pattern between the number of carbon atoms and boiling range.", 2, ["More carbon atoms gives a higher boiling range (1)", "Consistent trend from petrol to bitumen (1)"], "B", "Longer molecules boil higher"),
    P("Explain", "Explain, in terms of intermolecular forces, why larger molecules have higher boiling points.", 2, ["Stronger forces between larger molecules (1)", "More energy needed to separate them (1)"], "A", "Stronger forces"),
    P("State", "Alkanes have the general formula CₙH₂ₙ₊₂. State the formula of octane, which has 8 carbon atoms.", 1, ["C8H18"], "A", "C8H18"),
    P("State", "State what is meant by a hydrocarbon.", 1, ["A compound containing only hydrogen and carbon"], "A", "Only C and H"),
    P("Write", "Write the balanced symbol equation for the complete combustion of methane.", 2, ["Correct formulae CH4, O2, CO2, H2O (1)", "CH4 + 2O2 → CO2 + 2H2O (1)"], "A", "CH4 + 2O2 → CO2 + 2H2O")])

PP(S, T, TO, "MEDIUM",
   "A recycling plant sorts plastic bottles made of poly(ethene). Poly(ethene) is made by addition polymerisation of ethene, C₂H₄. A student notices that most plastics thrown away in landfill sites do not rot, even after many years.",
   [P("State", "State what is meant by a monomer.", 1, ["A small molecule that joins with many others to form a polymer"], "A", "Small repeating molecule"),
    P("Describe", "Describe the test that shows ethene is unsaturated.", 2, ["Add (shake with) bromine water (1)", "Orange/brown colour changes to colourless (1)"], "A", "Bromine water decolourises"),
    P("Explain", "Explain why ethene can polymerise but ethane cannot.", 2, ["Ethene has a C=C double bond (1)", "which opens so molecules can join; ethane is saturated with only single bonds (1)"], "A", "Double bond opens"),
    P("Write", "Write the repeating unit of poly(ethene).", 1, ["-CH2-CH2- (accept (CH2CH2)n)"], "A", "-CH2-CH2-"),
    P("Suggest", "Suggest why plastics do not rot in landfill sites.", 2, ["Microorganisms cannot break down the strong covalent bonds / long chains (1)", "So they persist in the environment for a very long time (1)"], "D", "Not biodegradable"),
    P("Suggest", "Suggest one advantage and one disadvantage of recycling poly(ethene) by melting and remoulding.", 2, ["Advantage e.g. saves crude oil / reduces landfill (1)", "Disadvantage e.g. needs sorting / uses energy / quality drops (1)"], "D", "Advantage and disadvantage")])

_mr = 12 * 8 + 18
_nO = 50000 / _mr
_co2 = _nO * 8 * 44 / 1000
PP(S, T, TO, "HARD",
   "A transport study compares a petrol car with an electric car. Petrol is treated as pure octane, C₈H₁₈. Complete combustion: 2C₈H₁₈ + 25O₂ → 16CO₂ + 18H₂O. A driver uses 50.0 kg of petrol each month. Ar: C 12.0, H 1.0, O 16.0.",
   [P("Show", "Show that the equation is balanced by counting the oxygen atoms on each side.", 2, ["Left: 25 × 2 = 50 (1)", "Right: 16 × 2 + 18 = 50 (1)"], "A", "50 = 50"),
    P("Calculate", "Calculate the relative formula mass of octane.", 1, [f"{_mr}"], "A", str(_mr)),
    P("Calculate", "Calculate the mass of carbon dioxide produced in a month. Give your answer to 3 significant figures.", 4, [f"Moles octane = 50 000/{_mr} = {_nO:.1f} (1)", "Mole ratio octane : CO2 = 1 : 8 (1)", f"Moles CO2 = {_nO*8:.0f}; Mr CO2 = 44 (1)", f"Mass = {sf(_co2,3)} kg (1)"], "A", f"{sf(_co2,3)} kg"),
    P("Explain", "Explain how carbon dioxide causes an enhanced greenhouse effect.", 3, ["Carbon dioxide absorbs infrared radiation emitted by the Earth (1)", "and re-radiates it, trapping heat in the atmosphere (1)", "More carbon dioxide leads to a rise in average global temperature (1)"], "A", "Absorbs infrared, traps heat"),
    P("Evaluate", "The electric car has no exhaust. Evaluate whether it is always better for the climate.", 2, ["Strength: no exhaust carbon dioxide / improves local air quality (1)", "Limitation: depends on how the electricity is generated (e.g. coal) / battery manufacture (1)"], "D", "Depends on electricity source")], calc=True)

_nso2 = 6.4e6 / 64
_caco3 = _nso2 * 100 / 1e6
PP(S, T, TO, "HARD",
   "A coal-fired power station burns coal containing sulfur and would release 6.4 tonnes of sulfur dioxide (SO₂) each day. The flue gases pass through a slurry of calcium carbonate: 2CaCO₃ + 2SO₂ + O₂ → 2CaSO₄ + 2CO₂. Ar: Ca 40, C 12, O 16, S 32. 1 tonne = 1 000 000 g.",
   [P("Explain", "Explain how sulfur dioxide forms when coal burns.", 2, ["Sulfur impurities in the coal (1)", "react with oxygen when burned: S + O2 → SO2 (1)"], "A", "Sulfur burns in oxygen"),
    P("Describe", "Describe how sulfur dioxide causes acid rain.", 2, ["It dissolves in rain water / reacts with water and oxygen (1)", "forming acids (sulfurous/sulfuric), lowering the pH (1)"], "A", "Dissolves to form acid"),
    P("State", "State two effects of acid rain.", 2, ["Any one effect e.g. kills trees; harms fish in lakes (1)", "A different second effect e.g. erodes limestone/marble buildings; corrodes metals (1)"], "D", "Damages trees, lakes, buildings"),
    P("Calculate", "Calculate the mass of calcium carbonate, in tonnes, needed each day.", 4, [f"Mr SO2 = 64; moles = 6 400 000/64 = {_nso2:.1e} (1)", "Ratio SO2 : CaCO3 = 1 : 1 (1)", "Mr CaCO3 = 100 (1)", f"Mass = {_caco3:.1f} tonnes (1)"], "A", f"{_caco3:.1f} tonnes"),
    P("Suggest", "Suggest one disadvantage of this method of removing sulfur dioxide.", 1, ["Produces carbon dioxide (greenhouse gas) / limestone quarrying damages landscape / waste solid to dispose of"], "D", "Produces CO2"),
    P("Suggest", "Suggest one use for the calcium sulfate produced.", 1, ["Plasterboard / plaster / cement additive"], "D", "Plasterboard")], calc=True)

PP(S, T, TO, "EASY",
   "A farm in Brazil makes ethanol (C₂H₅OH) fuel by fermenting sugar from sugar cane. Yeast converts glucose (C₆H₁₂O₆) into ethanol and carbon dioxide at about 30 °C without air. The mixture is then distilled. Ethanol boils at 78 °C and water at 100 °C.",
   [P("Complete", "Complete the word equation: glucose → ______ + ______", 1, ["ethanol + carbon dioxide (both for the mark)"], "A", "ethanol + carbon dioxide"),
    P("Write", "Write the balanced symbol equation for the fermentation.", 2, ["Correct formulae (1)", "C6H12O6 → 2C2H5OH + 2CO2 (1)"], "A", "C6H12O6 → 2C2H5OH + 2CO2"),
    P("Explain", "Explain why the mixture is kept at about 30 °C.", 2, ["Too cold: enzymes in yeast work too slowly (1)", "Too hot: enzymes are denatured (1)"], "A", "Enzymes work best"),
    P("Explain", "Explain how distillation separates ethanol from water.", 2, ["Ethanol has the lower boiling point so evaporates first (1)", "Its vapour is condensed and collected at about 78 °C (1)"], "A", "Different boiling points"),
    P("Write", "Write the balanced symbol equation for the complete combustion of ethanol.", 2, ["Correct formulae (1)", "C2H5OH + 3O2 → 2CO2 + 3H2O (1)"], "A", "C2H5OH + 3O2 → 2CO2 + 3H2O")])

# ---------------- CALCULATIONS ----------------
PP(S, T, TC, "EASY",
   "A baker adds sodium hydrogencarbonate (baking soda, NaHCO₃) to a cake mixture. When heated it decomposes: 2NaHCO₃ → Na₂CO₃ + H₂O + CO₂. The carbon dioxide makes the cake rise. Ar: H 1.0, C 12.0, O 16.0, Na 23.0. One mole of gas occupies 24 dm³ at room temperature.",
   [P("Calculate", "Calculate the relative formula mass of NaHCO₃.", 2, ["23.0 + 1.0 + 12.0 + 3 × 16.0 (1)", "84.0 (1)"], "A", "84.0"),
    P("Calculate", "Calculate the number of moles in 8.4 g of NaHCO₃.", 2, ["moles = mass/Mr = 8.4/84 (1)", "0.10 mol (1)"], "A", "0.10 mol"),
    P("Calculate", "Calculate the number of moles of carbon dioxide released from 8.4 g of NaHCO₃.", 1, ["0.050 mol (ratio 2 : 1)"], "A", "0.050 mol"),
    P("Calculate", "Calculate the volume of carbon dioxide released at room temperature.", 2, ["0.050 × 24 (1)", "1.2 dm³ (1)"], "A", "1.2 dm³"),
    P("Explain", "Explain why the mass of the cake mixture decreases during baking.", 2, ["Carbon dioxide (and steam) are gases that escape (1)", "so their mass leaves the mixture (1)"], "A", "Gases escape")], calc=True)

_c = 5.85 / 58.5 / 0.250
PP(S, T, TC, "MEDIUM",
   "A pool technician makes a salt solution for a salt-water chlorinator. She dissolves 5.85 g of sodium chloride (NaCl) in water to make 250 cm³ of solution. Ar: Na 23.0, Cl 35.5.",
   [P("Calculate", "Calculate the relative formula mass of sodium chloride.", 1, ["58.5"], "A", "58.5"),
    P("Calculate", "Calculate the number of moles of sodium chloride dissolved.", 2, ["5.85/58.5 (1)", "0.100 mol (1)"], "A", "0.100 mol"),
    P("Calculate", "Calculate the concentration of the solution in mol/dm³.", 2, ["0.100/0.250 (1)", f"{_c:.3f} mol/dm³ (1) (ECF)"], "A", f"{_c:.3f} mol/dm³"),
    P("Calculate", "Calculate the concentration in g/dm³.", 2, [f"{_c:.3f} × 58.5 (1)", f"{_c*58.5:.1f} g/dm³ (1)"], "A", f"{_c*58.5:.1f} g/dm³"),
    P("Calculate", "25.0 cm³ of this solution is diluted with water to 250 cm³. Calculate the new concentration in mol/dm³.", 2, ["Diluted ten times (1)", f"{_c/10:.4f} mol/dm³ (1)"], "A", f"{_c/10:.4f} mol/dm³"),
    P("Write", "Chlorine forms at the anode during electrolysis of the salt solution. Write the half-equation.", 2, ["2Cl− → Cl2 (1)", "+ 2e− (1)"], "A", "2Cl⁻ → Cl₂ + 2e⁻")], calc=True)

_mfe2o3 = 2 * 55.8 + 3 * 16.0
_nfe = 800000 / _mfe2o3
_fe = _nfe * 2 * 55.8 / 1000
PP(S, T, TC, "HARD",
   "Steel for bicycle frames starts as iron from a blast furnace, where carbon monoxide reduces iron(III) oxide: Fe₂O₃ + 3CO → 2Fe + 3CO₂. A furnace is loaded with 1000 kg of ore that is 80.0% iron(III) oxide by mass. Ar: Fe 55.8, O 16.0, C 12.0.",
   [P("Calculate", "Calculate the mass of iron(III) oxide in the ore and its relative formula mass.", 2, ["800 kg (1)", f"Mr = {_mfe2o3:.1f} (1)"], "A", f"800 kg; Mr {_mfe2o3:.1f}"),
    P("Calculate", "Calculate the maximum mass of iron that can be produced. Give your answer to 3 significant figures.", 3, [f"Moles Fe2O3 = 800 000/{_mfe2o3:.1f} = {_nfe:.0f} mol (1)", "Ratio 1 : 2 (1)", f"Mass Fe = {sf(_fe,3)} kg (1)"], "A", f"{sf(_fe,3)} kg"),
    P("Calculate", "The furnace actually produces 480 kg of iron. Calculate the percentage yield.", 2, [f"480/{_fe:.1f} × 100 (1)", f"{sf(480/_fe*100,3)}% (1)"], "A", f"{sf(480/_fe*100,3)}%"),
    P("Suggest", "Suggest two reasons why the percentage yield is less than 100%.", 2, ["One reason e.g. reaction incomplete / reversible (1)", "A second reason e.g. some iron lost in slag or dust / impurities in ore (1)"], "C", "Incomplete reaction, losses"),
    P("Explain", "Explain why carbon monoxide is described as a reducing agent in this reaction.", 2, ["It removes oxygen from iron(III) oxide (1)", "and is itself oxidised to carbon dioxide (1)"], "A", "Removes oxygen"),
    P("Explain", "Explain why aluminium cannot be extracted from its ore by heating with carbon.", 1, ["Aluminium is more reactive than carbon so carbon cannot displace it"], "A", "Aluminium more reactive than carbon")], calc=True)

PP(S, T, TC, "EASY",
   "A garden centre sells two nitrogen fertilisers: ammonium nitrate, NH₄NO₃, at 2.40 dollars per kg and urea, CO(NH₂)₂, at 2.80 dollars per kg. Plants need the nitrogen. Ar: H 1.0, C 12.0, N 14.0, O 16.0.",
   [P("Calculate", "Calculate the relative formula mass of ammonium nitrate.", 1, ["80.0"], "A", "80.0"),
    P("Calculate", "Calculate the percentage of nitrogen by mass in ammonium nitrate.", 2, ["28/80 × 100 (1)", "35.0% (1)"], "A", "35.0%"),
    P("Calculate", "Calculate the percentage of nitrogen by mass in urea.", 2, ["Mr urea = 60.0 (1)", f"28/60 × 100 = {28/60*100:.1f}% (1)"], "A", f"{28/60*100:.1f}%"),
    P("Calculate", "Calculate the cost of 1 kg of nitrogen from each fertiliser. Give your answers to 3 significant figures.", 3, ["Ammonium nitrate: 2.40/0.350 (1)", f"= {sf(2.40/0.35,3)} dollars (1)", f"Urea: 2.80/0.467 = {sf(2.80/(28/60),3)} dollars (1)"], "C", f"{sf(2.40/0.35,3)} and {sf(2.80/(28/60),3)} dollars"),
    P("Justify", "Justify which fertiliser is better value.", 2, ["Urea (1)", f"Cheaper per kg of nitrogen ({sf(2.80/(28/60),3)} compared with {sf(2.40/0.35,3)} dollars) (1)"], "D", "Urea cheaper per kg N")], calc=True)

_mm = 24.3 + 32.1 + 64.0
_n1 = 2.40 / _mm
_n2 = 2.52 / 18.0
PP(S, T, TC, "HARD",
   "Bath salts contain hydrated magnesium sulfate, MgSO₄·xH₂O. A student heats 4.92 g of the crystals in a crucible until the mass stops changing. The white anhydrous magnesium sulfate left has a mass of 2.40 g. Ar: H 1.0, O 16.0, Mg 24.3, S 32.1.",
   [P("Calculate", "Calculate the mass of water lost.", 1, ["4.92 - 2.40 = 2.52 g"], "A", "2.52 g"),
    P("Explain", "Explain why the student heats until the mass stops changing.", 2, ["Constant mass shows no more water is being lost (1)", "So all the water of crystallisation has been removed (1)"], "C", "Ensures all water removed"),
    P("Calculate", "Calculate the number of moles of anhydrous magnesium sulfate. Give your answer to 3 significant figures.", 2, [f"Mr = {_mm:.1f} (1)", f"2.40/{_mm:.1f} = {sf(_n1,3)} mol (1)"], "A", f"{sf(_n1,3)} mol"),
    P("Calculate", "Calculate the number of moles of water lost.", 2, ["Mr H2O = 18.0 (1)", f"2.52/18.0 = {_n2:.3f} mol (1)"], "A", f"{_n2:.3f} mol"),
    P("Determine", "Determine the value of x.", 2, [f"Ratio {_n2:.3f} / {sf(_n1,3)} = {_n2/_n1:.2f} (1)", "x = 7 (1)"], "A", "x = 7"),
    P("Suggest", "A second student obtains x = 6.2. Suggest one error that could explain why x is lower than 7.", 2, ["Crystals were not heated long enough / not all water driven off (1)", "So the calculated mass of water lost was too small (1)"], "C", "Incomplete heating")], calc=True)

write("pp-chemistry-a.json")
