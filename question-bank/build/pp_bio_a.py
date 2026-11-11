import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write, _ms_lines

def P(cmd, text, ms, ans, crit="A"):
    return part(cmd, text, sum(n for n, _ in _ms_lines(ms)), ms, crit, ans)

def pct(a, b): return round(a / b * 100, 1)

# ---------------- CELLS AND MICROSCOPY ----------------
img, act = 60, 0.12
mag = img / act
PP("Biology", "A-CONTEXT", "Cells and microscopy", "EASY",
 context="A student prepares a slide of onion bulb epidermis, stains it with iodine solution and views it under a light microscope. She draws one cell. On her drawing the cell is 60 mm long. She knows from a reference book that the real length of the cell is 0.12 mm.",
 parts=[
  P("Select", "Select the structure that is found in the onion cell but NOT in a human cheek cell. A  nucleus   B  cell wall   C  cell membrane   D  mitochondrion", ["B / cell wall"], "B cell wall"),
  P("Calculate", "Calculate the magnification of the drawing. Use magnification = image size ÷ actual size.", ["Substitution 60 ÷ 0.12 (1)", f"×{int(mag)} (1)"], f"×{int(mag)}"),
  P("State", "State the function of the cell vacuole.", ["Stores cell sap / keeps the cell turgid / supports the cell"], "Stores cell sap and keeps the cell firm (turgid)"),
  P("Explain", "Explain why the student added iodine solution to the slide.", ["Iodine stains parts of the cell (nucleus / starch) (1)", "so they can be seen more clearly because the cell is almost transparent (1)"], "Stain to make structures visible"),
  P("Suggest", "Suggest why the onion bulb cells do not contain chloroplasts.", ["The bulb grows underground where there is no light (1)", "so no photosynthesis takes place / chloroplasts are not needed (1)"], "Underground, no light, no photosynthesis"),
 ])

actual_um = round(46 / 23000 * 1000, 1)
PP("Biology", "A-CONTEXT", "Cells and microscopy", "MEDIUM",
 context="Escherichia coli is a bacterium that can cause food poisoning. A technician examines a sample of it using an electron microscope. One bacterium measures 46 mm long on the printed micrograph, which has a magnification of ×23 000. The technician compares bacterial cells with human cheek cells.",
 parts=[
  P("Complete", "Complete the table with a tick (✓) or cross (✗) for each cell type: (i) has a nucleus enclosed by a membrane; (ii) has a cell wall. Table columns: Feature | Bacterial cell | Human cheek cell.", ["(i) bacterial ✗, human ✓ (1)", "(ii) bacterial ✓, human ✗ (1)"], "Nucleus: ✗ / ✓; cell wall: ✓ / ✗"),
  P("State", "State where the genetic material is found in a bacterial cell.", ["Free in the cytoplasm as a single circular chromosome (nucleoid) / plasmids"], "Circular chromosome in the cytoplasm"),
  P("Calculate", "Calculate the real length of the bacterium in micrometres (µm). 1 mm = 1000 µm.", ["Real size = image ÷ magnification: 46 ÷ 23 000 (1)", "= 0.002 mm (1)", f"= {actual_um:g} µm (1)"], f"{actual_um:g} µm"),
  P("Explain", "An antibiotic works by stopping bacteria from building their cell walls. Explain why it does not harm human cheek cells.", ["Human (animal) cells do not have cell walls (1)", "so the antibiotic has no target in human cells (1)"], "Human cells lack cell walls"),
  P("Outline", "Outline how bacteria reproduce.", ["By binary fission: the cell copies its DNA (1)", "and divides into two identical cells (1)"], "Binary fission"),
 ])

PP("Biology", "A-CONTEXT", "Cells and microscopy", "HARD",
 context="Sports scientists took small samples of leg muscle from a group of cyclists before and after 12 weeks of endurance training. A mean of 1200 mitochondria per muscle cell was counted before training and 1800 after training. Skin cells from the same people contained a mean of 300 mitochondria.",
 parts=[
  P("State", "State the function of mitochondria.", ["Site of aerobic respiration / release energy from glucose"], "Aerobic respiration"),
  P("Calculate", "Calculate the percentage increase in the mean number of mitochondria per muscle cell after training.", ["(1800 − 1200) ÷ 1200 × 100 (1)", "= 50% (1)"], "50%"),
  P("Explain", "Explain why muscle cells contain more mitochondria than skin cells.", ["Muscle cells contract and need much more energy (1)", "so need more aerobic respiration / ATP (1)", "more mitochondria provide more sites for respiration (1)"], "Muscle needs more energy so more mitochondria"),
  P("Select", "Select the correct order of organisation, from smallest to largest. A  organ → tissue → cell → system   B  cell → tissue → organ → system   C  tissue → cell → system → organ   D  cell → organ → tissue → system", ["B"], "B"),
  P("Suggest", "After the cyclists stopped training for six months, the number of mitochondria fell. Suggest why.", ["Energy demand by the muscle cells fell (1)", "so fewer mitochondria were needed / unused ones broken down (1)"], "Lower energy demand"),
 ])

# ---------------- TRANSPORT IN CELLS ----------------
m0, m1 = 2.50, 2.80
ch = round((m1 - m0) / m0 * 100, 1)
zero = 0.2 + 0.2 * 5 / 8
PP("Biology", "A-CONTEXT", "Transport in cells", "EASY",
 context="A student cuts identical cylinders of potato and places each in a different sucrose solution for 60 minutes. She measures the percentage change in mass. Results: 0.0 mol/dm³ sucrose, +12%; 0.2 mol/dm³, +5%; 0.4 mol/dm³, −3%; 0.6 mol/dm³, −10%.",
 parts=[
  P("Identify", "Identify the dependent variable in this experiment.", ["Percentage change in mass of the potato cylinder"], "% change in mass"),
  P("Estimate", "Estimate the sucrose concentration at which the potato cylinders would not change in mass.", ["Between 0.2 and 0.4 mol/dm³ (1)", f"Value about {zero:.2f} mol/dm³ (accept 0.30-0.35) (1)"], f"About 0.3 mol/dm³"),
  P("Explain", "Explain why the cylinder in 0.0 mol/dm³ sucrose gained mass.", ["Water potential higher outside the potato / pure water (1)", "water moves into the cells by osmosis (1)", "through the partially permeable membrane (1)"], "Osmosis into cells"),
  P("Calculate", "A cylinder began at 2.50 g and finished at 2.80 g. Calculate its percentage change in mass.", ["(2.80 − 2.50) ÷ 2.50 × 100 (1)", f"= +{ch:g}% (1)"], f"+{ch:g}%"),
  P("State", "State the word used to describe a plant cell that is swollen and firm because it is full of water.", ["Turgid"], "Turgid"),
 ])

rows = []
for s in (1, 2, 3):
    rows.append(f"{s} cm cube | surface area {6*s*s} cm² | volume {s**3} cm³ | SA:V ratio {'?' if s>1 else '6:1'}")
PP("Biology", "A-CONTEXT", "Transport in cells", "MEDIUM",
 context="Students make model cells from agar cubes containing a pH indicator that turns from pink to colourless when acid diffuses in. They place cubes of side 1 cm, 2 cm and 3 cm in dilute acid and time how long each takes to turn completely colourless. Table: Cube | Surface area | Volume | SA:V ratio. " + " ; ".join(rows) + ".",
 parts=[
  P("Complete", "Calculate the SA:V ratios for the 2 cm and 3 cm cubes. Give each ratio in the form n:1.", ["2 cm cube 24 ÷ 8 = 3:1 (1)", "3 cm cube 54 ÷ 27 = 2:1 (1)"], "3:1 and 2:1"),
  P("State", "State which cube will turn colourless first.", ["The 1 cm cube"], "1 cm cube"),
  P("Explain", "Explain why the cube chosen in (b) changes colour first.", ["Largest SA:V ratio / more surface per unit volume (1)", "short diffusion distance to the centre (1)", "so acid reaches all of the cube sooner (1)"], "Highest SA:V, shortest diffusion distance"),
  P("Suggest", "Suggest why a large multicellular animal needs a circulatory system, but a single-celled amoeba does not.", ["Large animal has a small SA:V ratio (1)", "diffusion alone is too slow to supply deep cells (1)"], "Small SA:V; diffusion too slow"),
 ])

PP("Biology", "A-CONTEXT", "Transport in cells", "HARD",
 context="Barley roots were placed in a nitrate solution and the rate of nitrate uptake was measured while the oxygen concentration around the roots was changed. Results (oxygen %, uptake in µmol per g per hour): 0%, 1.5; 5%, 4.0; 10%, 7.5; 21%, 9.0. Nitrate ions are at a lower concentration in the soil water than inside the root hair cells.",
 parts=[
  P("State", "State what is meant by active transport.", ["Movement of particles against a concentration gradient (1)", "using energy from respiration (1)"], "Against gradient using energy"),
  P("Describe", "Describe the effect of oxygen concentration on the rate of nitrate uptake, using data.", ["Uptake increases as oxygen increases (1)", f"from 1.5 to 9.0 µmol/g/h, an increase of {9.0-1.5:g} (1)"], "Uptake rises with oxygen, 1.5 to 9.0"),
  P("Explain", "Explain these results.", ["Nitrate uptake is by active transport (1)", "which needs energy released by aerobic respiration (1)", "more oxygen means more respiration and more ATP (1)"], "Active transport needs respiration"),
  P("Suggest", "Suggest why the rate of uptake rises more slowly between 10% and 21% oxygen.", ["Another factor is limiting, e.g. the number of carrier proteins (1)", "all carriers working at maximum rate (1)"], "Limited by carrier proteins"),
  P("Select", "Select the process by which water enters root hair cells. A  active transport   B  osmosis   C  transpiration   D  translocation", ["B"], "B osmosis"),
 ])

# ---------------- ENZYMES AND NUTRITION ----------------
ml = round(4.8 * 250 / 100, 1)
PP("Biology", "A-CONTEXT", "Enzymes and nutrition", "EASY",
 context="Sam is lactose intolerant: his small intestine does not make enough of the enzyme lactase, so he cannot digest the sugar lactose in milk. Cow's milk contains 4.8 g of lactose per 100 cm³. A supermarket sells lactose-free milk made by adding lactase to ordinary milk.",
 parts=[
  P("State", "State the type of biological molecule that all enzymes are made of.", ["Protein"], "Protein"),
  P("State", "State the two simple sugars produced when lactase digests lactose.", ["Glucose and galactose (both needed)"], "Glucose and galactose"),
  P("Explain", "Explain why lactase cannot digest starch.", ["Enzymes are specific (1)", "the active site of lactase has a shape complementary to lactose only (1)", "starch cannot fit / no enzyme-substrate complex forms (1)"], "Active site specific to lactose"),
  P("Calculate", "Calculate the mass of lactose in a 250 cm³ glass of ordinary milk.", [f"4.8 × 250 ÷ 100 = {ml:g} g (1)"], f"{ml:g} g"),
  P("Suggest", "Suggest why Sam can drink lactose-free milk without symptoms.", ["The lactose has already been broken down by added lactase (1)", "so no undigested lactose reaches the large intestine (1)"], "Lactose already digested"),
 ])

temps = [20, 30, 40, 50, 60]; times = [120, 60, 30, 22, 150]
r40 = round(1000 / 30, 1)
PP("Biology", "A-CONTEXT", "Enzymes and nutrition", "MEDIUM",
 context="A washing powder manufacturer tests a protease enzyme. A piece of cloth stained with egg white is washed in detergent solution at different temperatures. The time for the stain to disappear is recorded: 20 °C, 120 s; 30 °C, 60 s; 40 °C, 30 s; 50 °C, 22 s; 60 °C, stain not removed after 150 s (no enzyme activity).",
 parts=[
  P("Identify", "Identify the temperature at which the enzyme works fastest.", ["50 °C"], "50 °C"),
  P("Calculate", "Calculate the rate of reaction at 40 °C using rate = 1000 ÷ time (s). Give your answer to 1 decimal place.", ["1000 ÷ 30 (1)", f"= {r40} (1)"], str(r40)),
  P("Explain", "Explain why the rate increases from 20 °C to 50 °C.", ["Particles gain kinetic energy / move faster (1)", "more frequent collisions between enzyme and substrate (1)", "more collisions with enough energy to react / more enzyme-substrate complexes (1)"], "More kinetic energy, more collisions"),
  P("Explain", "Explain why the stain was not removed at 60 °C.", ["Enzyme is denatured (1)", "the active site changes shape so the substrate no longer fits (1)"], "Denatured"),
  P("Select", "Select the stain that would NOT be removed by a protease. A  egg white   B  blood   C  butter   D  milk protein", ["C (butter / fat)"], "C butter"),
 ])

carb_kj, prot_kj, fat_kj = 17, 17, 37
rice100 = 28*carb_kj + 2.7*prot_kj + 0.3*fat_kj
rice150 = round(rice100*1.5)
PP("Biology", "A-CONTEXT", "Enzymes and nutrition", "HARD",
 context="A 17-year-old swimmer trains twice a day and eats rice with chicken. Per 100 g, cooked rice contains 28 g carbohydrate, 2.7 g protein and 0.3 g fat. Energy released by food: carbohydrate 17 kJ/g, protein 17 kJ/g, fat 37 kJ/g. Her doctor finds she has low iron and tires easily.",
 parts=[
  P("Calculate", "Calculate the energy in a 150 g portion of cooked rice. Give your answer to the nearest kJ.", ["Energy in 100 g = 28×17 + 2.7×17 + 0.3×37 (1)", f"= {rice100:.1f} kJ (1)", f"× 1.5 = {rice150} kJ (1)"], f"{rice150} kJ"),
  P("Explain", "Explain why a swimmer needs more protein than a person who does not exercise.", ["Protein supplies amino acids (1)", "for growth and repair of muscle tissue (1)"], "Amino acids for muscle repair"),
  P("Explain", "Explain why low iron in the diet makes the swimmer tired.", ["Iron is needed to make haemoglobin (1)", "fewer red blood cells / less haemoglobin carries less oxygen (1)", "less aerobic respiration so less energy released (1)"], "Less haemoglobin, less oxygen, less energy"),
  P("Suggest", "Suggest one food that she should eat more of to increase her iron intake.", ["Red meat / liver / spinach / lentils / fortified cereal"], "Red meat or green leafy vegetables"),
 ])

# ---------------- CIRCULATORY ----------------
co_u = 72*70; co_t = 52*100
PP("Biology", "A-CONTEXT", "Circulatory system", "EASY",
 context="Two friends train for a marathon. Their resting heart rates and stroke volumes (volume of blood pumped by the left ventricle per beat) were measured. Untrained friend: 72 beats per minute, stroke volume 70 cm³. Trained friend: 52 beats per minute, stroke volume 100 cm³. Cardiac output = heart rate × stroke volume.",
 parts=[
  P("Calculate", "Calculate the cardiac output of the untrained friend in cm³ per minute.", ["72 × 70 (1)", f"= {co_u} cm³/min (1)"], f"{co_u} cm³/min"),
  P("Calculate", "Calculate the cardiac output of the trained friend in cm³ per minute.", [f"52 × 100 = {co_t} cm³/min (1)"], f"{co_t} cm³/min"),
  P("Explain", "Explain how the trained friend has a lower heart rate but a similar cardiac output.", ["Training strengthens the heart muscle (1)", "so each beat pumps a larger volume of blood (1)"], "Bigger stroke volume"),
  P("Select", "Select why heart rate increases during the marathon. A  muscles need more oxygen and glucose delivered   B  blood must be cooled to 0 °C   C  less carbon dioxide is made   D  veins need more pressure", ["A"], "A"),
  P("Name", "Name the blood vessels that supply the heart muscle itself with blood.", ["Coronary arteries"], "Coronary arteries"),
 ])

frac = round(0.470/5.0*100, 1)
PP("Biology", "A-CONTEXT", "Circulatory system", "MEDIUM",
 context="At a blood donation centre, a donor gives 470 cm³ of blood. An adult has about 5.0 dm³ of blood in total. Blood is a tissue made of plasma, red blood cells, white blood cells and platelets. The donor is given a drink and is advised to eat iron-rich food over the next few days.",
 parts=[
  P("State", "State the function of platelets.", ["Help blood to clot at a wound / form scabs"], "Blood clotting"),
  P("Describe", "Describe two features of a red blood cell that help it to carry oxygen.", ["Contains haemoglobin (1)", "Biconcave shape gives large surface area / no nucleus leaves more room for haemoglobin (1)"], "Haemoglobin; biconcave; no nucleus"),
  P("Calculate", "Calculate the percentage of the donor's blood that was donated. 1 dm³ = 1000 cm³.", ["5.0 dm³ = 5000 cm³ (1)", f"470 ÷ 5000 × 100 = {frac:g}% (1)"], f"{frac:g}%"),
  P("Suggest", "Suggest why the donor is advised to eat iron-rich food.", ["Iron is needed to make haemoglobin (1)", "to replace the red blood cells that were lost (1)"], "Iron to make new haemoglobin"),
  P("Identify", "Identify the blood vessel that carries deoxygenated blood from the heart to the lungs.", ["Pulmonary artery"], "Pulmonary artery"),
 ])

# ---------------- RESPIRATION AND GAS EXCHANGE ----------------
inc = pct(58-30, 30)
PP("Biology", "A-CONTEXT", "Respiration and gas exchange", "MEDIUM",
 context="A baker investigates how temperature affects the rising of bread dough. Yeast in a sugar solution is kept at different temperatures and the number of carbon dioxide bubbles released per minute is counted. Results: 15 °C, 12 bubbles; 25 °C, 30 bubbles; 35 °C, 58 bubbles; 45 °C, 20 bubbles.",
 parts=[
  P("State", "State the word equation for anaerobic respiration in yeast.", ["glucose → (1)", "ethanol + carbon dioxide (1)"], "glucose → ethanol + carbon dioxide"),
  P("Explain", "Explain why bubbles of gas make the dough rise.", ["Carbon dioxide gas is trapped in the dough, expanding it"], "CO₂ trapped in dough"),
  P("Calculate", "Calculate the percentage increase in bubbles per minute from 25 °C to 35 °C.", ["(58 − 30) ÷ 30 × 100 (1)", f"= {inc:g}% (1)"], f"{inc:g}%"),
  P("Explain", "Explain why fewer bubbles were released at 45 °C than at 35 °C.", ["High temperature denatures the enzymes in yeast (1)", "so respiration / fermentation slows down (1)"], "Enzymes denatured"),
  P("State", "State the product of anaerobic respiration in human muscles during sprinting.", ["Lactic acid"], "Lactic acid"),
 ])

red = pct(70-42, 70)
PP("Biology", "A-CONTEXT", "Respiration and gas exchange", "HARD",
 context="Emphysema is a lung disease in which the walls of the alveoli break down, forming fewer, larger air spaces. In a healthy adult the total surface area of the alveoli is about 70 m². In a patient with emphysema, the surface area is measured as 42 m². The patient is breathless when walking up stairs.",
 parts=[
  P("Calculate", "Calculate the percentage reduction in alveolar surface area in the patient.", ["(70 − 42) ÷ 70 × 100 (1)", f"= {red:g}% (1)"], f"{red:g}%"),
  P("Describe", "Describe three features of healthy alveoli that make gas exchange efficient.", ["Very thin walls, one cell thick (1)", "Surrounded by dense network of capillaries / good blood supply (1)", "Moist surface / large surface area (1)"], "Thin walls, capillaries, large SA"),
  P("Explain", "Explain why the reduced surface area causes breathlessness and tiredness.", ["Less oxygen diffuses into the blood (1)", "less oxygen reaches muscle cells so less aerobic respiration (1)", "less energy is released / patient breathes faster to compensate (1)"], "Less O₂ absorbed, less energy"),
  P("Select", "Select the gas that diffuses from the blood into the alveoli. A  oxygen   B  nitrogen   C  carbon dioxide   D  hydrogen", ["C"], "C carbon dioxide"),
  P("Suggest", "Suggest why the patient's breathing rate rises further during exercise.", ["Muscles respire faster, producing more carbon dioxide (1)", "to take in more oxygen / remove CO₂ faster (1)"], "More O₂ needed, more CO₂ removed"),
 ])

PP("Biology", "A-CONTEXT", "Respiration and gas exchange", "EASY",
 context="A student compares inhaled and exhaled air. Inhaled air contains 21% oxygen and 0.04% carbon dioxide. Exhaled air contains 16% oxygen and 4% carbon dioxide. During exercise, the student breathes 40 times per minute, and each breath moves 1.2 dm³ of air.",
 parts=[
  P("Calculate", "Calculate the percentage of oxygen that is removed from the air in the lungs.", ["21 − 16 = 5%"], "5%"),
  P("Name", "Name the process in body cells that produces carbon dioxide.", ["Respiration / aerobic respiration"], "Respiration"),
  P("Describe", "Describe a test for carbon dioxide.", ["Bubble gas through limewater (1)", "limewater turns milky / cloudy (1)"], "Limewater turns cloudy"),
  P("Calculate", "Calculate the volume of air the student breathes in per minute during exercise.", ["40 × 1.2 (1)", f"= {40*1.2:g} dm³ per minute (1)"], f"{40*1.2:g} dm³/min"),
  P("Explain", "Explain why breathing rate increases during exercise.", ["Muscles respire faster (1)", "more oxygen needed and more carbon dioxide to remove (1)"], "More O₂ needed, more CO₂ to remove"),
 ])

# ---------------- PLANT NUTRITION AND TRANSPORT ----------------
PP("Biology", "A-CONTEXT", "Plant nutrition and transport", "MEDIUM",
 context="A community group grows lettuces on a city rooftop garden. A student measures photosynthesis in a lettuce leaf disc at different light intensities, counting oxygen bubbles per minute: light 10 units, 4; 20 units, 9; 30 units, 13; 40 units, 13; 50 units, 13. The temperature was kept constant.",
 parts=[
  P("State", "State the word equation for photosynthesis.", ["carbon dioxide + water (1)", "→ glucose + oxygen, with light energy and chlorophyll (1)"], "carbon dioxide + water → glucose + oxygen"),
  P("Describe", "Describe the effect of light intensity on the rate of photosynthesis.", ["Rate increases as light intensity increases up to 30 units (1)", "then stays constant at 13 bubbles per minute (1)"], "Increases then plateaus"),
  P("Explain", "Explain why the rate does not rise above 30 units of light.", ["Another factor is limiting (1)", "e.g. carbon dioxide concentration or temperature (1)"], "Limiting factor"),
  P("Suggest", "Suggest two ways the gardeners could increase the yield of lettuces in a greenhouse.", ["Increase carbon dioxide concentration / add artificial light (1)", "Control temperature / provide water and minerals (1)"], "Raise CO₂, light, temperature, water"),
  P("Select", "Select the leaf layer containing most chloroplasts. A  upper epidermis   B  palisade mesophyll   C  spongy mesophyll   D  guard cells", ["B"], "B"),
 ])

import math
vol = round(math.pi*0.5**2*36, 1); rate = round(vol/10, 2)
PP("Biology", "A-CONTEXT", "Plant nutrition and transport", "HARD",
 context="A student uses a potometer to measure water uptake by a leafy shoot. The capillary tube has an internal radius of 0.5 mm. In still air the air bubble moved 36 mm in 10 minutes. The student then repeats the experiment with a fan blowing across the leaves.",
 parts=[
  P("Calculate", "Calculate the volume of water taken up in 10 minutes. Use volume = πr²l and give your answer in mm³ to 1 decimal place.", ["π × 0.5² × 36 (1)", f"= {vol} mm³ (1)"], f"{vol} mm³"),
  P("Calculate", "Calculate the mean rate of water uptake in mm³ per minute (use your answer to (a)).", [f"{vol} ÷ 10 = {rate} mm³/min (1)"], f"{rate} mm³/min"),
  P("Explain", "Predict and explain the effect of the fan on the bubble movement.", ["Bubble moves faster / greater distance (1)", "fan removes water vapour near stomata, increasing the diffusion gradient (1)", "so faster transpiration pulls more water up the xylem (1)"], "Faster; steeper gradient"),
  P("Explain", "Explain how guard cells control transpiration.", ["Guard cells change shape to open and close stomata (1)", "closing stomata reduces water vapour loss (1)"], "Stomata open/close"),
  P("Suggest", "Suggest why the water uptake measured is not exactly equal to the water lost by transpiration.", ["Some water is used in photosynthesis (1)", "some water is used to keep cells turgid / kept in the plant (1)"], "Some water used in plant"),
 ])

PP("Biology", "A-CONTEXT", "Plant nutrition and transport", "EASY",
 context="A gardener grows tomato plants in a small vegetable patch. After two months the older leaves of some plants turn yellow and the plants are shorter than average. The soil is poor in minerals. She adds home-made compost to the soil.",
 parts=[
  P("Select", "Select the mineral ion needed to make chlorophyll. A  magnesium   B  calcium   C  sodium   D  chloride", ["A"], "A magnesium"),
  P("State", "State one use of nitrate ions in a plant.", ["To make amino acids / proteins"], "Make proteins"),
  P("Describe", "Describe how mineral ions move from the soil into the root hair cells.", ["By active transport (1)", "against the concentration gradient using energy from respiration (1)"], "Active transport"),
  P("Explain", "Explain how compost increases the mineral content of the soil.", ["Decomposers (bacteria and fungi) break down dead plant material (1)", "releasing mineral ions such as nitrates into the soil (1)", "which roots can then absorb (1)"], "Decomposers release minerals"),
  P("Name", "Name the tissue that carries water and minerals up the stem.", ["Xylem"], "Xylem"),
 ])

# ---------------- COORDINATION AND HOMEOSTASIS ----------------
PP("Biology", "A-CONTEXT", "Coordination and homeostasis", "MEDIUM",
 context="After a meal, blood glucose concentrations (mmol/dm³) were measured in a healthy person and in a person with type 1 diabetes. Healthy: 0 h, 5.0; 1 h, 7.8; 2 h, 6.0; 3 h, 5.2. Type 1 diabetes: 0 h, 9.0; 1 h, 14.0; 2 h, 13.0; 3 h, 11.5.",
 parts=[
  P("Name", "Name the hormone that lowers blood glucose and the organ that produces it.", ["Insulin (1)", "Pancreas (1)"], "Insulin; pancreas"),
  P("Describe", "Describe how insulin lowers blood glucose concentration.", ["Liver converts glucose to glycogen (1)", "cells take up more glucose from the blood (1)"], "Glucose to glycogen; more uptake"),
  P("Compare", "Compare the changes in blood glucose in the two people.", ["In the healthy person glucose rises then falls back near the starting value (1)", "In the person with diabetes it stays high / does not return to normal (1)"], "Healthy returns to normal; diabetic stays high"),
  P("Explain", "Explain why insulin is injected, not taken as a tablet.", ["Insulin is a protein (1)", "it would be digested by protease enzymes in the stomach/small intestine (1)"], "Protein digested"),
  P("State", "State the name of the type of control mechanism that keeps blood glucose constant.", ["Negative feedback"], "Negative feedback"),
 ])

PP("Biology", "A-CONTEXT", "Coordination and homeostasis", "HARD",
 context="A hiker walks uphill on a hot day. Her core body temperature is normally 37 °C. By the afternoon, her skin is red and she is sweating heavily. Later she rests in the shade and her temperature returns to normal.",
 parts=[
  P("State", "State the part of the brain that monitors blood temperature.", ["Hypothalamus"], "Hypothalamus"),
  P("Describe", "Describe two responses of the skin when body temperature rises.", ["Sweat glands release more sweat (1)", "Blood vessels near surface dilate (vasodilation) (1)"], "Sweating; vasodilation"),
  P("Explain", "Explain how sweating cools the body.", ["Sweat evaporates (1)", "taking heat energy from the skin (1)"], "Evaporation removes heat"),
  P("Explain", "Explain how this is an example of negative feedback.", ["Temperature rises above set point and is detected (1)", "responses reduce temperature (1)", "when back to normal, responses decrease/stop (1)"], "Change detected, reversed, returns to normal"),
  P("Suggest", "Suggest why the hiker would also lose water and why she should drink.", ["Sweat contains water and salts (1)", "replace lost water to prevent dehydration / keep blood volume (1)"], "Replace lost water"),
 ])

PP("Biology", "A-CONTEXT", "Coordination and homeostasis", "EASY",
 context="Mia touches a hot saucepan handle and pulls her hand away before she feels any pain. This is a reflex action. The signal travels from receptors in her fingertip, along nerves to her spinal cord, and back to the muscles in her arm.",
 parts=[
  P("Select", "Select the correct order of the reflex arc. A  receptor → relay neurone → sensory neurone → effector   B  receptor → sensory neurone → relay neurone → motor neurone → effector   C  effector → motor neurone → relay neurone → receptor   D  receptor → motor neurone → sensory neurone → effector", ["B"], "B"),
  P("Identify", "Identify the effector in Mia's reflex.", ["Muscle in the arm"], "Arm muscle"),
  P("Explain", "Explain why reflex actions are useful.", ["They are very fast / automatic (1)", "do not involve conscious thought, so protect the body from harm (1)"], "Fast and protective"),
  P("Name", "Name the gap between two neurones.", ["Synapse"], "Synapse"),
  P("Describe", "Describe how an impulse crosses this gap.", ["Neurotransmitter chemical released (1)", "diffuses across and binds to receptors on the next neurone (1)"], "Neurotransmitter diffuses across"),
  P("State", "State one difference between a nervous response and a hormonal response.", ["Nervous is faster / short-lived; hormonal slower / longer-lasting"], "Nervous is faster"),
 ])

# ---------------- REPRODUCTION ----------------
y_inc = pct(300-120, 120)
PP("Biology", "A-CONTEXT", "Reproduction", "MEDIUM",
 context="Apple growers in an orchard noticed that fewer bees visit the trees. They place beehives next to the trees and count the apples per tree: 0 hives per hectare, 120 apples; 2 hives, 210; 4 hives, 300; 6 hives, 310. Apple flowers have brightly coloured petals and produce nectar.",
 parts=[
  P("Define", "Define pollination.", ["Transfer of pollen from anther to stigma"], "Pollen from anther to stigma"),
  P("Select", "Select the feature typical of an insect-pollinated flower. A  small dull petals   B  large feathery stigma   C  sticky or spiky pollen   D  anthers hanging outside the flower", ["C"], "C"),
  P("Calculate", "Calculate the percentage increase in apples per tree from 0 to 4 hives per hectare.", ["(300 − 120) ÷ 120 × 100 (1)", f"= {y_inc:g}% (1)"], f"{y_inc:g}%"),
  P("Suggest", "Suggest why the yield increases very little from 4 to 6 hives.", ["Nearly all flowers are already pollinated (1)", "another factor, e.g. water or minerals, limits fruit production (1)"], "Flowers already pollinated"),
  P("Explain", "Explain what happens after pollination to form an apple.", ["Pollen tube grows to the ovule (1)", "male nucleus fuses with the egg: fertilisation (1)", "ovule forms seed and ovary develops into the fruit (1)"], "Fertilisation; ovary becomes fruit"),
 ])

births = round(250*0.26)
PP("Biology", "A-CONTEXT", "Reproduction", "HARD",
 context="A couple use IVF (in vitro fertilisation). The woman is given the hormone FSH, eggs are collected, fertilised in a laboratory and an embryo is placed in her uterus. She then receives progesterone injections. A clinic reports success rates: age 30, 32%; age 35, 26%; age 40, 12% of cycles lead to a birth.",
 parts=[
  P("State", "State the role of FSH in the menstrual cycle.", ["Stimulates egg maturation in follicle in ovary"], "Stimulates egg maturation"),
  P("Describe", "Describe two roles of oestrogen during the menstrual cycle.", ["Repair and thicken the uterus lining (1)", "Triggers the LH surge / inhibits FSH (1)"], "Repairs uterus lining; stimulates LH"),
  P("Explain", "Explain why progesterone is given after the embryo is placed in the uterus.", ["Maintains the thick uterus lining (1)", "so the embryo can implant and the pregnancy is not lost (1)"], "Maintains lining"),
  P("Calculate", "A clinic carries out 250 IVF cycles for women aged 35. Calculate the number expected to lead to a birth.", ["250 × 0.26 (1)", f"= {births} (1)"], str(births)),
  P("Suggest", "Suggest two reasons why the success rate falls with age.", ["Eggs/ovaries age (fewer or poorer-quality eggs) (1)", "Hormone levels change / uterus less suitable (1)"], "Egg quality falls"),
 ])

# ---------------- GENETICS ----------------
PP("Biology", "A-CONTEXT", "Genetics and inheritance", "EASY",
 context="Cystic fibrosis is an inherited disorder caused by a recessive allele (f). The dominant allele is F. A healthy couple each carry one copy of the allele and ask a genetic counsellor about the chance that a child will have cystic fibrosis.",
 parts=[
  P("State", "State the genotype of each parent.", ["Ff"], "Ff"),
  P("Complete", "Complete a Punnett square for the cross Ff × Ff and write the four possible genotypes.", ["Gametes F and f from each parent (1)", "Offspring FF, Ff, Ff, ff (1)"], "FF, Ff, Ff, ff"),
  P("State", "State the probability that a child has cystic fibrosis.", ["1 in 4 / 25% / 0.25"], "25%"),
  P("State", "State the probability that a child is a healthy carrier.", ["50% / 1 in 2"], "50%"),
  P("Explain", "Explain why two parents who do not have cystic fibrosis can have a child who does.", ["Both parents are carriers with one recessive allele (1)", "the child inherits one recessive allele from each parent (ff) (1)"], "Both pass recessive alleles"),
 ])

PP("Biology", "A-CONTEXT", "Genetics and inheritance", "MEDIUM",
 context="Human ABO blood group is controlled by three alleles: IA and IB are codominant, and i is recessive. A hospital checks a family. The mother has blood group A with genotype IAi. The father has blood group B with genotype IBi. A different man, genotype IAIB, claims to be the father of a baby with blood group O.",
 parts=[
  P("State", "State the gametes the mother can produce.", ["IA and i"], "IA and i"),
  P("Complete", "Complete a Punnett square for the mother and father and give the four child genotypes with blood groups.", ["IAIB (AB), IAi (A), IBi (B), ii (O) (2)"], "AB, A, B, O"),
  P("State", "State the probability that a child of the mother and father has blood group O.", ["25% / 1 in 4"], "25%"),
  P("Explain", "Explain what is meant by codominant alleles.", ["Both alleles are expressed in the phenotype of a heterozygote (1)", "e.g. IAIB gives group AB (1)"], "Both expressed together"),
  P("Justify", "Justify why the man with genotype IAIB cannot be the father of a baby with blood group O.", ["A group O baby has genotype ii and must inherit i from each parent (1)", "the man has no i allele (1)"], "He has no i allele"),
 ])

PP("Biology", "A-CONTEXT", "Genetics and inheritance", "HARD",
 context="Red-green colour blindness is caused by a recessive allele (Xb) carried on the X chromosome. The normal allele is XB. There is no matching gene on the Y chromosome. A woman who is a carrier (XBXb) has children with a man who has normal colour vision (XBY).",
 parts=[
  P("State", "State the sex chromosomes in a human male.", ["XY"], "XY"),
  P("Complete", "Draw a Punnett square for this cross and list the genotypes of the offspring.", ["Mother gametes XB, Xb; father gametes XB, Y (1)", "XBXB, XBXb, XBY, XbY (1)"], "XBXB, XBXb, XBY, XbY"),
  P("State", "State the probability that (i) a son is colour blind and (ii) any child is colour blind.", ["(i) 50% / 1 in 2 (1)", "(ii) 25% / 1 in 4 (1)"], "(i) 50%; (ii) 25%"),
  P("Explain", "Explain why red-green colour blindness is more common in males than in females.", ["Males have only one X chromosome (1)", "one recessive allele is enough for them to be colour blind (1)", "females need two copies (no dominant allele to mask) (1)"], "Males have one X"),
  P("Suggest", "Suggest why a daughter can only be colour blind if her father is colour blind.", ["She must inherit Xb from both parents (1)", "father gives her his X chromosome, so it must carry the allele (1)"], "Father's X must carry Xb"),
 ])

# ---------------- EVOLUTION ----------------
res = round(2_000_000*0.0005/100)
PP("Biology", "A-CONTEXT", "Evolution and natural selection", "MEDIUM",
 context="A hospital finds that an antibiotic is becoming less effective against a bacterium that causes skin infections. A sample from a patient contained 2 000 000 bacteria, of which 0.0005% already carried a gene giving resistance to the antibiotic.",
 parts=[
  P("Describe", "Describe how a gene for resistance can arise in a bacterial population.", ["A random mutation in the DNA (1)", "this produces a new allele that gives resistance (1)"], "Random mutation"),
  P("Explain", "Explain, using natural selection, why the proportion of resistant bacteria increases when the antibiotic is used.", ["Variation exists, some are resistant (1)", "antibiotic kills non-resistant bacteria (1)", "resistant bacteria survive and reproduce (1)", "passing the resistance allele to offspring (1)"], "Selection for resistant bacteria"),
  P("Calculate", "Calculate the number of resistant bacteria in the sample.", ["2 000 000 × 0.0005 ÷ 100 (1)", f"= {res} (1)"], str(res)),
  P("Suggest", "Suggest two ways doctors and patients can slow the spread of antibiotic resistance.", ["Patients finish the full course (1)", "Doctors only prescribe antibiotics when needed (1)"], "Finish course; avoid overuse"),
 ])

PP("Biology", "A-CONTEXT", "Evolution and natural selection", "EASY",
 context="Beetles live on an island covered in black volcanic rock. The beetles are either pale tan or dark brown, and birds eat the beetles they see. A survey of 200 beetles at the start found 120 tan and 80 dark beetles. Three years later, a survey of 200 beetles found 30 tan and 170 dark beetles.",
 parts=[
  P("Calculate", "Calculate the percentage of dark beetles at the start of the survey.", ["80 ÷ 200 × 100 = 40%"], "40%"),
  P("Calculate", "Calculate the percentage of dark beetles three years later.", ["170 ÷ 200 × 100 = 85%"], "85%"),
  P("Explain", "Explain why dark beetles became more common.", ["Dark beetles are better camouflaged on dark rock (1)", "fewer are eaten by birds so more survive and reproduce (1)", "passing on the allele for dark colour (1)"], "Camouflage, survive, reproduce"),
  P("State", "State the name of this process.", ["Natural selection"], "Natural selection"),
  P("Suggest", "Suggest what would happen to the beetle colours if the rock weathered to pale sand.", ["Tan beetles become better camouflaged (1)", "so tan becomes more common over generations (1)"], "Tan beetles increase"),
 ])

diff = round(11.6-8.2, 1); pc = pct(11.6-8.2, 8.2)
PP("Biology", "A-CONTEXT", "Evolution and natural selection", "HARD",
 context="A species of seed-eating bird arrived on two islands 200 000 years ago. On island A the seeds are small and soft. On island B the seeds are large and hard. The mean beak depth of the birds is 8.2 mm on island A and 11.6 mm on island B. The two populations no longer interbreed.",
 parts=[
  P("Define", "Define the term species.", ["A group of organisms that can interbreed (1)", "to produce fertile offspring (1)"], "Interbreed to produce fertile offspring"),
  P("Calculate", "Calculate the percentage by which mean beak depth on island B exceeds that on island A. Give your answer to the nearest whole number.", [f"({11.6} − {8.2}) ÷ 8.2 × 100 (1)", f"= {round(pc)}% (1)"], f"{round(pc)}%"),
  P("Explain", "Explain why birds with deeper beaks became more common on island B.", ["Deeper beaks crack hard seeds more easily (1)", "so those birds get more food, survive and reproduce (1)", "passing the beak allele to offspring (1)"], "Selection for deeper beaks"),
  P("Describe", "Describe how geographical isolation can lead to the formation of a new species.", ["Populations separated, no gene flow (1)", "different selection pressures / mutations accumulate (1)", "eventually cannot interbreed (1)"], "Isolation, different selection, cannot interbreed"),
  P("Suggest", "Suggest how DNA analysis could show that the two island populations share a recent common ancestor.", ["DNA sequences are very similar (1)", "few differences means recent separation (1)"], "Similar DNA"),
 ])

# ---------------- ECOLOGY ----------------
dec = pct(62-31, 62)
PP("Biology", "A-CONTEXT", "Ecology and the environment", "MEDIUM",
 context="Coral reefs are home to many species of fish. Corals contain microscopic algae that photosynthesise and give the coral food and colour. When seawater becomes too warm, corals expel the algae and turn white (coral bleaching). Percentage coral cover on one reef: 2010, 62%; 2015, 48%; 2020, 31%.",
 parts=[
  P("Calculate", "Calculate the percentage decrease in coral cover between 2010 and 2020.", ["(62 − 31) ÷ 62 × 100 (1)", f"= {dec:g}% (1)"], f"{dec:g}%"),
  P("Explain", "Explain why the relationship between coral and algae is described as mutualism.", ["Both organisms benefit (1)", "algae get shelter and compounds; coral gets glucose / oxygen from photosynthesis (1)"], "Both benefit"),
  P("Describe", "Describe how bleached coral can die.", ["Without algae the coral loses its main food supply", "so it starves if the algae do not return"], "Starves"),
  P("Suggest", "Suggest how the loss of coral affects the fish that live on the reef.", ["Less shelter and food (1)", "fish numbers fall / food web disrupted, biodiversity decreases (1)"], "Fish decline"),
  P("Suggest", "Suggest two actions that could help protect reefs.", ["Reduce greenhouse gas emissions (1)", "Limit pollution run-off / regulate fishing and tourism (1)"], "Cut emissions, limit pollution"),
 ])

PP("Biology", "A-CONTEXT", "Ecology and the environment", "EASY",
 context="A pond food web contains these feeding relationships: algae are eaten by water fleas, snails and ducks; water fleas are eaten by dragonfly larvae and minnows; dragonfly larvae are eaten by minnows; snails are eaten by ducks; minnows are eaten by herons. The algae contain 20 000 kJ of energy.",
 parts=[
  P("Identify", "Identify the producer in this food web.", ["Algae"], "Algae"),
  P("Write", "Write out a food chain with four organisms.", ["Algae → water flea → minnow → heron (accept algae → water flea → dragonfly larva → minnow)"], "Algae → water flea → minnow → heron"),
  P("Explain", "A disease kills most of the water fleas. Explain what happens to the number of minnows in the short term.", ["Minnows lose a main food source and decrease (1)", "dragonfly larvae, also eaten by minnows, lose their food too so fewer prey overall (1)"], "Minnows decrease"),
  P("Explain", "Explain why only about 10% of energy passes to the next trophic level.", ["Energy lost as heat from respiration (1)", "some not eaten / waste / used in movement (1)"], "Heat lost; not all eaten"),
  P("Calculate", "Assuming 10% transfer at each level, calculate the energy reaching the minnows through water fleas.", ["Algae → water fleas = 2000 kJ (1)", "Water fleas → minnows = 200 kJ (1)"], "200 kJ"),
 ])

dens = 80/(20*0.25); est = dens*1200
PP("Biology", "A-CONTEXT", "Ecology and the environment", "HARD",
 context="A lake lies next to farmland. After heavy rain, fertiliser runs into the lake, and over summer the surface becomes covered in green algae. Students sample a weed along the shore using 20 quadrats of area 0.25 m² and count 80 plants in total. The lake area is 1200 m².",
 parts=[
  P("Describe", "Describe how fertiliser run-off can lead to the death of fish in the lake.", ["Extra nitrates/phosphates cause algae to grow rapidly (1)", "algae block light so plants below die (1)", "bacteria decompose dead material using up oxygen (1)", "fish suffocate (1)"], "Eutrophication"),
  P("Calculate", f"Estimate the total number of weed plants in the 1200 m² lake, assuming the sample is representative.", ["Area sampled = 20 × 0.25 = 5 m² (1)", f"Density = 80 ÷ 5 = {dens:g} per m² (1)", f"× 1200 = {int(est)} (1)"], f"{int(est)}"),
  P("Suggest", "Suggest one way to reduce fertiliser run-off.", ["Use less fertiliser / leave unfarmed strip / apply when no rain is forecast"], "Buffer strip"),
  P("Explain", "Explain why biodiversity in the lake decreases.", ["Species that need oxygen die (1)", "fewer food sources / dominance by a few species (1)"], "Oxygen-dependent species die"),
 ])

# ---------------- HEALTH AND DISEASE ----------------
need = round(0.95*20000) - 18200
PP("Biology", "A-CONTEXT", "Health and disease", "EASY",
 context="Measles is a disease caused by a virus that spreads in droplets from coughs. A town of 20 000 people runs a vaccination campaign. So far, 18 200 people have been vaccinated. Health officials say that 95% of the population needs to be vaccinated to protect the community.",
 parts=[
  P("Select", "Select what is in a vaccine. A  antibiotics   B  weakened or dead pathogens or their antigens   C  antibodies from another person   D  white blood cells", ["B"], "B"),
  P("Describe", "Describe how a vaccine gives immunity.", ["Antigens in the vaccine stimulate lymphocytes to make antibodies (1)", "memory cells are produced (1)", "on later infection a faster, stronger response (1)"], "Antibodies and memory cells"),
  P("Calculate", "Calculate how many more people must be vaccinated to reach 95%.", ["95% of 20 000 = 19 000 (1)", f"19 000 − 18 200 = {need} (1)"], str(need)),
  P("Explain", "Explain what is meant by herd immunity.", ["When enough of the population is immune (1)", "disease spreads less so non-immune people are protected (1)"], "Protects unvaccinated"),
 ])

red2 = pct(450-180, 450)
PP("Biology", "A-CONTEXT", "Health and disease", "EASY",
 context="Malaria is caused by a single-celled organism, Plasmodium, that lives in red blood cells. It is spread by female mosquitoes that bite people. In a village, health workers distributed insecticide-treated bed nets and drained stagnant pools. Reported malaria cases in the year before: 450; in the year after: 180.",
 parts=[
  P("Identify", "Identify the vector that spreads malaria.", ["Anopheles mosquito (accept female mosquito)"], "Mosquito"),
  P("Calculate", "Calculate the percentage reduction in malaria cases.", ["(450 − 180) ÷ 450 × 100 (1)", f"= {red2:g}% (1)"], f"{red2:g}%"),
  P("Explain", "Explain how bed nets reduce the spread of malaria.", ["Mosquitoes bite at night (1)", "nets prevent contact and insecticide kills mosquitoes (1)"], "Prevent bites"),
  P("Suggest", "Suggest why draining stagnant pools helps.", ["Mosquitoes lay eggs in still water (1)", "fewer breeding sites so fewer mosquitoes (1)"], "Removes breeding sites"),
  P("Explain", "Explain why antibiotics are not used to treat malaria.", ["Antibiotics target bacteria; Plasmodium is a protist"], "Not a bacterium"),
 ])

a0, a4, a8 = 8.0, 5.6, 3.2; rt = round((a0-a8)/8, 1)
PP("Biology", "A-CONTEXT", "Health and disease", "HARD",
 context="Jonas cuts his knee in a bike accident. The wound bleeds, then a clot forms. Over the next week, the area becomes red and swollen as white blood cells arrive. The wound area is 8.0 cm² on day 0, 5.6 cm² on day 4 and 3.2 cm² on day 8.",
 parts=[
  P("Describe", "Describe how a blood clot forms.", ["Platelets release chemicals (1)", "soluble fibrinogen is converted to insoluble fibrin fibres that trap red blood cells (1)"], "Platelets; fibrin mesh"),
  P("Explain", "Explain two ways the clot helps the body.", ["Prevents blood loss (1)", "Forms a barrier to pathogens (1)"], "Stops bleeding; barrier"),
  P("Explain", "Explain how phagocytes help prevent infection in the wound.", ["Phagocytes engulf pathogens (1)", "and digest them with enzymes (1)"], "Engulf and digest"),
  P("Describe", "Describe the role of antibodies in defending against a pathogen.", ["Lymphocytes make antibodies specific to the antigen (1)", "antibodies bind to the pathogen (1)", "causing clumping / marking for destruction (1)"], "Specific antibodies bind pathogens"),
  P("Calculate", "Calculate the mean rate of wound healing between day 0 and day 8 in cm² per day.", ["(8.0 − 3.2) ÷ 8 (1)", f"= {rt} cm² per day (1)"], f"{rt} cm²/day"),
 ])

# ---------------- BIOTECHNOLOGY ----------------
inc2 = pct(7.8-6.2, 6.2)
PP("Biology", "A-CONTEXT", "Biotechnology and applications", "MEDIUM",
 context="Bt maize has been genetically modified by adding a gene from a soil bacterium that produces a protein poisonous to caterpillar pests. A farmer compares yields: conventional maize 6.2 tonnes per hectare, Bt maize 7.8 tonnes per hectare. Some people are worried about the use of GM crops.",
 parts=[
  P("Define", "Define genetically modified organism.", ["An organism whose DNA has been altered by inserting a gene from another organism"], "DNA altered with a foreign gene"),
  P("Outline", "Outline the main steps in producing Bt maize.", ["Cut out the Bt gene using restriction enzymes (1)", "Insert it into a vector/plasmid and into maize cells (1)", "Grow the cells into whole plants (1)"], "Cut gene, insert, grow"),
  P("Calculate", "Calculate the percentage increase in yield for Bt maize. Give your answer to 1 decimal place.", ["(7.8 − 6.2) ÷ 6.2 × 100 (1)", f"= {inc2:g}% (1)"], f"{inc2:g}%"),
  P("Suggest", "Suggest two concerns people may have about GM crops.", ["Gene may spread to wild plants (1)", "Effects on food safety / non-target insects / cost to farmers (1)"], "Gene spread; safety"),
  P("Explain", "Explain how growing Bt maize may reduce the use of pesticides.", ["Plants make their own toxin (1)", "so less spraying is needed (1)"], "Plants make own toxin"),
 ])

grow = 500 * 2**12
PP("Biology", "A-CONTEXT", "Biotechnology and applications", "HARD",
 context="Human insulin is made by genetically engineered E. coli bacteria grown in a large fermenter at 37 °C. The bacteria contain the human insulin gene on a plasmid. In the fermenter, the bacterial population doubles every 30 minutes. A fermenter is started with 500 bacteria.",
 parts=[
  P("State", "State the enzyme used to cut the plasmid and the gene.", ["Restriction enzyme"], "Restriction enzyme"),
  P("State", "State the enzyme used to join the gene into the plasmid.", ["DNA ligase"], "Ligase"),
  P("Explain", "Explain why bacteria are suitable for making human insulin.", ["They reproduce rapidly (1)", "They can take up plasmids (1)", "They make human insulin using the human gene (1)"], "Fast reproduction; plasmids"),
  P("Explain", "Explain why the fermenter is kept at 37 °C and stirred with oxygen supplied.", ["37 °C is the optimum temperature for the enzymes (1)", "Stirring mixes nutrients and bacteria (1)", "Oxygen allows aerobic respiration / faster growth (1)"], "Optimum temperature, mixing, aeration"),
  P("Calculate", "Calculate the number of bacteria after 6 hours.", ["6 hours = 12 doublings (1)", f"500 × 2¹² = {grow:,} (1)"], f"{grow:,}"),
  P("Suggest", "Suggest one advantage of bacterial insulin over insulin from pigs.", ["It is identical to human insulin / fewer allergic reactions, or unlimited supply, or ethical"], "Identical to human insulin"),
 ])

write("pp-biology-a.json")
