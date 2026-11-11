from common import *
S = "Chemistry"
Ar = {"H": 1, "C": 12, "N": 14, "O": 16, "Na": 23, "Mg": 24, "Al": 27, "S": 32, "Cl": 35.5, "K": 39, "Ca": 40, "Fe": 56, "Cu": 63.5, "Zn": 65}

# ---- Atomic structure & periodic table ----
T = "Atomic structure and the periodic table"
add(S, T, "Atomic structure", "EASY", 3, "An atom of sodium has atomic number 11 and mass number 23.\n(a) State the number of protons, neutrons and electrons. [2]\n(b) Write its electronic configuration. [1]",
    ["(a) BP1 (1): protons 11, electrons 11", "BP2 (1): neutrons 12", "(b) BP1 (1): 2,8,1"], "(a) 11p, 12n, 11e  (b) 2,8,1", command=["State", "Write"], criterion="A")
add(S, T, "Isotopes", "MEDIUM", 4, "Chlorine has two isotopes: chlorine-35 (75%) and chlorine-37 (25%).\n(a) State one difference and one similarity between them. [2]\n(b) Calculate the relative atomic mass of chlorine. [2]",
    ["(a) BP1 (1): different number of neutrons", "BP2 (1): same number of protons/electrons/chemical properties", "(b) BP1 (1): (35×75 + 37×25)/100", f"BP2 (1): {fmt((35*75+37*25)/100)}"], f"(b) {fmt((35*75+37*25)/100)}", command=["State", "Calculate"], criterion="A")
add(S, T, "Periodic table trends", "MEDIUM", 4, "Explain why potassium is more reactive than lithium.",
    ["BP1 (1): both have one outer electron", "BP2 (1): potassium atom is larger / outer electron further from nucleus", "BP3 (1): weaker attraction (more shielding)", "BP4 (1): electron lost more easily"], "see mark scheme", command=["Explain"], criterion="C")
add(S, T, "Periodic table trends", "EASY", 3, "State three properties of transition metals.",
    ["BP1 (1): high melting points / dense", "BP2 (1): form coloured compounds", "BP3 (1): act as catalysts / variable oxidation states (any three)"], "see mark scheme", command=["State"], criterion="A", qtype="SHORT")

# ---- Bonding ----
T = "Bonding and structure"
add(S, T, "Ionic bonding", "EASY", 3, "Describe how magnesium and chlorine form magnesium chloride, MgCl₂.",
    ["BP1 (1): magnesium loses two electrons forming Mg²⁺", "BP2 (1): each chlorine gains one electron forming Cl⁻", "BP3 (1): electrostatic attraction between oppositely charged ions"], "see mark scheme", command=["Describe"], criterion="A")
add(S, T, "Covalent bonding", "EASY", 2, "Draw a dot-and-cross diagram for a molecule of water.",
    ["BP1 (1): oxygen with two shared pairs and two lone pairs", "BP2 (1): two hydrogen atoms each sharing one pair"], "see mark scheme", command=["Draw"], criterion="A", qtype="SHORT")
add(S, T, "Structure and properties", "MEDIUM", 5, "Explain why (a) sodium chloride conducts electricity only when molten or dissolved (b) diamond has a very high melting point.",
    ["(a) BP1 (1): ions free to move when molten/dissolved", "BP2 (1): in the solid, ions are fixed in lattice", "(b) BP1 (1): giant covalent structure", "BP2 (1): many strong covalent bonds must be broken", "BP3 (1): requires a lot of energy"], "see mark scheme", command=["Explain"], criterion="C")
add(S, T, "Metallic bonding", "MEDIUM", 3, "Explain why metals are malleable and good electrical conductors.",
    ["BP1 (1): layers of positive ions slide over each other", "BP2 (1): sea of delocalised electrons", "BP3 (1): electrons carry charge through the metal"], "see mark scheme", command=["Explain"], criterion="C")

# ---- Calculations ----
T = "Chemical calculations"
Mr = 2 * Ar["Na"] + Ar["S"] + 4 * Ar["O"]
add(S, T, "Relative formula mass", "EASY", 2, "Calculate the relative formula mass of sodium sulfate, Na₂SO₄ (Ar: Na = 23, S = 32, O = 16).",
    ["BP1 (1): 2×23 + 32 + 4×16", f"BP2 (1): {fmt(Mr)}"], fmt(Mr), command=["Calculate"], criterion="A", qtype="SHORT")
m = 25.0; Mrc = Ar["C"] + 3 * Ar["O"] + Ar["Ca"]
add(S, T, "Moles", "MEDIUM", 4, "Calculate the mass of carbon dioxide produced when 25.0 g of calcium carbonate decomposes completely: CaCO₃ → CaO + CO₂ (Ar: Ca = 40, C = 12, O = 16).",
    ["BP1 (1): Mr(CaCO₃) = 100", "BP2 (1): moles = 25/100 = 0.25", "BP3 (1): 1:1 ratio so 0.25 mol CO₂", "BP4 (1): 0.25 × 44 = 11.0 g"], "11.0 g", command=["Calculate"], criterion="A")
add(S, T, "Percentage composition", "MEDIUM", 3, "Calculate the percentage by mass of iron in iron(III) oxide, Fe₂O₃ (Ar: Fe = 56, O = 16).",
    ["BP1 (1): Mr = 160", "BP2 (1): 112/160 × 100", f"BP3 (1): {fmt(112/160*100)}%"], f"{fmt(112/160*100)}%", command=["Calculate"], criterion="A")
add(S, T, "Empirical formula", "HARD", 5, "A compound contains 40.0% carbon, 6.7% hydrogen and 53.3% oxygen by mass. Calculate its empirical formula.",
    ["BP1 (1): moles C = 40/12 = 3.33", "BP2 (1): H = 6.7/1 = 6.7", "BP3 (1): O = 53.3/16 = 3.33", "BP4 (1): ratio 1 : 2 : 1", "BP5 (1): CH₂O"], "CH₂O", command=["Calculate"], criterion="A")
add(S, T, "Concentration", "MEDIUM", 3, "20.0 g of sodium hydroxide (Mr = 40) is dissolved to make 500 cm³ of solution. Calculate the concentration in mol/dm³.",
    ["BP1 (1): moles = 20/40 = 0.5", "BP2 (1): 0.5 ÷ 0.5 dm³", "BP3 (1): 1.0 mol/dm³"], "1.0 mol/dm³", command=["Calculate"], criterion="A")
add(S, T, "Titration", "HARD", 6, "25.0 cm³ of sodium hydroxide solution is neutralised by 20.0 cm³ of 0.100 mol/dm³ hydrochloric acid: NaOH + HCl → NaCl + H₂O.\n(a) Calculate the moles of HCl used. [2]\n(b) Calculate the concentration of the sodium hydroxide. [3]\n(c) State why a burette is used. [1]",
    ["(a) BP1 (1): 0.100 × 0.0200", "BP2 (1): 0.002 mol", "(b) BP1 (1): 1:1 ratio so 0.002 mol NaOH", "BP2 (1): 0.002 ÷ 0.0250", "BP3 (1): 0.080 mol/dm³", "(c) BP1 (1): to measure variable volumes accurately / to add acid dropwise"], "(b) 0.080 mol/dm³", command=["Calculate", "State"], criterion="B")
add(S, T, "Gas volumes", "MEDIUM", 3, "Calculate the volume of hydrogen at room temperature and pressure (24 dm³/mol) produced when 0.15 mol of magnesium reacts with excess acid.",
    ["BP1 (1): Mg + 2HCl → MgCl₂ + H₂ (1:1)", "BP2 (1): 0.15 mol H₂", "BP3 (1): 0.15 × 24 = 3.6 dm³"], "3.6 dm³", command=["Calculate"], criterion="A")

# ---- Reactions & energetics ----
T = "Chemical reactions and energy"
add(S, T, "Equations", "EASY", 3, "Balance: (a) H₂ + O₂ → H₂O  (b) Mg + HCl → MgCl₂ + H₂  (c) Fe + O₂ → Fe₂O₃",
    ["(a) BP1 (1): 2H₂ + O₂ → 2H₂O", "(b) BP1 (1): Mg + 2HCl → MgCl₂ + H₂", "(c) BP1 (1): 4Fe + 3O₂ → 2Fe₂O₃"], "see mark scheme", command=["Balance"], criterion="A")
add(S, T, "Rates of reaction", "MEDIUM", 4, "Explain, using collision theory, why increasing the temperature increases the rate of reaction.",
    ["BP1 (1): particles have more kinetic energy / move faster", "BP2 (1): more frequent collisions", "BP3 (1): more particles have energy ≥ activation energy", "BP4 (1): more successful collisions per second"], "see mark scheme", command=["Explain"], criterion="C")
add(S, T, "Rates of reaction", "HARD", 8, "A student investigates how the concentration of hydrochloric acid affects the rate of reaction with marble chips by measuring the volume of gas produced.\n(a) State the IV, DV and two CVs. [4]\n(b) Describe how the rate can be determined from the results. [2]\n(c) Predict and explain the result when acid concentration is doubled. [2]",
    ["(a) BP1 (1): IV = concentration of acid", "BP2 (1): DV = volume of gas (per time)", "BP3 (1): CV = mass/size of marble chips", "BP4 (1): CV = volume of acid / temperature", "(b) BP1 (1): plot volume against time", "BP2 (1): gradient of the graph / volume ÷ time", "(c) BP1 (1): rate increases", "BP2 (1): more particles per unit volume, more frequent collisions"], "see mark scheme", command=["State", "Describe", "Predict", "Explain"], criterion="B")
add(S, T, "Exothermic and endothermic", "EASY", 3, "State what is meant by an exothermic reaction and give one example.",
    ["BP1 (1): releases energy to the surroundings", "BP2 (1): temperature of surroundings increases", "BP3 (1): example - combustion / neutralisation"], "see mark scheme", command=["State"], criterion="A", qtype="SHORT")
add(S, T, "Energy changes", "HARD", 5, "In a reaction, bonds broken require 2 600 kJ/mol and bonds formed release 2 850 kJ/mol. Calculate the energy change and state whether the reaction is exothermic or endothermic.",
    ["BP1 (1): ΔH = energy in − energy out", "BP2 (1): 2600 − 2850", "BP3 (1): −250 kJ/mol", "BP4 (1): exothermic", "BP5 (1): more energy released than absorbed"], "−250 kJ/mol, exothermic", command=["Calculate", "State"], criterion="A")
add(S, T, "Electrolysis", "MEDIUM", 4, "Molten lead bromide is electrolysed. State what is formed at each electrode and write a half-equation for the cathode.",
    ["BP1 (1): cathode - lead", "BP2 (1): anode - bromine", "BP3 (1): Pb²⁺ + 2e⁻ → Pb", "BP4 (1): ions free to move in molten state"], "cathode Pb, anode Br₂", command=["State", "Write"], criterion="A")

# ---- Acids, bases, salts ----
T = "Acids, bases and salts"
add(S, T, "pH", "EASY", 3, "State the pH of (a) a strong acid (b) a neutral solution (c) a strong alkali.",
    ["(a) BP1 (1): 0-2", "(b) BP1 (1): 7", "(c) BP1 (1): 12-14"], "(a) 0-2  (b) 7  (c) 12-14", command=["State"], criterion="A", qtype="SHORT")
add(S, T, "Neutralisation", "MEDIUM", 3, "Write the word and balanced symbol equation for the reaction between sulfuric acid and sodium hydroxide.",
    ["BP1 (1): sulfuric acid + sodium hydroxide → sodium sulfate + water", "BP2 (1): H₂SO₄ + 2NaOH → Na₂SO₄ + 2H₂O", "BP3 (1): balanced"], "H₂SO₄ + 2NaOH → Na₂SO₄ + 2H₂O", command=["Write"], criterion="A")
add(S, T, "Making salts", "HARD", 6, "Describe how to prepare pure, dry crystals of copper(II) sulfate from copper(II) oxide and dilute sulfuric acid.",
    ["BP1 (1): warm the acid", "BP2 (1): add copper(II) oxide until in excess", "BP3 (1): filter off excess solid", "BP4 (1): heat filtrate to partly evaporate (crystallisation point)", "BP5 (1): leave to cool and crystallise", "BP6 (1): filter, wash and dry crystals"], "see mark scheme", command=["Describe"], criterion="B")
add(S, T, "Strong and weak acids", "HARD", 4, "Explain the difference between a strong acid and a concentrated acid.",
    ["BP1 (1): strong acid fully ionises in water", "BP2 (1): weak acid partly ionises", "BP3 (1): concentrated means a lot of acid per unit volume", "BP4 (1): independent of strength"], "see mark scheme", command=["Explain"], criterion="C")

# ---- Organic & environment ----
T = "Organic chemistry and the environment"
add(S, T, "Alkanes and alkenes", "MEDIUM", 4, "Describe a test to distinguish an alkane from an alkene and give the result for each.",
    ["BP1 (1): add bromine water", "BP2 (1): alkene - decolourises (orange to colourless)", "BP3 (1): alkane - stays orange", "BP4 (1): shake with the sample"], "bromine water test", command=["Describe"], criterion="B")
add(S, T, "Fuels", "EASY", 3, "Write a balanced equation for the complete combustion of methane.",
    ["BP1 (1): CH₄ + 2O₂", "BP2 (1): → CO₂ + 2H₂O", "BP3 (1): balanced"], "CH₄ + 2O₂ → CO₂ + 2H₂O", command=["Write"], criterion="A")
add(S, T, "Polymers", "MEDIUM", 3, "Poly(ethene) is made from ethene. Describe addition polymerisation.",
    ["BP1 (1): many small molecules (monomers) join", "BP2 (1): double bond opens", "BP3 (1): long chain forms with no other product"], "see mark scheme", command=["Describe"], criterion="A")
add(S, T, "Atmosphere", "MEDIUM", 4, "Explain how increasing the amount of carbon dioxide in the atmosphere leads to global warming.",
    ["BP1 (1): CO₂ is a greenhouse gas", "BP2 (1): absorbs infrared radiation reflected from Earth", "BP3 (1): re-emits heat to the surface", "BP4 (1): average temperature rises"], "see mark scheme", command=["Explain"], criterion="C")
add(S, T, "Metals and reactivity", "MEDIUM", 4, "Zinc is added to copper(II) sulfate solution. State two observations and write the ionic equation. Explain using reactivity.",
    ["BP1 (1): brown/pink solid forms", "BP2 (1): blue colour fades", "BP3 (1): Zn + Cu²⁺ → Zn²⁺ + Cu", "BP4 (1): zinc is more reactive than copper so displaces it"], "see mark scheme", command=["State", "Write", "Explain"], criterion="C")

def mcq(topic, sub, diff, q, opts, ans, why):
    add(S, topic, sub, diff, 1, q, [f"BP1 (1): {ans}"], ans, qtype="MCQ", options=opts, explanation=why, criterion="A", command=["Select"])
mcq("Atomic structure and the periodic table", "Periodic table", "EASY", "Which group contains the noble gases?", ["A. 1", "B. 7", "C. 0 (18)", "D. 2"], "C", "Noble gases are in group 0/18.")
mcq("Acids, bases and salts", "pH", "EASY", "Which pH is most acidic?", ["A. 2", "B. 5", "C. 7", "D. 10"], "A", "Lowest pH is most acidic.")
mcq("Bonding and structure", "Bonding", "MEDIUM", "Which substance has simple molecular structure?", ["A. NaCl", "B. SiO₂", "C. CO₂", "D. Cu"], "C", "CO₂ is a small covalent molecule.")
mcq("Chemical calculations", "Moles", "MEDIUM", "How many moles are in 36 g of water (Mr = 18)?", ["A. 0.5", "B. 1", "C. 2", "D. 18"], "C", "36/18 = 2.")
mcq("Chemical reactions and energy", "Rates", "MEDIUM", "Which change does NOT increase the rate of reaction?", ["A. heating", "B. using a catalyst", "C. crushing a solid", "D. diluting the acid"], "D", "Lower concentration decreases rate.")
mcq("Organic chemistry and the environment", "Alkenes", "HARD", "What is the formula of the alkene with 4 carbon atoms?", ["A. C₄H₆", "B. C₄H₈", "C. C₄H₁₀", "D. C₄H₁₂"], "B", "CₙH₂ₙ.")
