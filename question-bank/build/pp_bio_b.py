import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write

def inq(topic, diff, ctx, rq, iv, dv, ctrl, hyp, eq, rng, saf, ext, extra=(), gc=None):
    ps = [
      part("State", "State a research question that this student could investigate.", 1,
           [f"Question linking {iv} to {dv}, phrased as a question (1)"], "B", rq),
      part("Identify", "Identify the independent variable, the dependent variable and one control variable. Explain how the control variable would be kept constant.", 3,
           [f"Independent variable: {iv} (1)", f"Dependent variable: {dv} (1)", f"Control variable: {ctrl[0][0]}, kept constant by {ctrl[0][1]} (1)"], "B",
           f"IV: {iv}; DV: {dv}; control: {ctrl[0][0]} ({ctrl[0][1]})"),
      part("Formulate", "Formulate a hypothesis in the form If ... then ... because ... .", 3,
           [f"If: states the change in {iv} (1)", f"Then: predicts the direction of change in {dv} (1)", "Because: correct biological explanation (1)"], "B",
           f"If {hyp[0]}, then {hyp[1]}, because {hyp[2]}"),
      part("Select", eq[0] + " Justify your choice.", 2,
           [f"Correct selection: {eq[1]} (1)", f"Justification: {eq[2]} (1)"], "B", f"{eq[1]}: {eq[2]}"),
      part("State", "State a suitable range for the independent variable and the number of repeats. Give a reason for the number of repeats.", 2,
           [f"Suitable range / intervals: {rng[0]} (1)", f"Repeats ({rng[1]}) with reason: {rng[2]} (1)"], "B",
           f"{rng[0]}; {rng[1]}"),
      part("Outline", "Outline one safety or ethical precaution that should be taken.", 2,
           [f"Hazard or concern identified: {saf[0]} (1)", f"Precaution: {saf[1]} (1)"], "B", f"{saf[0]}: {saf[1]}"),
      part("Suggest", "Suggest three other variables the student could investigate in a later experiment to extend this work, stating what would be measured or changed for each.", 3,
           [f"Extension variable 1: {ext[0]} (1)", f"Extension variable 2: {ext[1]} (1)", f"Extension variable 3: {ext[2]} (1)"], "B",
           "; ".join(ext)),
    ]
    ps += list(extra)
    PP("Biology", "B-INQUIRY", topic, diff, ctx, ps, global_context=gc)

# ---------------- B-INQUIRY 1-8 ----------------
inq("Enzymes and nutrition", "EASY",
 "A student wants to find out how temperature affects the digestion of starch by amylase, the enzyme found in saliva. She mixes starch solution with amylase in a test tube and every 30 seconds places a drop of the mixture on iodine solution, which turns blue-black when starch is present. She records the time at which the drop no longer turns blue-black.",
 "How does temperature affect the time taken for amylase to digest starch?",
 "temperature of the mixture", "time taken for the starch to disappear (iodine no longer blue-black)",
 [("volume and concentration of starch and amylase", "measuring them with the same syringe or measuring cylinder each time")],
 ("the temperature is raised from 10°C towards 40°C", "the time taken for starch to disappear decreases", "higher temperature gives particles more kinetic energy, so more frequent successful collisions between enzyme and substrate"),
 ("Select the best equipment to keep the mixtures at fixed temperatures: A) a Bunsen burner, B) a thermostatically controlled water bath, C) a beaker of tap water, D) a fridge.", "B (water bath)", "it holds each temperature steady and constant throughout the test, unlike a flame or fridge"),
 ("10, 20, 30, 40, 50°C (at least five temperatures)", "3 repeats", "allows a mean to be calculated and anomalous results to be identified"),
 ("hot water or glassware could scald; iodine stains skin and clothes", "wear eye protection and a lab coat; handle hot water carefully / use tongs; wash iodine off skin"),
 ["change the pH of the mixture and measure the time to digest starch", "change the concentration of amylase and measure the time", "use different enzymes or substrates (e.g. protease and protein) at the same temperature"])

inq("Transport in cells", "EASY",
 "A class is studying osmosis. Potato cylinders, each cut with a cork borer to 5.0 cm long, are placed in beakers containing sucrose solutions of different concentrations for 24 hours. The students dry each cylinder with a paper towel and weigh it before and after soaking.",
 "How does the concentration of sucrose solution affect the percentage change in mass of potato cylinders?",
 "concentration of the sucrose solution", "percentage change in mass of the potato cylinder",
 [("size (length and diameter) of the potato cylinders", "cutting every cylinder with the same cork borer and measuring the length with a ruler")],
 ("the sucrose concentration is increased", "the potato cylinders lose more mass (or gain less)", "water moves by osmosis from the potato cells, where water potential is higher, into the more concentrated solution through a partially permeable membrane"),
 ("Select the most suitable balance for measuring the mass of the cylinders: A) kitchen scale reading to 10 g, B) electronic balance reading to 0.01 g, C) spring balance, D) a beam balance reading to 1 g.", "B", "the cylinders have a mass of only a few grams so a balance with high resolution is needed to see small changes"),
 ("0, 0.2, 0.4, 0.6, 0.8 mol/dm³ (at least five concentrations)", "3 cylinders per concentration", "a mean reduces the effect of natural variation between potato cylinders"),
 ("a sharp cork borer or scalpel could cut skin", "cut on a tile away from the body, with the blade pointing away; report cuts to the teacher"),
 ["use different plant tissue such as carrot or beetroot", "change the time the cylinders are left soaking", "change the temperature of the solutions"])

inq("Plant nutrition and transport", "MEDIUM",
 "A student places a piece of pondweed (Elodea) in a beaker of water with a pinch of sodium hydrogencarbonate. A lamp is placed at measured distances from the beaker and the student counts the bubbles of oxygen released from the cut stem in 2 minutes. The room has some daylight from a window.",
 "How does the distance of a lamp from pondweed affect the rate of photosynthesis, measured as the number of oxygen bubbles per minute?",
 "distance of the lamp from the pondweed (light intensity)", "number of bubbles released per minute",
 [("temperature of the water", "placing the beaker inside a larger water bath or placing a heat shield (glass tank of water) between the lamp and the beaker")],
 ("the lamp is moved closer to the pondweed", "the number of bubbles per minute increases", "light is the energy source for photosynthesis, so greater light intensity speeds the light-dependent reactions until another factor becomes limiting"),
 ("Select the best way to improve the accuracy of the measurement of the gas produced: A) counting bubbles by eye, B) collecting the gas in an inverted measuring tube or gas syringe, C) smelling the gas, D) measuring the mass of the beaker.", "B", "the volume of oxygen is measured directly, as bubbles vary in size"),
 ("lamp distances of 10, 20, 30, 40, 50 cm", "3 repeats at each distance", "to calculate a mean and spot anomalies; the pondweed needs a rest period at each distance to adjust"),
 ("electrical lamp near water, which could cause electric shock; hot bulb", "keep mains leads and sockets away from the water, use an LED or low-power lamp, do not touch the bulb"),
 ["change the colour (wavelength) of light using coloured filters", "change the concentration of hydrogencarbonate (carbon dioxide)", "change the temperature of the water"],
 gc=None)

inq("Circulatory system", "EASY",
 "A group of students aged 15 wants to find out how the intensity of exercise affects heart rate. Each volunteer rests for 5 minutes, then steps on and off a bench for 2 minutes. Their pulse is counted at the wrist for 15 seconds immediately after exercise and multiplied by 4.",
 "How does the rate of stepping affect the heart rate of 15-year-old students immediately after exercise?",
 "stepping rate (steps per minute)", "heart rate in beats per minute immediately after exercise",
 [("height of the bench step", "using the same bench for every volunteer and trial")],
 ("the stepping rate is increased", "the heart rate increases", "muscles respire faster and need more oxygen and glucose, so the heart beats faster to deliver blood and remove carbon dioxide"),
 ("Select the best equipment to time the stepping rate: A) a metronome and a stopwatch, B) a wall clock, C) counting in your head, D) a calendar.", "A", "the metronome keeps a steady stepping pace and the stopwatch times the exercise accurately"),
 ("20, 30, 40, 50 steps per minute with full recovery between each", "3 trials per rate", "so that a mean heart rate can be found and anomalies spotted"),
 ("volunteers could feel faint, injure themselves or have an undisclosed health problem; ethics: consent", "get informed consent and a health check, let volunteers stop at any time, have a mat or helper and keep data anonymous"),
 ["compare males and females or different fitness levels", "measure the time for the heart rate to return to resting rate", "change the duration of the exercise"])

inq("Reproduction", "MEDIUM",
 "A gardener notices that bean seeds sown in cold spring soil take much longer to germinate than seeds sown in summer. A student tests this by placing 20 bean seeds on damp cotton wool in each of several Petri dishes, keeping each dish at a different constant temperature in dark incubators for 7 days.",
 "How does temperature affect the percentage of bean seeds that germinate in 7 days?",
 "incubator temperature", "percentage of seeds germinating after 7 days",
 [("volume of water added to the cotton wool", "using a measuring cylinder to add the same volume to each dish")],
 ("the temperature is increased from 5°C to 25°C", "the percentage of seeds that germinate increases", "enzymes controlling germination and respiration work faster at warmer temperatures, mobilising the stored food"),
 ("Select the best method to judge that a seed has germinated: A) the seed swells, B) the radicle (root) has emerged by at least 2 mm, C) the seed turns brown, D) the seed floats.", "B", "a clear measurable and consistent criterion applied to every seed, whereas swelling happens in dead seeds too"),
 ("5, 10, 15, 20, 25, 30°C", "20 seeds per dish and 3 dishes per temperature", "large sample reduces chance variation because seeds differ in viability"),
 ("mould and bacteria growing on damp seeds; chemicals on treated seeds", "do not open dishes once mould grows; wash hands after handling seeds; use untreated seeds"),
 ["change the light (light versus dark)", "change the volume of water supplied", "change the age or species of the seed"])

inq("Ecology and the environment", "MEDIUM",
 "A school wants to know how soil moisture affects the rate at which fallen leaves decay. Students bury 10 g of dried, shredded leaves in mesh bags in plastic tubs of garden soil. Each tub is kept at a different moisture level and the bags are removed, washed, dried and reweighed after 4 weeks.",
 "How does soil moisture affect the loss in mass of leaf litter due to decomposers in 4 weeks?",
 "percentage moisture of the soil", "percentage loss in dry mass of leaf litter",
 [("type and mass of leaf litter", "using the same species of leaf cut to the same size with each bag starting at 10 g")],
 ("the soil moisture is increased up to a moderate level", "the percentage loss in mass of leaf litter increases", "decomposers (bacteria and fungi) need water for their enzymes and metabolism, so they break down the leaves faster when moist"),
 ("Select the best way to ensure that mass change is due to decomposition and not water: A) weigh the bags wet, B) dry the bags at 80°C to constant mass before weighing, C) weigh only before burying, D) compare colour.", "B", "wet mass includes water absorbed from the soil, so drying to constant mass ensures only organic matter is measured"),
 ("moisture levels 10, 20, 30, 40, 50 %", "3 bags per tub", "decomposition varies between bags so a mean is more reliable"),
 ("fungal spores and bacteria in soil could cause infection or allergy", "wear gloves, wash hands, avoid breathing dust, cover cuts"),
 ["change the temperature of the soil", "compare different leaf species with different toughness", "add earthworms or sterilise the soil to test decomposers"])

inq("Ecology and the environment", "HARD",
 "Ocean acidification lowers the pH of seawater. A marine biology club tests how it affects mollusc shell by placing identical empty mussel shells in tanks of seawater at different pH values, using dilute carbonic acid to adjust the pH. After 3 weeks they measure the force needed to crack each shell using a mass-loading rig.",
 "How does the pH of seawater affect the force required to crack a mussel shell after 3 weeks?",
 "pH of the seawater", "force (mass in newtons) needed to crack the shell",
 [("size and initial mass of the shells", "selecting shells of the same species within 1 g of mass and 1 cm in length")],
 ("the seawater pH is lowered from 8.1 to 7.4", "the force needed to crack the shell decreases", "calcium carbonate in the shell reacts with acid so the shell dissolves and thins, weakening it"),
 ("Select the most appropriate piece of equipment to monitor the pH of the tanks every day: A) litmus paper, B) a pH probe with a data logger, C) universal indicator colour chart, D) taste.", "B", "gives precise, continuous numerical values to 0.01 and detects drift in pH"),
 ("pH 8.1, 7.8, 7.6, 7.4, 7.2", "5 shells per tank", "shells differ in thickness so a larger sample lowers the effect of natural variation"),
 ("dilute acid and carbon dioxide; cracking shells produce sharp edges; ethics: use empty shells collected legally, not live animals", "wear goggles and gloves; handle shell fragments with care; use only dead shells from a sustainable source"),
 ["change the temperature of the seawater", "use different shell species such as snails or oysters", "change the length of time the shells are exposed"])

inq("Enzymes and nutrition", "HARD",
 "Liver tissue contains catalase, which breaks down toxic hydrogen peroxide into water and oxygen. A student adds 2 cm³ of buffer solution of different pH, then 5 cm³ of hydrogen peroxide solution, to 1 g of ground liver in a measuring cylinder and measures the height of foam produced after 60 seconds.",
 "How does pH affect the activity of catalase measured by foam height after 60 seconds?",
 "pH of the buffer solution", "height of the foam after 60 seconds (cm)",
 [("mass and source of the liver", "weighing 1 g of liver from the same animal on a balance each time")],
 ("the pH moves away from 7 in either direction", "the foam height decreases", "extreme pH changes the shape of the enzyme's active site (denatures it) so substrate no longer fits and less oxygen is produced"),
 ("Select the best equipment for measuring the volume of buffer: A) beaker with markings, B) 5 cm³ syringe or graduated pipette, C) 100 cm³ measuring cylinder, D) a spoon.", "B", "small volume measured with highest resolution and smallest uncertainty"),
 ("pH 3, 5, 7, 9, 11", "3 repeats per pH with fresh liver each time", "reduces random error and identifies anomalies; fresh liver avoids enzyme already used"),
 ("hydrogen peroxide can bleach skin and irritate eyes; raw liver may carry bacteria", "wear goggles and gloves; use dilute hydrogen peroxide; wash hands and disinfect the bench after handling raw liver"),
 ["change the temperature of the reaction", "use a different tissue such as potato or yeast", "change the concentration of hydrogen peroxide"],
 extra=[part("Describe", "Describe how the student could improve the measurement of the dependent variable to make it more reliable.", 2,
   ["Measure the volume of oxygen released using a gas syringe or an upturned measuring cylinder in water (1)", "Instead of foam height, as foam depends on bubble size / cylinder width (1)"], "B",
   "Collect and measure the volume of oxygen gas")])

# ---------------- B-INQUIRY 9-16 ----------------
inq("Respiration and gas exchange", "EASY",
 "A student wants to compare how much carbon dioxide is released by germinating peas and by dry peas. Each sample is placed in a sealed boiling tube with a small tube of hydrogencarbonate indicator, which changes from red to yellow as carbon dioxide concentration increases. The student records the time taken for the indicator to turn yellow.",
 "Do germinating peas release carbon dioxide faster than dry peas?",
 "state of the peas (germinating or dry)", "time for the hydrogencarbonate indicator to turn yellow",
 [("mass of peas", "weighing the same mass of peas on a balance")],
 ("germinating peas are compared with dry peas", "the indicator changes colour faster with germinating peas", "germinating seeds are actively respiring and release carbon dioxide, while dry seeds are dormant with very low respiration"),
 ("Select the best control to show that colour change is caused by the peas: A) a tube with no indicator, B) a tube with indicator but no peas, C) a tube with peas and no lid, D) a tube with water only.", "B", "it shows the indicator does not change on its own over time"),
 ("two conditions (germinating vs dry), perhaps adding boiled peas; at least 10 min timing", "3 repeats", "to calculate a mean and judge consistency"),
 ("small seeds could be swallowed or inhaled; glassware could break", "do not eat the seeds; wash hands; keep tubes in a rack and sweep up broken glass"),
 ["change the temperature of the peas", "use different seed species such as beans", "change the mass of peas"])

inq("Coordination and homeostasis", "MEDIUM",
 "Reaction time depends on how quickly the nervous system carries impulses from the eye to the muscles. In a ruler-drop test one student holds a 30 cm ruler vertically while a partner places a thumb and finger around the zero mark. The ruler is dropped without warning and the distance it falls before it is caught is recorded and converted to reaction time.",
 "How does the number of hours of sleep affect the reaction time of teenage students?",
 "hours of sleep the previous night", "distance the ruler falls before being caught (cm)",
 [("hand used to catch the ruler", "all participants use their dominant hand")],
 ("sleep decreases from 9 hours to 4 hours", "the ruler drop distance increases", "tiredness slows the processing of information in the brain so impulses are sent more slowly along neurones to muscles"),
 ("Select the best way to improve the precision of measuring reaction time: A) a stopwatch started by hand, B) an electronic reaction timer or computer test, C) a wall clock, D) a ruler marked in metres.", "B", "it measures to a millisecond and removes the human delay of starting and stopping a stopwatch"),
 ("sleep groups such as 4, 6, 8, 10 hours (self-reported with a sleep diary)", "5 drops per participant and 10 or more participants per group", "first drops are practice and a mean reduces random variation between participants"),
 ("ethics: personal health data and consent; risk of anxiety about sleep", "informed consent, anonymous data, no sleep deprivation imposed, only reporting normal nights"),
 ["compare caffeine intake with reaction time", "compare the use of the dominant and non-dominant hand", "compare reaction to sound versus visual signals"])

inq("Genetics and inheritance", "HARD",
 "Fruit flies (Drosophila) are bred in school laboratories to study inheritance. A student crosses flies that are heterozygous for wing shape (normal wings N dominant over vestigial wings n) and counts the offspring phenotypes in each of several different-sized batches of 20, 50, 100 and 200 flies.",
 "How does the number of offspring counted affect how closely the ratio of normal to vestigial wings matches 3:1?",
 "number of offspring counted (sample size)", "ratio of normal-winged to vestigial-winged flies (or difference from 3:1)",
 [("parental genotypes", "using only flies from the same pure-breeding stock, both Nn")],
 ("the number of offspring counted is increased", "the ratio gets closer to 3 normal : 1 vestigial", "fertilisation is random so small samples show chance variation, while larger samples approach the predicted probability"),
 ("Select the best way to count flies safely and accurately: A) kill them with spray, B) anaesthetise lightly with CO₂ or cold, count and then recover, C) count them flying, D) crush them.", "B", "immobilises flies so that phenotypes can be checked without harm, which is also the ethical choice"),
 ("20, 50, 100, 200 and 400 offspring", "3 independent crosses", "to see whether the same ratio pattern repeats across crosses"),
 ("ethics: handling live animals; CO₂ gas hazards; escapes", "handle gently, use minimum anaesthesia, return to the food vials, keep vials sealed to prevent escape and dispose in ethanol or freeze humanely"),
 ["change the temperature at which larvae develop", "investigate a second gene such as eye colour (dihybrid cross)", "investigate sex-linked inheritance"],
 extra=[part("Explain", "Explain why the student crossed flies of genotype Nn rather than homozygous flies.", 2,
   ["Nn × Nn can produce both phenotypes (1)", "offspring ratio 3:1 can be predicted and compared (1)"], "B", "Heterozygous crosses give both phenotypes in a predicted 3:1 ratio")])

inq("Health and disease", "EASY",
 "A student wants to compare how effective different household products are at killing bacteria. Sterile filter paper discs are soaked in different brands of hand sanitiser and placed on agar plates that have been spread with a harmless bacterium. After 48 hours at 25°C, the clear zone around each disc is measured.",
 "Which brand of hand sanitiser produces the largest zone of inhibition on a bacterial lawn?",
 "brand of sanitiser (active ingredient concentration)", "diameter of the clear zone of inhibition (mm)",
 [("volume of sanitiser on each disc", "using a micropipette to add exactly the same volume")],
 ("a sanitiser with a higher alcohol concentration is used", "the zone of inhibition is larger", "more alcohol denatures proteins and damages the membranes of more bacteria, which prevents their growth"),
 ("Select the best equipment for measuring the diameter of the clear zone: A) a ruler marked in millimetres, B) a measuring tape in metres, C) a thermometer, D) a balance.", "A", "clear zone is a few mm to cm wide, so a ruler with mm resolution suits it"),
 ("at least four brands plus a water-soaked disc as a negative control", "3 plates per brand", "for a mean and to reduce the effect of uneven bacterial growth"),
 ("bacteria could cause infection if the plate is opened or mishandled", "use only harmless species, tape lids shut, do not open plates, sterilise afterwards in an autoclave, wash hands"),
 ["change the incubation temperature", "test the effect of sanitiser dilution", "test different species of bacteria"])

inq("Cells and microscopy", "MEDIUM",
 "Red onion epidermis cells contain a purple pigment in the vacuole, which makes plasmolysis easy to see under a light microscope. A student places strips of epidermis in salt solutions of different concentrations for 10 minutes and counts how many out of 50 cells show the cell membrane pulled away from the cell wall.",
 "How does the concentration of salt solution affect the percentage of onion epidermal cells that are plasmolysed?",
 "concentration of the salt solution", "percentage of cells that are plasmolysed",
 [("time in the solution", "timing 10 minutes with a stopwatch for each strip")],
 ("the concentration of salt is increased", "the percentage of cells plasmolysed increases", "water leaves the vacuole by osmosis to the more concentrated external solution, so the cytoplasm shrinks away from the cell wall"),
 ("Select the best magnification for counting cells: A) ×4 only, B) ×100 only, C) ×400 or ×40 objective after focusing at low power, D) no microscope.", "C", "cells must be large enough to see the membrane separate from the cell wall, so ×400 is used after focusing at low power"),
 ("0, 0.5, 1.0, 1.5, 2.0 mol/dm³ NaCl", "3 strips per concentration and 50 cells counted on each", "to take a mean and reduce sampling bias"),
 ("glass slides and coverslips can cut; microscope lenses damaged by salt solutions or the stage by dripping", "wipe spills, carry the microscope with two hands, handle glass carefully, bin broken glass"),
 ["use a different plant tissue", "change the time of exposure", "use sucrose instead of salt"])

inq("Biotechnology and applications", "MEDIUM",
 "A baker wants a loaf of bread to rise more quickly. Yeast respires anaerobically in dough, making carbon dioxide that causes the dough to expand. A student mixes yeast, flour and warm water with different masses of sugar, places each in a 100 cm³ measuring cylinder, and measures the height of dough after 30 minutes.",
 "How does the mass of added sugar affect the rise in dough height in 30 minutes?",
 "mass of sugar added", "rise in dough height (cm) in 30 minutes",
 [("temperature of the dough", "placing all cylinders in the same water bath at 35°C")],
 ("the mass of sugar is increased", "the dough rises more", "more sugar gives more substrate for anaerobic respiration so yeast produces more carbon dioxide gas, at least until another factor or too high a concentration limits it"),
 ("Select the best way to compare rising dough: A) estimating by eye, B) measuring the volume increase with a ruler against the cylinder scale, C) the smell, D) the colour.", "B", "gives a quantitative measure and comparison between cylinders"),
 ("0, 2, 4, 6, 8 g of sugar", "3 repeats", "dough varies, so means help reduce this effect"),
 ("hot water scalds; flour dust is an allergen; do not eat anything made in the lab", "use warm rather than boiling water; avoid raising dust; do not taste any food"),
 ["change the type of sugar (glucose or sucrose)", "change the temperature of the dough", "change the amount of yeast"])

inq("Evolution and natural selection", "HARD",
 "Bacteria can evolve antibiotic resistance. A student models natural selection using 100 coloured beads (red = resistant, white = non-resistant) in a bowl. Each 'generation', a partner removes beads by chance with forceps, while at the 'antibiotic' step all white beads picked are removed, and the survivors double. The student records the number of red beads after each of five generations.",
 "How does the frequency of antibiotic exposure affect the proportion of resistant beads after five generations in the bead model?",
 "number of antibiotic treatments per five generations", "percentage of red (resistant) beads after five generations",
 [("starting number of resistant beads", "starting each run with 2 red and 98 white beads")],
 ("the number of antibiotic treatments increases", "the percentage of resistant beads increases", "non-resistant bacteria are killed, so resistant survivors reproduce and pass on the resistance allele, which is natural selection"),
 ("Select the best way to make the model random: A) choosing beads by eye, B) drawing beads without looking, C) taking only red, D) taking the top beads.", "B", "avoids bias in selection so that chance determines which beads are removed"),
 ("0, 1, 2, 3, 4 treatments", "5 runs per treatment", "random element means large variation between runs"),
 ("beads are a choking hazard", "do not put them in the mouth; collect them after the experiment"),
 ["change the starting proportion of resistant beads", "change the number of beads", "change the mutation rate by adding extra red beads at random each generation"],
 extra=[part("Suggest", "Suggest two limitations of using a bead model to represent real bacterial populations.", 2,
   ["Real bacteria mutate / acquire resistance randomly whereas the beads are fixed (1)", "Real bacteria reproduce at different rates and populations are huge; model has few generations (1)"], "B",
   "Model does not include mutation, differing reproduction rates, or realistic population size")])

# ---------------- B-INQUIRY 17-24 ----------------
inq("Plant nutrition and transport", "MEDIUM",
 "Water travels up a plant in xylem and evaporates from the leaves in transpiration. A student uses a potometer, with a cut leafy shoot sealed into a tube attached to a capillary tube with an air bubble, and measures how far the bubble moves in 5 minutes under different wind speeds produced by a fan placed at various distances.",
 "How does the distance of a fan from a leafy shoot affect the rate of water uptake measured with a potometer?",
 "distance of the fan from the shoot (air movement)", "distance moved by the air bubble in 5 minutes (mm)",
 [("the leafy shoot used", "using the same shoot, cut underwater, with the same leaf area for every trial")],
 ("the fan is moved closer to the shoot", "the bubble moves faster (more water uptake)", "moving air removes water vapour from near the leaf, increasing the diffusion gradient so transpiration speeds up"),
 ("Select the best way to make the potometer airtight: A) cutting the shoot in air, B) assembling underwater and sealing joints with petroleum jelly, C) using tape only, D) leaving it open.", "B", "air bubbles in the xylem or leaks would break the water column and give false readings"),
 ("fan distances 20, 40, 60, 80, 100 cm", "3 repeats at each distance, resetting the bubble", "to calculate a mean and reduce effect of random error"),
 ("water near electrical fan; glass capillary tubes can break", "keep the fan's cable away from water; handle glass carefully; wipe spills"),
 ["change the temperature", "change humidity by covering the shoot with a plastic bag", "use leaves with different stomata numbers or smear petroleum jelly on one leaf surface"])

inq("Ecology and the environment", "EASY",
 "A student wants to know how a trampled path affects the number of small plants growing in a school field. She places a 0.5 m × 0.5 m square quadrat on the grass at distances 0, 1, 2, 3 and 4 m from the edge of a footpath and counts the number of daisy plants inside each quadrat.",
 "How does the distance from a footpath affect the number of daisy plants in a quadrat?",
 "distance from the footpath", "number of daisy plants in the quadrat",
 [("size of the quadrat", "using the same 0.5 m × 0.5 m quadrat each time")],
 ("the distance from the path increases", "the number of daisies per quadrat increases", "trampling damages stems and compacts soil, so fewer plants can survive near the path"),
 ("Select the best method to avoid bias when placing quadrats along each distance: A) throw the quadrat backwards over your shoulder or use random coordinates, B) place it on the thickest patch, C) place it where daisies are easy to count, D) always use the same spot.", "A", "random placement removes bias in the selection of sampling sites"),
 ("distances 0, 1, 2, 3, 4 m", "at least 5 random quadrats at each distance", "to calculate a mean and represent the area"),
 ("ticks, sharp objects, or allergy to pollen in the field; going onto wet ground", "wear closed shoes, check hands for ticks afterwards, work in pairs, stay in the area agreed by the teacher"),
 ["compare the same path at different seasons", "measure soil compaction or soil moisture at each distance", "record a different plant species or the height of the plants"])

inq("Respiration and gas exchange", "HARD",
 "Respirometers measure oxygen uptake by small organisms. A student places 10 germinating bean seeds in a sealed tube with a small container of soda lime (which absorbs carbon dioxide) and a capillary tube containing a coloured liquid drop. As the beans use oxygen, the drop moves toward the tube. The student measures how far the drop moves in 10 minutes at different temperatures.",
 "How does temperature affect the rate of oxygen uptake of germinating beans?",
 "temperature of the water bath surrounding the respirometer", "distance moved by the liquid drop in 10 minutes (mm)",
 [("mass of seeds and stage of germination", "using 10 g of beans soaked for the same time")],
 ("temperature increases from 10°C to 35°C", "the drop moves further (greater oxygen uptake)", "respiratory enzymes work faster at higher temperature as particles have more kinetic energy, increasing the rate of respiration"),
 ("Select the best control: A) a tube containing glass beads of the same volume as the seeds, B) a tube with no soda lime, C) an empty tube, D) tube without liquid drop.", "A", "it accounts for changes in the apparatus due to temperature and pressure and not respiration"),
 ("10, 15, 20, 25, 30, 35°C, allowing 5 minutes to equilibrate each time", "3 repeats", "to compute a mean and see anomalies"),
 ("soda lime is caustic; glass tubes may break", "wear goggles and gloves, wash with water if spilled, handle glass carefully"),
 ["change the type of organism, such as woodlice or maggots", "use germinating seeds at different days of germination", "change the substrate such as glucose"],
 extra=[part("Explain", "Explain why soda lime is needed in the respirometer.", 2,
   ["Respiration also releases carbon dioxide (1)", "CO₂ would replace the oxygen taken in so volume would not change; absorbing it means volume change shows oxygen used only (1)"], "B",
   "It absorbs CO₂ so that gas volume change equals O₂ uptake")])

inq("Health and disease", "MEDIUM",
 "Vitamin C is found in many fruit juices. DCPIP is a blue dye that becomes colourless when vitamin C is added. A student adds fruit juice drop by drop from a burette to 1 cm³ of DCPIP solution until the blue just disappears and records the volume of juice needed. Juices tested include orange, apple, lemon and blackcurrant.",
 "How does the type of fruit juice affect the volume of juice needed to decolourise DCPIP?",
 "type of fruit juice", "volume of juice needed to decolourise DCPIP (cm³)",
 [("volume and concentration of DCPIP", "pipetting 1 cm³ of 0.1% DCPIP each time")],
 ("a juice with higher vitamin C content is used", "a smaller volume is needed to decolourise DCPIP", "vitamin C reduces DCPIP so more vitamin C decolourises it quickly"),
 ("Select the best apparatus for adding juice drop by drop: A) beaker, B) burette or graduated pipette, C) spoon, D) test tube.", "B", "allows precise delivery and volume reading to 0.1 cm³"),
 ("at least four juices plus a vitamin C standard solution", "3 repeats", "to calculate a mean and spot anomalies"),
 ("juice may be acidic and DCPIP stains; allergies to fruits", "wear goggles and aprons; check for allergies; do not taste any juice used in the lab"),
 ["test the effect of storing juice at different temperatures", "compare fresh and cooked fruit", "compare different brands or concentrates"])

inq("Enzymes and nutrition", "EASY",
 "Many washing powders contain protease enzymes to remove food stains. A student places pieces of photographic film coated with gelatin (a protein) in different concentrations of a protease solution and records the time taken for the black coating to clear from the film.",
 "How does the concentration of protease solution affect the time taken to digest the gelatin?",
 "concentration of protease solution", "time taken for the film to turn clear",
 [("temperature of the solutions", "keeping the beakers in the same water bath at 30°C")],
 ("the concentration of protease increases", "the time taken for the film to clear decreases", "more enzyme molecules means more active sites available for substrate so more collisions and faster digestion"),
 ("Select the best equipment for timing: A) a stopwatch, B) a wall clock, C) a calendar, D) a sundial.", "A", "records seconds with suitable accuracy"),
 ("0, 1, 2, 3, 4% concentration", "3 repeats", "to find an average and reduce error"),
 ("protease can cause skin or eye irritation and respiratory allergies", "wear gloves and eye protection; do not inhale powders; wash splashes immediately"),
 ["change the temperature of the solution", "change the pH using buffer", "use different washing powders"])

inq("Circulatory system", "HARD",
 "Blood pressure changes when a person changes posture. A class uses a digital blood pressure monitor on 10 volunteers aged 16-17. After lying down for 5 minutes, systolic pressure is measured; the volunteer then stands up and is measured again after 10 seconds, 1 minute and 3 minutes. The class records the change in systolic pressure from lying down.",
 "How does the time after standing up affect the change in systolic blood pressure compared with lying down?",
 "time after standing up (seconds)", "change in systolic blood pressure (mmHg)",
 [("rest period before the first reading", "all volunteers lie for exactly 5 minutes")],
 ("the time after standing up increases", "the pressure change decreases (returns towards the lying value)", "baroreceptors in arteries detect the drop in pressure and the nervous system increases heart rate and constricts blood vessels, which restores blood pressure"),
 ("Select the most reliable measuring approach: A) the same digital monitor and arm for all measurements, B) different monitors, C) a pulse count, D) guess.", "A", "keeps instrument error consistent so changes are due to time, not equipment"),
 ("10 s, 30 s, 1 min, 2 min, 3 min", "3 trials per volunteer after full recovery", "blood pressure varies, so a mean is used"),
 ("volunteers could faint when standing; privacy of health data", "have a chair ready, supervise closely, allow withdrawal and keep data anonymous with consent"),
 ["compare different age groups", "compare after exercise or caffeine", "compare men and women"],
 extra=[part("Describe", "Describe how the data should be recorded to allow for differences in resting blood pressure between volunteers.", 2,
   ["Record the baseline (lying) pressure for each volunteer (1)", "Calculate the change in pressure for each volunteer, rather than raw values (1)"], "B",
   "Calculate change from each person's baseline")])

inq("Reproduction", "EASY",
 "Pollen grains of many plants will grow a tube when placed in sugar solution, a process that mimics growth down the style. A student places pollen on microscope slides with sugar solutions of different concentrations and after 20 minutes counts how many out of 50 pollen grains have grown a tube.",
 "How does the concentration of sugar solution affect the percentage of pollen grains that grow pollen tubes?",
 "concentration of sucrose solution", "percentage of pollen grains that grow tubes",
 [("time before counting", "timing 20 minutes with a stopwatch")],
 ("sugar concentration increases from 0% to 10%", "the percentage of grains that germinate increases at first", "sugar provides energy and balances water potential so the pollen can grow without bursting"),
 ("Select the best method for counting: A) view at ×400 with a microscope, B) a naked-eye look, C) feel, D) weigh.", "A", "pollen grains are microscopic and tubes are only visible under magnification"),
 ("0, 5, 10, 15, 20% sucrose", "3 slides per concentration", "pollen viability varies"),
 ("pollen can cause allergies and asthma; handling glass slides", "avoid inhaling pollen, check for hay fever, handle slides carefully"),
 ["change the temperature", "use pollen from different plant species", "add boron or calcium to the solution"])

inq("Coordination and homeostasis", "MEDIUM",
 "Plants respond to light by growing towards it (phototropism). A student grows 30 cress seedlings in identical trays and shines light from one side using a lamp. After 3 days the student measures the angle of bending of each seedling, using trays of different colours of filter placed over the lamp.",
 "How does the colour of light affect the angle at which cress seedlings bend towards it?",
 "colour (wavelength) of light", "angle of bending of the seedling (°)",
 [("light intensity", "using the same lamp at the same distance and checking with a light meter")],
 ("blue light is used compared with red light", "seedlings bend by a larger angle in blue light", "auxin is redistributed to the shaded side in response to blue light detected by photoreceptors, causing greater cell elongation on the shaded side"),
 ("Select the best equipment to measure the angle: A) a protractor on a photograph, B) a ruler, C) a thermometer, D) a balance.", "A", "directly measures angle with 1° resolution"),
 ("red, green, blue and white light with a no-light control", "10 seedlings per colour", "individual seedlings vary"),
 ("hot lamp; electrical safety with water", "keep the lamp away from water; do not touch the bulb; use LEDs"),
 ["change light intensity", "change the age of seedlings", "use other plants such as mustard"])

# ---------------- B-INQUIRY 25-32 ----------------
inq("Transport in cells", "MEDIUM",
 "Beetroot cells contain a red pigment, betalain, inside their vacuoles. High temperatures damage the cell membrane and the pigment leaks out into the water. A student cuts identical 1 cm cubes of beetroot, washes them, and places one in each of several test tubes of water held at different temperatures for 10 minutes, then measures how much pigment has leaked using a colorimeter.",
 "How does temperature affect the amount of pigment leaking from beetroot cubes?",
 "temperature of the water", "absorbance of the water measured by the colorimeter",
 [("size of the beetroot cubes", "cutting each to 1 cm using a ruler and a cutting tile with the same blade")],
 ("the temperature of the water is raised above 50°C", "the absorbance of the water increases", "heat denatures the proteins in the cell membrane, making it more permeable, so betalain leaks out"),
 ("Select the best way to compare pigment: A) judging the colour by eye, B) a colorimeter with a blue-green filter, C) tasting the water, D) weighing the water.", "B", "gives a numerical value for colour intensity and removes subjective judgment"),
 ("20, 30, 40, 50, 60, 70°C", "3 cubes per temperature", "beetroot samples vary in pigment, so means improve reliability"),
 ("hot water, sharp knives, beetroot stains", "use gloves, a tile, handle hot water carefully with tongs"),
 ["change the time cubes spend in water", "test the effect of alcohol or detergent", "use another plant tissue"])

inq("Cells and microscopy", "EASY",
 "A student wants to compare the sizes of cheek cells and onion cells using a light microscope. She uses a stage micrometer to calibrate the eyepiece graticule at ×400 and then measures the length of 20 cells of each type, recording them in eyepiece units.",
 "Do human cheek cells have a smaller length than onion epidermal cells?",
 "type of cell (cheek or onion)", "mean cell length (µm)",
 [("magnification used", "using the same ×400 objective for all measurements")],
 ("human cheek cells are compared with onion epidermal cells", "cheek cells are shorter", "animal cells have no cell wall or large vacuole and so are generally smaller and rounder than plant cells"),
 ("Select the best stain for cheek cells: A) iodine or methylene blue, B) food colouring, C) vinegar, D) ink.", "A", "stains the nucleus and cytoplasm so they can be seen"),
 ("two cell types, 20 cells each", "20 cells in different fields of view", "to calculate a mean and reduce variation"),
 ("ethics and infection risk with cheek swabs; stains", "use own cells only, a clean sterile cotton bud, disinfect and discard swabs; wear gloves with stains"),
 ["compare cells at different positions in the same onion", "compare nucleus size", "compare cells from another plant"])

inq("Ecology and the environment", "HARD",
 "Fertiliser runoff from farms can cause algal blooms in ponds. A student grows green algae in 250 cm³ flasks of pond water, adds different concentrations of nitrate fertiliser, and places them under identical lights. Each day for 10 days a sample is taken and the number of algal cells is counted in a haemocytometer under a microscope.",
 "How does the concentration of nitrate fertiliser affect the number of algal cells per cm³ after 10 days?",
 "concentration of nitrate fertiliser", "number of algal cells per cm³",
 [("light intensity and duration", "using the same lamp at the same distance on a timer for 12 hours per day")],
 ("the nitrate concentration increases", "the number of algal cells increases", "nitrates provide nitrogen for protein synthesis, so algae can grow and reproduce faster until another factor such as light limits growth"),
 ("Select the best way to ensure that the algal count is representative: A) count one square, B) mix the flask before sampling and count several squares, C) sample the surface, D) count the dead cells only.", "B", "mixing spreads cells evenly, so the sample represents the whole flask"),
 ("0, 5, 10, 20, 40 mg/dm³", "3 flasks per concentration", "algal growth varies"),
 ("pond water may contain harmful microbes; fertiliser irritant; environmental harm if poured away", "wear gloves, wash hands, dispose of used cultures with disinfectant instead of into drains"),
 ["change the phosphate concentration", "change the temperature", "change the light intensity"],
 extra=[part("Outline", "Outline why a flask with no added fertiliser should be included.", 2,
   ["It acts as a control / baseline (1)", "To show the algae's growth caused by fertiliser and not by other factors (1)"], "B", "A control gives a baseline to compare")])

inq("Genetics and inheritance", "MEDIUM",
 "Mutations can be caused by ultraviolet (UV) light. Baker's yeast cells are spread on agar and exposed to UV lamps for different lengths of time, with a card covering half of each plate. After incubation, the student counts the colonies that grow on each plate, as UV damages DNA in cells.",
 "How does the exposure time to UV radiation affect the number of yeast colonies that grow?",
 "time of UV exposure", "number of yeast colonies on the plate",
 [("number of yeast cells spread on each plate", "spreading 0.1 cm³ of the same culture dilution on each plate")],
 ("the UV exposure time increases", "the number of colonies decreases", "UV damages DNA by causing mutations (thymine dimers) and cell death, so fewer cells can divide to form colonies"),
 ("Select the best safety equipment when using UV lamps: A) UV-blocking goggles and lid on the lamp, B) sunglasses, C) none, D) gloves only.", "A", "UV can damage eyes and skin, so eyes and skin must be shielded"),
 ("0, 15, 30, 60, 120 seconds", "3 plates", "to find a mean and spot anomalies"),
 ("UV radiation harms skin and eyes; microbial cultures", "wear UV goggles, never look at the lamp, keep the plate lids closed and wash hands"),
 ["change the distance from the UV lamp", "use another microbe", "use a UV-blocking sunscreen to test its protection"])

inq("Health and disease", "HARD",
 "Antibiotic resistance is a major public health concern. A student spreads a harmless bacterium on nutrient agar, places discs soaked in antibiotic solution on the plate, and measures the clear zone after incubation. She repeats using bacteria that have been previously exposed to sub-lethal doses of the antibiotic across three weeks.",
 "How does prior exposure to a low dose of antibiotic affect the size of the zone of inhibition?",
 "number of weeks of exposure of the bacteria to a sub-lethal dose", "diameter of the zone of inhibition (mm)",
 [("concentration and volume of antibiotic on each disc", "preparing discs with the same pipette from one stock solution")],
 ("the number of weeks of prior exposure increases", "the zone of inhibition becomes smaller", "bacteria with resistance mutations survive and reproduce so resistance spreads in the population by natural selection"),
 ("Select the best way to avoid contamination: A) work near a Bunsen flame and use sterile technique, B) work in an open room, C) lick the loop, D) reuse plates.", "A", "air movement and contact introduce contaminants, so aseptic technique protects the plate"),
 ("0, 1, 2, 3 weeks exposure", "3 plates per week", "differences in growth across plates"),
 ("bacteria could cause infection; resistant strains might spread", "use non-pathogenic strains, tape lids, autoclave, keep cultures at 25°C, wash hands; never culture samples from people"),
 ["use another antibiotic", "change the incubation temperature", "test several species"],
 extra=[part("Suggest", "Suggest why plates should not be incubated at 37°C in a school laboratory.", 2,
   ["37°C is the human body temperature and favours human pathogens (1)", "this risks growing harmful bacteria, so 25°C is used (1)"], "B", "37°C favours pathogens; school plates incubated at 25°C")])

inq("Plant nutrition and transport", "EASY",
 "A student wants to know whether plants need light to make starch. She places pot plants in darkness for 48 hours, then covers part of a leaf of each plant with black paper and places them in light for different numbers of hours. She then tests the leaves for starch with iodine solution and describes the colour.",
 "How does the time that a leaf is in light affect whether starch is produced?",
 "time in light (hours)", "colour of the leaf after iodine test (blue-black = starch)",
 [("species of plant", "using leaves from the same species of plant")],
 ("the time in light increases", "the leaf shows a darker blue-black colour with iodine", "photosynthesis makes glucose, which is stored as starch in the leaf"),
 ("Select the best method to remove chlorophyll so that colour change is visible: A) boil in water, then warm in ethanol, B) boil in vinegar, C) freeze, D) rub with oil.", "A", "water kills the leaf and ethanol dissolves the green chlorophyll, which makes the iodine colour visible"),
 ("0, 2, 4, 6, 8 hours", "3 leaves per time", "leaves vary"),
 ("ethanol is flammable; hot water", "use a water bath instead of an open flame and keep ethanol away from flames; wear goggles"),
 ["use different colours of light", "compare variegated leaves", "compare different species"])

inq("Reproduction", "HARD",
 "Some plants reproduce asexually using runners or cuttings. A student takes 10 cm cuttings from a geranium and dips them in rooting hormone powder of different concentrations before planting in identical compost. After 4 weeks, she measures the total root length on each cutting.",
 "How does the concentration of rooting hormone affect the total root length of geranium cuttings after 4 weeks?",
 "concentration of rooting hormone powder", "total length of roots on each cutting after 4 weeks (cm)",
 [("length and age of the cuttings", "using stems of 10 cm cut from the same parent plant, just below a node")],
 ("the concentration of rooting hormone is increased", "the total root length increases up to a point", "auxin promotes cell division and root formation, though very high concentrations inhibit growth"),
 ("Select the best control: A) a cutting with no hormone but planted in the same compost, B) a cutting with extra water, C) an older plant, D) no cutting.", "A", "shows baseline root growth with no hormone"),
 ("0, 0.1, 0.2, 0.4, 0.8%", "8 cuttings per concentration", "cuttings vary in natural rooting ability"),
 ("rooting hormone dust may irritate skin and eyes; knives", "wear gloves and goggles, wash hands, cut away from the body on a tile"),
 ["change the temperature", "use different species", "change the humidity by covering with a plastic bag"],
 extra=[part("Describe", "Describe how total root length could be measured without damaging the cuttings.", 2,
   ["Use string laid along the roots or photograph the roots next to a scale (1)", "Measure the string against a ruler or use image software, after washing the roots gently (1)"], "B", "Photograph with scale or use string")])

inq("Coordination and homeostasis", "EASY",
 "Skin senses touch using receptors. A student tests how sensitive different parts of the body are by pressing two pin points of a compass on the skin at various separations. The volunteer, with eyes closed, says whether they feel one or two points, and the smallest separation felt as two points is recorded.",
 "How does the body region affect the minimum distance at which two points can be felt?",
 "body region tested (fingertip, palm, forearm, back)", "smallest distance between the points felt as two (mm)",
 [("pressure applied", "using the same light touch each time")],
 ("a more sensitive body region such as the fingertip is tested", "the minimum distance felt as two points is smaller", "fingertips have more touch receptors per area than the back"),
 ("Select the best way to ensure unbiased results: A) the volunteer keeps eyes closed and random sometimes one point is used, B) the volunteer watches, C) tell the volunteer the answers, D) only use one point.", "A", "random one or two-point trials avoid guessing and bias"),
 ("fingertip, palm, forearm, back of neck, back; separation steps 2 mm", "3 trials on each region", "to make results more reliable"),
 ("sharp points can break skin", "use blunt points and gentle pressure; wash with antiseptic if contact; get consent"),
 ["compare the dominant and non-dominant hand", "compare different ages", "compare cold or warm skin"])

inq("Biotechnology and applications", "HARD",
 "Lactase breaks down lactose in milk into glucose and galactose, and is used to make lactose-free dairy products. A student traps lactase in alginate beads of different diameters, places 20 beads in 20 cm³ of milk at 30°C and tests for glucose after 10 minutes with a glucose test strip scored from 0 (none) to 5 (high).",
 "How does the diameter of immobilised lactase beads affect the glucose concentration produced in 10 minutes?",
 "diameter of the alginate beads", "glucose test strip score after 10 minutes",
 [("number of beads and volume of milk", "using 20 beads and measuring 20 cm³ of milk with a measuring cylinder")],
 ("the diameter of the beads is increased", "less glucose is produced in 10 minutes", "larger beads have a smaller surface-area-to-volume ratio, so substrate diffuses more slowly to the enzyme inside"),
 ("Select the best way to make beads of known diameter: A) drip alginate mixture from a syringe of fixed nozzle into calcium chloride, B) by hand shaping, C) cutting with scissors, D) crushing.", "A", "a syringe nozzle makes beads of consistent, known size"),
 ("beads of 2, 3, 4, 5, 6 mm diameter", "3 repeats", "bead sizes and enzyme content vary"),
 ("calcium chloride solution is an irritant; milk spills", "wear goggles and gloves; do not drink the milk products; clean up spills"),
 ["change the temperature", "change the pH", "change the concentration of lactase in the beads"])

# =============== BCD-INVESTIGATION ===============
def mean(l): return sum(l)/len(l)
def r(x,n=1):
    v=round(x,n)
    return str(int(v)) if n==0 or v==int(v) and n==0 else f"{v:.{n}f}"

def bcd(topic, diff, ctx, goal, design, proc, valid, concl, evalp, impl=None, trend=None, gc=None):
    """design: list of ms lines (6-8). proc/valid/concl/evalp/impl/trend: (text, marks, ms list, answer, cmd)"""
    n = len(design)
    ps = [part("Design", f"Design a method to {goal}. Your method must state the independent variable and how it is changed, the dependent variable and how it is measured, two control variables, the equipment and the main steps.", n, design, "B",
               "Method with IV, DV, two controls, equipment, steps, repeats")]
    for crit, spec in (("C", proc), ("C", trend), ("C", valid), ("C", concl), ("D", evalp), ("D", impl)):
        if spec is None: continue
        text, marks, ms, ans, cmd = spec
        ps.append(part(cmd, text, marks, ms, crit, ans))
    PP("Biology", "BCD-INVESTIGATION", topic, diff, ctx, ps, calc=True, global_context=gc)


# ---- BCD 1: lipase and bile (HARD? MEDIUM) ----
t = {0:[410,395,402], 1:[310,298,305], 2:[215,222,210], 3:[160,158,455], 4:[150,148,155]}
m3 = mean([160,158]); m0 = mean(t[0]); m4 = mean(t[4])
bcd("Enzymes and nutrition", "MEDIUM",
 "A student investigates the effect of bile salts on fat digestion by lipase. Each tube holds 5 cm³ of full-fat milk, 7 cm³ of dilute sodium carbonate and a few drops of phenolphthalein (pink in alkaline conditions), plus bile salts and 1 cm³ of lipase. The time for the pink colour to disappear is recorded in seconds.\\n"
 "Bile salts (%) | Trial 1 | Trial 2 | Trial 3\\n0 | 410 | 395 | 402\\n1 | 310 | 298 | 305\\n2 | 215 | 222 | 210\\n3 | 160 | 158 | 455\\n4 | 150 | 148 | 155",
 "investigate how a different variable, the temperature of the milk, affects the time taken for lipase to digest fat in this experiment",
 ["Independent variable: temperature of the milk-lipase mixture, e.g. 10, 20, 30, 40, 50°C (1)", "Dependent variable: time for pink colour to disappear, measured with a stopwatch (1)", "Control 1, e.g. volume of milk, sodium carbonate and lipase (1)", "Control 2, e.g. concentration of lipase / bile salts / number of indicator drops (1)", "Equipment: water baths or thermometer, stopwatch, syringes (1)", "Steps: bring tubes and lipase to temperature before mixing, mix, start timing, repeat at least 3 times (1)"],
 (f"At 3% bile salts one result is anomalous. Identify the anomalous result and calculate the mean time at 3% without it.", 2, ["Anomaly is 455 s (1)", f"Mean of 160 and 158 = {r(m3,0)} s (1)"], f"455 s; {r(m3,0)} s", "Calculate"),
 ("Explain what the results show about the effect of bile salts on the time taken for fat digestion.", 3, ["As bile salt concentration increases the time taken falls (1)", f"e.g. mean time falls from {r(m0,0)} s at 0% to {r(m4,0)} s at 4% (using data) (1)", "Bile emulsifies fat into small droplets, increasing surface area for lipase, so digestion is faster (1)"], "Time decreases with bile salts as emulsification raises surface area", "Explain"),
 ("Comment on the reliability of the data.", 3, ["Repeats at each concentration allow a mean (1)", "Results at most concentrations are close together (e.g. 410, 395, 402), which shows good reliability (1)", "One anomaly (455 s at 3%) reduces reliability; should be repeated (1)"], "Mostly reliable; one anomaly", "Comment"),
 ("Evaluate the method and suggest two improvements.", 3, ["Strength or limitation identified, e.g. colour end-point judged by eye is subjective (1)", "Improvement 1: use a pH meter/probe or a colorimeter (1)", "Improvement 2: use more concentrations between 0 and 1% or more repeats (1)"], "pH probe and more repeats", "Evaluate"),
 ("Suggest how this knowledge could help a person who has had their gall bladder removed.", 2, ["Bile storage is lost, so less fat emulsified (1)", "Advise low-fat meals in smaller portions / supplements (1)"], "Smaller low-fat meals", "Suggest"))

# ---- BCD 2: osmosis in visking tubing ----
init = [10.2,10.1,10.3]; fin = {0.0:[10.9,11.0,10.8], 0.2:[10.5,10.4,10.6], 0.4:[10.2,10.2,10.1]}
pc = {k: (mean(v)-mean(init))/mean(init)*100 for k,v in fin.items()}
bcd("Transport in cells", "EASY",
 "Three sections of Visking tubing (a partially permeable membrane) are each filled with 10 cm³ of 0.5 mol/dm³ sucrose solution, tied, dried and weighed. They are placed in beakers of water or sucrose solution for 40 minutes, dried and reweighed. Mean starting mass is 10.2 g.\\n"
 "Beaker solution (mol/dm³) | Mean final mass (g)\\n0.0 | 10.9\\n0.2 | 10.5\\n0.4 | 10.2",
 "investigate how the concentration of sucrose in the surrounding beaker affects the mass change of Visking tubing bags",
 ["Independent variable: concentration of sucrose in the beaker (0, 0.1 ... 0.5 mol/dm³) (1)", "Dependent variable: change in mass of the bag measured with a balance (1)", "Control 1: time in the solution (e.g. 40 min) (1)", "Control 2: volume/concentration of solution inside the bag or temperature (1)", "Equipment: Visking tubing, balance, beakers, stopwatch, paper towels (1)", "Steps: fill, tie, dry, weigh, soak, dry and reweigh; repeat 3 times (1)"],
 (f"Calculate the percentage change in mass of the bag in the 0.0 mol/dm³ solution. Give your answer to 1 decimal place.", 3, ["Change = 10.9 - 10.2 = 0.7 g (1)", "(0.7 ÷ 10.2) × 100 (1)", f"= {pc[0.0]:.1f}% (1) (accept 6.9%)"], f"{(0.7/10.2*100):.1f}%", "Calculate"),
 ("Describe the pattern shown in the table.", 2, ["As the beaker concentration increases the final mass decreases (1)", "Bag gained mass in water and is almost unchanged at 0.4 mol/dm³ (1)"], "Mass falls as concentration rises", "Describe"),
 ("Explain why the bag in water gained mass.", 2, ["Water has a higher water potential outside than the sucrose solution inside (1)", "Water moves into the bag by osmosis across the partially permeable membrane (1)"], "Osmosis into the bag", "Explain"),
 ("Evaluate the validity of the conclusion that 0.4 mol/dm³ sucrose is isotonic with the bag contents, and suggest an improvement.", 3, ["Not valid as the bag started with 0.5 mol/dm³, so isotonic would be around 0.5 (1)", "Only three concentrations with no value above 0.4 (1)", "Test more concentrations, particularly 0.4 to 0.6 mol/dm³, with repeats (1)"], "Not valid; test a wider range", "Evaluate"),
 ("Discuss one possible ethical or environmental issue raised by the disposal of the sugar solutions or tubing.", 2, ["Identify an issue such as the plastic-like tubing or sugar entering drains (1)", "Suggest a response such as disposal in bins/reuse (1)"], "Responsible disposal", "Discuss"))

# ---- BCD 3: light colour and photosynthesis (HARD) ----
bub = {"Red":[34,36,35], "Green":[6,8,7], "Blue":[30,28,32], "White":[52,50,54]}
mb = {k: mean(v) for k,v in bub.items()}
bcd("Plant nutrition and transport", "HARD",
 "A student places a piece of Elodea under coloured filters at a fixed distance from a 10 W LED lamp in a water bath at 25°C. She counts the bubbles released in 1 minute in each filter, with three trials.\\n"
 "Filter | Trial 1 | Trial 2 | Trial 3\\nRed | 34 | 36 | 35\\nGreen | 6 | 8 | 7\\nBlue | 30 | 28 | 32\\nWhite | 52 | 50 | 54",
 "test whether the colour of light affects the rate of photosynthesis in Elodea",
 ["Independent variable: colour of light using red, green, blue filters and no filter (1)", "Dependent variable: volume or number of oxygen bubbles per minute (1)", "Control 1: distance and intensity of the lamp (1)", "Control 2: temperature of the water / same piece of Elodea / hydrogencarbonate concentration (1)", "Equipment: lamp, filters, beaker, pondweed, stopwatch, ruler (1)", "Steps: adapt for 2 minutes, count for 1 minute, repeat 3 times per colour (1)"],
 ("Calculate the mean number of bubbles per minute for each filter and the percentage fewer bubbles under green light than under white light, to the nearest whole number.", 3, ["Means: red 35, green 7, blue 30, white 52 (1)", "(52 - 7) ÷ 52 × 100 (1)", f"= {round((52-7)/52*100)}% (1)"], f"{round((52-7)/52*100)}% fewer", "Calculate"),
 ("Draw a conclusion about which colours of light are most effective, supported by the data and biological reasoning.", 3, ["Red and blue light give a higher rate than green (1)", "Data: 35 and 30 bubbles compared with 7 for green (1)", "Chlorophyll absorbs red and blue light strongly, but reflects green, so green drives less photosynthesis (1)"], "Red and blue best; green reflected", "Draw a conclusion"),
 ("Comment on the validity of the experiment. Refer to the way bubbles were measured.", 3, ["Counting bubbles of varying size is not a valid measure of gas volume (1)", "Colour filters also change the light intensity, so light intensity is not controlled (1)", "Improve by measuring volume of gas and using a light meter or equal-intensity LEDs (1)"], "Bubble size varies; intensity changes", "Comment"),
 ("Evaluate why the white-light result is a useful part of the investigation.", 2, ["Acts as a control/baseline with all wavelengths (1)", "Shows how much each filtered colour reduces the rate compared to normal light (1)"], "Control comparison", "Evaluate"),
 ("Discuss how knowledge of light colour could be used by greenhouse growers, considering energy use.", 3, ["Use red and blue LEDs only (1)", "Saves electricity / reduces cost and carbon emissions (1)", "Limitation: might affect plant quality or growth form; needs balance with other wavelengths (1)"], "Red-blue LEDs save energy", "Discuss"))

# ---- BCD 4: recovery heart rate ----
a=[2.0,2.5,1.5,2.0,2.5]; b=[4.0,3.5,4.5,5.0,4.0]
ma,mb_=mean(a),mean(b)
bcd("Circulatory system", "EASY",
 "Five regular sports-team members and five students who rarely exercise each ran on a treadmill for 3 minutes at the same speed. A teacher timed how long (in minutes) it took for each person's pulse to return to its resting rate.\\n"
 "Sports-team students | 2.0 | 2.5 | 1.5 | 2.0 | 2.5\\nRarely exercise | 4.0 | 3.5 | 4.5 | 5.0 | 4.0",
 "investigate how the amount of weekly exercise affects how quickly heart rate returns to resting rate after exercise",
 ["Independent variable: weekly exercise level (e.g. 0, 2, 4, 6 hours per week) (1)", "Dependent variable: recovery time, measured with a stopwatch and a pulse monitor (1)", "Control 1: speed and duration of the exercise (1)", "Control 2: age of volunteers / time since eating (1)", "Equipment: treadmill or step, pulse monitor, stopwatch (1)", "Steps: record resting pulse, exercise, record the time until back at resting; several volunteers per group (1)"],
 (f"Calculate the mean recovery time for each group and the percentage by which the mean for the sports-team students is shorter than for the other students, to the nearest whole number.", 3, [f"Sports mean = {r(ma)} min, other mean = {r(mb_)} min (1)", f"(({r(mb_)} - {r(ma)}) ÷ {r(mb_)}) × 100 (1)", f"= {round((mb_-ma)/mb_*100)}% (1)"], f"{ma} min; {mb_} min; {round((mb_-ma)/mb_*100)}%", "Calculate"),
 ("Explain the difference between the two groups in the data.", 3, ["Sports students recover faster (1)", "Regular exercise strengthens the heart so more blood is pumped per beat (larger stroke volume) (1)", "Oxygen debt/ lactic acid and carbon dioxide are removed faster, so the heart rate returns sooner (1)"], "Stronger heart and efficient oxygen supply", "Explain"),
 ("Evaluate whether the data are enough to conclude that exercise alone caused the difference.", 3, ["Groups were not randomly assigned so other factors may differ (1)", "Only five students per group; a small sample (1)", "Improve with larger samples and controlling age, health, diet (1)"], "Not enough; small groups, uncontrolled factors", "Evaluate"),
 ("Discuss one ethical consideration when asking teenagers to take part in a fitness test.", 2, ["Risk to health or embarrassment (1)", "Consent, allowing withdrawal, medical screening or privacy (1)"], "Consent and screening", "Discuss"))

# ---- BCD 5: brine shrimp hatching ----
sal=[0,10,20,30,40]; hat=[2,11,21,23,15]; pct=[h/50*100 for h in hat]
bcd("Reproduction", "MEDIUM",
 "Brine shrimp eggs are sold for feeding fish in aquariums. A student places 50 eggs in each of five dishes of water with different salinities (grams of salt per dm³ of water) at 25°C and counts the number that have hatched after 48 hours.\\n"
 "Salinity (g/dm³) | 0 | 10 | 20 | 30 | 40\\nEggs hatched (out of 50) | 2 | 11 | 21 | 23 | 15",
 "find the salinity that gives the best hatching rate of brine shrimp eggs between 20 and 40 g/dm³",
 ["Independent variable: salinity from 20 to 40 g/dm³ in smaller steps (e.g. 24, 28, 32, 36) (1)", "Dependent variable: percentage of eggs hatched after 48 hours (1)", "Control 1: temperature (same incubator or water bath) (1)", "Control 2: number of eggs / volume of water / light (1)", "Equipment: dishes, balance for salt, measuring cylinder, thermometer, hand lens (1)", "Steps: make solutions, add 50 eggs each, count hatched shrimp at 48 h, repeat 3 times (1)"],
 ("Calculate the percentage of eggs that hatched at each salinity. Give answers as whole numbers.", 2, [f"Percentages: {', '.join(str(round(p)) + '%' for p in pct)} (any three correct for 1 mark) (1)", "All five correct (1)"], ", ".join(f"{round(p)}%" for p in pct), "Calculate"),
 ("Describe the trend shown in the data.", 2, ["Hatching increases with salinity from 0 to 30 g/dm³ (1)", "Then falls at 40 g/dm³ (1)"], "Rises to 30 then falls", "Describe"),
 ("Suggest why fewer eggs hatched at 40 g/dm³ than at 30 g/dm³.", 2, ["At high salinity the water potential outside is very low, so water leaves the eggs/animals by osmosis (1)", "Enzyme or cell function is disrupted, so development fails (1)"], "Osmotic stress", "Suggest"),
 ("Comment on the reliability of this experiment.", 3, ["Only one dish per salinity, no repeats (1)", "No mean can be calculated and anomalies cannot be identified (1)", "Add repeats / larger sample to improve (1)"], "No repeats", "Comment"),
 ("Evaluate one way in which the findings could be useful for a hatchery.", 3, ["Hatchery can set salinity close to 30 g/dm³ to maximise hatching (1)", "Increases supply of live food / reduces cost (1)", "Limitation: needs finer testing around 30 and other conditions like temperature affect results (1)"], "Use about 30 g/dm³", "Evaluate"))

# ---- BCD 6: decomposition ----
tmp=[5,15,25,35,45]; fm=[9.6,8.1,5.9,4.2,7.5]; loss=[(10-x)/10*100 for x in fm]
bcd("Ecology and the environment", "MEDIUM",
 "A class buried 10.0 g of dried leaves in mesh bags in compost kept at different temperatures for 6 weeks. The bags were then dug up, cleaned, dried and reweighed.\\n"
 "Temperature (°C) | 5 | 15 | 25 | 35 | 45\\nFinal dry mass (g) | 9.6 | 8.1 | 5.9 | 4.2 | 7.5",
 "investigate the effect of soil temperature on the rate of leaf decomposition",
 ["Independent variable: temperature of the compost (incubators at 5, 15, 25, 35, 45°C) (1)", "Dependent variable: dry mass of leaves remaining or % loss (1)", "Control 1: type and starting mass of leaves (1)", "Control 2: moisture of compost / time buried (1)", "Equipment: mesh bags, balance, oven, incubators/thermometer (1)", "Steps: weigh, bury, incubate for 6 weeks, wash, dry to constant mass, reweigh; repeat bags (1)"],
 ("Calculate the percentage loss in mass at 35°C. Give your answer to 3 significant figures.", 2, ["(10.0 - 4.2) ÷ 10.0 × 100 (1)", "= 58.0% (1)"], "58.0%", "Calculate"),
 ("Describe the pattern in the results.", 2, ["Mass loss increases as temperature rises from 5 to 35°C (1)", "Falls at 45°C (1)"], "Increases to 35 then decreases", "Describe"),
 ("Explain the result at 45°C.", 3, ["Decomposers are bacteria and fungi (1)", "Their enzymes are denatured at high temperature (1)", "Fewer decomposers are active, so less decay (1)"], "Denatured enzymes", "Explain"),
 ("Evaluate the validity of using a drying oven to find the dry mass.", 3, ["Removes water so that only the leaf mass is measured (1)", "Must be dried to constant mass otherwise water remains (1)", "Mass may also be lost from fine fragments passing through the mesh (1)"], "Drying to constant mass valid", "Evaluate"),
 ("Discuss how global warming could affect decomposition in a forest.", 3, ["Warmer soils speed up decomposition (1)", "More carbon dioxide released into the atmosphere which accelerates warming (1)", "Nutrients recycled faster, but organic matter in soil falls (1)"], "Faster decomposition; more CO₂", "Discuss"))

# ---- BCD 7: yeast respiration ----
gl=[0,2,4,6,8]; vol=[0,12,22,31,32]
bcd("Respiration and gas exchange", "MEDIUM",
 "Yeast respires anaerobically when sugar is available and no oxygen is present. A student mixes 1 g of dried yeast with 20 cm³ of glucose solution at 35°C, seals the flask, and measures the volume of gas collected in a gas syringe over 10 minutes.\\n"
 "Glucose concentration (%) | 0 | 2 | 4 | 6 | 8\\nVolume of gas collected in 10 min (cm³) | 0 | 12 | 22 | 31 | 32",
 "investigate how the temperature of the mixture affects the volume of carbon dioxide produced by yeast",
 ["Independent variable: temperature, e.g. 15, 25, 35, 45, 55°C using water baths (1)", "Dependent variable: volume of gas in 10 minutes in a gas syringe (1)", "Control 1: mass of yeast and volume of glucose solution (1)", "Control 2: concentration of glucose / time (1)", "Equipment: gas syringe, flask and bung, water bath, thermometer, stopwatch (1)", "Steps: warm to temperature, mix, seal and time 10 min; repeat three times (1)"],
 (f"Calculate the mean rate of gas production at 6% glucose in cm³ per minute.", 2, ["31 ÷ 10 (1)", "= 3.1 cm³/min (1)"], "3.1 cm³/min", "Calculate"),
 ("Describe how the rate of gas production changes as glucose concentration increases.", 2, ["Increases rapidly from 0 to 6% (1)", "Levels off between 6 and 8% (1)"], "Increases then plateaus", "Describe"),
 ("Explain why the volume of gas hardly increases between 6% and 8% glucose.", 3, ["Another factor is limiting (e.g. enzyme or yeast cell number) (1)", "All enzyme active sites are saturated with glucose (1)", "More substrate cannot increase the rate (1)"], "Enzyme saturation / limiting factor", "Explain"),
 ("Comment on the validity of the conclusion that glucose concentration alone caused the changes.", 3, ["Temperature and yeast mass controlled (1)", "No repeats, so reliability of the volumes is not known (1)", "Gas could dissolve in water or leak; start-up delay (1)"], "Mostly valid; limitations", "Comment"),
 ("Evaluate the use of yeast fermentation for producing biofuel from plant waste.", 3, ["Renewable; uses waste (1)", "Releases CO₂ but plants absorbed it (carbon neutral) (1)", "Limitation: land use / low yield / cost (1)"], "Renewable but land and yield limits", "Evaluate"))

# ---- BCD 8: potometer humidity ----
st=[30,28,32]; fa=[50,54,52]; hu=[9,7,8]
bcd("Plant nutrition and transport", "EASY",
 "A student uses a potometer with a leafy shoot of privet. She measures how far the air bubble moves in 5 minutes in three conditions: still air, a fan blowing on the shoot, and the shoot enclosed in a clear plastic bag with a damp paper towel. She repeats each condition three times.\\n"
 "Condition | Trial 1 (mm) | Trial 2 (mm) | Trial 3 (mm)\\nStill air | 30 | 28 | 32\\nFan | 50 | 54 | 52\\nBagged and humid | 9 | 7 | 8",
 "investigate how the temperature of the air around a shoot affects the rate of water uptake in a potometer",
 ["Independent variable: air temperature (e.g. 15, 20, 25, 30°C) by using a room or heater/water bath (1)", "Dependent variable: distance moved by the bubble in 5 minutes (1)", "Control 1: same shoot / leaf area (1)", "Control 2: wind speed and humidity / light intensity (1)", "Equipment: potometer, thermometer, stopwatch, ruler (1)", "Steps: assemble underwater, reset bubble, time 5 minutes, repeat 3 times (1)"],
 (f"Calculate the mean rate of water uptake in the fan condition in mm per minute, and how many times greater it is than in the humid condition.", 3, [f"Mean distance fan = {r(mean(fa),0)} mm; rate = 52 ÷ 5 = {r(mean(fa)/5)} mm/min (1)", f"Humid rate = 8 ÷ 5 = {r(mean(hu)/5)} mm/min (1)", f"10.4 ÷ 1.6 = {r(mean(fa)/mean(hu),1)} times (1)"], f"{mean(fa)/5} mm/min; {mean(fa)/mean(hu)} times", "Calculate"),
 ("Describe the pattern in the three conditions.", 2, ["Fan gives the greatest uptake and bagged humid the least (1)", "Still air is intermediate (1)"], "Fan > still > humid", "Describe"),
 ("Explain why the shoot in the plastic bag took up very little water.", 3, ["Water vapour builds up in the bag, so the air around the leaf is humid (1)", "Water potential gradient between leaf and air is smaller (1)", "So less diffusion of vapour out of stomata and less transpiration pull (1)"], "Humid air reduces diffusion gradient", "Explain"),
 ("Evaluate the reliability of the results in the table.", 3, ["Three repeats per condition and close values (1)", "Differences between conditions are much larger than the spread within them (1)", "Possible improvement: more repeats or control the light and temperature (1)"], "Reliable", "Evaluate"),
 ("Suggest how farmers could use this knowledge to reduce water loss from crops.", 2, ["Use windbreaks / hedges / mulch to reduce air movement (1)", "Plant in humid conditions, tunnels or irrigate at night (1)"], "Windbreaks and covers", "Suggest"))

# ---- BCD 9: stomata density ----
sun=[18,20,19,21,17]; sha=[11,10,12,9,13]; area=0.25
bcd("Cells and microscopy", "MEDIUM",
 "A student takes leaf impressions using clear nail varnish from the lower surface of ten leaves of the same tree: five from the sunny side and five from the shaded side. Using a microscope, she counts the stomata in one field of view of area 0.25 mm² on each impression.\\n"
 "Sun leaves | 18 | 19 | 20 | 21 | 17\\nShade leaves | 11 | 10 | 12 | 9 | 13",
 "investigate whether the number of stomata per mm² differs between the upper and lower surface of leaves",
 ["Independent variable: surface of the leaf (upper or lower) (1)", "Dependent variable: stomata per mm² counted under the microscope (1)", "Control 1: same leaf species and age (1)", "Control 2: same field of view area / same magnification (1)", "Equipment: nail varnish, clear tape, microscope slides, microscope (1)", "Steps: paint varnish, peel off with tape, count in several fields, repeat on several leaves (1)"],
 (f"Calculate the mean number of stomata per field of view for sun leaves and then the stomatal density per mm² for sun leaves.", 3, [f"Mean sun = (18+20+19+21+17) ÷ 5 = {r(mean(sun))} (1)", f"Density = mean ÷ 0.25 (1)", f"= {r(mean(sun)/area,0)} stomata per mm² (1)"], f"{mean(sun)}; {mean(sun)/area:.0f}/mm²", "Calculate"),
 ("Describe the difference between sun and shade leaves.", 2, ["Sun leaves have more stomata than shade leaves (1)", "Sun mean 19 compared with shade mean 11 (1)"], "Sun leaves have more stomata", "Describe"),
 ("Explain why a plant growing in strong sunlight might have more stomata.", 3, ["More light gives a higher photosynthesis rate (1)", "More carbon dioxide needed so more diffusion through stomata (1)", "Also more transpiration to cool the leaf (1)"], "More CO₂ for photosynthesis", "Explain"),
 ("Comment on the reliability and validity of the data.", 3, ["Five leaves per group with fairly consistent values (1)", "Only one field of view per leaf; stomata not evenly spread (1)", "Sun and shade leaves may differ in age/size or tree branch, which reduces validity (1)"], "Moderate reliability", "Comment"),
 ("Discuss one environmental consideration when collecting leaves for a field study.", 2, ["Avoid damaging the tree or protected species (1)", "Take only a few leaves and get permission (1)"], "Minimal harm and permission", "Discuss"))

# ---- BCD 10: caffeine reaction ----
bf=[18,20,22,19,21]; af=[15,16,19,15,17]
bcd("Coordination and homeostasis", "HARD",
 "Five students completed a ruler-drop reaction test before and 30 minutes after drinking a cup of a caffeinated drink. The distance (cm) that a 30 cm ruler fell before being caught is shown. A shorter distance means a faster reaction.\\n"
 "Student | A | B | C | D | E\\nBefore caffeine (cm) | 18 | 20 | 22 | 19 | 21\\nAfter caffeine (cm) | 15 | 16 | 19 | 15 | 17",
 "test whether caffeine speeds up reaction time more reliably, including a way to remove bias from the participants' expectations",
 ["Independent variable: drink with caffeine or the same drink without caffeine (placebo) (1)", "Dependent variable: ruler-drop distance or electronic reaction time (1)", "Control 1: same volume, temperature and taste of drink / same time delay (1)", "Control 2: same hand and same person dropping the ruler / same time of day (1)", "Participants and bias: random assignment and blind (participants not told) (1)", "Steps and equipment: rulers and timer; baseline test, drink, wait 30 minutes, retest; many participants and repeat trials (1)"],
 (f"Calculate the mean distance after caffeine and the percentage decrease in the mean distance after caffeine, to the nearest whole number.", 3, [f"Mean before = {r(mean(bf))} cm; mean after = {r(mean(af))} cm (1)", f"(({r(mean(bf))} - {r(mean(af))}) ÷ {r(mean(bf))}) × 100 (1)", f"= {round((mean(bf)-mean(af))/mean(bf)*100)}% (1)"], f"{mean(af)} cm; {round((mean(bf)-mean(af))/mean(bf)*100)}%", "Calculate"),
 ("Describe the effect of caffeine on the five students.", 2, ["All five students fell a shorter distance after caffeine (1)", "Faster reaction; decreases from 3 to 4 cm (1)"], "All faster", "Describe"),
 ("Comment on the validity of concluding that caffeine caused the change.", 3, ["No control group without caffeine (1)", "Practice effect: students improve by repeating the test (1)", "Placebo effect / expectation and small sample of five (1)"], "Not valid; no control and practice effect", "Comment"),
 ("Evaluate the ruler-drop method and suggest one improvement.", 3, ["Simple and cheap (1)", "Human error: releasing the ruler, the catcher's expectation of the drop (1)", "Use a computer reaction timer or random release times (1)"], "Use electronic timer", "Evaluate"),
 ("Discuss whether it would be ethical for a school to test caffeine on students.", 3, ["Caffeine can raise heart rate, anxiety and affect sleep in teenagers (1)", "Consent from students and guardians required; right to withdraw (1)", "Benefits are small, so safer alternatives such as testing exercise or sleep (1)"], "Risks and consent", "Discuss"))

# ---- BCD 11: daphnia heart rate ----
tt=[10,15,20,25,30]; d1=[[21,22,23],[30,31,32],[39,40,41],[51,52,53],[65,66,67]]
hr=[mean(x)*6 for x in d1]
bcd("Circulatory system", "HARD",
 "Daphnia (water fleas) are transparent, so their heart can be seen under a microscope. A student places a Daphnia in a small dish of pond water at different temperatures, waits 2 minutes, and counts heart beats in 10 seconds. Each temperature is tested three times.\\n"
 "Temperature (°C) | 10 | 15 | 20 | 25 | 30\\nBeats in 10 s (mean of 3) | 22 | 31 | 40 | 52 | 66",
 "investigate how the concentration of caffeine in the water affects the heart rate of Daphnia in a humane way",
 ["Independent variable: caffeine concentration (e.g. 0, 0.1, 0.2, 0.4 g/dm³) (1)", "Dependent variable: heart rate in beats per minute from beats counted in 10 s × 6 (1)", "Control 1: temperature of the water (1)", "Control 2: size/age of the Daphnia and time in solution (1)", "Equipment: microscope, cavity slide, pipettes, stopwatch, thermometer (1)", "Steps: place Daphnia in the solution for set time, count beats, repeat with different animals; return to pond water (1)", "Ethics/safety: minimal time on slide, put back in pond water afterwards (1)"],
 (f"Calculate the heart rate in beats per minute at 20°C and the percentage increase in heart rate between 10°C and 30°C, to the nearest whole number.", 3, ["Heart rate at 20°C = 40 × 6 = 240 beats per minute (1)", "Heart rate at 10°C = 132; at 30°C = 396 (1)", f"(396 - 132) ÷ 132 × 100 = {round((66-22)/22*100)}% (1)"], f"240 bpm; {round((66-22)/22*100)}%", "Calculate"),
 ("Explain why the heart rate of Daphnia increases with temperature.", 3, ["Daphnia are ectotherms, so body temperature rises with the water (1)", "Enzymes in respiration work faster (1)", "More energy needed so the heart pumps faster to deliver oxygen (1)"], "Faster metabolism", "Explain"),
 ("Comment on the reliability of the data.", 2, ["Means of three repeats were used, but the individual results are not shown to judge spread (1)", "Count over only 10 s, which makes small errors large when multiplied by 6 (1)"], "Moderate reliability", "Comment"),
 ("Evaluate the ethical aspects of this investigation and suggest how to reduce harm.", 3, ["Live animals are exposed to temperature stress (1)", "Keep exposure short and avoid extreme temperatures (1)", "Return Daphnia to pond water afterward; use fewest animals (1)"], "Minimise stress", "Evaluate"))

# ---- BCD 12: woodland transect ----
dist=[0,5,10,15,20]; lux=[12000,7000,3500,1500,800]; cov=[80,65,40,20,10]
bcd("Ecology and the environment", "EASY",
 "Ecology students lay a 20 m transect running from the edge of a wood into the shaded interior. At 5 m intervals they measure light intensity with a light meter and estimate the percentage ground cover of plants in a 1 m² quadrat.\\n"
 "Distance from edge (m) | 0 | 5 | 10 | 15 | 20\\nLight intensity (lux) | 12000 | 7000 | 3500 | 1500 | 800\\nGround cover (%) | 80 | 65 | 40 | 20 | 10",
 "investigate how the soil moisture changes along the transect from the edge of the wood into the shaded interior",
 ["Independent variable: distance from the woodland edge along the transect (0, 5, 10, 15, 20 m) (1)", "Dependent variable: soil moisture (% water in the soil sample or from a moisture meter) (1)", "Control 1: same depth of soil sample (1)", "Control 2: same time of day / same day after rain (1)", "Equipment: tape measure, soil moisture meter or trowel, balance and oven (1)", "Steps: measure at each distance and take several samples at each, then repeat (1)"],
 ("Calculate the percentage decrease in ground cover from 0 m to 20 m.", 2, ["(80 - 10) ÷ 80 × 100 (1)", f"= {(80-10)/80*100:.1f}% (accept 87.5 or 88%) (1)"], "87.5%", "Calculate"),
 ("Describe the relationship between light intensity and ground cover.", 2, ["As light intensity decreases, ground cover decreases (positive correlation) (1)", "Use data, e.g. 12000 lux gives 80% cover while 800 lux gives 10% cover (1)"], "Positive correlation", "Describe"),
 ("Explain why there is less ground cover where light intensity is low.", 3, ["Less light means less photosynthesis (1)", "Less glucose for respiration/growth (1)", "Fewer plants survive, or there is competition from canopy trees (1)"], "Light limits photosynthesis", "Explain"),
 ("Evaluate the sampling method and suggest one improvement.", 3, ["A single transect with one quadrat per point is not representative (1)", "Estimated percentage cover is subjective (1)", "Improve with multiple transects and random quadrats (1)"], "Use more transects", "Evaluate"),
 ("Suggest one action to protect ground plants in the woodland if many walkers visit.", 2, ["Create fixed paths or boardwalks (1)", "Reduces trampling / educates visitors (1)"], "Fixed paths", "Suggest"))

# ---- BCD 13: antibiotic discs ----
dA=[22,24,23]; dB=[14,15,13]; dC=[0,0,0]
bcd("Health and disease", "HARD",
 "A laboratory technician tests two antibiotics on a harmless bacterium spread on agar plates. Discs of antibiotic A, antibiotic B and a control disc of sterile water were placed on each of three plates. After 48 hours at 25°C the diameters of the clear zones were measured.\\n"
 "Disc | Plate 1 (mm) | Plate 2 (mm) | Plate 3 (mm)\\nAntibiotic A | 22 | 24 | 23\\nAntibiotic B | 14 | 15 | 13\\nSterile water | 0 | 0 | 0",
 "investigate how the concentration of antibiotic A affects the size of the zone of inhibition",
 ["Independent variable: concentration of antibiotic on the discs (1)", "Dependent variable: diameter of zone of inhibition (mm) (1)", "Control 1: volume of solution on each disc (1)", "Control 2: same bacterial species, agar and incubation temperature/time (1)", "Safety: aseptic technique, tape lids, incubate at 25°C (1)", "Repeats and a negative control disc of sterile water (1)"],
 (f"Calculate the mean diameter of the zone for antibiotic A and its area, using area = π r². Give the area to the nearest mm².", 3, [f"Mean diameter = {r(mean(dA),0)} mm (1)", "radius = 11.5 mm (1)", f"Area = π × 11.5² = {round(3.14159265*11.5**2)} mm² (accept 415-416) (1)"], f"23 mm; {round(3.14159265*11.5**2)} mm²", "Calculate"),
 ("Draw a conclusion about the effectiveness of antibiotics A and B, using the data.", 3, ["Antibiotic A is more effective (1)", "Zone of 23 mm compared with 14 mm for B (1)", "Because antibiotic A prevents the growth of bacteria over a larger area; the control shows no effect from water alone (1)"], "A more effective than B", "Draw a conclusion"),
 ("Comment on the reliability and validity of the results.", 3, ["Replicates are consistent (22-24 and 13-15 mm) so reliable (1)", "Control with no zone supports validity (1)", "Zone size also depends on how far the drug diffuses, not just killing power; discs may hold different amounts (1)"], "Reliable; diffusion limits validity", "Comment"),
 ("Explain why the same antibiotic could become less effective over time in a hospital.", 3, ["Random mutation can give some bacteria resistance (1)", "Resistant bacteria survive treatment and reproduce (1)", "Resistance allele increases in frequency (natural selection) (1)"], "Natural selection for resistance", "Explain"),
 ("Discuss one way that doctors and patients can slow the spread of antibiotic resistance.", 2, ["Complete the whole course of antibiotics / only use when needed (1)", "Reduces survival of partly resistant bacteria / reduce misuse in farming (1)"], "Use antibiotics responsibly", "Discuss"))

# ---- BCD 14: dissolved oxygen ----
bcd("Ecology and the environment", "EASY",
 "A power station releases warm cooling water into a river. To model this, students heated river water samples to different temperatures and measured the dissolved oxygen concentration with a probe. Most river fish need at least 5 mg/dm³.\\n"
 "Temperature (°C) | 5 | 15 | 25 | 35\\nDissolved oxygen (mg/dm³) | 12.8 | 10.1 | 8.3 | 7.0",
 "investigate how the temperature of river water affects its dissolved oxygen concentration",
 ["Independent variable: temperature of the water (5, 15, 25, 35°C) (1)", "Dependent variable: dissolved oxygen in mg/dm³ measured with an oxygen probe (1)", "Control 1: volume and source of river water (1)", "Control 2: allow time to equilibrate, no stirring or same stirring (1)", "Equipment: beakers, water baths, thermometer, oxygen probe (1)", "Steps: bring each sample to temperature, measure oxygen, repeat three times (1)"],
 (f"Calculate the percentage decrease in dissolved oxygen between 5°C and 35°C, to 3 significant figures.", 2, ["(12.8 - 7.0) ÷ 12.8 × 100 (1)", f"= {(12.8-7.0)/12.8*100:.1f}% (1)"], f"{(12.8-7.0)/12.8*100:.1f}%", "Calculate"),
 ("Describe how dissolved oxygen changes with temperature.", 2, ["As temperature increases, dissolved oxygen decreases (1)", "The decrease is steeper at lower temperatures / non-linear (1)"], "Decreases", "Describe"),
 ("Explain why warm river water might harm fish even when oxygen stays above 5 mg/dm³.", 3, ["Fish are ectotherms, so metabolic rate increases (1)", "Need more oxygen for respiration (1)", "Less oxygen is dissolved at the same time, so fish may be stressed (1)"], "Higher oxygen demand, lower supply", "Explain"),
 ("Evaluate the conclusion that the river will stay safe for fish at 35°C.", 3, ["Data show 7.0 mg/dm³, above the 5 mg/dm³ minimum (1)", "But the lab sample lacks real-world respiration by organisms and decomposers that use oxygen (1)", "Test in the river with a longer period of time and several species (1)"], "Unsafe to conclude", "Evaluate"),
 ("Discuss one way the power station could reduce environmental harm.", 2, ["Cool water in cooling towers or ponds before release (1)", "Recycle the heat for other uses / regulate discharge (1)"], "Cool water before release", "Discuss"))

# ---- BCD 15: natural selection model ----
bcd("Evolution and natural selection", "HARD",
 "A teacher models natural selection with 20 light and 20 dark paper 'moths' pinned on either a pale lichen-covered board or a sooty dark board. A student acts as a predator and picks up as many moths as possible in 30 seconds. Three students repeat the test on each board. The numbers of moths picked up are:\\n"
 "Board | Light moths eaten (S1, S2, S3) | Dark moths eaten (S1, S2, S3)\\nPale board | 14, 16, 15 | 5, 6, 4\\nDark board | 4, 5, 6 | 15, 13, 14",
 "model how background colour affects the survival of two colour forms of an insect species",
 ["Independent variable: background colour (pale or dark board) (1)", "Dependent variable: number of each colour of moth eaten in 30 seconds (1)", "Control 1: same number and size of each moth (1)", "Control 2: same time, same predator or same distance (1)", "Equipment: coloured paper, pins, boards, stopwatch (1)", "Steps: place randomly, time 30 s, count; several predators and repeats (1)"],
 ("Calculate the mean number of light moths eaten on the pale board and the percentage of the 20 light moths that this represents.", 2, ["Mean = (14 + 16 + 15) ÷ 3 = 15 (1)", "15 ÷ 20 × 100 = 75% (1)"], "15; 75%", "Calculate"),
 ("Describe the pattern shown in the results.", 2, ["On the pale board more light moths are eaten (1)", "On the dark board more dark moths are eaten (1)"], "Camouflage pattern", "Describe"),
 ("Explain how the results model natural selection in a real moth population in a polluted area.", 3, ["Dark moths are camouflaged on soot-covered trees and survive (1)", "They reproduce and pass on the dark allele (1)", "Over generations the frequency of dark moths increases (1)"], "Camouflaged survive and reproduce", "Explain"),
 ("Evaluate the model, giving two limitations.", 3, ["Predator is human, sees differently and is not hungry (1)", "No reproduction or inheritance in the model (1)", "Few moths and repeats / random placement difficult (1)"], "Model oversimplifies", "Evaluate"),
 ("Discuss how the reduction in air pollution might affect the moth population.", 3, ["Lichens recover, trees get lighter (1)", "Pale moths gain a survival advantage again (1)", "Frequency of the pale allele increases over generations (1)"], "Pale moths increase", "Discuss"))

# ---- BCD 16: vitamin C storage ----
days=[0,2,4,6,8]; vj=[1.0,1.2,1.6,2.0,2.5]
bcd("Health and disease", "EASY",
 "Fresh orange juice contains vitamin C. A student stores a carton of juice, opened on day 0, at room temperature. On each test day she adds the juice drop by drop to 1 cm³ of blue DCPIP until it just becomes colourless, and records the volume of juice needed.\\n"
 "Day | 0 | 2 | 4 | 6 | 8\\nVolume of juice needed (cm³) | 1.0 | 1.2 | 1.6 | 2.0 | 2.5",
 "compare the vitamin C content of juice stored in a fridge and juice stored at room temperature",
 ["Independent variable: storage temperature (fridge at about 4°C or room temperature) (1)", "Dependent variable: volume of juice needed to decolourise DCPIP (1)", "Control 1: same brand/carton of juice and same days of storage (1)", "Control 2: same volume and concentration of DCPIP (1)", "Equipment: burette or syringe, measuring cylinder, DCPIP, fridge (1)", "Steps: test on days 0, 2, 4...; at least 3 repeats each time (1)"],
 ("A smaller volume of juice means more vitamin C. Calculate the vitamin C content on day 6 as a percentage of day 0.", 3, ["Vitamin C is inversely proportional to volume needed (1)", "(1.0 ÷ 2.0) × 100 (1)", "= 50% (1)"], "50%", "Calculate"),
 ("Describe the trend in the results.", 2, ["The volume of juice needed increases with time (1)", "So vitamin C content falls over the 8 days (1)"], "Volume rises; vitamin C falls", "Describe"),
 ("Suggest why vitamin C decreases in the opened juice.", 2, ["Vitamin C reacts with oxygen / is oxidised in air (1)", "Warmth and light speed up the breakdown (1)"], "Oxidation", "Suggest"),
 ("Comment on the reliability of the results.", 3, ["Only one result per day with no repeats (1)", "Hard to judge the exact point at which blue disappears by eye (1)", "Repeat and use a colorimeter to improve (1)"], "No repeats", "Comment"),
 ("Discuss how this finding could help reduce food waste and improve nutrition.", 2, ["Drink opened juice within a few days / keep it cold (1)", "Gives people more vitamin C, preventing deficiency (scurvy) (1)"], "Store cold and drink early", "Discuss"))

# ---- BCD 17: potato catalase ----
tmp=[10,20,30,40,50,60]; ox=[8,15,24,28,6,0]
bcd("Enzymes and nutrition", "MEDIUM",
 "Potato contains catalase. A student drops a 2 g piece of grated potato into 10 cm³ of hydrogen peroxide solution at different temperatures and collects the oxygen produced in a gas syringe during 60 seconds.\\n"
 "Temperature (°C) | 10 | 20 | 30 | 40 | 50 | 60\\nOxygen collected in 60 s (cm³) | 8 | 15 | 24 | 28 | 6 | 0",
 "find whether the mass of potato affects the volume of oxygen released in 60 seconds",
 ["Independent variable: mass of grated potato (e.g. 1, 2, 3, 4 g) (1)", "Dependent variable: volume of oxygen collected in 60 s with a gas syringe (1)", "Control 1: volume and concentration of hydrogen peroxide (1)", "Control 2: temperature / grated to the same size (1)", "Equipment: balance, gas syringe, bung, flask, stopwatch (1)", "Steps: add potato, seal at once, time 60 s; repeat 3 times and use a mean (1)"],
 ("Calculate the mean rate of oxygen production at 30°C in cm³ per second, to 1 significant figure.", 2, ["24 ÷ 60 (1)", "= 0.4 cm³/s (1)"], "0.4 cm³/s", "Calculate"),
 ("Describe the pattern in the data.", 2, ["Oxygen volume increases up to 40°C (1)", "Then decreases to zero by 60°C (1)"], "Rises to 40 then falls", "Describe"),
 ("Explain the results at 50°C and 60°C.", 3, ["High temperature breaks the bonds holding the enzyme's shape (1)", "Active site changes shape so substrate no longer fits (denatured) (1)", "Fewer successful reactions, so less oxygen (1)"], "Denaturation", "Explain"),
 ("Evaluate the conclusion that the optimum temperature of catalase is exactly 40°C.", 3, ["Only 10°C intervals, so optimum could be between 30 and 50°C (1)", "No repeats shown (1)", "Test at 2-5°C intervals near 40°C with repeats (1)"], "Not exact; use narrower intervals", "Evaluate"),
 ("Discuss how knowledge of enzyme temperature sensitivity is used in industry.", 3, ["Industrial processes set an optimum temperature for maximum rate (1)", "Avoid denaturing the enzyme and wasting product (1)", "Heating costs / heat-tolerant enzymes from thermophilic bacteria used (1)"], "Optimal conditions save cost", "Discuss"))

# ---- BCD 18: fertiliser and bean growth ----
gain=[4.2,6.8,9.1,9.9,5.0]
bcd("Plant nutrition and transport", "MEDIUM",
 "A student grows identical bean seedlings in pots of the same soil. Each pot is watered every day with 50 cm³ of liquid fertiliser at a different concentration. After 14 days she records the mean increase in height of the five seedlings in each pot.\\n"
 "Fertiliser (g/dm³) | 0 | 1 | 2 | 4 | 8\\nMean height gain (cm) | 4.2 | 6.8 | 9.1 | 9.9 | 5.0",
 "investigate how the concentration of fertiliser affects the mean height gain of bean seedlings",
 ["Independent variable: fertiliser concentration (0, 1, 2, 4, 8 g/dm³) (1)", "Dependent variable: height gain after 14 days measured with a ruler (1)", "Control 1: volume of liquid given daily (1)", "Control 2: light, temperature or same soil and bean variety (1)", "Equipment: pots, ruler, measuring cylinder (1)", "Steps: plant 5 seedlings per pot, water daily, measure at start and finish; repeat pots (1)"],
 (f"Calculate the percentage increase in mean height gain from 0 g/dm³ to 2 g/dm³, to the nearest whole number.", 2, ["(9.1 - 4.2) ÷ 4.2 × 100 (1)", f"= {round((9.1-4.2)/4.2*100)}% (1)"], f"{round((9.1-4.2)/4.2*100)}%", "Calculate"),
 ("Explain why the seedlings grew better with fertiliser up to 4 g/dm³.", 3, ["Fertiliser supplies nitrates (1)", "Nitrate used for amino acids and proteins, magnesium for chlorophyll (1)", "More growth and photosynthesis (1)"], "Mineral ions", "Explain"),
 ("Explain why the height gain at 8 g/dm³ was lower.", 2, ["The soil solution is more concentrated than the root cells so water potential lower (1)", "Water leaves root cells by osmosis, so plants wilt/ damage (1)"], "Osmosis out of roots", "Explain"),
 ("Comment on the reliability of the data.", 3, ["Mean of five seedlings per pot improves reliability (1)", "Only one pot per concentration (1)", "No spread/range data presented; repeat pots (1)"], "Moderate", "Comment"),
 ("Discuss the environmental impact of farmers using high concentrations of fertiliser.", 3, ["Excess fertiliser runs off into rivers/lakes (1)", "Algae grow rapidly (eutrophication), block light and die (1)", "Decomposers use up oxygen and fish die (1)"], "Eutrophication", "Discuss"))

# ---- BCD 19: hydration during a run ----
fl=[0,250,500,750]; ml=[1.6,1.2,0.8,0.4]
bcd("Coordination and homeostasis", "MEDIUM",
 "Five runners of mass about 70 kg ran for 60 minutes on a warm day on a treadmill. Each runner drank a different volume of water during the run and was weighed before and after. The mean loss in body mass is shown. The air temperature was 30°C.\\n"
 "Water drunk (cm³) | 0 | 250 | 500 | 750\\nMean loss in body mass (kg) | 1.6 | 1.2 | 0.8 | 0.4",
 "investigate how the amount of water drunk by athletes affects their loss of body mass during exercise",
 ["Independent variable: volume of water drunk (e.g. 0, 250, 500, 750 cm³) (1)", "Dependent variable: change in body mass measured with a scale (1)", "Control 1: same speed and duration of exercise (1)", "Control 2: same temperature and clothing / same type of athlete (1)", "Equipment: treadmill, accurate scales, measuring cylinder, thermometer (1)", "Steps: weigh before and after; dry sweat; test each runner at all volumes on different days (1)"],
 ("Calculate the mean percentage of body mass lost by a 70 kg runner who drank no water, to 2 significant figures.", 2, ["1.6 ÷ 70 × 100 (1)", f"= {1.6/70*100:.1f}% (1)"], f"{1.6/70*100:.1f}%", "Calculate"),
 ("Explain why body mass is lost during the run.", 3, ["Sweat is produced to cool the body (1)", "Evaporation of sweat transfers heat from the skin (1)", "Water lost from blood plasma and tissues (and mass of respiration) (1)"], "Sweating loses water", "Explain"),
 ("Comment on the validity of using body mass change as a measure of water loss.", 3, ["Some mass also lost from respiration, CO₂ and water vapour in breath (1)", "Sweat in clothing is not measured (1)", "Food or toilet use between weighings changes mass (1)"], "Body mass also changes for other reasons", "Comment"),
 ("Evaluate the suggestion that drinking 750 cm³ of water is enough to avoid dehydration.", 3, ["Mass loss is only 0.4 kg, much less than without water (1)", "Some loss remains, so water is not fully replaced (1)", "Longer or hotter exercise would need more, plus salts (1)"], "Reduces but does not remove loss", "Evaluate"),
 ("Discuss one ethical issue in carrying out the heat exercise experiment with teenagers.", 2, ["Risk of heat exhaustion/dehydration (1)", "Medical screening, consent, access to water, and stop on request (1)"], "Safety and consent", "Discuss"))

# ---- BCD 20: pea cross ----
rd=[21,17,19]; wr=[7,8,6]
TR,TW=sum(rd),sum(wr); N=TR+TW
bcd("Genetics and inheritance", "HARD",
 "A plant breeder crosses two pea plants that are both heterozygous for seed shape (R = round, dominant; r = wrinkled, recessive). The seeds from the pods of three different offspring plants are counted.\\n"
 "Plant | Round seeds | Wrinkled seeds\\n1 | 21 | 7\\n2 | 17 | 8\\n3 | 19 | 6",
 "test whether a different pair of pea traits, flower colour and plant height, are inherited independently",
 ["Independent variable: the genotype of the parent cross (e.g. both heterozygous for each trait) (1)", "Dependent variable: number of each phenotype among the offspring (1)", "Control 1: same pea variety or growing conditions (1)", "Control 2: large number of offspring counted (1)", "Equipment: pots, soil, pollination brush, labels (1)", "Steps: cross-pollinate, grow F1, count phenotypes, repeat across many plants (1)"],
 (f"Calculate the total number of round and wrinkled seeds, and the ratio of round to wrinkled seeds in the form x : 1 to 2 decimal places.", 3, [f"Total round = {TR}, wrinkled = {TW} (1)", f"{TR} ÷ {TW} (1)", f"= {TR/TW:.2f} : 1 (1)"], f"{TR} round, {TW} wrinkled; {TR/TW:.2f}:1", "Calculate"),
 ("Show, using a Punnett square in words, that the expected ratio is 3 round : 1 wrinkled.", 3, ["Gametes R and r from each parent (1)", "Offspring RR, Rr, Rr, rr (1)", "Three show the dominant round phenotype and one wrinkled gives 3 : 1 (1)"], "RR, Rr, Rr, rr = 3:1", "Show that"),
 ("Comment on how well the results match the expected ratio.", 3, [f"Observed ratio ({TR/TW:.2f}:1) is close to 3:1 (1)", f"Expected counts: {N*3/4:.1f} round and {N/4:.1f} wrinkled, observed {TR} and {TW} (1)", "Small differences due to random fertilisation; a larger sample would be closer (1)"], "Close to 3:1", "Comment"),
 ("Evaluate how reliable the conclusion about the inheritance pattern is.", 3, ["Only three parent plants/78 seeds, which is a small sample (1)", "Seed counts vary between plants (2.3:1 to 3.5:1) (1)", "More crosses and counts would improve reliability (1)"], "Small sample", "Evaluate"),
 ("Discuss one ethical or social issue related to selective breeding or modifying crop plants.", 2, ["Identify issue such as reduced biodiversity / allergy / patent costs (1)", "Explain an impact on farmers or the environment (1)"], "Reduced genetic diversity", "Discuss"))

# ---- BCD 21: spirometer ----
sw=[4.8,5.2,5.0,4.6,5.4]; ns=[3.9,4.2,4.0,4.4,3.5]
bcd("Respiration and gas exchange", "HARD",
 "A school measures the vital capacity (the largest volume of air that can be breathed out after a deep breath) of 16-year-old boys using a spirometer with disposable mouthpieces. Five members of the swimming team are compared with five boys who do not do regular sport.\\n"
 "Swimmers (dm³) | 4.8 | 5.2 | 5.0 | 4.6 | 5.4\\nNon-sporty (dm³) | 3.9 | 4.2 | 4.0 | 4.4 | 3.5",
 "investigate whether a person's height affects vital capacity",
 ["Independent variable: height of the participants (e.g. measured with a stadiometer, grouped) (1)", "Dependent variable: vital capacity in dm³ with a spirometer (1)", "Control 1: same age and sex of participants (1)", "Control 2: same instrument, same posture and breath technique (1)", "Safety/ethics: new mouthpiece, consent, dizziness precautions (1)", "Repeats: three attempts per person, take the highest or the mean (1)"],
 (f"Calculate the mean vital capacity of each group and the percentage by which the swimmers' mean is higher than that of the non-sporty boys.", 3, [f"Swimmers mean = {r(mean(sw),1)} dm³; non-sporty = {r(mean(ns),1)} dm³ (1)", f"({r(mean(sw))} - {r(mean(ns))}) ÷ {r(mean(ns))} × 100 (1)", f"= {(mean(sw)-mean(ns))/mean(ns)*100:.0f}% (1)"], f"{mean(sw):.1f}; {mean(ns):.1f}; {(mean(sw)-mean(ns))/mean(ns)*100:.0f}%", "Calculate"),
 ("Explain how regular swimming could increase vital capacity.", 3, ["Training strengthens the diaphragm and intercostal muscles (1)", "Lungs can expand more, so more alveoli ventilated (1)", "More oxygen can be absorbed for muscles (1)"], "Stronger breathing muscles", "Explain"),
 ("Comment on the validity of the conclusion that swimming caused higher vital capacity.", 3, ["Swimmers may have been selected for naturally large lungs (1)", "Differences in height, body size and genetics were not controlled (1)", "Cannot show cause from a one-time comparison; need to follow people over time (1)"], "Correlation, not proof", "Comment"),
 ("Evaluate one safety measure and one limitation of the spirometer method.", 3, ["Disposable mouthpieces prevent spread of infection (1)", "Dizziness is possible after repeated deep breaths, so rest between (1)", "Technique varies between people so results vary (1)"], "Hygiene; technique", "Evaluate"),
 ("Suggest why vital capacity data from teenagers may not apply to elderly people.", 2, ["Lung elasticity falls with age (1)", "Weaker muscles, loss of alveolar surface (1)"], "Lung elasticity declines", "Suggest"))

# ---- BCD 22: bread mould ----
cp=[0,0.1,0.2,0.4,0.8]; area=[24,15,8,2,0]
bcd("Biotechnology and applications", "EASY",
 "A bakery owner wants to reduce mould on sliced bread. A student bakes slices of bread containing different concentrations of calcium propionate (a food preservative), stores them in sealed bags at 25°C, and after 5 days measures the area covered by mould on each slice.\\n"
 "Calcium propionate (%) | 0 | 0.1 | 0.2 | 0.4 | 0.8\\nMould area (cm²) | 24 | 15 | 8 | 2 | 0",
 "investigate how storing bread at different temperatures affects mould growth",
 ["Independent variable: storage temperature (fridge, room, warm cupboard) (1)", "Dependent variable: area of mould after 5 days measured with a grid or ruler (1)", "Control 1: same bread type and size of slice (1)", "Control 2: same time and moisture in the bags (1)", "Equipment: sealed bags, thermometer, ruler/grid (1)", "Steps: label, store, measure mould after 5 days; repeat 3 times and do not open the bags (1)"],
 ("Calculate the percentage decrease in mould area at 0.2% compared with the bread without preservative.", 2, ["(24 - 8) ÷ 24 × 100 (1)", f"= {(24-8)/24*100:.1f}% (1)"], f"{(24-8)/24*100:.1f}%", "Calculate"),
 ("Describe the effect of calcium propionate on mould growth.", 2, ["As the concentration increases, mould area decreases (1)", "No mould at 0.8% (1)"], "Mould decreases", "Describe"),
 ("Explain why a preservative stops mould growing.", 2, ["It prevents the fungus from using enzymes / respiring and reproducing (1)", "Mould spores cannot grow into hyphae, so no decay (1)"], "Inhibits fungal growth", "Explain"),
 ("Evaluate the method used to find the area of mould.", 3, ["Mould is irregular, so area is estimated (1)", "Grid squares or image software give greater precision (1)", "Opening the bag spreads spores and is hazardous, so photographs are better (1)"], "Use grids or photographs", "Evaluate"),
 ("Discuss the advantages and disadvantages of using preservatives in food.", 3, ["Less food waste and longer shelf-life (1)", "Some people may be allergic or sensitive (1)", "Consumers prefer natural foods; balance by the use of safe, low concentrations (1)"], "Waste reduction vs health concerns", "Discuss"))

# ---- BCD 23: seed imbibition ----
hh=[0,2,4,6,8]; ms_=[5.0,6.8,7.9,8.5,8.6]
bcd("Reproduction", "EASY",
 "Dry pea seeds must take in water before they can germinate. A student weighs 20 dry seeds, soaks them in water at 20°C, and every 2 hours removes them, dries the surface and reweighs them.\\n"
 "Time soaking (h) | 0 | 2 | 4 | 6 | 8\\nMass of 20 seeds (g) | 5.0 | 6.8 | 7.9 | 8.5 | 8.6",
 "investigate how the temperature of the water affects the amount of water absorbed by pea seeds",
 ["Independent variable: temperature of the water (e.g. 5, 15, 25, 35°C) (1)", "Dependent variable: percentage increase in mass after a set time (1)", "Control 1: same number and type of seeds (1)", "Control 2: same soaking time and volume of water (1)", "Equipment: balance, water baths, thermometer, paper towels (1)", "Steps: weigh dry seeds, soak, dry the surface, reweigh, repeat 3 times (1)"],
 ("Calculate the percentage increase in mass after 4 hours, to 1 decimal place.", 2, ["(7.9 - 5.0) ÷ 5.0 × 100 (1)", f"= {(7.9-5.0)/5.0*100:.1f}% (1)"], f"{(7.9-5.0)/5.0*100:.1f}%", "Calculate"),
 ("Describe how the rate of water uptake changes during the 8 hours.", 2, ["Fastest at the beginning (1.8 g in first 2 hours) (1)", "Slows and levels off near 8.6 g (1)"], "Fast then slows", "Describe"),
 ("Explain why the mass levels off.", 2, ["The seeds become saturated with water, so tissues are full (1)", "Water potential inside the seed equals that of the water so no net movement (1)"], "Saturation", "Explain"),
 ("Comment on the reliability and validity of the experiment.", 3, ["No repeats, so cannot show reliability (1)", "Surface water left on seeds would overestimate mass (1)", "Using 20 seeds averages individual differences (1)"], "Surface water; no repeats", "Comment"),
 ("Suggest why farmers might soak seeds before planting and one environmental risk of doing so.", 2, ["Speeds up germination so seedlings emerge quickly (1)", "Soaked seeds can rot or leach chemicals in wastewater (1)"], "Quicker germination", "Suggest"))

# ---- BCD 24: glucose tolerance ----
A=[4.8,7.2,6.0,5.2,4.9]; B=[8.5,13.0,15.2,14.0,12.8]
bcd("Coordination and homeostasis", "HARD",
 "Doctors test how well the body controls blood glucose. Two adult patients fast overnight, drink a sugary solution at time 0, and have their blood glucose concentration (mmol/dm³) measured over two hours. Patient A has normal glucose control; patient B has type 2 diabetes.\\n"
 "Time (min) | 0 | 30 | 60 | 90 | 120\\nPatient A | 4.8 | 7.2 | 6.0 | 5.2 | 4.9\\nPatient B | 8.5 | 13.0 | 15.2 | 14.0 | 12.8",
 "investigate whether 20 minutes of exercise before the drink changes the peak blood glucose of healthy volunteers",
 ["Independent variable: exercise before the drink (none or 20 min) (1)", "Dependent variable: peak blood glucose measured with a glucose monitor (1)", "Control 1: same glucose drink volume and concentration (1)", "Control 2: same fasting time and time of day (1)", "Ethics/safety: informed consent, sterile lancets, medical screening, anonymity (1)", "Repeats: several volunteers and each tested in both conditions on different days (1)", "Steps: measure baseline, drink, measure every 30 minutes for 2 hours (1)"],
 ("Calculate the percentage rise in blood glucose from 0 minutes to the peak for patient A, to the nearest whole number.", 2, ["(7.2 - 4.8) ÷ 4.8 × 100 (1)", f"= {round((7.2-4.8)/4.8*100)}% (1)"], f"{round((7.2-4.8)/4.8*100)}%", "Calculate"),
 ("Describe how the response of patient B differs from patient A.", 3, ["B starts higher (8.5 vs 4.8) (1)", "B reaches a higher peak (15.2 vs 7.2) later at 60 min (1)", "B does not return to the baseline in 120 min while A does (1)"], "Higher, later, slower to fall", "Describe"),
 ("Explain how patient A's body brings glucose back to normal.", 3, ["Raised glucose detected by the pancreas (1)", "Insulin is released and carries a signal to liver and muscle (1)", "Glucose converted into glycogen, lowering blood glucose, which is negative feedback (1)"], "Insulin and glycogen; negative feedback", "Explain"),
 ("Comment on the validity of comparing patient A and patient B.", 2, ["Each is one person, so individual differences may matter (1)", "Differences in age, weight, medication and diet are not controlled (1)"], "Single individuals", "Comment"),
 ("Discuss how this test could help in the care and prevention of type 2 diabetes.", 3, ["Diagnoses glucose intolerance early (1)", "Allows diet and exercise advice before serious damage (1)", "Test needs fasting and repeated pricks / cost, so only used for people at risk (1)"], "Early diagnosis and lifestyle changes", "Discuss"))

# ---- BCD 25: disease transmission model ----
bcd("Health and disease", "MEDIUM",
 "A class of 24 students models the spread of an infectious disease. Each student has a cup of colourless liquid; one cup contains sodium hydroxide 'infection'. In each round every student mixes liquid with one random partner. At the end, phenolphthalein shows who is infected (pink). The class repeats with a rule that students wash their hands before each exchange, which is modelled by only half of the exchanges taking place.\\n"
 "Round | 0 | 1 | 2 | 3 | 4\\nInfected, no handwashing | 1 | 2 | 4 | 8 | 15\\nInfected, handwashing rule | 1 | 1 | 2 | 3 | 4",
 "model how the number of contacts per round affects the spread of infection through a class",
 ["Independent variable: number of exchanges per student per round (1, 2 or 3) (1)", "Dependent variable: number of infected students after each round (1)", "Control 1: class size and number of initially infected students (1)", "Control 2: same volume of liquid / same number of rounds (1)", "Equipment: cups, sodium hydroxide, indicator, pipettes, goggles (1)", "Steps: mix, test, record; repeat with different classes (1)"],
 ("Calculate the percentage of the class infected after round 4 with no handwashing, and the number of infections prevented by handwashing by round 4.", 3, ["15 ÷ 24 × 100 = 62.5% (1)", "15 - 4 = 11 fewer infections (1)", "Accept 63% (1)"], "62.5%; 11", "Calculate"),
 ("Describe the pattern of spread with no handwashing.", 2, ["The number of infected students roughly doubles each round (1)", "Exponential growth, e.g. 1, 2, 4, 8 (1)"], "Doubling each round", "Describe"),
 ("Explain how the model shows why handwashing slows the spread of disease.", 3, ["Fewer transfers of pathogens between people (1)", "Each infected person passes it to fewer others (1)", "Growth is slower, so fewer cases and less pressure on the health system (1)"], "Reduces transmission", "Explain"),
 ("Evaluate the limitations of the model for real diseases.", 3, ["Pathogens are not spread only by contact (airborne, vector) (1)", "Real infection has incubation, immunity and vaccination (1)", "Contacts are random and class small (1)"], "Oversimplified", "Evaluate"),
 ("Discuss one issue to consider when public health authorities introduce measures such as isolation.", 2, ["Restriction of freedom, mental health or economic effects (1)", "Balance with protection of the community (1)"], "Benefits vs freedoms", "Discuss"))

# ---- BCD 26: hydroponics ----
bcd("Plant nutrition and transport", "EASY",
 "A student grows identical tomato seedlings in four solutions in a hydroponics set-up: a complete nutrient solution, a solution without nitrate, a solution without magnesium and distilled water. After 3 weeks she dries the plants in an oven and measures the dry mass. Each result is the mean of 5 plants.\\n"
 "Solution | Complete | No nitrate | No magnesium | Distilled water\\nMean dry mass (g) | 2.4 | 0.9 | 1.5 | 0.6",
 "investigate how the amount of nitrate in the solution affects the growth of tomato seedlings",
 ["Independent variable: concentration of nitrate (e.g. 0, 25, 50, 100, 200 mg/dm³) (1)", "Dependent variable: dry mass or height after 3 weeks (1)", "Control 1: same volume of solution and same seedlings (1)", "Control 2: light and temperature (1)", "Equipment: containers, aeration, balance, oven, ruler (1)", "Steps: grow, then dry to constant mass; repeat with 5 plants each (1)"],
 ("Calculate the percentage decrease in dry mass for the plants without nitrate compared with the complete solution.", 2, ["(2.4 - 0.9) ÷ 2.4 × 100 (1)", f"= {(2.4-0.9)/2.4*100:.1f}% (1)"], f"{(2.4-0.9)/2.4*100:.1f}%", "Calculate"),
 ("Explain why plants without nitrate grew poorly.", 3, ["Nitrate provides nitrogen for amino acids (1)", "Needed to make proteins/enzymes and for growth (1)", "Also for chlorophyll and DNA bases, so photosynthesis is lowered (1)"], "No nitrate means no protein", "Explain"),
 ("Describe two symptoms of magnesium deficiency a student might see.", 2, ["Yellowing (chlorosis) of leaves, especially older leaves (1)", "Poor growth / smaller leaves (1)"], "Yellow leaves", "Describe"),
 ("Comment on the reliability of the data.", 3, ["Mean of 5 plants each (1)", "No range or standard deviation shown (1)", "Only one solution per type; repeat sets are needed (1)"], "Moderate", "Comment"),
 ("Discuss one environmental benefit and one drawback of hydroponics for growing food.", 2, ["Benefit: uses less water / no soil erosion / recirculates nutrients (1)", "Drawback: energy use or nutrient waste if discharged (1)"], "Water saving vs energy", "Discuss"))

# ---- BCD 27: mown vs unmown ----
mo=[4,5,3,4,4]; un=[8,9,7,10,8]
bcd("Ecology and the environment", "HARD",
 "A town council mows its park every week but leaves a strip of meadow uncut. Students use 1 m² quadrats placed at random in each area and count the number of different plant species in each quadrat.\\n"
 "Mown lawn: 4, 5, 3, 4, 4 species\\nUncut meadow: 8, 9, 7, 10, 8 species",
 "find whether the number of insect pollinators differs between mown lawn and uncut meadow",
 ["Independent variable: the habitat (mown lawn or uncut meadow) (1)", "Dependent variable: number of pollinators counted in a fixed time (1)", "Control 1: same time of day and weather, and the same observation time (1)", "Control 2: same quadrat size and number of replicate observations (1)", "Random sampling: use random coordinates to avoid bias (1)", "Equipment: quadrats, tape, timer, field guide; repeat on several days (1)"],
 (f"Calculate the mean number of species per quadrat in each area and how many times greater the mean is in the meadow.", 3, [f"Lawn mean = {mean(mo)}; meadow mean = {mean(un)} (1)", f"{mean(un)} ÷ {mean(mo)} (1)", f"= {mean(un)/mean(mo):.1f} times (accept 2.1) (1)"], f"{mean(mo)}; {mean(un)}; {mean(un)/mean(mo):.1f}x", "Calculate"),
 ("Explain why the uncut meadow has more species.", 3, ["Mowing removes flowers and prevents seeds (1)", "Uncut grass lets tall species survive without competition from only grasses (1)", "Gives habitats and food for many insects so complex communities support more plants (1)"], "Less disturbance", "Explain"),
 ("Evaluate the sampling method used by the students.", 3, ["Random quadrats avoid bias (1)", "Only five quadrats from one site, one date, so not representative (1)", "Counting species depends on student identification skills (1)"], "Small sample", "Evaluate"),
 ("Comment on whether the data support the conclusion that mowing reduces biodiversity in all parks.", 3, ["Data clearly show a lower mean species in lawn (4 compared with 8.4) (1)", "Only one park, so cannot generalise (1)", "Need more parks, seasons and statistical tests (1)"], "Not for all parks", "Comment"),
 ("Discuss the benefits and costs to the council of reducing the amount of mowing.", 2, ["Benefits: more biodiversity and pollinators; saves fuel and labour (1)", "Costs: residents may find it untidy, or ticks/allergies (1)"], "Biodiversity vs tidiness", "Discuss"))

# ---- BCD 28: microplastics ----
mp=[0,0.5,1,2,4]; ge=[96,92,85,70,52]
bcd("Ecology and the environment", "MEDIUM",
 "Microplastics are tiny plastic fragments that enter soil from sewage sludge and tyres. A student mixes plastic fragments into pots of compost at different concentrations by mass and sows 50 cress seeds in each pot. After 7 days the percentage of seeds that have germinated is recorded.\\n"
 "Microplastic in compost (%) | 0 | 0.5 | 1 | 2 | 4\\nGermination (%) | 96 | 92 | 85 | 70 | 52",
 "investigate how the concentration of microplastics affects the growth in height of cress seedlings",
 ["Independent variable: percentage of microplastic in the compost (1)", "Dependent variable: seedling height after 10 days measured with a ruler (1)", "Control 1: same compost, volume of water (1)", "Control 2: light and temperature (1)", "Equipment: pots, balance, ruler, plastic fragments (1)", "Steps: sow equal seeds, water daily, measure heights; repeat pots (1)"],
 ("Calculate the percentage decrease in germination from 0% to 4% microplastic, to 1 decimal place.", 2, ["(96 - 52) ÷ 96 × 100 (1)", f"= {(96-52)/96*100:.1f}% (1)"], f"{(96-52)/96*100:.1f}%", "Calculate"),
 ("Describe the relationship between microplastic concentration and germination.", 2, ["Negative correlation: germination falls as microplastic rises (1)", "The decrease gets steeper above 1% (1)"], "Falls, steeper at high concentration", "Describe"),
 ("Suggest two ways microplastics might reduce germination.", 2, ["Change the soil's structure so water and oxygen are less available (1)", "Release toxic additives or block the radicle (1)"], "Reduced water or toxic additives", "Suggest"),
 ("Comment on the reliability of the results.", 3, ["Percentages are based on 50 seeds in one pot each (1)", "No repeats, so no means (1)", "Seeds have natural variation in viability (1)"], "Not repeated", "Comment"),
 ("Evaluate the conclusion that microplastics in soil will reduce crop yields, and discuss one action to limit microplastics.", 3, ["Pot trial with cress cannot show effects on crops in fields (1)", "Longer-term effects and other soil organisms are not examined (1)", "Action: filter wastewater / reduce plastics / ban microbeads (1)"], "Limited evidence; reduce sources", "Evaluate"))

# ---- BCD 29: altitude haemoglobin ----
wk=[0,1,2,3,4]; hb=[14.2,15.0,15.9,16.6,17.0]
bcd("Circulatory system", "HARD",
 "Six athletes trained for four weeks at an altitude of 3500 m, where air pressure and the oxygen available are lower. The mean haemoglobin concentration in their blood was measured at the start of each week.\\n"
 "Week | 0 | 1 | 2 | 3 | 4\\nMean haemoglobin (g/dL) | 14.2 | 15.0 | 15.9 | 16.6 | 17.0",
 "investigate how the altitude of training affects the red blood cell count of athletes",
 ["Independent variable: altitude of training (e.g. sea level, 1500 m, 3500 m) (1)", "Dependent variable: haemoglobin concentration or red blood cell count (1)", "Control 1: type and amount of training (1)", "Control 2: diet and age of athletes, time of day for blood tests (1)", "Equipment: haemoglobin meter or blood analyser operated by a nurse (1)", "Steps: baseline test, weekly tests, comparison with a sea-level control group (1)", "Ethics: informed consent and medical supervision for blood sampling (1)"],
 ("Calculate the percentage increase in mean haemoglobin from week 0 to week 4, to 1 decimal place.", 2, ["(17.0 - 14.2) ÷ 14.2 × 100 (1)", f"= {(17.0-14.2)/14.2*100:.1f}% (1)"], f"{(17.0-14.2)/14.2*100:.1f}%", "Calculate"),
 ("Explain why haemoglobin increases at high altitude.", 3, ["Less oxygen available in the air, so less oxygen reaches the tissues (1)", "Kidneys release a hormone (EPO) that stimulates bone marrow to make more red blood cells (1)", "More haemoglobin carries more oxygen to the muscles (1)"], "EPO increases red cells", "Explain"),
 ("Comment on the validity of using these data to conclude that altitude caused the rise.", 3, ["No control group training at sea level (1)", "Training itself might raise haemoglobin (1)", "Only six athletes; small sample (1)"], "No control group", "Comment"),
 ("Evaluate the risk of too high a haemoglobin concentration.", 3, ["Blood becomes thicker (more viscous) (1)", "Raises risk of clots, strokes and heart strain (1)", "Benefits to the athlete must be balanced against these health risks (1)"], "Thick blood; clots", "Evaluate"),
 ("Discuss whether it is fair to compare altitude training with blood doping in sport.", 2, ["Altitude training is natural but only available to wealthy athletes; doping is banned and risky (1)", "Both increase red cells, so fairness and health issues arise (1)"], "Fairness and health", "Discuss"))

# ---- BCD 30: agar cubes SA:V ----
side=[1,2,3]; tm=[6,23,52]
bcd("Cells and microscopy", "EASY",
 "Agar blocks containing phenolphthalein are pink in alkali. A student cuts cubes of different side lengths, places them in dilute hydrochloric acid and measures the time for the pink colour to disappear from the whole cube, which models diffusion of a substance to the centre of a cell.\\n"
 "Side of cube (cm) | 1 | 2 | 3\\nTime for pink to disappear (min) | 6 | 23 | 52",
 "investigate how the temperature of the acid affects the time for diffusion into the agar cubes",
 ["Independent variable: temperature of the acid (e.g. 10, 20, 30, 40°C) (1)", "Dependent variable: time for the pink colour to disappear (1)", "Control 1: size of the agar cubes (1)", "Control 2: concentration and volume of acid (1)", "Equipment: water baths, thermometer, stopwatch, knife and tile (1)", "Steps: cut, place in the acid, time to colourless; repeat 3 times (1)"],
 ("Calculate the surface area to volume ratio of the 2 cm cube. Give the answer in the form x : 1.", 3, ["Surface area = 6 × 2 × 2 = 24 cm² (1)", "Volume = 2 × 2 × 2 = 8 cm³ (1)", "Ratio = 24 ÷ 8 = 3 : 1 (1)"], "3 : 1", "Calculate"),
 ("Describe how the time taken changes as the cube gets larger.", 2, ["Time increases as side length increases (1)", "The increase is more than proportional: 6 to 23 to 52 minutes (1)"], "Time rises sharply", "Describe"),
 ("Explain the results using surface area to volume ratio.", 3, ["Larger cubes have a smaller surface area to volume ratio (1)", "Diffusion distance to the centre is longer (1)", "So the acid takes longer to reach the centre of the cube (1)"], "Smaller SA:V and longer distance", "Explain"),
 ("Evaluate the validity of the colour-change end point.", 3, ["Judging the last trace of pink is subjective (1)", "Cube centre cannot be seen without cutting; cutting disturbs it (1)", "Use a colorimeter, or cut and view at set times (1)"], "Subjective end point", "Evaluate"),
 ("Suggest one example of how organisms use a large surface area to speed up diffusion.", 2, ["Alveoli / villi / root hairs / gills (1)", "Many folds increase the area for absorption (1)"], "Alveoli or villi", "Suggest"))

# ---- BCD 31: woodlice choice chamber ----
wl=[16,15,17,14,16]
bcd("Ecology and the environment", "HARD",
 "A choice chamber has two halves: one with damp filter paper and one with dry filter paper, covered by a lid. In each trial 20 woodlice are placed in the centre, left for 10 minutes, and the number on the damp side is counted. The experiment is repeated five times, with fresh woodlice each time and the chamber cleaned between trials.\\n"
 "Trial | 1 | 2 | 3 | 4 | 5\\nWoodlice on damp side | 16 | 15 | 17 | 14 | 16",
 "investigate whether woodlice prefer light or dark conditions using a choice chamber, while treating the animals humanely",
 ["Independent variable: light or dark half of the chamber (cover one side) (1)", "Dependent variable: number of woodlice in each half after 10 minutes (1)", "Control 1: same humidity and temperature in both halves (1)", "Control 2: same number of woodlice placed centrally, same time (1)", "Ethics: handle gently with a soft brush, short time, return to habitat after (1)", "Repeats: five trials with fresh woodlice and reversal of the sides to control for chamber position (1)"],
 ("Calculate the mean number of woodlice on the damp side and the mean percentage on the damp side.", 3, [f"Mean = (16+15+17+14+16) ÷ 5 = {mean(wl):.1f} (1)", f"{mean(wl):.1f} ÷ 20 × 100 (1)", f"= {mean(wl)/20*100:.0f}% (1)"], f"{mean(wl):.1f}; {mean(wl)/20*100:.0f}%", "Calculate"),
 ("Explain why woodlice prefer damp conditions.", 3, ["Woodlice have gills/ breathe through thin respiratory surfaces which need moisture (1)", "Dry air makes them lose water quickly by evaporation through their thin exoskeleton (1)", "Selection in damp habitats protects them from dehydration (1)"], "Avoid desiccation", "Explain"),
 ("Comment on the reliability and validity of the experiment.", 3, ["Five consistent trials suggest reliability (1)", "Fresh woodlice each time avoid learning or fatigue effects (1)", "Chemical trails or light differences could affect the result, not only humidity (1)"], "Fairly reliable; confounding factors", "Comment"),
 ("Evaluate the ethical treatment of the woodlice in this investigation and suggest an improvement.", 3, ["Woodlice are handled and confined for a short period (1)", "Risk of stress or injury from handling or a hot lamp (1)", "Use a soft brush and return the animals to their habitat (1)"], "Minimise handling stress", "Evaluate"),
 ("Discuss how knowledge of woodlice habitat needs could be used in conservation of soil ecosystems.", 2, ["Preserve damp leaf litter and logs as habitats (1)", "Woodlice help decomposition and recycle nutrients; drying climate threatens them (1)"], "Protect damp leaf litter", "Discuss"))

# ---- BCD 32: gel electrophoresis ----
bcd("Biotechnology and applications", "HARD",
 "In a forensic laboratory, DNA from a crime scene and from two suspects is cut by the same restriction enzyme and separated by gel electrophoresis. DNA fragments move from the negative to the positive electrode; smaller fragments travel further. A ladder of known sizes shows fragment size in base pairs (bp) against distance moved.\\n"
 "Ladder: 1000 bp moved 20 mm | 500 bp moved 35 mm | 250 bp moved 48 mm | 100 bp moved 62 mm\\n"
 "Crime scene sample: bands at 35 mm and 62 mm\\nSuspect 1: bands at 35 mm and 62 mm\\nSuspect 2: bands at 35 mm and 48 mm",
 "test how the concentration of agarose in the gel affects the distance moved by DNA fragments of known size",
 ["Independent variable: percentage agarose in the gel (e.g. 0.5, 1, 1.5, 2%) (1)", "Dependent variable: distance moved by each ladder band in mm (1)", "Control 1: voltage and running time (1)", "Control 2: same DNA ladder and buffer/ volume loaded (1)", "Equipment: gel tank, power supply, micropipettes, ruler, DNA stain (1)", "Steps: make gels, load samples, run for a set time, measure; repeat three times (1)"],
 ("State the sizes of the two DNA fragments in the crime-scene sample.", 2, ["Band at 35 mm = 500 bp (1)", "Band at 62 mm = 100 bp (1)"], "500 bp and 100 bp", "State"),
 ("Explain why the smaller fragments travel further along the gel.", 2, ["DNA is negatively charged so moves towards the positive electrode (1)", "Small fragments move more easily through the pores in the agarose gel (1)"], "Less resistance in gel", "Explain"),
 ("Draw a conclusion about which suspect's DNA matches the crime scene and give two limitations of this conclusion.", 3, ["Suspect 1 matches because the bands are at the same distances (1)", "Limitation: only two bands, so another person could match by chance (1)", "Limitation: sample contamination or degraded DNA (1)"], "Suspect 1", "Draw a conclusion"),
 ("Comment on the validity of estimating fragment size by reading from the ladder.", 3, ["Distance moved is not linear with size (it relates to log of size) (1)", "Ladder lanes and sample lanes must run in the same gel (1)", "Uneven gel or bands that are wide reduce accuracy (1)"], "Non-linear relationship", "Comment"),
 ("Evaluate improvements to make the identification more reliable.", 2, ["Use more DNA regions / restriction enzymes, as two bands may match by chance (1)", "Run repeats and known controls; use modern STR profiling (1)"], "More markers", "Evaluate"),
 ("Discuss one ethical issue about the use of DNA databases in crime investigation.", 2, ["Privacy and the storage of personal genetic data (1)", "Risk of wrongful accusation or discrimination balanced against public safety (1)"], "Privacy vs safety", "Discuss"))
write("pp-biology-b.json")
