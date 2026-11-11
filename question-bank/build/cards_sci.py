from cards_math import deck

# ---------- Physics ----------
P = "Physics"
deck(P, "Forces and motion", [
 ("Equation for speed?", "speed = distance ÷ time"),
 ("Equation for acceleration?", "a = (v − u) ÷ t"),
 ("State Newton's second law.", "F = ma: resultant force = mass × acceleration."),
 ("State Newton's third law.", "Every action has an equal and opposite reaction (on a different object)."),
 ("What is the difference between mass and weight?", "Mass is amount of matter (kg); weight is gravitational force (N) = mg."),
 ("What does the gradient of a distance-time graph show?", "Speed."),
 ("What does the area under a speed-time graph show?", "Distance travelled."),
 ("What is terminal velocity?", "Constant speed when air resistance equals weight."),
 ("Equation for moments?", "moment = force × perpendicular distance from the pivot."),
 ("Equation for pressure?", "p = F ÷ A"),
 ("State Hooke's law.", "Extension is proportional to force up to the limit of proportionality."),
 ("Equation for momentum?", "p = mv"),
])
deck(P, "Energy and thermal physics", [
 ("Equation for kinetic energy?", "KE = ½mv²"),
 ("Equation for gravitational potential energy?", "GPE = mgh"),
 ("Equation for power?", "P = E ÷ t (or W ÷ t)"),
 ("Equation for efficiency?", "useful energy out ÷ total energy in × 100%"),
 ("Principle of conservation of energy?", "Energy cannot be created or destroyed, only transferred."),
 ("Equation for thermal energy change?", "Q = mcΔθ"),
 ("What is specific heat capacity?", "Energy needed to raise 1 kg of a substance by 1°C."),
 ("What are the three methods of heat transfer?", "Conduction, convection and radiation."),
 ("Why can't conduction happen in a vacuum?", "There are no particles to pass on vibrations."),
 ("Name three renewable energy sources.", "Solar, wind, hydroelectric (also tidal, geothermal)."),
])
deck(P, "Waves, light and sound", [
 ("Wave equation?", "v = fλ"),
 ("Relationship between frequency and period?", "f = 1/T"),
 ("What is the difference between transverse and longitudinal waves?", "Transverse: oscillations perpendicular to travel (light). Longitudinal: parallel (sound)."),
 ("What is the law of reflection?", "Angle of incidence = angle of reflection."),
 ("Define refractive index.", "n = sin i ÷ sin r"),
 ("What is total internal reflection?", "Light reflects fully inside a denser medium when the angle exceeds the critical angle."),
 ("Order of the electromagnetic spectrum (long to short wavelength)?", "Radio, microwave, infrared, visible, ultraviolet, X-ray, gamma."),
 ("What range of sound can humans hear?", "About 20 Hz to 20 000 Hz."),
 ("What is an echo?", "Sound reflected from a surface."),
 ("What is diffraction?", "Waves spreading out when passing a gap or edge; greatest when the gap ≈ wavelength."),
])
deck(P, "Electricity and magnetism", [
 ("Ohm's law?", "V = IR"),
 ("Electrical power equations?", "P = IV and P = I²R"),
 ("Charge equation?", "Q = It"),
 ("How do you add resistors in series?", "R = R₁ + R₂ + …"),
 ("How do you add two resistors in parallel?", "1/R = 1/R₁ + 1/R₂"),
 ("What is the current in a series circuit?", "The same everywhere."),
 ("What is the voltage across parallel branches?", "The same across each branch."),
 ("What does a fuse do?", "Melts when the current is too high, breaking the circuit."),
 ("What are the colours of the live, neutral and earth wires?", "Brown, blue, green/yellow."),
 ("What is the transformer equation?", "Vs/Vp = Ns/Np"),
 ("What does electromagnetic induction produce?", "A voltage when a conductor cuts magnetic field lines."),
])
deck(P, "Atomic physics and space", [
 ("What are protons, neutrons and electrons' charges?", "+1, 0 and −1."),
 ("What is an isotope?", "Atoms with the same protons but different neutrons."),
 ("Describe alpha, beta and gamma radiation.", "Alpha: helium nucleus, stopped by paper. Beta: electron, stopped by aluminium. Gamma: EM wave, reduced by lead."),
 ("What is half-life?", "Time for half of the radioactive nuclei (or activity) to decay."),
 ("Name two sources of background radiation.", "Radon gas from rocks and cosmic rays."),
 ("What is nuclear fusion?", "Light nuclei join to form a heavier one, releasing energy (in stars)."),
 ("What is nuclear fission?", "A heavy nucleus splits into smaller nuclei, releasing energy."),
 ("What is red-shift?", "Light from receding galaxies shifts to longer wavelengths; evidence the universe expands."),
 ("Life cycle of a star like the Sun?", "Nebula → main sequence → red giant → white dwarf."),
])

# ---------- Chemistry ----------
C = "Chemistry"
deck(C, "Atomic structure and the periodic table", [
 ("What is the charge and mass of a proton, neutron, electron?", "Proton +1, 1; neutron 0, 1; electron −1, almost 0."),
 ("What does atomic number tell you?", "The number of protons."),
 ("What does mass number tell you?", "Protons + neutrons."),
 ("Electronic configuration of sodium?", "2,8,1"),
 ("What are isotopes?", "Atoms of the same element with different numbers of neutrons."),
 ("Why are Group 1 metals stored in oil?", "They react with air and water."),
 ("Trend in reactivity down Group 1?", "Increases: the outer electron is lost more easily."),
 ("Trend in reactivity down Group 7?", "Decreases: it is harder to gain an electron."),
 ("Why are noble gases unreactive?", "They have full outer shells."),
 ("Three properties of transition metals?", "High density, coloured compounds, catalysts."),
])
deck(C, "Bonding and structure", [
 ("How are ionic bonds formed?", "Electron transfer between a metal and non-metal giving oppositely charged ions."),
 ("How are covalent bonds formed?", "Atoms share pairs of electrons."),
 ("What is metallic bonding?", "Positive ions in a sea of delocalised electrons."),
 ("Why do ionic compounds have high melting points?", "Strong electrostatic attractions between ions in a lattice."),
 ("Why do simple molecules have low melting points?", "Weak intermolecular forces."),
 ("Why does graphite conduct electricity?", "It has delocalised electrons."),
 ("Why is diamond very hard?", "Each carbon forms four strong covalent bonds in a giant lattice."),
 ("What is an alloy and why is it harder?", "A mixture of metals; different sized atoms disrupt layers."),
])
deck(C, "Chemical calculations", [
 ("Equation for moles from mass?", "n = m ÷ Mr"),
 ("Equation for concentration?", "c = n ÷ V (mol/dm³; V in dm³)"),
 ("Molar volume of gas at RTP?", "24 dm³/mol"),
 ("How do you calculate percentage yield?", "actual yield ÷ theoretical yield × 100"),
 ("What is Avogadro's constant?", "6.0 × 10²³ per mole"),
 ("How do you find an empirical formula?", "Divide masses by Ar to get moles, then the simplest whole-number ratio."),
 ("What is the limiting reactant?", "The reactant that is used up first and determines the product amount."),
 ("What is relative formula mass?", "Sum of the relative atomic masses in a formula."),
])
deck(C, "Reactions, rates and energy", [
 ("What is collision theory?", "Reactions need particles to collide with enough energy (≥ activation energy)."),
 ("Four ways to increase the rate of reaction?", "Higher temperature, concentration, surface area or a catalyst."),
 ("What does a catalyst do?", "Lowers the activation energy and is not used up."),
 ("What is an exothermic reaction?", "Releases energy; temperature of surroundings rises."),
 ("What is an endothermic reaction?", "Absorbs energy; temperature of surroundings falls."),
 ("Energy change calculation using bond energies?", "Energy in (bonds broken) − energy out (bonds formed)."),
 ("What happens at the cathode in electrolysis?", "Positive ions gain electrons (reduction)."),
 ("What does OIL RIG stand for?", "Oxidation Is Loss of electrons; Reduction Is Gain."),
 ("What does ⇌ mean?", "A reversible reaction that can reach equilibrium."),
])
deck(C, "Acids, bases and salts", [
 ("What ion do acids produce in water?", "H⁺"),
 ("What ion do alkalis produce in water?", "OH⁻"),
 ("Acid + metal → ?", "Salt + hydrogen"),
 ("Acid + base → ?", "Salt + water"),
 ("Acid + carbonate → ?", "Salt + water + carbon dioxide"),
 ("Test for hydrogen?", "Lighted splint: squeaky pop."),
 ("Test for carbon dioxide?", "Limewater turns milky."),
 ("Test for oxygen?", "Glowing splint relights."),
 ("Test for chlorine?", "Damp blue litmus paper is bleached white."),
 ("What is the difference between strong and weak acids?", "Strong acids fully ionise; weak acids partly ionise."),
])
deck(C, "Metals and organic chemistry", [
 ("Reactivity series (most to least reactive)?", "K, Na, Ca, Mg, Al, (C), Zn, Fe, (H), Cu, Ag, Au"),
 ("How are unreactive metals extracted?", "Reduction with carbon (below carbon in the series)."),
 ("How are reactive metals extracted?", "Electrolysis of molten ore (above carbon)."),
 ("Two conditions for rusting?", "Oxygen and water."),
 ("What is cracking?", "Breaking long-chain alkanes into shorter alkanes and alkenes using heat and a catalyst."),
 ("General formula of alkanes / alkenes?", "CₙH₂ₙ₊₂; CₙH₂ₙ"),
 ("Test for an alkene?", "Bromine water turns from orange to colourless."),
 ("What is fermentation?", "Yeast converts glucose to ethanol and carbon dioxide (no oxygen)."),
 ("What is a polymer?", "A long chain made of many repeating monomer units."),
 ("What causes acid rain?", "Sulfur dioxide and nitrogen oxides dissolving in rainwater."),
])

# ---------- Biology ----------
B = "Biology"
deck(B, "Cells and transport", [
 ("Function of the nucleus?", "Contains DNA and controls the cell."),
 ("Function of mitochondria?", "Site of aerobic respiration."),
 ("Function of chloroplasts?", "Site of photosynthesis."),
 ("What does a cell wall do?", "Supports the plant cell; made of cellulose."),
 ("Formula for magnification?", "magnification = image size ÷ real size"),
 ("Define diffusion.", "Net movement of particles from high to low concentration."),
 ("Define osmosis.", "Diffusion of water through a partially permeable membrane."),
 ("What is active transport?", "Movement against a concentration gradient using energy."),
 ("What happens to an animal cell in pure water?", "It swells and may burst."),
 ("What happens to a plant cell in pure water?", "It becomes turgid (firm)."),
 ("Why is a large surface area to volume ratio useful?", "Faster exchange of materials per unit volume."),
])
deck(B, "Enzymes, nutrition and digestion", [
 ("What is an enzyme?", "A protein that acts as a biological catalyst."),
 ("What does denatured mean?", "The enzyme's active site has changed shape so it no longer works."),
 ("Which enzyme digests starch?", "Amylase (to maltose/glucose)."),
 ("Which enzyme digests protein?", "Protease (to amino acids)."),
 ("Which enzyme digests fat?", "Lipase (to fatty acids and glycerol)."),
 ("Function of bile?", "Neutralises acid and emulsifies fat."),
 ("Test for starch?", "Iodine turns blue-black."),
 ("Test for reducing sugars?", "Benedict's solution and heat: blue to orange/brick-red."),
 ("Test for protein?", "Biuret: blue to purple."),
 ("How are villi adapted for absorption?", "Large surface area, thin walls and rich blood supply."),
])
deck(B, "Circulation, respiration and gas exchange", [
 ("Equation for aerobic respiration?", "glucose + oxygen → carbon dioxide + water (+ energy)"),
 ("Equation for anaerobic respiration in muscles?", "glucose → lactic acid (+ small energy)"),
 ("Equation for anaerobic respiration in yeast?", "glucose → ethanol + carbon dioxide"),
 ("Which side of the heart carries oxygenated blood?", "The left side."),
 ("Why is the left ventricle wall thicker?", "It pumps blood around the whole body at higher pressure."),
 ("What do arteries do?", "Carry blood away from the heart at high pressure."),
 ("What do veins have that arteries do not?", "Valves to prevent backflow."),
 ("What are alveoli adapted for?", "Gas exchange: thin walls, moist, large surface, good blood supply."),
 ("What happens to the diaphragm during inhalation?", "It contracts and flattens, increasing chest volume."),
 ("Function of red blood cells / platelets?", "Carry oxygen / help clotting."),
])
deck(B, "Plants and photosynthesis", [
 ("Equation for photosynthesis?", "carbon dioxide + water → glucose + oxygen (light, chlorophyll)"),
 ("Name three limiting factors for photosynthesis.", "Light intensity, CO₂ concentration, temperature."),
 ("Where does photosynthesis occur?", "In chloroplasts, mostly in palisade cells."),
 ("What is transpiration?", "Loss of water vapour from leaves through stomata."),
 ("What carries water up a plant?", "Xylem."),
 ("What carries sugars in a plant?", "Phloem (translocation)."),
 ("Why do plants need nitrate and magnesium?", "Nitrate for proteins; magnesium for chlorophyll."),
 ("What do guard cells do?", "Open and close the stomata."),
])
deck(B, "Coordination, reproduction and genetics", [
 ("What is a reflex action?", "A fast, automatic response that avoids the brain's decision."),
 ("Reflex arc order?", "Receptor → sensory → relay → motor neurone → effector."),
 ("What does insulin do?", "Lowers blood glucose by helping glucose enter cells and be stored as glycogen."),
 ("What does ADH do?", "Increases water reabsorption in the kidneys."),
 ("Structure of DNA?", "A double helix of two strands; A–T and C–G base pairs."),
 ("What is an allele?", "A version of a gene."),
 ("What is a genotype versus phenotype?", "Genotype: alleles present. Phenotype: observable characteristics."),
 ("Heterozygous × heterozygous cross ratio?", "3 dominant : 1 recessive."),
 ("Which sex chromosomes do males and females have?", "Male XY; female XX."),
 ("Sexual vs asexual reproduction?", "Sexual: two parents, variation. Asexual: one parent, clones."),
 ("What is mitosis?", "Cell division producing two identical cells for growth and repair."),
])
deck(B, "Evolution, ecology and health", [
 ("Steps of natural selection?", "Variation → competition → survival of the fittest → pass on alleles."),
 ("What is a mutation?", "A random change in DNA."),
 ("Why do bacteria become resistant to antibiotics?", "Resistant bacteria survive, reproduce and pass on resistance."),
 ("What is a producer?", "An organism that makes its own food by photosynthesis."),
 ("About what percentage of energy passes between trophic levels?", "About 10%."),
 ("What causes eutrophication?", "Fertiliser run-off leading to algal bloom, oxygen depletion and death of fish."),
 ("What is biodiversity?", "The variety of living organisms in an ecosystem."),
 ("How does a vaccine work?", "Introduces a harmless antigen so memory cells are made."),
 ("What are pathogens?", "Microorganisms that cause disease."),
 ("Name the carbon cycle processes.", "Photosynthesis, respiration, decomposition and combustion."),
])

# ---------- Integrated Sciences ----------
I = "Integrated Sciences"
deck(I, "Working scientifically", [
 ("What is an independent variable?", "The variable you change."),
 ("What is a dependent variable?", "The variable you measure."),
 ("What is a control variable?", "A variable kept the same to make the test fair."),
 ("What makes a test valid?", "It measures what it claims to and controls other variables."),
 ("What does reliable mean?", "Repeating gives similar results."),
 ("Accuracy versus precision?", "Accuracy: close to the true value. Precision: results close to each other."),
 ("What is an anomaly?", "A result that does not fit the pattern; check and exclude with reason."),
 ("Name the SI unit for length, mass, time.", "Metre, kilogram, second."),
 ("What should a conclusion include?", "A link back to the hypothesis supported by data."),
 ("Random vs systematic error?", "Random: unpredictable scatter. Systematic: consistent offset."),
])
deck(I, "Matter and chemical change", [
 ("Describe particles in a solid, liquid and gas.", "Solid: fixed, vibrate. Liquid: close, flow. Gas: far apart, random."),
 ("Difference between element, compound and mixture?", "Element: one type of atom. Compound: bonded atoms. Mixture: not bonded."),
 ("What is a chemical change?", "A new substance forms and is usually hard to reverse."),
 ("What is conserved in every reaction?", "Mass (atoms are rearranged, not lost)."),
 ("Name the pH colours of universal indicator.", "Red (acid), green (neutral), purple (alkali)."),
 ("Acid + alkali gives?", "Salt + water (neutralisation)."),
 ("Four ways to speed up a reaction?", "Heat, concentration, surface area, catalyst."),
 ("Separation methods for insoluble solids / soluble solids?", "Filtration; evaporation or crystallisation."),
 ("What is density?", "mass ÷ volume."),
 ("Fire triangle?", "Fuel, oxygen and heat."),
])
deck(I, "Energy, forces and waves", [
 ("Law of conservation of energy?", "Energy cannot be created or destroyed, only transferred."),
 ("Equation for kinetic energy?", "½mv²"),
 ("Equation for gravitational potential energy?", "mgh"),
 ("Equation for speed?", "distance ÷ time"),
 ("Newton's second law?", "F = ma"),
 ("Weight formula?", "W = mg"),
 ("Wave speed formula?", "v = fλ"),
 ("Ohm's law?", "V = IR"),
 ("Name three renewable energy resources.", "Solar, wind, hydro."),
 ("How does light behave at a mirror?", "It reflects; angle of incidence = angle of reflection."),
 ("What does an ammeter measure and how is it connected?", "Current; in series."),
])
deck(I, "Living systems and ecosystems", [
 ("Levels of organisation?", "Cell → tissue → organ → organ system → organism."),
 ("Equation for photosynthesis?", "carbon dioxide + water → glucose + oxygen"),
 ("Equation for aerobic respiration?", "glucose + oxygen → carbon dioxide + water"),
 ("What do enzymes do?", "Speed up reactions; they are proteins."),
 ("Where does most absorption of digested food happen?", "Small intestine."),
 ("Define a producer, consumer and decomposer.", "Makes food; eats others; breaks down dead matter."),
 ("What is a food web?", "Interlinked food chains in an ecosystem."),
 ("How are dominant and recessive alleles different?", "Dominant shows with one copy; recessive needs two."),
 ("What is biodiversity?", "The variety of species in a habitat."),
 ("Why are quadrats used?", "To sample populations in a small area for estimation."),
])
deck(I, "Earth, space and society", [
 ("Why do we have seasons?", "The Earth's axis is tilted as it orbits the Sun."),
 ("What causes the Moon's phases?", "How much of the Moon's lit side faces Earth."),
 ("Order of the inner planets?", "Mercury, Venus, Earth, Mars."),
 ("Types of rock?", "Igneous, sedimentary, metamorphic."),
 ("What causes earthquakes?", "Movement of tectonic plates at their boundaries."),
 ("Main greenhouse gases?", "Carbon dioxide, methane, water vapour."),
 ("Stages of the water cycle?", "Evaporation, condensation, precipitation, collection."),
 ("What is a light-year?", "Distance light travels in one year."),
 ("Why does burning fossil fuels cause global warming?", "It releases CO₂ that traps heat."),
 ("What is sustainable development?", "Meeting present needs without compromising the future."),
])
