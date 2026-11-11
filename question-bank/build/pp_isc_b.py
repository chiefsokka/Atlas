import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write, _ms_lines

S = "Integrated Sciences"
T_SI = "Scientific inquiry and measurement"; T_MP = "Matter and the particle model"; T_CC = "Chemical change"
T_EN = "Energy"; T_FM = "Forces and motion"; T_LS = "Living systems"; T_EE = "Ecosystems and the environment"
T_ES = "Earth and space"; T_WL = "Waves, light and electricity"; T_SH = "Science, health and society"


def inq(topic, diff, ctx, rq, iv, dv, ctrl, hyp, eq, rng, safe, ext, extra, gc=None):
    """rq: model RQ str; iv, dv: str; ctrl: str (acceptable controls); hyp: (if, then, because)
    eq: (text with options, letter, why); rng: (text, ms1, ms2); safe: (text, ms1, ms2);
    ext: (variable, how changed, what measured); extra: (cmd, text, ms list, answer, crit)"""
    parts = [
        part("Formulate", "Formulate a research question for this investigation.", 1,
             [f"A question linking the independent variable to the dependent variable, e.g. {rq}"], "B", rq),
        part("Identify", "Identify the independent variable, the dependent variable and one control variable.", 3,
             [f"Independent variable: {iv}", f"Dependent variable: {dv}", f"One control variable, e.g. {ctrl}"], "B",
             f"IV: {iv}; DV: {dv}; control: {ctrl.split(';')[0]}"),
        part("Formulate", "Write a hypothesis for the investigation in the form If ... then ... because ... .", 3,
             [f"If: {hyp[0]}", f"Then: {hyp[1]}", f"Because: {hyp[2]}"], "B",
             f"If {hyp[0]}, then {hyp[1]}, because {hyp[2]}."),
        part("Select", eq[0], 1, [f"{eq[1]} ({eq[2]})"], "B", eq[1]),
        part(rng[3] if len(rng) > 3 else "State", rng[0], 2, [rng[1], rng[2]], "B", rng[1] + " " + rng[2]),
        part("State", safe[0], 2, [safe[1], safe[2]], "B", safe[1] + " " + safe[2]),
        part(extra[0], extra[1], sum(n for n, _ in _ms_lines(extra[2])), extra[2], extra[4], extra[3]),
        part("Suggest", "Suggest one other variable that could be investigated with similar apparatus. State how you would change it and what you would measure.", 3,
             [f"A different suitable independent variable, e.g. {ext[0]}", f"How it would be changed: {ext[1]}", f"What would be measured: {ext[2]}"], "B",
             f"{ext[0]}; {ext[1]}; measure {ext[2]}"),
    ]
    return PP(S, "B-INQUIRY", topic, diff, ctx, parts, global_context=gc)

# =========================== B-INQUIRY: BIOLOGY ===========================
inq(T_LS, "EASY",
 "A school greenhouse club wants to know whether the colour of light changes how fast cress seedlings grow. They have clear plastic filters (red, green, blue and clear), identical LED lamps and trays of cress seeds sown on the same day. Each tray sits in its own cardboard box, lit by one lamp shining through one filter.",
 "How does the colour of the light (red, green, blue, clear) affect the mean height of cress seedlings after 7 days?",
 "colour of the light (filter used)", "height of the seedlings after 7 days (cm)",
 "brightness of the lamp; distance of lamp from the tray; volume of water given; temperature; type and number of seeds",
 ("cress seedlings are grown under red or blue light", "they grow taller than seedlings under green light",
  "chlorophyll absorbs red and blue light most strongly, so more photosynthesis occurs and more glucose is available for growth (accept the reverse prediction with a correct reason)"),
 ("Select the best piece of equipment for measuring the height of a seedling. A metre stick  B 30 cm ruler marked in mm  C measuring cylinder  D balance", "B", "reads to the nearest mm, suited to seedlings a few cm tall"),
 ("State the values of the independent variable you would test and the number of seedlings you would measure in each tray, giving a reason for the number.",
  "Four colours tested: red, green, blue and clear (the clear filter acts as the control) (1)",
  "At least 10 seedlings measured per tray and a mean found, because seedlings vary biologically / this reduces the effect of anomalies (1)"),
 ("State two safety precautions for this investigation.", "Keep water and wet soil away from the mains-powered lamps / plugs (1)", "Wash hands after handling soil and seeds / do not touch the lamps if they are warm / do not eat seeds (1)"),
 ("another factor such as light intensity", "move the lamp to different distances (e.g. 10, 20, 30, 40 cm) or use different numbers of layers of filter", "mean seedling height (or mass) after 7 days"),
 ("Describe", "Describe how the height of each seedling should be measured so that the measurements are consistent.",
  ["Measure from the soil surface to the tip of the shoot / highest leaf each time (1)", "Hold the ruler vertically and read at eye level (accept: measure all seedlings on the same day and at the same time) (1)"],
  "From soil surface to shoot tip, ruler vertical, read at eye level.", "B"))

inq(T_LS, "MEDIUM",
 "A trainee baker notices that dough rises faster on warm days. To test this, she mixes 5 g of dried yeast and 10 g of sugar into 100 cm³ of water in a flask at different temperatures. The carbon dioxide released by the yeast is collected through a delivery tube and the gas collected in the first 5 minutes is measured. Flasks are kept in water baths at 20, 30, 40, 50 and 60 °C.",
 "How does the temperature of the mixture affect the volume of carbon dioxide produced by yeast in 5 minutes?",
 "temperature of the water bath (°C)", "volume of carbon dioxide collected in 5 minutes (cm³)",
 "mass of yeast; mass of sugar; volume of water; time allowed; same type of yeast",
 ("the temperature of the mixture is raised from 20 °C to 40 °C", "more carbon dioxide is produced in 5 minutes",
  "enzymes in yeast work faster as the particles have more kinetic energy and collide with substrate more often (so respiration/fermentation is faster)"),
 ("Select the most suitable equipment to collect and measure the volume of carbon dioxide. A 250 cm³ beaker  B gas syringe  C thermometer  D pH probe", "B", "a gas syringe measures the volume of gas directly"),
 ("State a suitable range and interval for the independent variable and the number of times the investigation should be done at each temperature.",
  "20 °C to 60 °C in 10 °C intervals (at least 5 temperatures) (1)", "Repeat at least 3 times at each temperature and calculate a mean (1)"),
 ("Identify one hazard in the investigation and state a precaution that reduces the risk.", "Hazard: hot water / water bath can scald (accept: gas pressure building up in a sealed flask, glass breaking) (1)", "Precaution: use tongs or heat-proof gloves and pour carefully (accept: do not seal the flask completely / use goggles) (1)"),
 ("concentration of sugar solution", "use different masses of sugar (e.g. 0, 5, 10, 15, 20 g) dissolved in the same volume of water at the same temperature", "volume of carbon dioxide in 5 minutes"),
 ("Sketch", "Describe the shape of the graph of volume of carbon dioxide (y-axis) against temperature (x-axis) that you would expect, and explain the shape above about 45 °C.",
  ["Volume rises as temperature rises up to an optimum of about 35-45 °C (1)", "At higher temperatures the volume falls (1)", "Enzymes in yeast denature (change shape of active site) so substrate no longer fits (1)"],
  "Rises to an optimum then falls steeply because enzymes denature.", "B"))

inq(T_LS, "HARD",
 "A food technician knows that liver cells contain catalase, an enzyme that breaks down hydrogen peroxide into water and oxygen. She wants to find out whether pH affects how fast catalase works. For each test she adds 1 g of minced liver to 10 cm³ of 3% hydrogen peroxide mixed with 5 cm³ of a buffer solution and collects the oxygen produced for 60 seconds.",
 "How does pH affect the volume of oxygen released by catalase from liver in 60 seconds?",
 "pH of the buffer solution", "volume of oxygen produced in 60 seconds (cm³)",
 "mass and surface area of the liver pieces; volume and concentration of hydrogen peroxide; temperature; volume of buffer",
 ("the pH of the mixture moves further away from pH 7 (the usual optimum for catalase in liver)", "less oxygen is produced in 60 seconds",
  "extremes of pH change the shape of the enzyme's active site (denature it), so the substrate can no longer bind and the reaction slows"),
 ("Select the equipment that would allow her to measure both the volume of oxygen and the time. A thermometer and ruler  B gas syringe and stopwatch  C pH paper and balance  D beaker and filter paper", "B", "gas syringe measures gas volume; stopwatch gives time"),
 ("State a suitable range of pH values and describe how the liver should be treated in each repeat.",
  "pH 3, 5, 7, 9, 11 (at least 5 values spread either side of neutral) (1)", "Use fresh liver (same size pieces) for each repeat, at least 3 repeats per pH, then calculate a mean (1)"),
 ("State two safety precautions for this investigation.", "Wear goggles because hydrogen peroxide and buffers can irritate eyes/skin; rinse spills (1)", "Wash hands and clean the bench after handling raw liver (avoid cross-contamination) (1)"),
 ("temperature of the reaction mixture", "keep the mixture in water baths at 10, 20, 30, 40, 50 °C using a buffer of constant pH", "volume of oxygen produced in 60 seconds"),
 ("Explain", "Explain why a buffer solution is used to set the pH rather than simply adding drops of acid or alkali.",
  ["A buffer resists changes in pH (1)", "so the pH stays constant while liver and the products are added / throughout the 60 seconds (1)"],
  "Buffers hold the pH constant during the test.", "B"))

inq(T_SH, "EASY",
 "Students in a PE class want to know how exercise affects heart rate. Volunteers will step up and down on a 30 cm step at a steady rhythm. A partner finds the volunteer's pulse at the wrist and counts the beats for 15 seconds immediately after the stepping stops. The stepping time will be changed between trials.",
 "How does the length of time spent stepping affect a person's pulse rate in beats per minute?",
 "length of time spent stepping (minutes)", "pulse rate (beats per minute)",
 "height of the step; stepping rhythm (steps per minute); same volunteer; time between stopping and counting the pulse",
 ("the time spent stepping increases", "the pulse rate increases", "muscles respire faster and need more oxygen and glucose, so the heart beats faster to deliver them"),
 ("Select the item that is essential for measuring pulse rate in beats per minute. A balance  B stopwatch  C light sensor  D metre rule", "B", "a stopwatch times the 15 s count"),
 ("State a suitable range for the independent variable and say how the volunteer should be treated between trials.",
  "0 to 4 minutes in 1-minute steps (accept any range of at least 4 values, e.g. 1, 2, 3, 4 min) (1)", "Rest until the pulse returns to its resting rate before the next trial, and repeat with several volunteers or at least 3 times (1)"),
 ("State two safety precautions for this investigation.", "Check that volunteers have no health problem such as asthma or heart condition, and let them stop if they feel unwell (1)", "Use a stable, non-slip step with a clear space around it (1)"),
 ("the intensity of exercise (e.g. step height)", "use steps of 10, 20, 30, 40 cm while stepping for the same time and rate", "pulse rate in beats per minute"),
 ("Explain", "Explain why the volunteer should rest until their pulse returns to normal before each new trial.",
  ["Otherwise the pulse would start higher than resting rate / the effect of the previous exercise carries over (1)", "so the results would not show the effect of the time spent stepping alone (accept: unfair test) (1)"],
  "To stop the previous exercise affecting the next result.", "B"))

inq(T_LS, "MEDIUM",
 "A gardener finds that potted plants dry out faster on windy days. A student sets up a potometer with a leafy geranium shoot. As the shoot takes up water, an air bubble moves along a capillary tube, and the student records how far the bubble moves in 5 minutes. A desk fan can be placed at different distances from the shoot.",
 "How does the distance of a fan from a leafy shoot affect the distance an air bubble moves in 5 minutes?",
 "distance of the fan from the shoot (cm)", "distance moved by the bubble in 5 minutes (mm), showing water uptake",
 "same shoot and leaf area; temperature; humidity; light intensity; fan setting",
 ("the fan is placed closer to the shoot (faster air movement at the leaves)", "the bubble moves further in 5 minutes",
  "moving air removes water vapour from around the stomata, which steepens the concentration gradient so more water evaporates and is drawn up the stem (transpiration increases)"),
 ("Select the best way to check that the air speed at the leaves is the same in each repeat at a given distance. A use a thermometer  B use an anemometer  C use a hygrometer  D use a light meter", "B", "an anemometer measures air speed"),
 ("State suitable values of the independent variable and the number of repeats at each value.",
  "Fan at 25, 50, 75 and 100 cm plus a no-fan control (at least 5 conditions) (1)", "At least 3 repeats at each distance, letting the shoot settle for a few minutes first, then a mean (1)"),
 ("State two safety precautions for this investigation.", "Keep water away from the mains-powered fan and sockets (1)", "Cut the shoot with care (use scalpel on a cutting board, cut away from the body) / keep fan guard on (1)"),
 ("light intensity or humidity", "place a lamp at 10, 20, 30, 40 cm from the shoot (or enclose the shoot in a bag with different amounts of damp paper)", "distance moved by the bubble in 5 minutes"),
 ("Explain", "Explain why the shoot is cut and fitted into the potometer under water.",
  ["To prevent air bubbles entering the xylem (air lock) (1)", "because an air lock would block water uptake so the bubble would not show the true transpiration rate (1)"],
  "To stop air entering and blocking the xylem.", "B"))

inq(T_EE, "MEDIUM",
 "In cold countries, road crews spread salt on icy roads. Salty meltwater runs onto verges where wild flowers grow. A class tests the effect of salt on germination. They place 20 mustard seeds on damp cotton wool in each of several Petri dishes and add salt solutions of different concentrations. Dishes are kept in the same warm cupboard and the seeds that have germinated are counted after 5 days.",
 "How does the concentration of salt solution affect the percentage of mustard seeds that germinate after 5 days?",
 "concentration of the salt solution (g per 100 cm³)", "percentage (or number) of seeds germinated after 5 days",
 "number and type of seeds; volume of solution added; temperature; light; same cotton wool",
 ("the concentration of salt solution is increased", "fewer seeds germinate",
  "the salty solution has a lower water concentration than the seed cells, so water leaves or enters the seed more slowly by osmosis and the seed cannot take in the water it needs to start growth"),
 ("Select the most suitable equipment for measuring exactly 10 cm³ of each solution. A 250 cm³ beaker  B 10 cm³ syringe  C 100 cm³ measuring cylinder  D dropper bottle", "B", "small graduated volume gives the best precision"),
 ("State the values of the independent variable you would test and explain why one dish has no salt.",
  "At least 5 concentrations, e.g. 0, 1, 2, 4, 8 g per 100 cm³ (1)", "The 0 g dish (water only) is a control for comparison, to show how many seeds germinate without salt (1)"),
 ("State two safety precautions for this investigation.", "Wash hands after handling seeds and cotton wool; do not eat the seeds (1)", "Wipe up spills to avoid slipping / keep Petri dishes covered to limit mould spores (1)"),
 ("temperature at which the seeds are kept", "place dishes in water baths or incubators at 10, 15, 20, 25, 30 °C with the same solution", "number of seeds germinated after 5 days"),
 ("Explain", "The class repeats the experiment with 3 dishes at each concentration. Explain why this is better than using one dish with 60 seeds.",
  ["Repeats show whether results are reproducible / consistent (1)", "A mean can be calculated and a dish giving an anomalous result (e.g. mould) can be identified without ruining the whole data set (1)"],
  "Separate dishes allow anomalies to be spotted and a mean to be found.", "B"))

inq(T_LS, "HARD",
 "Beetroot cells contain a red pigment inside their vacuoles. A technician wants to find out how heating affects cell membranes. She cuts 1 cm cubes of beetroot, rinses them, and places each cube in 10 cm³ of distilled water in a water bath for 10 minutes. She removes the cube and measures how red the water is using a colorimeter, which gives an absorbance reading in arbitrary units.",
 "How does the temperature of the water bath affect the absorbance of the water around beetroot cubes?",
 "temperature of the water bath (°C)", "absorbance of the water (colorimeter reading, arbitrary units)",
 "size and surface area of the cubes; time in the water bath; volume of distilled water; same beetroot; colorimeter filter",
 ("the temperature of the water bath is raised above about 45 °C", "the water becomes redder (higher absorbance)",
  "heat denatures the proteins in the cell membranes, which makes them leaky, so red pigment diffuses out of the vacuoles into the water"),
 ("Select the best equipment for comparing how red the water is in a way that does not depend on judgement by eye. A ruler  B colorimeter with a blue-green filter  C pH meter  D balance", "B", "gives an objective numerical reading"),
 ("State a suitable range and interval for the independent variable and the number of cubes that should be used at each temperature.",
  "20 °C to 80 °C at 10 °C intervals (at least 6 temperatures) (1)", "At least 3 new cubes at each temperature, with a mean taken (1)"),
 ("State two safety precautions for this investigation.", "Use tongs or heat-proof gloves for hot water bath and cubes (1)", "Cut beetroot on a cutting board with a sharp knife used with care, cutting away from the body (accept: wear an apron to avoid staining) (1)"),
 ("the concentration of ethanol or detergent solution", "place cubes in solutions of 0, 10, 20, 30, 40% ethanol at the same temperature for the same time", "absorbance of the solution"),
 ("Explain", "Explain why the cut cubes are rinsed in distilled water before they are placed in the water baths.",
  ["Cells damaged by cutting leak pigment from the cut surface (1)", "This pigment would add colour to all samples, increasing the absorbance for reasons other than temperature (1)"],
  "To remove pigment from damaged surface cells.", "B"))

inq(T_SH, "EASY",
 "A family notices that bread goes mouldy faster in a kitchen cupboard than in the fridge. A student places identical slices of bread, each with one drop of water, in sealed clear bags and stores them at different temperatures. Each day she places a transparent 1 cm² grid over the bag and counts the squares of the slice that are covered in mould.",
 "How does the storage temperature affect the percentage of the surface of a bread slice covered by mould after 5 days?",
 "storage temperature (°C)", "percentage of the slice surface covered by mould after 5 days",
 "type and size of bread slice; amount of water added; time; light; type of bag",
 ("the storage temperature is increased from 4 °C to 30 °C", "more of the slice is covered by mould",
  "warmer conditions speed up the enzyme-controlled growth and reproduction of fungi (mould) so it spreads faster"),
 ("Select the best way to measure how much of the slice is covered in mould. A weigh the slice  B use a transparent 1 cm² grid  C measure the pH  D use a thermometer", "B", "a grid lets the area covered be counted"),
 ("State at least four storage temperatures you would test and the number of slices needed at each temperature.",
  "At least four temperatures, e.g. 4, 10, 20, 30 °C (1)", "At least 3 slices at each temperature, then a mean (1)"),
 ("State two safety precautions for this investigation.", "Do not open the bags once mould has grown (spores can cause allergies or breathing problems) (1)", "Wash hands after handling bags; dispose of bags sealed (1)"),
 ("humidity or a preservative", "add different amounts of preservative (calcium propanoate) to slices, or different amounts of water to the bags, at the same temperature", "percentage of the slice covered by mould"),
 ("Explain", "Explain why every slice is placed in a sealed bag with the same amount of water.",
  ["Mould needs moisture to grow, so unequal water would change the growth (1)", "Sealing stops spores/moisture entering or leaving, so only temperature differs between slices (1)"],
  "To keep moisture and spore exposure the same.", "B"))

inq(T_EE, "HARD",
 "Farmers use nitrate fertiliser on fields beside a lake. A scientist suspects that run-off causes green algae to multiply. In the lab she fills identical clear flasks with 200 cm³ of lake water and adds different concentrations of dissolved fertiliser. The flasks stand in an incubator with a lamp at 22 °C. After 14 days a light sensor measures the percentage of light that passes through each flask.",
 "How does the concentration of nitrate fertiliser affect the percentage of light passing through lake water containing algae after 14 days?",
 "concentration of nitrate fertiliser (mg per dm³)", "percentage of light transmitted through the flask after 14 days (low value = more algae)",
 "volume of lake water; light intensity; temperature; flask type; same sample of lake water",
 ("the concentration of fertiliser is increased", "the percentage of light transmitted decreases (more algae grow)",
  "nitrates are nutrients that algae use to make proteins, so more nitrates allow faster growth and reproduction, making the water cloudier"),
 ("Select the best equipment for keeping the temperature of all flasks the same. A Bunsen burner  B incubator or thermostatically controlled water bath  C ice bath  D electric fan", "B", "holds a constant set temperature"),
 ("State a suitable range of nitrate concentrations and the number of flasks used at each concentration.",
  "At least 5 values including 0 as a control, e.g. 0, 5, 10, 20, 40 mg per dm³ (1)", "At least 3 flasks at each concentration, then a mean (1)"),
 ("State two safety precautions for this investigation.", "Wear gloves/wash hands because lake water may contain harmful bacteria (1)", "Wear goggles when handling fertiliser; handle glass flasks carefully (1)"),
 ("phosphate concentration or temperature", "add different concentrations of phosphate (or incubate flasks at 10, 15, 20, 25, 30 °C) with fixed nitrate", "percentage of light transmitted after 14 days"),
 ("Explain", "After a time the algae die. Explain what would happen to the concentration of dissolved oxygen in the water.",
  ["Dissolved oxygen would decrease (1)", "Bacteria decompose the dead algae (1)", "by aerobic respiration, which uses up the oxygen (1)"],
  "Oxygen falls as decomposers respire aerobically.", "B"))

inq(T_SH, "MEDIUM",
 "A sports scientist wants to know whether using a phone affects how quickly people react. A volunteer sits with the forearm on a table while a partner holds a 30 cm ruler vertically between the volunteer's thumb and finger. The partner drops the ruler without warning and the volunteer catches it. The distance the ruler falls before it is caught is read from the ruler. The test is done with no distraction and while the volunteer reads text messages.",
 "How does reading text messages affect the distance a ruler falls before a volunteer catches it?",
 "type of distraction (none, music, reading texts)", "distance the ruler falls before it is caught (cm)",
 "same volunteer and hand; same starting position of the ruler; same person dropping it; same environment",
 ("the volunteer is distracted by reading text messages", "the ruler falls further before it is caught (slower reaction)",
  "the brain has to process two tasks at once, so the nerve impulse from the eyes is processed and the signal to the hand muscles is sent more slowly"),
 ("Select the best equipment for measuring the distance fallen as precisely as possible. A metre rule in cm  B 30 cm ruler marked in mm  C measuring tape  D stopwatch", "B", "reads to the nearest mm and is the item being dropped"),
 ("State the conditions you would test and the number of trials for each condition.",
  "At least two conditions: no distraction (control) and reading texts (a third such as music is acceptable) (1)", "At least 10 drops per condition (or several volunteers), then a mean (1)"),
 ("State two safety precautions for this investigation.", "Keep music/phone volume at a safe level (1)", "Sit on a stable chair with space around, and keep the ruler drop clear of feet or other people (1)"),
 ("practice (number of attempts) or age of volunteer", "give the same volunteer 1 to 10 attempts in a row, or test volunteers aged 12 to 60", "distance the ruler falls (cm)"),
 ("Explain", "Explain why the partner should drop the ruler at random times rather than counting down.",
  ["So that the volunteer cannot anticipate the drop (1)", "Anticipation would give a shorter distance than the true reaction time, so results would not show the effect of the distraction (1)"],
  "To prevent anticipation affecting the result.", "B"))

inq(T_EE, "EASY",
 "Woodlice are often found under logs and stones. A class builds a choice chamber, a plastic dish divided into two halves with a lid. One half has damp filter paper and the other half has dry filter paper. The students place 10 woodlice in the middle and count how many are on each side every minute for 10 minutes.",
 "Do woodlice prefer damp conditions or dry conditions?",
 "humidity of the side of the chamber (damp or dry)", "number of woodlice on each side of the chamber",
 "temperature; light level on both sides; number of woodlice; species of woodlouse; time",
 ("woodlice are given a choice between damp and dry surfaces", "more woodlice are found on the damp side",
  "woodlice lose water easily through their body surface and risk drying out, so they move to where evaporation is slower"),
 ("Select the best way to keep the light level the same on both sides. A cover the whole chamber with a black card lid  B use a clear lid  C shine a lamp on one side  D put a mirror over one side", "A", "a dark lid gives the same light on both sides"),
 ("Describe how the number of woodlice and number of trials should be chosen to make the results reliable.",
  "Use about 10 woodlice and count them at fixed times (every minute for 10 minutes) (1)", "Repeat the whole experiment at least 3 times with new woodlice and calculate the mean number on each side (1)", "Describe"),
 ("Outline two ways to treat the woodlice responsibly and safely.", "Wash hands after handling woodlice; handle gently with a soft brush (1)", "Keep the test short and return the woodlice to where they were found afterwards (1)"),
 ("light intensity (dark or light side)", "cover half the lid with black card and half clear, keeping humidity the same on both sides", "number of woodlice on each side"),
 ("Explain", "In some trials the students swap the damp and dry sides. Explain why.",
  ["So that the result is not caused by the position of the dish, for example tilt, draught or light from a window (1)", "so that any preference can be linked to humidity only (1)"],
  "To show the choice is due to humidity, not position.", "B"))

# =========================== B-INQUIRY: CHEMISTRY ===========================
inq(T_CC, "MEDIUM",
 "People take antacid tablets to relieve indigestion caused by too much hydrochloric acid in the stomach. A student wants to compare how much acid three brands of tablet can neutralise. She crushes one tablet, mixes it with 50 cm³ of water and adds a few drops of universal indicator. She then adds 0.10 mol/dm³ hydrochloric acid from a burette until the indicator turns green.",
 "How does the brand of antacid tablet affect the volume of hydrochloric acid needed to neutralise it?",
 "brand of antacid tablet", "volume of hydrochloric acid needed to turn the indicator green (cm³)",
 "mass of tablet; how finely it is crushed; volume of water; volume of indicator; concentration of the acid; temperature",
 ("a brand of tablet contains a greater mass of active base (such as magnesium hydroxide)", "a larger volume of acid is needed to neutralise it",
  "more base particles are present, and each reacts with hydrogen ions from the acid, so more acid is needed before the mixture becomes neutral"),
 ("Select the best equipment for adding the acid a little at a time and reading the volume used. A measuring cylinder  B burette  C beaker  D teat dropper without markings", "B", "gives precise volume readings during addition"),
 ("State how many brands and tablets you would test and how you would decide when the results are good enough to use.",
  "At least 3 brands, with at least 3 tablets (titrations) of each brand (1)", "Repeat until two results agree within 0.1 cm³ (concordant), then take the mean (1)"),
 ("State two safety precautions for this investigation.", "Wear goggles because dilute hydrochloric acid and indicator can irritate the eyes (1)", "Do not taste tablets or eat in the lab; clamp the burette securely and wipe spills (1)"),
 ("temperature, or time allowed for the tablet to react", "keep the acid and tablet mixture at 10, 20, 30, 40 °C in a water bath", "volume of acid needed to reach neutrality"),
 ("Describe", "Describe how the student will know the neutral end-point has been reached and how she should read the burette.",
  ["The indicator turns green (from purple/blue in alkaline conditions) and stays green after swirling (1)", "Read the bottom of the meniscus at eye level, to the nearest 0.05 cm³ (accept 0.1 cm³) (1)"],
  "Indicator turns green; read the meniscus at eye level.", "B"))

inq(T_MP, "EASY",
 "A village wants a cheap filter for muddy river water. A student makes model filters from plastic bottles with the neck pointing downwards, filling each with a different depth of sand on a plug of cotton wool. She pours 200 cm³ of muddy water through each filter. She tests how clear the filtered water is by pouring it into a turbidity tube until a black cross at the bottom can no longer be seen, then measuring the depth of water in the tube.",
 "How does the depth of sand in a filter affect the clarity of filtered muddy water?",
 "depth of sand in the filter (cm)", "depth of filtered water in the turbidity tube when the cross disappears (cm); a greater depth means clearer water",
 "volume of muddy water poured through; mud concentration; type and grain size of sand; type of bottle",
 ("the depth of sand in the filter is increased", "the filtered water is clearer (a greater depth of water is needed before the cross vanishes)",
  "there are more small gaps between sand grains in a deeper layer, so more mud particles are trapped"),
 ("Select the best equipment for measuring the depth of water in the turbidity tube. A ruler or metre rule  B thermometer  C stopwatch  D balance", "A", "gives the depth directly"),
 ("State a suitable range for the independent variable and the number of filters you would make for each depth.",
  "At least 4 depths such as 2, 4, 6, 8 cm (1)", "At least 3 filters at each depth, using fresh sand each time, then the mean (1)"),
 ("State two safety precautions for this investigation.", "Do not drink the filtered water, as it is not safe (1)", "Wash hands after handling muddy water; wipe spills; teacher cuts the bottles (accept: wear gloves) (1)"),
 ("grain size of the sand, or adding a charcoal layer", "use sand sieved to 0.2, 0.5, 1.0, 2.0 mm grains at the same depth", "depth of water at which the cross disappears"),
 ("Explain", "The muddy water is stirred just before each 200 cm³ portion is poured. Explain why.",
  ["Mud settles to the bottom of the container over time (1)", "so each portion would otherwise contain a different mud concentration, making it an unfair test (1)"],
  "Stirring keeps the mud concentration the same.", "B"))

inq(T_CC, "EASY",
 "A student reacts marble chips (calcium carbonate) with dilute hydrochloric acid and collects the carbon dioxide gas in a gas syringe. She wants to know whether the size of the marble pieces changes how quickly the gas is made. She uses 5 g of marble each time in three forms: large chips, small chips and powder, and records the gas volume after 60 seconds.",
 "How does the size of the marble pieces affect the volume of carbon dioxide made in 60 seconds?",
 "size of the marble pieces (large chips, small chips, powder)", "volume of carbon dioxide collected in 60 seconds (cm³)",
 "mass of marble; volume of acid; concentration of acid; temperature",
 ("smaller pieces of marble are used", "more gas is collected in 60 seconds (the reaction is faster)",
  "smaller pieces have a larger surface area exposed to the acid, so there are more frequent collisions between acid and marble particles"),
 ("Select the best equipment to collect and measure carbon dioxide gas. A 100 cm³ gas syringe  B thermometer  C filter funnel  D balance", "A", "measures gas volume directly"),
 ("State the number of particle sizes you would test and the number of repeats.",
  "At least 3 sizes (large, small and powder) (1)", "At least 3 repeats for each size and a mean calculated (1)"),
 ("State two safety precautions for this investigation.", "Wear goggles because acid can irritate the eyes (1)", "Avoid breathing in marble powder / do not put a bung on tightly without a gas syringe (accept: wipe spills, keep the flask steady) (1)"),
 ("concentration of the acid", "use 0.5, 1.0, 1.5, 2.0 mol/dm³ acid with the same size chips", "volume of gas in 60 seconds"),
 ("Describe", "Describe how the same apparatus could be used to find the rate of reaction rather than just the total volume.",
  ["Record the gas volume at regular time intervals, for example every 10 seconds, using a stopwatch (1)", "Rate = change in volume ÷ time (accept: gradient of a volume-time graph) (1)"],
  "Record volume at regular intervals; rate = volume ÷ time.", "B"))

inq(T_CC, "MEDIUM",
 "Cars rust faster in coastal towns and in places where salt is spread on roads. A student places identical iron nails in test tubes, each containing 20 cm³ of water with a different mass of salt dissolved in it, and leaves the tubes in a rack for one week. She then estimates the percentage of the surface of each nail covered in orange-brown rust by placing it over a transparent 1 mm grid.",
 "How does the concentration of salt in water affect the percentage of an iron nail's surface that rusts in one week?",
 "concentration of salt in the water (g per 100 cm³)", "percentage of the nail's surface covered in rust after one week",
 "type and size of the nail; volume of solution; temperature; time; exposure to air",
 ("the concentration of salt is increased", "more of the nail's surface is covered in rust",
  "dissolved ions make the water a better conductor so iron reacts faster with oxygen and water (corrosion is faster)"),
 ("Select the equipment needed to prepare 20 cm³ solutions containing known masses of salt. A balance and measuring cylinder  B thermometer and stopwatch  C ruler and pH meter  D burette and filter paper", "A", "balance gives mass of salt, cylinder gives volume of water"),
 ("State a suitable range of salt concentrations and the number of nails for each.",
  "At least 5 values including 0, e.g. 0, 1, 2, 4, 8 g per 100 cm³ (1)", "At least 3 nails at each concentration, then a mean (1)"),
 ("State two safety precautions for this investigation.", "Test tubes are glass: keep in a rack and handle carefully (1)", "Wash hands after handling rusty nails / wear goggles when making solutions (1)"),
 ("temperature or a protective coating", "keep tubes at 5, 15, 25, 35 °C, or coat nails with paint, oil, zinc", "percentage of surface covered with rust after one week"),
 ("Explain", "The student also includes a tube of boiled water with a layer of oil on top. Explain what this tube is designed to show.",
  ["Boiling removes dissolved oxygen (1)", "The oil stops oxygen from dissolving again (1)", "If the nail does not rust, oxygen is needed for rusting (1)"],
  "Shows that oxygen is needed for rusting.", "B"))

inq(T_MP, "EASY",
 "A cafe worker notices that sugar dissolves more quickly in hot tea than in iced tea. A student tests this by stirring one sugar cube (4 g) into 100 cm³ of water at different temperatures. She times how long it takes until no solid can be seen.",
 "How does the temperature of water affect the time for a sugar cube to dissolve?",
 "temperature of the water (°C)", "time taken for the sugar cube to dissolve (s)",
 "mass and size of the sugar cube; volume of water; stirring speed; same type of sugar",
 ("the water temperature increases", "the time to dissolve decreases",
  "particles have more kinetic energy, so water particles collide with the sugar more often and with more energy, pulling sugar particles away faster"),
 ("Select the best equipment to hold and check the water at each temperature. A digital thermometer and a water bath  B pH meter  C light gate  D balance only", "A", "controls and measures the temperature"),
 ("State a suitable range for the independent variable and the number of repeats.",
  "10 °C to 70 °C in 20 °C intervals (at least four temperatures) (1)", "At least 3 repeats at each temperature and a mean (1)"),
 ("State two safety precautions for this investigation.", "Hot water can scald: use heat-proof gloves and pour carefully (1)", "Wipe spills (sugar makes floor sticky/slippery) / do not drink the solution in the lab (1)"),
 ("stirring speed or particle size of the sugar", "stir at 0, 30, 60, 90 stirs per minute, or use granulated sugar, sugar lumps and icing sugar", "time to dissolve"),
 ("Explain", "Explain why stirring should be done at the same steady rate in every trial.",
  ["Stirring brings fresh water into contact with the sugar and speeds dissolving (1)", "so a different rate would change the time and make it unfair/not just due to temperature (1)"],
  "Stirring affects dissolving time, so it must be controlled.", "B"))

inq(T_CC, "HARD",
 "Disposable hand warmers contain iron powder, salt and water, which react with oxygen from the air and release heat. A student wants to find how the mass of iron powder affects the highest temperature reached. She mixes iron powder with 2 g of salt and 5 cm³ of water in a polystyrene cup with a lid that has a small hole for the thermometer and a gap for air. She stirs and records the temperature every 30 seconds for 10 minutes.",
 "How does the mass of iron powder affect the maximum temperature rise of the hand warmer mixture?",
 "mass of iron powder (g)", "maximum temperature rise of the mixture (°C)",
 "mass of salt; volume of water; starting temperature; same cup and lid; stirring; particle size of iron",
 ("the mass of iron powder is increased (up to 5 g)", "the maximum temperature rise is greater",
  "more iron reacts with oxygen (rusts) in an exothermic reaction, releasing more energy to the surroundings and the same mass of water"),
 ("Select the best equipment for weighing 1 to 5 g of iron powder. A balance reading to 0.01 g  B kitchen scale reading to 10 g  C measuring cylinder  D spring balance", "A", "gives precision for small masses"),
 ("State a suitable range of masses and the number of repeats you would carry out.",
  "At least 5 values such as 1, 2, 3, 4, 5 g (1)", "At least 3 repeats for each mass, then a mean of the maximum temperature rise (1)"),
 ("State two safety precautions for this investigation.", "Fine iron powder can ignite/is a hazard: keep away from flames and avoid breathing it in (1)", "The mixture may get hot: do not touch it directly; wear goggles (1)"),
 ("amount of salt, or particle size of the iron", "use 0, 1, 2, 3, 4 g of salt, or iron filings and iron powder", "maximum temperature rise"),
 ("Explain", "Explain why a polystyrene cup with a lid is used instead of a metal can.",
  ["Polystyrene is a poor conductor (insulator) so less heat is lost to the surroundings (1)", "so the temperature rise is closer to the energy released by the reaction, giving more valid results (1)"],
  "Polystyrene insulates so less energy is lost.", "B"))

inq(T_SH, "HARD",
 "Fruit juice labels often claim to be 'high in vitamin C'. A food laboratory compares samples of orange juice using DCPIP, a blue dye that vitamin C turns colourless. A technician places 1.0 cm³ of DCPIP solution in a test tube and adds juice drop by drop from a 1 cm³ syringe, shaking after each drop, until the blue colour just disappears. The juice has been stored in an open jug for different numbers of days.",
 "How does the number of days that orange juice has been stored open affect the volume of juice needed to decolourise 1.0 cm³ of DCPIP?",
 "number of days the juice has been stored open", "volume of juice needed to turn 1.0 cm³ of DCPIP colourless (cm³)",
 "volume and concentration of DCPIP; temperature; the juice brand/batch; storage conditions; size of drops",
 ("the juice is stored open for more days", "a larger volume of juice is needed to decolourise the DCPIP",
  "vitamin C in the juice is oxidised by oxygen from the air, so there is a lower concentration of vitamin C and more juice is needed to react with the same amount of DCPIP"),
 ("Select the best equipment for adding the juice and measuring the volume used. A 1 cm³ graduated syringe  B 100 cm³ measuring cylinder  C beaker  D unmarked dropper", "A", "small graduated volumes give precise measurement"),
 ("State a suitable range for the independent variable and describe how results should be checked for consistency.",
  "At least 5 values, e.g. 0, 1, 2, 3, 4 days (1)", "Repeat the test at least 3 times for each age of juice until the volumes agree within 0.1 cm³, then calculate a mean (1)"),
 ("State two safety precautions for this investigation.", "Wear goggles and gloves: DCPIP can stain and irritate (1)", "Do not drink juice samples or taste in the lab; wash hands (1)"),
 ("storage temperature, or type of fruit juice", "store juice at 4, 10, 20, 30 °C for the same time, or test different juices", "volume of juice needed to decolourise 1.0 cm³ DCPIP"),
 ("Suggest", "Orange juice is slightly cloudy and orange. Suggest one reason why the end-point may be hard to judge, and one way to improve this.",
  ["Orange colour/cloudiness hides the blue-to-colourless change (1)", "Use a white tile or white background, dilute the juice slightly, filter the juice, or have the same person judge the end-point each time (1)"],
  "Juice colour masks the end-point; use a white background or filter.", "B"))

inq(T_CC, "MEDIUM",
 "In a school lab, a 3 cm strip of magnesium ribbon is dropped into 25 cm³ of dilute hydrochloric acid. It reacts and gives off hydrogen gas. A student wants to find out how the concentration of the acid changes the time taken for the ribbon to disappear completely. She has 1.0 mol/dm³ acid and distilled water to prepare weaker solutions.",
 "How does the concentration of hydrochloric acid affect the time taken for magnesium ribbon to react completely?",
 "concentration of hydrochloric acid (mol/dm³)", "time taken for the magnesium ribbon to disappear (s)",
 "length/mass of magnesium; volume of acid; temperature; surface area of the ribbon",
 ("the concentration of the acid is increased", "the magnesium disappears in a shorter time",
  "there are more acid particles in the same volume, so collisions with magnesium atoms are more frequent and the reaction is faster"),
 ("Select the best equipment for preparing 25 cm³ of 0.50 mol/dm³ acid from 1.0 mol/dm³ acid and water. A measuring cylinders or pipette/burette for the acid and the water  B balance  C thermometer  D filter funnel", "A", "diluting needs accurate volumes of acid and water"),
 ("State a suitable range of concentrations and the number of repeats.",
  "At least 5 values, e.g. 0.2, 0.4, 0.6, 0.8, 1.0 mol/dm³ (1)", "At least 3 repeats at each concentration, then a mean time (1)"),
 ("State two safety precautions for this investigation.", "Hydrogen is flammable: no naked flames (1)", "Wear goggles because acid can irritate and magnesium reaction can spit (1)"),
 ("temperature of the acid", "use a water bath at 20, 30, 40, 50 °C with acid of the same concentration", "time for the magnesium to disappear"),
 ("Explain", "The student cleans each ribbon with sandpaper before use. Explain why this is necessary.",
  ["The ribbon has a layer of magnesium oxide on its surface (1)", "which would delay the reaction starting / stop the acid from reaching the metal, adding an uncontrolled variable (1)"],
  "Removes the oxide layer that would delay reaction.", "B"))

inq(T_WL, "HARD",
 "Sports drinks contain dissolved salts that let the liquid conduct electricity. A student prepares sodium chloride solutions of different concentrations. She places two graphite electrodes 2 cm apart and 3 cm deep in 100 cm³ of each solution, connects them to a 6 V d.c. supply in series with an ammeter, and reads the current after 10 seconds.",
 "How does the concentration of sodium chloride solution affect the current that flows through it?",
 "concentration of sodium chloride solution (mol/dm³)", "current in the ammeter (mA)",
 "potential difference of the supply; distance between and depth of electrodes; temperature; volume of solution; same electrodes",
 ("the concentration of sodium chloride is increased", "the current increases",
  "a more concentrated solution has more mobile ions (Na+ and Cl-) per unit volume, so more charge is carried each second"),
 ("Select the correct way to measure the current. A voltmeter in parallel with the solution  B ammeter in series with the electrodes and supply  C balance under the beaker  D thermometer in the solution", "B", "current is measured with an ammeter in series"),
 ("State a suitable range of concentrations and what should be done to the electrodes between readings.",
  "At least 5 values including distilled water, e.g. 0, 0.1, 0.2, 0.4, 0.8 mol/dm³ (1)", "Rinse electrodes in distilled water and dry between solutions; repeat each solution 3 times and take a mean (1)"),
 ("State two safety precautions for this investigation.", "Use only the low-voltage supply and keep it away from water/mains (1)", "Keep readings short and work in a ventilated area because electrolysis can release chlorine gas (accept: wear goggles) (1)"),
 ("distance between electrodes, or temperature", "move electrodes 1, 2, 3, 4 cm apart, or warm solution to 20, 30, 40, 50 °C", "current in mA"),
 ("Explain", "Graphite electrodes are used rather than copper. Explain why.",
  ["Graphite is inert (unreactive) and conducts (1)", "Copper electrodes could react or dissolve and add extra ions to the solution, changing the current for reasons other than concentration (1)"],
  "Graphite is inert, so it does not change the solution.", "B"))

inq(T_MP, "MEDIUM",
 "Hard water contains dissolved calcium and magnesium ions, which react with soap to form a scum. A student compares water samples from five towns. She adds soap solution from a burette, 1 cm³ at a time, to 25 cm³ of each sample in a stoppered bottle, and shakes the bottle for 10 seconds after each addition. She records the volume of soap needed to get a lather lasting 30 seconds.",
 "How does the source of the water sample affect the volume of soap solution needed to make a lasting lather?",
 "source (hardness) of the water sample", "volume of soap solution needed for a lasting lather (cm³)",
 "volume of water sample; concentration of soap solution; amount and time of shaking; temperature; same bottle",
 ("a water sample contains more dissolved calcium ions (is harder)", "more soap solution is needed to make a lasting lather",
  "calcium ions react with soap to form insoluble scum, so the lather can form only once these ions have been used up"),
 ("Select the best equipment for adding soap solution 1 cm³ at a time. A 25 cm³ burette  B 250 cm³ beaker  C 100 cm³ measuring cylinder  D spatula", "A", "gives measured small volumes"),
 ("State what samples you would use for comparison and the number of repeats.",
  "The five samples plus distilled water as a soft-water comparison (1)", "At least 3 repeats for each sample, then a mean (1)"),
 ("State two safety precautions for this investigation.", "Wear goggles because soap solution can irritate the eyes (1)", "Wipe up spills to prevent slipping / wash hands after use (1)"),
 ("boiling the water, or adding washing soda", "boil samples for 0, 5, 10, 15 minutes before testing, or add 0, 0.5, 1.0, 1.5 g of washing soda", "volume of soap solution needed"),
 ("Describe", "Describe how the student can decide, in a way that is the same for every sample, that the lather has 'lasted'.",
  ["Use a stopwatch to check that the lather remains for 30 seconds (1)", "Use a consistent measure of lather, such as a layer of bubbles at least 1 cm deep measured with a ruler (1)"],
  "Time lather for 30 s; use a set lather depth.", "B"))

inq(T_CC, "EASY",
 "Red cabbage juice changes colour in acidic and alkaline solutions. A student makes an indicator by boiling chopped red cabbage in water and filtering the liquid when cool. She adds 2 cm³ of the indicator to 10 cm³ of each of six household liquids (lemon juice, vinegar, tap water, baking soda solution, shampoo and soapy water) and records the colour in each.",
 "How does the type of household liquid affect the colour of red cabbage indicator?",
 "type of household liquid (its pH)", "colour of the indicator",
 "volume of indicator; volume of liquid; same batch of indicator; temperature",
 ("a liquid is acidic", "the cabbage indicator turns red or pink",
  "hydrogen ions from the acid change the structure of the pigment (anthocyanin), which changes the colour it reflects"),
 ("Select the best equipment for finding the actual pH of each liquid. A pH meter or universal indicator paper  B thermometer  C balance  D ruler", "A", "gives pH values"),
 ("State what range of liquids you would test and the number of repeats.",
  "At least 3 acids and 3 alkalis/neutral liquids to cover a range of pH (1)", "At least 3 samples of each liquid (new samples) and compare the colours (1)"),
 ("State two safety precautions for this investigation.", "Wear goggles because some liquids are irritants (1)", "Hot water used to make the indicator can scald: use care; do not taste (1)"),
 ("pH of rain or soil samples, or an indicator from another plant", "use beetroot or blackcurrant indicator, or test soil/rain samples", "colour of the indicator"),
 ("Explain", "The same volume of indicator is added to each liquid. Explain why this is important.",
  ["The depth of colour depends on the amount of indicator (1)", "so unequal amounts would make colours hard to compare / change the colour for reasons other than pH (1)"],
  "Keeps colour intensity comparable.", "B"))

# =========================== B-INQUIRY: PHYSICS ===========================
inq(T_EN, "EASY",
 "A cafe owner wants to keep drinks hot for longer. A student fills identical metal cups with 200 cm³ of water at 80 °C. She wraps each cup in a different material (cotton wool, newspaper, bubble wrap or aluminium foil) and leaves one cup unwrapped. She records the temperature of each cup after 10 minutes.",
 "How does the type of wrapping material affect the temperature of the water in a cup after 10 minutes?",
 "type of wrapping material", "temperature of the water after 10 minutes (°C)",
 "starting temperature; volume of water; thickness of the wrapping; type of cup; room temperature; lid",
 ("a cup is wrapped in cotton wool", "the water cools the least (is hottest after 10 minutes)",
  "cotton wool traps air, which is a poor conductor, so less thermal energy is lost by conduction and convection"),
 ("Select the best thermometer for measuring the water temperature to the nearest 0.1 °C. A digital thermometer -10 to 110 °C  B clinical thermometer 35 to 42 °C  C light sensor  D newton meter", "A", "suitable range and precision"),
 ("State a suitable number of conditions to test and the number of repeats.",
  "At least 4 materials plus an unwrapped control cup (1)", "At least 3 repeats for each material and a mean (1)"),
 ("State two safety precautions for this investigation.", "Water at 80 °C can scald: pour carefully and use heat-proof gloves (1)", "Wipe up spills to prevent slipping; keep kettle cord away from walkways (1)"),
 ("thickness of the insulation (number of layers)", "wrap cups in 1, 2, 3, 4 layers of the same material", "temperature after 10 minutes"),
 ("Explain", "Explain why every cup should be fitted with a lid.",
  ["A lid reduces heat loss by evaporation and convection from the surface (1)", "so that the wrapping is the only thing that differs between cups / a fair test (1)"],
  "Lid reduces heat loss that would differ.", "B"))

inq(T_WL, "MEDIUM",
 "A school wants to power a small garden fountain using a solar cell. In a dark room, a student connects a solar cell to a voltmeter and shines a 60 W lamp onto it from different distances. The cell faces the lamp directly in each test. She reads the voltage produced.",
 "How does the distance between a lamp and a solar cell affect the voltage produced?",
 "distance between the lamp and the solar cell (cm)", "voltage produced by the solar cell (V)",
 "same lamp (power); angle of the cell; room darkness; same cell; temperature",
 ("the distance from the lamp to the solar cell is increased", "the voltage produced decreases",
  "light spreads over a larger area as it travels, so lower light intensity (fewer photons per second) reaches the cell, and less energy is transferred to electricity"),
 ("Select the instrument that would check the light intensity at the cell at each distance. A light meter (lux meter)  B voltmeter  C thermometer  D stopwatch", "A", "measures light intensity"),
 ("State a suitable set of distances and the number of repeats.",
  "At least 5 distances such as 10, 20, 30, 40, 50 cm measured from the lamp to the cell (1)", "At least 3 readings at each distance, then a mean (1)"),
 ("State two safety precautions for this investigation.", "The lamp becomes hot: do not touch it and let it cool before moving (1)", "Keep wires/mains away from water and do not look directly at the bright lamp (1)"),
 ("angle of the cell to the lamp", "tilt the cell at 0, 15, 30, 45, 60° with the lamp 30 cm away", "voltage produced"),
 ("Explain", "The experiment is carried out in a dark room. Explain why.",
  ["Light from windows or other sources would also fall on the cell (1)", "which would add to the voltage and hide the effect of the lamp's distance (1)"],
  "Other light would affect the voltage.", "B"))

inq(T_FM, "EASY",
 "In an old clock tower, a long pendulum swings once every few seconds. A student builds a model pendulum using string tied to a small metal ball hung from a clamp. She pulls the ball back a small angle, releases it and times 10 complete swings with a stopwatch. She wants to find out whether the length of the string affects the time for one swing.",
 "How does the length of a pendulum affect the time taken for one complete swing?",
 "length of the pendulum string (cm)", "time for one complete swing (period, s)",
 "mass of the ball; angle the ball is released from; same ball and string; same stopwatch",
 ("the length of the pendulum is increased", "the time for one swing increases",
  "the ball travels along a longer path and accelerates more slowly along the arc, so each swing takes longer"),
 ("Select the best way to reduce the error caused by human reaction time when timing. A time 1 swing  B time 10 swings and divide by 10  C use a bigger release angle  D use a heavier ball", "B", "the reaction-time error is shared between 10 swings"),
 ("State a suitable set of lengths and the number of repeats.",
  "At least 5 lengths such as 20, 40, 60, 80, 100 cm (1)", "Time each length at least 3 times (10 swings each) and take a mean (1)"),
 ("State two safety precautions for this investigation.", "Fix the clamp and stand firmly so they do not topple (1)", "Keep people and faces away from the swinging ball / avoid trip hazards (1)"),
 ("mass of the ball", "use balls or added masses of 20, 40, 60, 80 g on the same length", "time for 10 swings"),
 ("Explain", "Explain why the ball should be released from the same small angle each time.",
  ["The release angle is a variable that can change the time of swing (1)", "so it must be controlled for a fair test of length alone (accept: a small angle keeps the string from going slack) (1)"],
  "Angle must be controlled.", "B"))

inq(T_FM, "EASY",
 "A toy company tests how far a toy car rolls along a flat floor after it leaves a ramp. A student makes a ramp from a smooth board, raises one end using books, and releases the car from the top without pushing it. She measures how far the car travels along the floor from the bottom of the ramp until it stops.",
 "How does the height of the ramp affect the distance a toy car rolls along the floor?",
 "height of the ramp (cm)", "distance travelled by the car along the floor (cm)",
 "mass of the car; release point on the ramp; surface of the floor; same ramp length",
 ("the ramp is made higher", "the car rolls further along the floor",
  "the car has more gravitational potential energy at the top, so it has more kinetic energy at the bottom, and it takes a longer distance for friction to remove it"),
 ("Select the best equipment for measuring the distance rolled along the floor. A tape measure or metre rule  B protractor  C stopwatch  D newton meter", "A", "measures length"),
 ("State a suitable set of ramp heights and the number of repeats.",
  "At least 5 heights such as 5, 10, 15, 20, 25 cm (1)", "At least 3 runs for each height, then a mean (1)"),
 ("State two safety precautions for this investigation.", "Stack the books securely so they do not fall (1)", "Keep the floor path clear to avoid tripping and keep feet away from the cars' route (1)"),
 ("mass of the car", "add 10, 20, 30, 40 g to the car using modelling clay at the same height", "distance rolled"),
 ("Explain", "Explain why the car is released rather than pushed down the ramp.",
  ["Releasing it gives zero starting speed each time (1)", "A push would add an uncontrolled energy input that differs each time (1)"],
  "A push would be inconsistent.", "B"))

inq(T_WL, "MEDIUM",
 "A technician designing a heating element wants to know how the length of nichrome wire affects its resistance. A student connects a length of wire in series with a 3 V supply and an ammeter and connects a voltmeter across the wire. She moves a crocodile clip along the wire to change the length in the circuit and calculates resistance using R = V ÷ I.",
 "How does the length of a nichrome wire affect its resistance?",
 "length of the wire in the circuit (cm)", "resistance of the wire (Ω), calculated from voltage and current",
 "same wire material and thickness; temperature of the wire; potential difference of the supply",
 ("the length of the wire is increased", "the resistance increases (in direct proportion)",
  "electrons collide with more metal ions along a longer wire, so it is harder for charge to flow"),
 ("Select how the voltmeter should be connected. A in series with the wire  B in parallel across the wire  C in series with the ammeter  D in parallel across the lamp only", "B", "a voltmeter is connected across (in parallel with) the component"),
 ("State a suitable set of lengths and the number of repeats.",
  "At least 5 lengths, e.g. 20, 40, 60, 80, 100 cm (1)", "Repeat the readings for each length at least 3 times and take a mean resistance (1)"),
 ("State two safety precautions for this investigation.", "The wire may become hot: switch off between readings and do not touch it (1)", "Check connections and keep water away from the circuit (accept: use low voltage only) (1)"),
 ("thickness (diameter) of the wire", "use wires of the same length and material with diameters of 0.2, 0.4, 0.6, 0.8 mm", "resistance (V ÷ I)"),
 ("Explain", "The circuit is switched off between readings. Explain why.",
  ["The current heats the wire (1)", "and the resistance of a metal wire increases as its temperature rises, so results would not be only due to length (1)"],
  "Heating changes the resistance.", "B"))

inq(T_EN, "MEDIUM",
 "Outdoor water tanks in hot countries are often painted white. A student wonders whether the colour of a surface affects how quickly a hot object loses thermal energy. She fills four identical metal cans, painted matt black, matt white, shiny silver and left unpainted, with 250 cm³ of water at 90 °C and puts them in a draught-free room. A temperature probe connected to a data logger records the temperature of each can every minute for 15 minutes.",
 "How does the colour or finish of the surface of a can affect the temperature fall of hot water in 15 minutes?",
 "colour/finish of the surface of the can", "temperature fall of the water in 15 minutes (°C)",
 "starting temperature; volume of water; size and material of the can; position in the room; lid",
 ("the can has a matt black surface", "the water cools fastest",
  "dark matt surfaces are the best emitters of infrared radiation, so thermal energy is radiated away faster"),
 ("Select the best equipment for recording the temperature each minute without relying on reading the thermometer by eye. A data logger with a temperature probe  B stopwatch only  C measuring cylinder  D newton meter", "A", "records readings automatically"),
 ("State the surfaces you would test and the number of repeats.",
  "At least 3 different surfaces, e.g. matt black, matt white, shiny silver, (plus unpainted) (1)", "At least 3 repeats for each surface and a mean fall in temperature (1)"),
 ("State two safety precautions for this investigation.", "Hot water at 90 °C can scald: pour carefully, use heat-proof gloves (1)", "Keep the kettle's flex tidy; wipe up spills to avoid slips (1)"),
 ("the volume of water or the shape of the can", "use 100, 200, 300, 400 cm³ of water in identical cans", "temperature fall after 15 minutes"),
 ("Explain", "All cans must be placed in the same part of the room. Explain why.",
  ["Draughts, sunlight or nearby heaters would affect the cooling differently in different places (1)", "so heat loss would differ for reasons other than surface colour (1)"],
  "Location affects the heat loss.", "B"))

inq(T_EN, "HARD",
 "A sports equipment company tests a new basketball. A technician drops the ball from different heights onto a hard floor beside a metre rule fixed to a wall. She films the bounce with a camera on a tripod and finds the highest point of the first bounce by viewing the video frame by frame.",
 "How does the height from which a basketball is dropped affect the height of its first bounce?",
 "drop height (m)", "rebound height of the first bounce (m)",
 "the same ball; air pressure in the ball; same floor; position of the camera; way the ball is released",
 ("the drop height is increased", "the rebound height increases",
  "the ball has more gravitational potential energy at a greater height, so it has more kinetic energy on impact and returns more energy to the bounce, though some is always lost as thermal energy and sound"),
 ("Select the best way to read the rebound height accurately. A look at the ball by eye from above  B film at the height of the bounce and view frame by frame with a metre rule in the image  C use a light sensor  D use a stopwatch", "B", "removes parallax and speeds of the bounce"),
 ("State a suitable range of drop heights and the number of drops.",
  "At least 5 heights such as 0.5, 1.0, 1.5, 2.0, 2.5 m (1)", "At least 3 drops from each height and a mean rebound (1)"),
 ("State two safety precautions for this investigation.", "Clear the floor area so nobody trips on rolling balls (1)", "Use a stable step/platform (not a chair) when releasing from height and keep bystanders away (1)"),
 ("the type of floor surface, or the air pressure in the ball", "drop on wood, carpet, concrete, rubber mat, or use pressures 40, 50, 60, 70 kPa", "rebound height"),
 ("Explain", "The rebound height is always lower than the drop height. Explain why in terms of energy.",
  ["Not all of the kinetic energy is returned as elastic energy of the ball (1)", "Some is transferred to thermal energy in the ball and floor and sound (1)", "Total energy is conserved, but less is available as gravitational potential energy on the way up (1)"],
  "Energy is transferred to heat and sound.", "B"))

inq(T_WL, "HARD",
 "A music studio wants cheap soundproofing. A student places a small speaker playing a steady 500 Hz tone, produced by a signal generator, inside a cardboard box. She lines all inside faces with foam of different thicknesses. She measures the sound level in decibels (dB) with a sound-level meter held 30 cm from the box in a quiet room.",
 "How does the thickness of the foam lining affect the sound level measured outside the box?",
 "thickness of the foam lining (cm)", "sound level outside the box (dB)",
 "frequency and amplitude of the signal; distance of the meter; same box; background noise; position of the speaker",
 ("the thickness of the foam lining is increased", "the sound level outside the box decreases",
  "more sound energy is absorbed (changed to thermal energy) in the trapped air and foam, so less is transmitted through the walls of the box"),
 ("Select the best way to keep the sound produced the same in every trial. A a phone playing music  B signal generator at a fixed frequency and amplitude  C a person speaking  D a radio changing station", "B", "gives a constant sound source"),
 ("State a suitable range of thicknesses and the number of readings.",
  "At least 5 thicknesses including 0 cm (no foam) as a control, e.g. 0, 1, 2, 3, 4 cm (1)", "At least 3 readings for each thickness, then the mean (1)"),
 ("State two safety precautions for this investigation.", "Keep the sound level below a safe limit (about 85 dB) or use ear protection (1)", "Keep electrical equipment away from water / do not cover the speaker so it overheats (1)"),
 ("type of material or the frequency of the sound", "use foam, cotton wool, cardboard, wood of equal thickness, or tones of 250, 500, 1000, 2000 Hz", "sound level in dB"),
 ("Explain", "The student measures the background sound level before starting. Explain why this is needed.",
  ["It gives a baseline reading to compare against (1)", "If background noise is as loud as the sound escaping the box, the meter cannot show the real effect of the foam (1)"],
  "To make sure results are not hidden by background noise.", "B"))

inq(T_FM, "HARD",
 "A toy designer tests parachutes made from square sheets cut from a plastic bin bag. Four threads of equal length join the corners of each sheet to a 50 g mass. The student releases each parachute from a balcony 4 m above the ground, and a phone video placed beside a wall clock shows the time taken to land, read frame by frame.",
 "How does the area of the canopy affect the time a parachute takes to fall 4 m?",
 "area of the canopy (cm²)", "time taken to fall 4 m (s)",
 "mass attached; length of the threads; material of the canopy; drop height; method of release",
 ("the area of the canopy is increased", "the parachute takes longer to fall 4 m",
  "a larger area pushes aside more air, so air resistance is greater, balances the weight at a lower speed, and the parachute falls more slowly"),
 ("Select the best way to reduce the timing error caused by human reaction time. A time with a clock on the wall by eye  B video the fall next to a clock and read it frame by frame  C take only one measurement  D only time the middle of the fall", "B", "removes the delay of starting and stopping a stopwatch"),
 ("State a suitable range of canopy areas and the number of drops for each.",
  "At least 4 areas, e.g. squares of side 10, 20, 30, 40 cm (areas 100, 400, 900, 1600 cm²) (1)", "At least 3 drops for each area and a mean time (1)"),
 ("State two safety precautions for this investigation.", "Do not lean over the balcony rail; an adult supervises (1)", "Make sure the area below is clear of people and obstacles (1)"),
 ("shape of the canopy or the mass attached", "use circles, squares, triangles of equal area, or masses of 20, 50, 80, 110 g", "time taken to fall 4 m"),
 ("Explain", "The investigation is done on a day with no wind. Explain why wind would make the results less valid.",
  ["Wind causes forces and air currents on the canopy that differ between drops (1)", "which would change the fall time for reasons other than area (1)"],
  "Wind would add an uncontrolled force.", "B"))

inq(T_EN, "HARD",
 "A town council is choosing the best design for a small wind turbine. A student uses a model turbine whose card blades can be fitted to the hub at different pitch angles (the angle of the blade face to the oncoming air). A desk fan blows steady air at the turbine and a small generator connected to a voltmeter shows the voltage produced.",
 "How does the pitch angle of the blades affect the voltage produced by a model wind turbine?",
 "pitch angle of the blades (degrees)", "voltage produced by the generator (V)",
 "fan speed and distance to the turbine; number and size of the blades; same generator; same hub",
 ("the pitch angle is increased from 0° to about 30°", "the voltage increases (and then decreases at very large angles)",
  "at small angles the air passes through without pushing the blades, but at moderate angles the air exerts a larger turning force; at very large angles the blades block the airflow so the turbine slows"),
 ("Select the best way to make sure the air speed is the same for each angle. A use an anemometer to check the air speed at the turbine  B use a stopwatch  C use a thermometer  D use a ruler to measure blades", "A", "an anemometer measures air speed"),
 ("State a suitable range of angles and the number of repeats.",
  "At least 5 angles, e.g. 0, 15, 30, 45, 60, 75° (1)", "At least 3 readings for each angle after the turbine has reached a steady speed, then a mean (1)"),
 ("State two safety precautions for this investigation.", "Keep fingers, hair and clothing away from spinning blades (1)", "Keep the fan's cable clear and away from water (1)"),
 ("number of blades or blade length", "use 2, 3, 4, 5, 6 blades or lengths 10, 15, 20, 25 cm", "voltage produced"),
 ("Suggest", "Suggest two reasons why the voltage from a real wind turbine outdoors would not be as steady as the lab results.",
  ["Wind speed varies / gusts (1)", "Wind direction changes so the blades are not always facing the wind (accept: turbulence from buildings and trees) (1)"],
  "Varying wind speed and direction.", "B"))


# =========================== BCD-INVESTIGATION ===========================
def fmt(x, nd=1):
    return f"{x:.{nd}f}"


def mean(xs):
    return sum(xs) / len(xs)


def bcd(topic, diff, intro, headers, rows, aim, m, process, trend, vr, concl, ev, soc, gc=None):
    table = "\n".join(" | ".join(str(x) for x in r) for r in [headers] + rows)
    ctx = intro.strip() + "\n\n" + table
    mt = (f"Design a method to {aim}. Include the independent and dependent variables, two control variables, "
          "the equipment, numbered steps and how you will collect enough data.")
    steps = m["steps"] if isinstance(m["steps"], list) else [m["steps"]]
    ml = [f"Independent variable and the values to be used: {m['iv']}",
          f"Dependent variable and how it is measured: {m['dv']}",
          f"Two control variables, each with how it is kept constant: {m['ctrl']}",
          f"Equipment: {m['equip']}"]
    ml += [f"Method steps in a logical sequence: {s} (accept any clear, workable sequence)" for s in steps]
    ml.append(f"Repeats / sufficient data: {m['rep']}")
    if m.get("safety"):
        ml.append(f"Safety precaution: {m['safety']}")
    parts = [part("Design", mt, len(ml), ml, "B", "Method with IV, DV, 2 controls, equipment, steps, repeats.")]
    for t, crit in ((process, "C"), (trend, "C"), (vr, "C"), (concl, "C"), (ev, "D"), (soc, "D")):
        if t is None:
            continue
        mk = sum(n for n, _ in _ms_lines(t[2]))
        cm = [t[0]] + ([t[1].split()[0]] if t[1].split()[0] in ("Evaluate", "Comment", "Describe", "Calculate", "Explain", "Suggest") and t[1].split()[0] != t[0] else [])
        parts.append(part(cm, t[1], mk, t[2], crit, t[3]))
    return PP(S, "BCD-INVESTIGATION", topic, diff, ctx, parts, global_context=gc)

# ---------------- B1 pondweed light
d = [10, 20, 30, 40, 50]
tr = [[52, 50, 54], [31, 30, 32], [18, 25, 17], [11, 10, 12], [6, 6, 7]]
m20 = mean(tr[1]); m30 = mean([18, 17])
rows = [[d[i]] + tr[i] for i in range(5)]
bcd(T_LS, "EASY",
 "A student studies how light affects photosynthesis in the pondweed Elodea. She places a 10 cm shoot in a beaker of water containing a little sodium hydrogencarbonate, shines a lamp on it from different distances and counts the bubbles of gas released from the cut stem in 2 minutes. Three trials were done at each distance.",
 ["Distance of lamp (cm)", "Trial 1", "Trial 2", "Trial 3"], rows,
 "find how the distance of a lamp from a pondweed shoot affects the number of bubbles it releases",
 dict(iv="distance of the lamp from the beaker, e.g. 10, 20, 30, 40, 50 cm (at least 5 values)",
      dv="number of bubbles released in a fixed time (e.g. 2 minutes), counted with a stopwatch",
      ctrl="temperature of the water (use a heat shield or water bath); same shoot and length; same lamp; sodium hydrogencarbonate concentration; dark room",
      equip="lamp, metre rule, beaker, pondweed, stopwatch, sodium hydrogencarbonate solution",
      steps="Set up the shoot; place the lamp at the first distance; allow the shoot to settle for 2 minutes; count bubbles for 2 minutes; repeat at each distance",
      rep="at least 3 trials at each distance and a mean calculated"),
 ("Calculate", f"Calculate the mean number of bubbles in 2 minutes at 20 cm and hence the mean rate in bubbles per minute.",
  ["Mean = (31 + 30 + 32) ÷ 3 = 31 bubbles (1)", f"Rate = 31 ÷ 2 = {fmt(m20/2)} bubbles per minute (1)"], f"{fmt(m20/2)} bubbles per minute"),
 ("Describe", "Describe the trend shown by the results.", ["As the distance from the lamp increases the number of bubbles decreases (accept: falls quickly at first, then more slowly) (1)"], "Bubbles fall as distance increases."),
 ("Comment", "Comment on the reliability of the results, identifying any anomalous result.",
  ["Anomaly: 25 bubbles in trial 2 at 30 cm (1)", "Other repeats are close together (within about 2 bubbles) so most results are reliable (1)", f"Anomaly should be left out so the mean at 30 cm is {fmt(m30)} bubbles (accept: counting by eye may be inconsistent) (1)"],
  "Anomaly 25 at 30 cm; other repeats are close."),
 ("Justify", "Write a conclusion for this investigation, supported by data.",
  ["As the lamp moves further away the rate of photosynthesis (bubbles) decreases (1)", "Data: about 52 bubbles at 10 cm falling to about 6 bubbles at 50 cm (1)", "Light intensity falls with distance, so less light energy is absorbed by chlorophyll, which limits photosynthesis (1)"],
  "Rate falls with distance (52 to 6) because light intensity decreases."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: counting bubbles is inaccurate because bubble sizes vary / bubbles may be missed (1)", "Effect: this makes the rate less valid (1)", "Improvement: collect the gas in a capillary tube or gas syringe and measure its volume (accept: use a heat shield or LED lamp so temperature does not rise) (1)"],
  "Counting bubbles is imprecise; measure gas volume."),
 ("Suggest", "Suggest how growers could use this knowledge in greenhouses.",
  ["Use artificial lighting (for example LEDs) at the best intensity to increase photosynthesis and crop yield (1)", "Avoid using more light than needed, saving electricity and cost / reducing carbon emissions (1)"],
  "Use optimum lighting to raise yield and save energy."))

# ---------------- B2 Daphnia heart rate
temps = [10, 15, 20, 25, 30]
hr = [[14, 15, 14], [20, 19, 21], [27, 28, 26], [34, 35, 33], [41, 40, 39]]
rows = [[temps[i]] + hr[i] for i in range(5)]
m25 = mean(hr[3]); m10 = mean(hr[0]); m30 = mean(hr[4])
bcd(T_LS, "HARD",
 "Daphnia (water fleas) are tiny transparent animals whose heart can be seen under a microscope. A student places a Daphnia in a small dish of pond water on the microscope stage, counts its heartbeats for 10 seconds and repeats this for different water temperatures. A different animal was used for each trial, and each animal was returned to the pond water afterwards.",
 ["Water temperature (°C)", "Beats in 10 s: trial 1", "Trial 2", "Trial 3"], rows,
 "investigate how water temperature affects the heart rate of Daphnia",
 dict(iv="water temperature, e.g. 10, 15, 20, 25, 30 °C (at least 5 values), set using ice and warm water in a bath",
      dv="heartbeats counted in 10 seconds under a microscope and converted to beats per minute",
      ctrl="age/size of the Daphnia; time for the animal to adjust (e.g. 2 minutes); light intensity (lamp heat); volume of pond water",
      equip="microscope, dish/cavity slide, thermometer, ice, warm water bath, stopwatch, pipette",
      steps=["Place a Daphnia in water at the first temperature with a thermometer next to it and wait 2 minutes (handle gently, short exposure, return to pond water)", "Count heartbeats for 10 s, then return the animal to pond water and repeat at the next temperature"],
      rep="at least 3 different animals (trials) at each temperature, then a mean; limit time on the microscope"),
 ("Calculate", f"Calculate the mean heart rate in beats per minute at 25 °C.",
  [f"Mean in 10 s = (34 + 35 + 33) ÷ 3 = {fmt(m25,0)} (1)", f"× 6 = {fmt(m25*6,0)} beats per minute (1)"], f"{fmt(m25*6,0)} beats per minute"), None,
 ("Comment", "Comment on the validity and reliability of the investigation.",
  ["Reliability: repeats at each temperature agree within about 2 beats, so results are fairly reliable (1)", "Validity: counting for only 10 s gives a large percentage error (±1 beat is about 7%) (accept: different animals vary) (1)", "The microscope lamp may warm the water so the real temperature may differ from the thermometer reading (1)"],
  "Repeats agree; but short count time and lamp heat reduce validity."),
 ("Justify", "Write a conclusion linking the data to scientific ideas.",
  [f"Heart rate increases as temperature increases, from {fmt(m10*6,0)} beats per minute at 10 °C to {fmt(m30*6,0)} beats per minute at 30 °C (1)", "Daphnia is cold-blooded (an ectotherm), so its body temperature follows the water (1)", "Warmer cells have faster enzyme-controlled reactions and respiration, so the heart supplies oxygen faster (1)"],
  f"Heart rate rises from {fmt(m10*6,0)} to {fmt(m30*6,0)} bpm because metabolism speeds up."),
 ("Suggest", "Suggest one improvement to the method and explain how it would improve the data.",
  ["Count for 30 or 60 seconds (or film and replay the heart) (1)", "to reduce the percentage error in the count (1)", "Accept: use the same animal at all temperatures to remove variation between animals / use more animals (1)"],
  "Count for longer or film; reduces counting error."),
 ("Explain", "Explain one possible effect on a pond community if climate change raises pond temperatures.",
  ["Cold-blooded animals such as Daphnia have faster metabolic rates (1)", "but warmer water holds less dissolved oxygen, so animals may be stressed or die, disrupting food chains (1)"],
  "Higher metabolism with less oxygen harms populations and food webs."))

# ---------------- B3 stomata
sun = [36, 40, 34, 38, 42]; sh = [22, 25, 21, 24, 28]
rows = [[i + 1, sun[i], sh[i]] for i in range(5)]
ms_, mh_ = mean(sun), mean(sh)
bcd(T_LS, "EASY",
 "A student takes clear nail varnish peels from the lower surface of five leaves growing in full sun and five leaves from the shaded side of the same tree. She views each peel under a microscope and counts the stomata in one field of view. The area of the field of view is 0.20 mm².",
 ["Leaf number", "Stomata in field: sun leaf", "Stomata in field: shade leaf"], rows,
 "compare the number of stomata on the lower surface of leaves growing in sun and in shade",
 dict(iv="light conditions the leaf grew in (sun leaves and shade leaves)",
      dv="number of stomata counted in one field of view (converted to number per mm²)",
      ctrl="same tree/species; same side (lower surface) and same part of the leaf; same magnification and field of view; leaves of the same age",
      equip="clear nail varnish, clear sticky tape, microscope slides, microscope, forceps",
      steps="Paint a patch of varnish on the lower surface, let it dry, peel it with tape, mount it on a slide and count stomata in a field of view",
      rep="at least 5 leaves of each type (and several fields per leaf) with a mean"),
 ("Calculate", "Calculate the mean number of stomata per mm² for the sun leaves.",
  [f"Mean in field = {fmt(ms_,0)} (1)", f"Divide by 0.20 mm²: {fmt(ms_/0.2,0)} stomata per mm² (1)", "Unit given: per mm² (1)"], f"{fmt(ms_/0.2,0)} per mm²"), None,
 ("Comment", "Comment on the reliability and validity of the investigation.",
  ["Only 5 leaves from one tree is a small sample, so the results may not apply to other trees (1)", "Stomata at the edge of the field are hard to count, causing counting errors (1)", "Using the same field area, tree and leaf surface for both leaf types keeps the comparison fair (valid) (1)"],
  "Small sample from one tree; counting error; same controls help validity."),
 ("Justify", "Write a conclusion using the data.",
  [f"Sun leaves have more stomata per mm² than shade leaves ({fmt(ms_/0.2,0)} compared with {fmt(mh_/0.2,0)} per mm²) (1)", "More stomata let more carbon dioxide diffuse in for photosynthesis in bright light (1)", "Shade leaves need fewer because less light limits photosynthesis, and fewer stomata reduce water loss (1)"],
  f"Sun {fmt(ms_/0.2,0)} v shade {fmt(mh_/0.2,0)} per mm²."),
 ("Suggest", "Evaluate the method and suggest one improvement.",
  ["Weakness: leaves from only one tree / only one field of view per leaf (1)", "Effect: the mean may not represent the whole leaf or other trees (1)", "Improvement: sample leaves from several trees and count several fields per leaf (1)"],
  "Use more trees and fields of view."),
 ("Suggest", "Suggest how knowledge about stomata could help farmers in regions with little rain.",
  ["Plant breeders can develop crops with fewer or more efficiently controlled stomata that lose less water (1)", "so crops need less irrigation and survive drought, improving food security (1)"],
  "Drought-resistant crops with fewer stomata."))

# ---------------- B4 potato osmosis
conc = [0.0, 0.2, 0.4, 0.6, 0.8]; mi = [2.10, 2.05, 2.08, 2.12, 2.06]; mf = [2.52, 2.19, 1.98, 1.85, 1.72]
pc = [(mf[i] - mi[i]) / mi[i] * 100 for i in range(5)]
x0 = 0.2 + 0.2 * pc[1] / (pc[1] - pc[2])
rows = [[conc[i], mi[i], mf[i]] for i in range(5)]
bcd(T_LS, "HARD",
 "A student investigates osmosis in potato. She cuts five potato cylinders of the same length and diameter (using a cork borer), blots and weighs each, and places each in 30 cm³ of a different sucrose solution for 24 hours. She then blots each dry and weighs it again.",
 ["Sucrose concentration (mol/dm³)", "Initial mass (g)", "Final mass (g)"], rows,
 "investigate how the concentration of sucrose solution affects the mass of potato cylinders",
 dict(iv="concentration of sucrose solution, e.g. 0.0, 0.2, 0.4, 0.6, 0.8 mol/dm³ (at least 5 values)",
      dv="percentage change in mass of the potato cylinder after 24 hours",
      ctrl="length and diameter of cylinders (same potato); volume of solution; time in solution; temperature; blotting method",
      equip="cork borer, balance (0.01 g), measuring cylinder, boiling tubes, sucrose solutions, paper towel, ruler",
      steps="Cut cylinders from one potato, blot and weigh each, place in solutions, leave 24 h, blot and reweigh, calculate % change",
      rep="at least 3 cylinders in each solution and a mean % change"),
 ("Calculate", f"Calculate the percentage change in mass for the 0.6 mol/dm³ solution, and use the data to estimate the concentration at which there would be no change in mass.",
  [f"Change = 1.85 − 2.12 = −0.27 g (1)", f"% change = −0.27 ÷ 2.12 × 100 = {fmt(pc[3])}% (a loss of {fmt(abs(pc[3]))}%) (1)", f"No change at about {fmt(x0,2)} mol/dm³ (accept 0.30 to 0.34), where the % change line crosses zero between 0.2 and 0.4 (1)"],
  f"{fmt(pc[3])}%; about {fmt(x0,2)} mol/dm³"), None,
 ("Comment", "Comment on the reliability and validity of the investigation.",
  ["Reliability: only one cylinder per concentration, so an anomaly could not be identified (1)", "Validity: using percentage change allows for different starting masses (1)", "Inconsistent blotting changes the mass of surface water, reducing validity (1)"],
  "One cylinder only; % change helps validity; blotting varies."),
 ("Justify", "Write a conclusion using the data and the idea of osmosis.",
  [f"At low concentrations the potato gains mass (+{fmt(pc[0])}% in pure water), and at higher concentrations it loses mass (down to {fmt(pc[4])}% at 0.8 mol/dm³) (1)", "In pure water, water moves into the cells by osmosis (from high to low water concentration through a partially permeable membrane); in strong solutions water leaves (1)", f"The potato cell contents are equal to the solution at about {fmt(x0,2)} mol/dm³ where there is no net movement (1)"],
  f"Mass gain at low, loss at high; equal solute concentration at about {fmt(x0,2)} mol/dm³."),
 ("Suggest", "Evaluate the investigation and suggest two improvements.",
  ["Weakness: one cylinder per concentration and gaps (only five concentrations) in the range 0.2 to 0.4 (1)", "Improvement: use 3 cylinders per concentration and calculate a mean (1)", "Improvement: test more concentrations between 0.2 and 0.4 mol/dm³ (accept: blot for the same time) (1)"],
  "Repeat and add concentrations around 0.3."),
 ("Suggest", "Suggest how a farmer's use of salty irrigation water could affect crops.",
  ["Salty water lowers the water concentration around roots, so water moves out of root cells by osmosis and plants wilt / grow poorly (1)", "Yield falls, so farmers may need fresh water or salt-tolerant crops, affecting food supply (1)"],
  "Roots lose water; yields fall."))

# ---------------- B5 antibiotic discs
tri = {"A": [18, 20, 19], "B": [9, 8, 10], "C": [0, 0, 0], "D": [25, 26, 24]}
rows = [[k] + v for k, v in tri.items()]
mD = mean(tri["D"]); aD = 3.14159265 * (mD / 2) ** 2
bcd(T_SH, "HARD",
 "A microbiologist spreads a harmless bacterium evenly on four nutrient agar plates each. She places a paper disc soaked in one of four antibiotics (A to D) of the same concentration on each plate, tapes the lids and incubates the plates at 25 °C for 48 hours. She then measures the diameter of the clear zone (where no bacteria grew) around each disc. Each disc is 6 mm across.",
 ["Antibiotic", "Clear zone diameter (mm): plate 1", "Plate 2", "Plate 3"], rows,
 "compare how well different antibiotics prevent bacteria from growing",
 dict(iv="type of antibiotic (A, B, C, D) plus a control disc with sterile water",
      dv="diameter of the clear zone around each disc (mm), measured with a ruler",
      ctrl="same bacterium and amount spread; same concentration/volume of antibiotic; incubation time and temperature; same agar depth",
      equip="agar plates, sterile spreader, paper discs, forceps, tape, incubator, ruler, disinfectant",
      steps="Use aseptic technique (incubate at no more than 25 °C, tape lids, do not open after incubation): spread bacteria, flame-sterilise forceps, place discs, tape the lid (do not seal fully), incubate at 25 °C upside down, measure zones",
      rep="3 plates for each antibiotic and a mean diameter"),
 ("Calculate", "Calculate the area of the clear zone around antibiotic D, using the mean diameter and the formula area = πr².",
  [f"Mean diameter = (25 + 26 + 24) ÷ 3 = {fmt(mD,1)} mm so r = {fmt(mD/2,1)} mm (1)", "Substitution: π × 12.5² (1)", f"Area ≈ {fmt(aD,0)} mm² (accept 490 to 491) (1)"], f"{fmt(aD,0)} mm²"), None,
 ("Comment", "Comment on the validity and reliability of the results.",
  ["Reliability: repeats for each antibiotic agree within 2 mm, so they are reliable (1)", "Validity: the same bacteria, amount and conditions were used, but antibiotics diffuse through agar at different rates, so zone size is not only due to effectiveness (1)", "Edges of zones are fuzzy and are measured to the nearest mm, which adds error (1)"],
  "Reliable repeats; diffusion rates and edge reading reduce validity."),
 ("Justify", "Write a conclusion for the investigation using the data.",
  [f"Antibiotic D is the most effective with the largest mean clear zone ({fmt(mD,1)} mm) followed by A, then B (1)", "Antibiotic C has no clear zone (0 mm), so the bacteria are resistant to it or it has no effect (1)", "Antibiotics prevent growth by killing or stopping reproduction of bacteria around the disc, which creates a clear zone (1)"],
  "D most effective; C no effect."),
 ("Suggest", "Evaluate the method and suggest one improvement.",
  ["Weakness: antibiotics diffuse at different rates / zone edge unclear (1)", "Effect: zone diameter may not compare effectiveness fairly (1)", "Improvement: use a standard measure such as the minimum concentration that stops growth in liquid culture, or add a control disc (1)"],
  "Use a liquid-culture minimum inhibitory concentration."),
 ("Explain", "Explain why doctors are asked to prescribe antibiotics only when needed.",
  ["Overuse allows resistant bacteria to survive and reproduce (natural selection) (1)", "so antibiotics become ineffective for treating infections, harming public health (1)"],
  "Overuse selects for resistant bacteria."))


# ---------------- B6 amylase
T = [20, 30, 40, 50, 60]; tm = [480, 240, 150, 300, None]
rows = [[T[i], tm[i] if tm[i] else "more than 900 (no change)"] for i in range(5)]
bcd(T_LS, "MEDIUM",
 "A student studies the enzyme amylase, which digests starch. She mixes 5 cm³ of amylase solution with 5 cm³ of starch solution at a set temperature in a water bath. Every 30 seconds she removes a drop and adds it to iodine solution on a spotting tile. Iodine is blue-black with starch and stays orange-brown when no starch is left. The time at which a drop first stays orange-brown is recorded as the time taken to digest all the starch.",
 ["Temperature (°C)", "Time for starch to disappear (s)"], rows,
 "find the temperature at which amylase digests starch fastest",
 dict(iv="temperature of the water bath, e.g. 20, 30, 40, 50, 60 °C",
      dv="time for starch to disappear (iodine drops stay orange-brown), in seconds",
      ctrl="concentration and volume of amylase; concentration and volume of starch; pH (use a buffer); volume and number of drops of iodine",
      equip="water baths, thermometers, test tubes, spotting tile, iodine solution, stopwatch, measuring syringes",
      steps="Bring enzyme and starch separately to the temperature, mix, start the stopwatch, test drops every 30 s until no blue-black colour",
      rep="at least 3 trials at each temperature, then a mean time"),
 ("Calculate", "The rate of reaction = 1 ÷ time. Calculate the rate at 30 °C and at 50 °C, in s⁻¹ to 3 significant figures.",
  [f"30 °C: 1 ÷ 240 = {1/240:.5f} s⁻¹ = {1/240:.3g} s⁻¹ (1)", f"50 °C: 1 ÷ 300 = {1/300:.3g} s⁻¹ (1)"], f"{1/240:.3g} s⁻¹; {1/300:.3g} s⁻¹"),
 ("Describe", "Describe the trend in the results.", ["The time falls as temperature rises to a minimum at 40 °C, then rises again at 50 °C, and at 60 °C starch is not digested (1)"], "Fastest at 40 °C then slower; none at 60 °C."),
 ("Comment", "Comment on the validity and reliability of the results.",
  ["Reliability: only one result per temperature is shown so repeats are needed to assess consistency (1)", "Validity: deciding when the iodine stays orange-brown is subjective, and samples every 30 s limit precision to ±30 s (1)", "Enzyme and starch must be at the correct temperature before mixing; otherwise the temperature is not controlled (1)"],
  "No repeats; end-point judged by eye; 30 s intervals."),
 ("Justify", "Write a conclusion using the data.",
  ["The enzyme works fastest at about 40 °C (shortest time 150 s, rate 0.00667 s⁻¹) (1)", "Below this the particles move slower, so fewer collisions between enzyme and substrate (1)", "At 60 °C no digestion occurs because the enzyme is denatured (the active site changes shape) (1)"],
  "Optimum about 40 °C; denatured at 60 °C."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: 30 s sampling is coarse and end-point is subjective (1)", "Effect: the optimum temperature cannot be located precisely (1)", "Improvement: sample every 10 s or use a colorimeter, and test 35, 40, 45 °C (1)"],
  "Sample more often and test extra temperatures near the optimum."),
 ("Suggest", "Biological washing powders contain enzymes. Suggest one environmental benefit of this.",
  ["Enzymes work well at low temperature, so clothes can be washed at 30 °C (1)", "using less electricity (less carbon dioxide) and needing fewer harsh chemicals (1)"],
  "Lower washing temperatures save energy."))

# ---------------- B7 river oxygen
sites = ["Upstream of outlet", "0.5 km below", "1 km below", "2 km below", "4 km below", "8 km below"]
d1 = [9.1, 4.2, 3.1, 5.0, 7.2, 8.6]; d2 = [9.0, 4.4, 3.3, 5.2, 7.1, 8.8]
rows = [[sites[i], d1[i], d2[i]] for i in range(6)]
m1 = mean([d1[2], d2[2]])
bcd(T_EE, "EASY",
 "A sewage works releases treated wastewater into a river. Students collect water samples at six sites, from upstream of the outlet to 8 km downstream, and measure the dissolved oxygen with an oxygen probe on two different days. The probe was calibrated before each use and samples were taken from 10 cm below the surface.",
 ["Site", "Dissolved oxygen, day 1 (mg/dm³)", "Day 2 (mg/dm³)"], rows,
 "find out how the distance downstream from a sewage outlet affects the dissolved oxygen in a river",
 dict(iv="distance downstream from the outlet, e.g. upstream, 0.5, 1, 2, 4, 8 km",
      dv="dissolved oxygen concentration (mg/dm³) measured with an oxygen probe",
      ctrl="depth of sampling; time of day; river water temperature; same probe, calibrated; same side of the river",
      equip="oxygen probe, sample bottles, thermometer, GPS or tape to measure distance, waders/safety rope",
      steps="At each site collect water from 10 cm depth, measure oxygen at once, record temperature, move downstream",
      rep="repeat on at least 3 days (or take 3 samples at each site) and calculate means"),
 ("Calculate", f"Calculate the mean dissolved oxygen at the site 1 km below the outlet.",
  [f"(3.1 + 3.3) ÷ 2 = {fmt(m1)} (1)", f"{fmt(m1)} mg/dm³ (units) (1)"], f"{fmt(m1)} mg/dm³"), None,
 ("Comment", "Comment on the reliability and validity of the data.",
  ["The two days' results at each site are close (within 0.4 mg/dm³), so the data are reliable (1)", "Only two sets of data were collected, so it is hard to be certain (1)", "Dissolved oxygen changes with time of day (photosynthesis) and temperature, which reduces validity unless these are controlled (1)"],
  "Two days agree; few repeats; time and temperature may vary."),
 ("Justify", "Write a conclusion for the investigation using the data.",
  ["Dissolved oxygen falls sharply just below the outlet, from about 9.1 mg/dm³ upstream to 3.2 mg/dm³ at 1 km (1)", "Then it recovers to about 8.7 mg/dm³ at 8 km (1)", "Bacteria feeding on organic waste use oxygen in respiration; further downstream the water is diluted and oxygen is replaced by diffusion and photosynthesis (1)"],
  "Oxygen falls near the outlet then recovers."),
 ("Evaluate", "Evaluate the investigation and suggest one improvement.",
  ["Weakness: only two days' samples / only six sites (1)", "Effect: unusual weather or discharge on one day could affect the pattern (1)", "Improvement: sample on several days and seasons, and add a site between 0 and 1 km (1)"],
  "More days and sites."),
 ("Suggest", "Suggest why it is important for water companies to monitor oxygen levels in rivers.",
  ["Low oxygen kills fish and invertebrates, reducing biodiversity (1)", "Monitoring shows when treatment is failing so action can be taken to protect water for people, fishing and wildlife (1)"],
  "Protects aquatic life and water quality."))

# ---------------- B8 quadrats
mown = [12, 15, 11, 14, 13]; unm = [4, 6, 3, 5, 7]
rows = [[i + 1, mown[i], unm[i]] for i in range(5)]
mm = mean(mown)
bcd(T_EE, "EASY",
 "A class compares the number of dandelion plants on a regularly mown school lawn and an unmown wildlife strip beside it. They use a 0.25 m² quadrat placed at 5 random positions in each area (found with random numbers for coordinates) and count the dandelions inside each quadrat.",
 ["Quadrat", "Dandelions on mown lawn", "Dandelions on unmown strip"], rows,
 "compare the density of dandelions on two areas of grassland using quadrats",
 dict(iv="type of grassland (mown lawn and unmown strip)",
      dv="number of dandelion plants per quadrat, converted to number per m²",
      ctrl="quadrat size; number of quadrats; same time of year and day; random placement; soil type/same field",
      equip="0.25 m² quadrat, two long tape measures, random number table, clipboard",
      steps="Lay tapes as axes; pick random coordinates; place the quadrat; count the dandelions; repeat",
      rep="at least 10 quadrats in each area (5 is the minimum) and calculate the mean"),
 ("Calculate", "Calculate the mean number of dandelions per m² on the mown lawn.",
  [f"Mean per quadrat = (12 + 15 + 11 + 14 + 13) ÷ 5 = {fmt(mm,0)} (1)", f"Per m²: {fmt(mm,0)} ÷ 0.25 = {fmt(mm/0.25,0)} per m² (1)"], f"{fmt(mm/0.25,0)} per m²"),
 ("Describe", "Compare the numbers of dandelions in the two areas.", ["Every mown quadrat has more dandelions than every unmown quadrat / the mean on the mown lawn is higher (13 compared with 5 per quadrat) (1)"], "Mown lawn has more."),
 ("Comment", "Comment on the reliability of the data.",
  ["Only 5 quadrats were used in each area, so the means may not represent the whole area (1)", "Random placement avoids bias in choosing where to count (1)", "Counts within each area are fairly close (range 4 in mown; 4 in unmown), but further samples would improve confidence (1)"],
  "Small sample; random placement; fairly consistent."),
 ("Justify", "Write a conclusion using the data.",
  [f"Dandelion density is greater on the mown lawn ({fmt(mm/0.25,0)} per m²) than the unmown strip ({fmt(mean(unm)/0.25,0)} per m²) (1)", "Dandelions grow as low rosettes of leaves that mowers miss, so they survive (1)", "In unmown strips taller grasses shade them and compete for light, water and nutrients (1)"],
  f"{fmt(mm/0.25,0)} v {fmt(mean(unm)/0.25,0)} per m²; competition and shading."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: small number of quadrats / areas may differ in soil, moisture or sunlight (1)", "Effect: differences may not be due to mowing alone (1)", "Improvement: use more quadrats and measure soil moisture and light in each area (1)"],
  "More quadrats and measure other factors."),
 ("Suggest", "Suggest one benefit of leaving areas of school grounds unmown.",
  ["Provides habitats and food (flowers) for insects such as bees and other wildlife, increasing biodiversity (1)", "Reduces fuel use and carbon emissions from mowing (1)"],
  "Habitat for wildlife; less fuel."))

# ---------------- B9 germination
Tg = [5, 15, 25, 35, 45]; g = [[0, 0, 0], [8, 9, 7], [17, 18, 16], [12, 13, 11], [0, 1, 0]]
rows = [[Tg[i]] + g[i] for i in range(5)]
g25 = mean(g[2])
bcd(T_EE, "EASY",
 "A student tests how temperature affects the germination of bean seeds. She places 20 seeds on damp cotton wool in each of 15 sealed Petri dishes, puts three dishes in each of five incubators set at different temperatures, and counts the seeds that have germinated after 4 days. The results are shown for each of the three dishes at each temperature.",
 ["Temperature (°C)", "Seeds germinated: dish 1", "Dish 2", "Dish 3"], rows,
 "investigate how temperature affects the percentage of bean seeds that germinate",
 dict(iv="temperature, e.g. 5, 15, 25, 35, 45 °C (at least 5 values) using incubators",
      dv="percentage of seeds germinated after 4 days (radicle visible)",
      ctrl="number and type/batch of seeds; volume of water; light (dark or same); time",
      equip="Petri dishes, cotton wool, bean seeds, incubators or water baths, thermometer, measuring cylinder",
      steps="Place 20 seeds on damp cotton wool in each dish, incubate, count germinated seeds after 4 days",
      rep="3 dishes at each temperature and a mean percentage"),
 ("Calculate", "Calculate the mean percentage of seeds germinated at 25 °C.",
  [f"Mean = (17 + 18 + 16) ÷ 3 = {fmt(g25,0)} seeds (1)", f"Percentage = {fmt(g25,0)} ÷ 20 × 100 = {fmt(g25/20*100,0)}% (1)"], f"{fmt(g25/20*100,0)}%"),
 ("Describe", "Describe the trend shown in the table.", ["Germination increases with temperature up to 25 °C then decreases at higher temperatures; no germination at 5 °C and almost none at 45 °C (1)"], "Rises to an optimum at 25 °C then falls."),
 ("Comment", "Comment on the reliability and validity of the data.",
  ["Repeats at each temperature are close (within 2 seeds), so reliable (1)", "Same number of seeds, water and dishes in each incubator makes the test valid (1)", "Seeds come from a single batch, so results may not apply to all bean seeds (1)"],
  "Repeats close; controls; single batch."),
 ("Justify", "Write a conclusion using the data.",
  ["The best germination was at 25 °C (mean 85%) (1)", "At low temperatures enzyme reactions in the seed are too slow; at 45 °C the enzymes denature (1)", "The optimum for these seeds is therefore around 25 to 35 °C (accept 25 °C, or between 15 and 35 °C) (1)"],
  "Optimum about 25 °C; enzymes slow or denature."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: temperature steps of 10 °C are wide, so the exact optimum is unknown (1)", "Effect: the best temperature may lie anywhere between 15 and 35 °C (1)", "Improvement: test additional temperatures such as 20, 25, 30 °C (1)"],
  "Use smaller temperature intervals around the optimum."),
 ("Suggest", "Suggest how this finding might help farmers as the climate warms.",
  ["Farmers can choose a sowing time or crop variety suited to the soil temperature at which seeds germinate best (1)", "Warmer soils above the optimum would reduce germination and crop yield, so growers may need varieties tolerant of heat (1)"],
  "Adjust sowing time or choose heat-tolerant crops."))

# ---------------- B10 milk souring
days = [0, 1, 2, 3]
fr = [6.7, 6.7, 6.6, 6.5]; rm = [6.7, 6.4, 5.8, 5.1]; wm = [6.7, 5.6, 4.7, 4.4]
rows = [[days[i], fr[i], rm[i], wm[i]] for i in range(4)]
rate35 = (6.7 - 4.4) / 3
bcd(T_SH, "EASY",
 "Fresh milk contains bacteria that turn lactose into lactic acid, making milk sour. A student pours the same fresh milk into three clean covered beakers. She stores one in a fridge at 4 °C, one in a cupboard at 20 °C and one in an incubator at 35 °C. Every day she uses a pH probe to measure the pH of the milk in each beaker.",
 ["Day", "pH at 4 °C", "pH at 20 °C", "pH at 35 °C"], rows,
 "find out how storage temperature affects how quickly milk turns sour",
 dict(iv="storage temperature, e.g. 4, 20, 35 °C (at least 3 values)",
      dv="pH of the milk, measured each day with a calibrated pH probe",
      ctrl="same batch and volume of milk; same type of beaker and cover; time of measuring; keep covered",
      equip="pH probe, beakers, fridge, incubator, thermometer, measuring cylinder",
      steps="Pour equal volumes into clean beakers, store at each temperature, measure pH at the same time each day for 3 days",
      rep="repeat with at least 3 beakers at each temperature and a mean"),
 ("Calculate", "Calculate the mean decrease in pH per day for the milk stored at 35 °C over the 3 days.",
  ["Total decrease = 6.7 − 4.4 = 2.3 (1)", f"2.3 ÷ 3 = {fmt(rate35,2)} pH units per day (1)"], f"{fmt(rate35,2)} per day"),
 ("Describe", "Describe the trend shown by the data.", ["pH falls over time at every temperature, and the fall is faster at higher temperatures (35 °C > 20 °C > 4 °C) (1)"], "Faster pH fall in warmer milk."),
 ("Comment", "Comment on the reliability of the results.",
  ["There is only one beaker at each temperature, so no repeats to check consistency (1)", "The pH is read to 0.1 and changes in the fridge are small, so they may be within error (1)", "Using one batch of milk makes the comparison fair (valid) (1)"],
  "No repeats; small changes; same batch."),
 ("Justify", "Write a conclusion using data.",
  ["The milk becomes more acidic (lower pH) faster when stored warmer: down to pH 4.4 at 35 °C compared with 6.5 at 4 °C after 3 days (1)", "Bacteria multiply and respire faster in warmth, making more lactic acid (1)", "Cold slows bacterial growth, so the fridge preserves milk (1)"],
  "pH 4.4 at 35 °C v 6.5 at 4 °C; bacteria grow faster when warm."),
 ("Evaluate", "Evaluate the investigation and suggest one improvement.",
  ["Weakness: opening the beakers daily may let in bacteria from the air / only one sample (1)", "Effect: could add bacteria and change the results (1)", "Improvement: use a separate sealed sample for each day, or a pH data logger left in place, with repeats (1)"],
  "Separate sealed samples, repeats."),
 ("Suggest", "Suggest one way that refrigeration helps reduce food waste in homes and one environmental cost.",
  ["Benefit: slows bacterial growth so food stays fresh for longer and less is thrown away (1)", "Cost: fridges use electricity (and some use coolant gases), contributing to carbon emissions if the power is from fossil fuels (1)"],
  "Reduces spoilage; uses electricity."))

# ---------------- B11 blood glucose
tmin = [0, 30, 60, 90, 120]
wb = [4.8, 8.9, 7.6, 6.0, 5.1]; ln = [4.9, 6.1, 6.4, 5.8, 5.2]
rows = [[tmin[i], wb[i], ln[i]] for i in range(5)]
rb = max(wb) - wb[0]; rl = max(ln) - ln[0]
bcd(T_SH, "HARD",
 "A sports nutrition student wants to compare how quickly two foods raise blood glucose. Six adult volunteers (who gave informed consent and had no diabetes) each fasted overnight. On separate mornings each ate white bread or lentil stew containing 50 g of carbohydrate. A finger-prick blood glucose meter measured glucose at the times shown. The table shows the mean for the six volunteers.",
 ["Time after eating (min)", "White bread: glucose (mmol/dm³)", "Lentil stew: glucose (mmol/dm³)"], rows,
 "compare the effect of two foods on blood glucose concentration in volunteers",
 dict(iv="type of food (white bread and lentil stew)",
      dv="blood glucose concentration (mmol/dm³) at regular times, measured with a glucose meter",
      ctrl="mass of carbohydrate eaten (50 g); fasting time; volunteers' activity; time of day; same volunteers on both foods",
      equip="glucose meter, test strips, lancets, balance, stopwatch, food, consent forms",
      steps="Volunteers fast, record glucose at 0, eat the food within 10 minutes, then measure at 30, 60, 90, 120 minutes; repeat with the other food on another day",
      rep="six or more volunteers and calculate the mean glucose at each time"),
 ("Calculate", "Calculate the maximum rise in blood glucose for each food and how many times greater the rise is for white bread than for lentil stew.",
  [f"Bread: 8.9 − 4.8 = {fmt(rb)} mmol/dm³ (1)", f"Lentils: 6.4 − 4.9 = {fmt(rl)} mmol/dm³ (1)", f"Ratio = {fmt(rb)} ÷ {fmt(rl)} = {fmt(rb/rl)} (accept 2.7) (1)"], f"{fmt(rb)}; {fmt(rl)}; {fmt(rb/rl)} times"), None,
 ("Comment", "Comment on the validity and reliability of the investigation.",
  ["Using the same volunteers and 50 g carbohydrate for both foods makes the comparison valid (1)", "Only the mean is given, so the spread between volunteers is not known / biological variation between people (1)", "Finger-prick meters have measurement error, and earlier meals or activity could affect results (1)"],
  "Same volunteers and carbohydrate; variation and meter error."),
 ("Justify", "Write a conclusion for this investigation using data.",
  ["Bread causes a higher and faster peak (8.9 mmol/dm³ at 30 min) than lentils (6.4 mmol/dm³ at 60 min) (1)", "Lentils release glucose more slowly because their fibre and protein slow digestion and absorption (1)", "Both returned to near the fasting level by 120 minutes (accept: blood glucose is controlled by insulin) (1)"],
  "Bread peak 8.9 at 30 min v lentils 6.4 at 60 min."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: only six volunteers, no repeat on a different day for each person (1)", "Effect: results may not apply to the wider population (1)", "Improvement: more volunteers of different ages and repeats, or a continuous glucose monitor (1)"],
  "More volunteers and repeats."),
 ("Suggest", "Suggest how this information could help people with type 2 diabetes.",
  ["They can choose foods that cause slower, smaller rises in blood glucose (low glycaemic index), helping them control blood glucose (1)", "This can reduce complications and healthcare costs, and food labelling can help choices (1)"],
  "Choose slow-release foods to manage glucose."))


# =========================== BCD: CHEMISTRY ===========================
# ---------------- C1 thiosulfate
vols = [50, 40, 30, 20, 10]; t1 = [28, 36, 48, 76, 150]; t2 = [30, 34, 50, 74, 154]
tmean = [(a + b) / 2 for a, b in zip(t1, t2)]
rate = [1000 / t for t in tmean]
rows = [[vols[i], 50 - vols[i], t1[i], t2[i]] for i in range(5)]
bcd(T_CC, "MEDIUM",
 "Sodium thiosulfate reacts with dilute hydrochloric acid to form a pale yellow precipitate of sulfur that makes the mixture cloudy. A student mixes different volumes of 0.20 mol/dm³ sodium thiosulfate with water to give 50 cm³ of solution, adds 5 cm³ of dilute hydrochloric acid, and times how long it takes for a cross marked under the flask to disappear. All trials are at 22 °C.",
 ["Thiosulfate solution (cm³)", "Water added (cm³)", "Time, trial 1 (s)", "Time, trial 2 (s)"], rows,
 "find how the concentration of sodium thiosulfate affects the rate of its reaction with hydrochloric acid",
 dict(iv="concentration of thiosulfate, changed by mixing 50, 40, 30, 20, 10 cm³ of solution with water to 50 cm³ total",
      dv="time for the cross to disappear (s), timed with a stopwatch",
      ctrl="volume and concentration of acid; temperature of the solutions; total volume (50 cm³); same flask and cross; same observer",
      equip="conical flask, measuring cylinders or burettes, stopwatch, thermometer, paper with a cross",
      steps="Measure thiosulfate and water into the flask on the cross, add the acid, start the stopwatch, swirl, stop when the cross vanishes; rinse the flask",
      rep="at least 3 trials for each concentration and a mean time"),
 ("Calculate", f"Rate = 1000 ÷ mean time. Calculate the mean time and the rate for the 30 cm³ solution.",
  [f"Mean time = (48 + 50) ÷ 2 = {fmt(tmean[2],0)} s (1)", f"Rate = 1000 ÷ {fmt(tmean[2],0)} = {fmt(rate[2],1)} (units 1/s ×1000) (1)"], f"{fmt(tmean[2],0)} s; rate {fmt(rate[2],1)}"),
 ("Describe", "Describe the trend in the mean time as the volume of thiosulfate solution decreases.", ["The time taken increases as the volume (concentration) of thiosulfate decreases (1)"], "Time increases as concentration falls."),
 ("Comment", "Comment on the validity and reliability of the investigation.",
  ["Repeats agree closely (within 2 to 4 s) at most concentrations, so are reliable; the 10 cm³ trials differ by 4 s but are a smaller percentage of a longer time (1)", "Judging when the cross disappears is subjective, reducing validity (1)", "Keeping total volume, acid volume and temperature constant means only concentration changes (valid) (1)"],
  "Repeats agree; end-point is subjective; controls make it valid."),
 ("Justify", "Write a conclusion using the data.",
  [f"Rate increases as the concentration of thiosulfate increases: from {fmt(rate[4],1)} at 10 cm³ to {fmt(rate[0],1)} at 50 cm³ (1)", f"Concentration is 5 times greater, and the rate is about {fmt(rate[0]/rate[4],1)} times greater, so rate is roughly proportional to concentration (1)", "More particles per volume give more frequent collisions between thiosulfate and hydrogen ions (1)"],
  f"Rate rises from {fmt(rate[4],1)} to {fmt(rate[0],1)}; roughly proportional."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: deciding when the cross disappears depends on the observer (1)", "Effect: different people or lighting could give different times (1)", "Improvement: use a light sensor and data logger, or the same observer in the same light every time (1)"],
  "Use a light sensor."),
 ("Suggest", "Suggest how manufacturers could use this idea to speed up chemical production, and one risk.",
  ["Increase the concentration of reactants to produce more product in the same time (1)", "Risk/cost: higher concentrations are more hazardous (e.g. violent reaction, more hazardous waste) or cost more (1)"],
  "Higher concentration raises rate but increases hazards."))

# ---------------- C2 thermometric
V = [0, 5, 10, 15, 20, 25, 30, 35, 40]; Tm = [20.0, 22.2, 23.8, 25.1, 26.0, 26.7, 26.2, 25.6, 25.2]
rows = [[V[i], Tm[i]] for i in range(9)]
dT = 26.7 - 20.0; q = 50 * 4.18 * dT
bcd(T_CC, "HARD",
 "A student adds 1.0 mol/dm³ sodium hydroxide solution from a burette in 5.0 cm³ portions to 25.0 cm³ of 1.0 mol/dm³ hydrochloric acid in an insulated polystyrene cup. She stirs after each addition and records the highest temperature reached. The starting temperature of both solutions was 20.0 °C. The density of the solutions can be taken as 1.0 g/cm³ and the specific heat capacity as 4.18 J/g/°C.",
 ["Volume of NaOH added (cm³)", "Highest temperature (°C)"], rows,
 "find the volume of sodium hydroxide needed to neutralise hydrochloric acid using temperature changes",
 dict(iv="volume of sodium hydroxide added, 0 to 40 cm³ in 5 cm³ steps",
      dv="highest temperature of the mixture (°C), measured with a thermometer or temperature probe",
      ctrl="volume and concentration of acid; concentration of alkali; starting temperature of both solutions; same insulated cup and lid; stirring",
      equip="polystyrene cup with lid, burette, 25 cm³ pipette or measuring cylinder, thermometer (0.1 °C) or probe, stirrer, stand",
      steps="Place acid in the cup, measure the temperature, add alkali portions, stir, record the highest temperature each time",
      rep="repeat the whole series at least twice to compare results and find a mean"),
 ("Calculate", f"Use the highest temperature recorded to calculate the energy released in the reaction, using energy = mass × specific heat capacity × temperature change. Assume that the volume of solution is 50 cm³ at the neutralisation point.",
  [f"Temperature change = 26.7 − 20.0 = {fmt(dT)} °C (1)", f"Energy = 50 × 4.18 × {fmt(dT)} (1)", f"≈ {q:.0f} J (1.4 kJ) (1)"], f"{q:.0f} J"), None,
 ("Comment", "Comment on the reliability and validity of the data.",
  ["Reliability: only one run is shown, so no repeats to compare (1)", "Validity: insulation and a lid limit heat loss but some energy is still lost, so the highest temperature may be slightly low (1)", "Thermometer reads to 0.1 °C and readings were taken after stirring; a continuous probe would reduce error (1)"],
  "One run; heat loss; thermometer precision."),
 ("Justify", "Write a conclusion using the data, including the volume of sodium hydroxide that neutralises the acid.",
  ["The temperature rose to a maximum of 26.7 °C when 25 cm³ was added, so 25 cm³ of NaOH neutralises 25 cm³ acid (equal concentrations, reacting 1:1) (1)", "Neutralisation is exothermic, so energy is released to the solution until the acid is used up (1)", "After this, the temperature falls because extra cooler alkali is added and the mixture is diluted, with no more reaction (1)"],
  "Neutral at 25 cm³; peak 26.7 °C; exothermic."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: heat loss to the surroundings and thermometer reading error (1)", "Effect: the calculated energy would be lower than the true value (1)", "Improvement: use a lid and a data logger with a temperature probe, and take the maximum from a temperature-volume graph (1)"],
  "Use a lid and probe."),
 ("Suggest", "Suggest one way neutralisation reactions are used to protect the environment.",
  ["Factories neutralise acidic waste (with an alkali such as calcium hydroxide) before releasing it (1)", "Lakes/soils affected by acid rain are treated with lime to protect fish and plants (1)"],
  "Neutralising acidic waste and treating lakes with lime."))

# ---------------- C3 displacement
metals = ["Magnesium", "Zinc", "Iron", "Silver"]; ti = [21.0, 21.0, 20.5, 21.0]; tf = [44.5, 30.8, 27.0, 21.0]
dts = [round(tf[i] - ti[i], 1) for i in range(4)]
rows = [[metals[i], ti[i], tf[i], "to be calculated" if i in (1, 2) else dts[i]] for i in range(4)]
bcd(T_CC, "EASY",
 "More reactive metals displace less reactive metals from solutions of their salts, and the reaction releases heat. A student adds 1.0 g of each metal powder to 25 cm³ of 0.20 mol/dm³ copper(II) sulfate solution in a polystyrene cup, stirs, and records the highest temperature reached.",
 ["Metal powder", "Starting temperature (°C)", "Highest temperature (°C)", "Temperature change (°C)"], rows,
 "compare how strongly different metals displace copper from copper sulfate solution",
 dict(iv="type of metal powder (e.g. magnesium, zinc, iron, silver)",
      dv="temperature change of the solution (highest − starting), measured with a thermometer",
      ctrl="mass of metal (1.0 g); volume and concentration of copper sulfate; starting temperature; particle size of the powder; same cup, lid and stirring",
      equip="polystyrene cups with lids, thermometer (0.1 °C), balance, measuring cylinder, stirrer",
      steps="Measure the solution into the cup, record the temperature, add the metal, stir, record the highest temperature",
      rep="at least 3 trials for each metal and a mean temperature change"),
 ("Calculate", "Calculate the temperature change for zinc and for iron.",
  [f"Zinc: 30.8 − 21.0 = {fmt(dts[1])} °C (1)", f"Iron: 27.0 − 20.5 = {fmt(dts[2])} °C (1)"], f"Zinc {fmt(dts[1])} °C; iron {fmt(dts[2])} °C"),
 ("State", "State the order of the metals from the largest to the smallest temperature change.", ["Magnesium, zinc, iron, silver (1)"], "Mg > Zn > Fe > Ag"),
 ("Comment", "Comment on the validity and reliability of the investigation.",
  ["Only one trial per metal, so reliability cannot be judged (1)", "Different powders may have different particle sizes/surface areas which changes the speed of reaction and the heat loss (1)", "Heat loss to the surroundings and a thermometer with limited precision reduce validity (1)"],
  "No repeats; particle size; heat loss."),
 ("Justify", "Write a conclusion using the data.",
  ["Magnesium is the most reactive (largest temperature change of 23.5 °C), then zinc, then iron (1)", "Silver gave no temperature change (0.0 °C), so it does not displace copper because it is less reactive than copper (1)", "The more reactive the metal, the more energy is released when it displaces copper from solution (1)"],
  "Mg > Zn > Fe > Ag in reactivity; silver is less reactive than copper."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: heat is lost through the cup/lid and the powders react at different speeds (1)", "Effect: the highest temperature may not reflect the total energy released (1)", "Improvement: use lids and a temperature probe to log the temperature, and use the same particle size (1)"],
  "Lid and logger; same particle size."),
 ("Suggest", "Suggest how the reactivity series is used in recycling or mining.",
  ["Scrap iron can be added to waste copper(II) solutions to recover (displace) copper metal (1)", "This recycles valuable metal, cuts waste, and reduces the need for mining new ore (1)"],
  "Iron displaces copper from waste solutions."))

# ---------------- C4 solubility KNO3
mass10 = [3.2, 4.6, 6.4, 8.5, 11.0]; c1 = [21, 31, 39, 49, 61]; c2 = [19, 29, 41, 52, 59]
rows = [[mass10[i], c1[i], c2[i]] for i in range(5)]
cm = [mean([c1[i], c2[i]]) for i in range(5)]
bcd(T_MP, "MEDIUM",
 "A student measures how the solubility of potassium nitrate in water changes with temperature. She heats a weighed mass of potassium nitrate with 10.0 g of water in a boiling tube until it dissolves, then lets it cool slowly while stirring with a thermometer and records the temperature at which crystals first appear. She does this twice for each mass.",
 ["Mass of KNO₃ in 10.0 g water (g)", "Crystals first appear: trial 1 (°C)", "Trial 2 (°C)"], rows,
 "find how the solubility of potassium nitrate varies with temperature",
 dict(iv="mass of potassium nitrate in a fixed mass of water (e.g. 3.2, 4.6, 6.4, 8.5, 11.0 g in 10.0 g), which sets the temperature at saturation",
      dv="temperature at which crystals first appear on cooling (°C)",
      ctrl="mass of water (10.0 g); same rate of cooling; same stirring; same thermometer and tube",
      equip="boiling tubes, balance (0.01 g), thermometer, water bath, stirrer, hot plate or kettle",
      steps="Weigh the solid and water, heat until dissolved, remove, stir while cooling and note the temperature when crystals first appear",
      rep="repeat each mass at least twice more and calculate a mean temperature"),
 ("Calculate", "Calculate the solubility in g per 100 g of water for the sample with 6.4 g in 10.0 g, and the mean crystallisation temperature for the sample with 8.5 g.",
  ["Solubility = 6.4 × 10 = 64 g per 100 g of water (1)", f"Mean temperature = (49 + 52) ÷ 2 = {fmt(cm[3])} °C (1)"], f"64 g/100 g; {fmt(cm[3])} °C"),
 ("Describe", "Describe the trend in solubility with temperature.", ["Solubility increases as temperature increases (and increases faster at higher temperatures) (1)"], "Solubility rises with temperature."),
 ("Comment", "Comment on the validity and reliability of the results.",
  ["Reliability: pairs of results agree within 2 to 3 °C, which is fairly reliable (1)", "Validity: crystals are first seen by eye and solutions can be cooled below the true saturation temperature (supercooling), giving temperature errors (1)", "Same mass of water and cooling rate keep the test fair (1)"],
  "Pairs agree within 3 °C; eye judgement and supercooling reduce validity."),
 ("Justify", "Write a conclusion using the data.",
  [f"Potassium nitrate becomes more soluble as the temperature rises: about 32 g per 100 g of water at {fmt(cm[0],0)} °C and 110 g at {fmt(cm[4],0)} °C (1)", "That is more than three times as much (110 ÷ 32 ≈ 3.4) (1)", "Particles gain energy at higher temperature, so water particles separate ions from the crystal more effectively (1)"],
  "About 32 g at 20 °C rising to 110 g at 60 °C per 100 g."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: crystals are detected by eye and the temperature when they first appear depends on cooling speed (1)", "Effect: causes error in the temperature recorded (1)", "Improvement: cool slowly and steadily with constant stirring; use a temperature probe and a light sensor to detect cloudiness, and repeat more times (1)"],
  "Cool slowly; use a probe and sensor."),
 ("Suggest", "Suggest how this knowledge helps in making fertiliser or salt crystals in industry.",
  ["A hot saturated solution is cooled to crystallise the solid, and the solubility curve tells how much solid will crystallise (1)", "Controlling temperature maximises yield and reduces waste of material and energy (1)"],
  "Cooling crystallisation; yield control."))


# ---------------- C5 alcohol fuels
al = ["Methanol (1 carbon)", "Ethanol (2 carbons)", "Propan-1-ol (3 carbons)", "Butan-1-ol (4 carbons)"]
mb = [2.10, 1.80, 1.50, 1.40]; dTa = [23.0, 22.5, 21.5, 22.0]
qa = [200 * 4.18 * x for x in dTa]; epg = [qa[i] / mb[i] for i in range(4)]
rows = [[al[i], mb[i], dTa[i]] for i in range(4)]
bcd(T_CC, "MEDIUM",
 "A student compares four alcohols as fuels. She burns each in a spirit burner under a metal can containing 200 g of water, using the flame until the water has warmed by a similar amount. She weighs each burner before and after to find the mass of alcohol burnt, and records the rise in water temperature. Take the specific heat capacity of water as 4.18 J/g/°C.",
 ["Alcohol", "Mass of alcohol burnt (g)", "Temperature rise of water (°C)"], rows,
 "compare the energy released per gram when different alcohols are burnt",
 dict(iv="type of alcohol (methanol, ethanol, propan-1-ol, butan-1-ol)",
      dv="temperature rise of the water and mass of alcohol burnt, used to calculate energy per gram",
      ctrl="mass (200 g) of water; distance from flame to can; same can; starting temperature; draught shields",
      equip="spirit burners, copper or metal can, clamp stand, thermometer, balance (0.01 g), measuring cylinder, heat shield",
      steps="Weigh the burner, measure water and starting temperature, burn until the temperature has risen about 20 °C, extinguish, stir, record the highest temperature, reweigh the burner",
      rep="at least 3 trials for each alcohol and a mean energy per gram"),
 ("Calculate", "Calculate the energy released per gram of propan-1-ol, using energy = mass of water × 4.18 × temperature rise.",
  [f"Energy to water = 200 × 4.18 × 21.5 = {qa[2]:.0f} J (1)", f"Per gram = {qa[2]:.0f} ÷ 1.50 = {epg[2]:.0f} J/g (1)", f"Correct rounding/unit: about {epg[2]/1000:.1f} kJ/g (12 000 J/g to 2 sf) (1)"], f"{epg[2]/1000:.1f} kJ/g"), None,
 ("Comment", "Comment on the validity and reliability of the results.",
  ["Only one trial per alcohol, so reliability cannot be judged (1)", "Much of the energy is lost to the air, the can and as incomplete combustion (soot), so values are too low and results may differ between fuels (1)", "Using the same mass of water and the same distance helps make the comparison fair (1)"],
  "No repeats; heat loss and soot reduce validity."),
 ("Justify", "Write a conclusion using the data.",
  [f"Energy per gram increases with chain length: {epg[0]/1000:.1f} kJ/g (methanol), {epg[1]/1000:.1f} (ethanol), {epg[2]/1000:.1f} (propan-1-ol), {epg[3]/1000:.1f} (butan-1-ol) (1)", "Larger alcohol molecules contain a greater proportion of carbon and hydrogen (less oxygen already in the molecule) per gram, so more energy is released on burning (1)", "The experimental values are lower than data-book values because of heat loss (1)"],
  f"Energy per gram rises from {epg[0]/1000:.1f} to {epg[3]/1000:.1f} kJ/g."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: large heat losses to the surroundings and incomplete combustion (1)", "Effect: lower and inconsistent energy values (1)", "Improvement: use a draught shield and insulated calorimeter, and place the can closer to the flame (1)"],
  "Use shields and insulation."),
 ("Suggest", "Ethanol made from sugar cane is used as a fuel. Suggest one environmental advantage and one disadvantage.",
  ["Advantage: renewable, and the carbon dioxide released was taken in by the growing plants, so it can reduce net carbon emissions (1)", "Disadvantage: needs farmland that could grow food or cause deforestation, and fertiliser and energy are used in production (1)"],
  "Renewable but uses land."))

# ---------------- C6 electroplating
tt = [5, 10, 15, 20, 25]; mg_ = [0.05, 0.10, 0.14, 0.20, 0.24]
rows = [[tt[i], mg_[i]] for i in range(5)]
rt = mg_[-1] / 25
bcd(T_CC, "MEDIUM",
 "A student plates a steel key with copper. The key is the cathode and a copper plate is the anode, both in copper(II) sulfate solution. A constant current of 0.50 A is passed. At intervals she removes the key, rinses and dries it, then weighs it and records the mass gained.",
 ["Time (min)", "Mass of copper deposited (g)"], rows,
 "investigate how the time of electrolysis affects the mass of copper deposited",
 dict(iv="time the current flows, e.g. 5, 10, 15, 20, 25 minutes",
      dv="mass of copper deposited on the cathode (g), found by weighing before and after",
      ctrl="current (use a rheostat and ammeter); concentration and volume of copper sulfate; distance between electrodes; same electrodes",
      equip="power supply, ammeter, rheostat, copper and steel electrodes, copper sulfate solution, beaker, balance (0.01 g), stopwatch, propanone for drying",
      steps="Clean and weigh the cathode, set up the circuit, run for the time, remove, rinse, dry and reweigh; repeat for each time with a fresh cathode",
      rep="at least 3 runs for each time, calculate a mean mass gained"),
 ("Calculate", "Calculate the mean mass of copper deposited per minute over the 25 minutes.",
  ["Mass ÷ time = 0.24 ÷ 25 (1)", f"= {rt:.4f} g per minute (0.0096 g/min) (1)"], f"{rt:.4f} g/min"),
 ("Describe", "Describe the relationship between time and mass of copper deposited.", ["Mass increases steadily in direct proportion to time (the data fall on a straight line through the origin) (1)"], "Directly proportional."),
 ("Comment", "Comment on the reliability and validity of the data.",
  ["Only one run for each time is shown, so no check for anomalies (1)", "Mass readings to 0.01 g give a high percentage error at 0.05 g (about 20%) (1)", "Wet or flaking copper when weighed will affect values; a steady current keeps the test valid (1)"],
  "No repeats; small masses; drying/flaking."),
 ("Justify", "Write a conclusion using the data and the process at the cathode.",
  ["The mass of copper increases in proportion to time at constant current (e.g. 0.10 g at 10 min, 0.20 g at 20 min) (1)", "Copper ions gain electrons at the cathode: Cu²⁺ + 2e⁻ → Cu (1)", "A constant current means charge flows at a steady rate, so copper is deposited at a steady rate (1)"],
  "Mass ∝ time; Cu²⁺ + 2e⁻ → Cu."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: weighing small masses; current may drift as the solution changes (1)", "Effect: uncertainty in the rate (1)", "Improvement: use longer times or larger electrodes to get larger masses, dry with propanone and keep the current constant with a rheostat/ammeter (1)"],
  "Larger masses and constant current."),
 ("Suggest", "Suggest one environmental problem caused by electroplating industries and one way to reduce it.",
  ["Waste solutions contain toxic heavy metal ions that can harm aquatic life if released (1)", "Treat and recycle the waste solutions, recover the metals, or use closed rinsing systems (1)"],
  "Toxic waste; treatment and recycling."))

# ---------------- C7 titration
tit = [24.60, 23.45, 23.50, 23.40]
mt_ = mean(tit[1:])
nNaOH = 0.100 * mt_ / 1000
cdil = nNaOH / 0.025; corig = cdil * 10; gdm = corig * 60
rows = [["Rough", tit[0]], ["1", tit[1]], ["2", tit[2]], ["3", tit[3]]]
bcd(T_CC, "HARD",
 "A bottle of vinegar claims to contain at least 5.0 g of ethanoic acid (CH₃COOH) per 100 cm³. A technician dilutes 25.0 cm³ of the vinegar to 250 cm³ with distilled water. She titrates 25.0 cm³ portions of the diluted vinegar against 0.100 mol/dm³ sodium hydroxide, using phenolphthalein as the indicator. The equation is CH₃COOH + NaOH → CH₃COONa + H₂O. The relative formula mass of ethanoic acid is 60.",
 ["Titration", "Volume of NaOH added (cm³)"], rows,
 "find the concentration of ethanoic acid in vinegar by titration",
 dict(iv="the volume of sodium hydroxide added from the burette until the end-point (reading the titre)",
      dv="titre (cm³) at the colour change of the indicator, giving the concentration of acid",
      ctrl="same 25.0 cm³ volume of diluted vinegar each time; same concentration of NaOH; same indicator and number of drops; swirl at a constant rate",
      equip="burette, pipette and filler, conical flask, white tile, funnel, indicator, volumetric flask, 0.100 mol/dm³ NaOH",
      steps="Pipette 25.0 cm³ vinegar into a flask, add indicator, run NaOH in from the burette (rough, then drop by drop near the end), swirl, record the titre at the first permanent pink",
      rep="repeat until at least two concordant titres (within 0.10 cm³) are obtained, then take the mean of the concordant values"),
 ("Calculate", "Calculate the concentration of ethanoic acid in the original vinegar in mol/dm³. Use the mean of the concordant titres.",
  [f"Mean of concordant titres = {mt_:.2f} cm³; moles NaOH = 0.100 × {mt_:.2f} ÷ 1000 = {nNaOH:.6f} mol (1)", f"Moles acid in 25.0 cm³ = same (1:1) so concentration of diluted acid = {nNaOH:.6f} ÷ 0.0250 = {cdil:.4f} mol/dm³ (1)", f"Original vinegar: × 10 = {corig:.3f} mol/dm³ (0.94 mol/dm³) (1)"], f"{corig:.2f} mol/dm³"), None,
 ("Comment", "Comment on the reliability and validity of the results.",
  ["The rough titre (24.60) is higher because the end-point was overshot; it is correctly excluded (1)", "The three accurate titres agree within 0.10 cm³ (23.40 to 23.50), so the results are reliable (1)", "Phenolphthalein is suitable for a weak acid and strong alkali; errors in the dilution or the pipette affect validity (1)"],
  "Rough excluded; concordant within 0.10; indicator suitable."),
 ("Justify", "Write a conclusion that tests the label claim, using your calculation. The mass concentration = mol/dm³ × 60.",
  [f"Mass concentration = {corig:.3f} × 60 = {gdm:.1f} g/dm³ (about 5.6 g per 100 cm³) (1)", "This is greater than the label minimum of 5.0 g per 100 cm³ (50 g/dm³), so the claim is supported (1)", "The concordant titres give confidence in this value (1)"],
  f"{gdm:.1f} g/dm³ (5.6 g per 100 cm³) which is more than 5.0 g per 100 cm³."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: overshooting the end-point by one drop (about 0.05 cm³) and judging the faint pink colour (1)", "Effect: error in the titre, so in the final concentration (1)", "Improvement: add NaOH drop by drop near the end, use a white tile, or use a pH meter (1)"],
  "Add dropwise near the end; use a white tile or pH meter."),
 ("Suggest", "Suggest why accurate measurement of the acid concentration in vinegar matters to a food company.",
  ["The preservative effect and safety of pickles depend on enough acid (1)", "Accurate labels meet food laws and keep consumer trust (1)"],
  "Preservation and labelling accuracy."))

# ---------------- C8 pond nitrate
dist = [10, 30, 50, 100, 200]; n1 = [42, 31, 22, 12, 6]; n2 = [45, 29, 23, 14, 5]
rows = [[dist[i], n1[i], n2[i]] for i in range(5)]
n100 = mean([12, 14]); m10 = mean([42, 45]); m200 = mean([6, 5])
bcd(T_EE, "EASY",
 "A farmer uses nitrate fertiliser on a field. A ditch flows away from the field, and students collect water samples from points along the ditch on two different days. They use a nitrate test kit that gives a reading in mg per dm³ for the water sample, comparing the colour with a colour chart.",
 ["Distance from the field (m)", "Nitrate, day 1 (mg/dm³)", "Nitrate, day 2 (mg/dm³)"], rows,
 "investigate how the distance from the field affects the nitrate concentration in the ditch water",
 dict(iv="distance along the ditch from the field, e.g. 10, 30, 50, 100, 200 m",
      dv="nitrate concentration (mg/dm³) found with a test kit or nitrate probe",
      ctrl="depth and position of sampling; same test kit/probe; time of day; rainfall conditions/flow rate",
      equip="sample bottles, nitrate test kit or probe, tape measure, gloves, marker",
      steps="Measure the distances, collect 250 cm³ at the same depth in the middle of the ditch, test immediately",
      rep="repeat on at least 3 days and calculate a mean"),
 ("Calculate", "Calculate the mean nitrate concentration at 100 m.",
  [f"(12 + 14) ÷ 2 = {fmt(n100)} (1)", f"{fmt(n100)} mg/dm³ (1)"], f"{fmt(n100)} mg/dm³"), None,
 ("Comment", "Comment on the reliability and validity of the data.",
  ["The two days agree within 3 mg/dm³ at each point, so results are fairly reliable (1)", "Only two repeats are shown, so reliability is limited (1)", "Matching the colour of a test kit by eye is subjective and rainfall changes the concentration, reducing validity (1)"],
  "Two days agree; few repeats; colour matching subjective."),
 ("Justify", "Write a conclusion using the data.",
  [f"Nitrate concentration decreases with distance from the field (mean {fmt(m10)} mg/dm³ at 10 m to {fmt(m200)} mg/dm³ at 200 m, a fall of {fmt((m10-m200)/m10*100,0)}%) (1)", "The fertiliser reaches the ditch in run-off from the field (1)", "Further along, the nitrate is diluted by other water and taken up by plants and algae (1)"],
  f"Falls from {fmt(m10)} to {fmt(m200)} mg/dm³; dilution and plant uptake."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: only five sampling points, and only two days (1)", "Effect: rainfall on one day might have changed concentrations (1)", "Improvement: sample more points and on more days, using a nitrate probe (1)"],
  "More points and days; probe."),
 ("Suggest", "Suggest one environmental problem caused by nitrate run-off, and one action farmers could take.",
  ["Nitrates cause eutrophication: algal blooms block light, and decomposition lowers oxygen, killing fish (1)", "Farmers can apply less fertiliser, avoid spreading before rain, or leave buffer strips of vegetation beside ditches (1)"],
  "Eutrophication; buffer strips, less fertiliser."))

# ---------------- C9 distillation
tmin2 = [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]; tdis = [22, 40, 62, 77, 78, 78, 79, 85, 96, 99]
rows = [[tmin2[i], tdis[i]] for i in range(10)]
rr = (77 - 22) / 6
bcd(T_MP, "MEDIUM",
 "A student separates a mixture of 25 cm³ ethanol and 25 cm³ water by simple distillation. The mixture is heated gently in a flask with anti-bumping granules, fitted with a thermometer at the neck, and a condenser. The temperature of the vapour at the thermometer is recorded every 2 minutes. The boiling point of ethanol is 78 °C and of water is 100 °C.",
 ["Time (min)", "Temperature at thermometer (°C)"], rows,
 "separate ethanol from water by distillation and show how the vapour temperature changes with time",
 dict(iv="time of heating (the vapour temperature is recorded every 2 minutes)",
      dv="temperature of the vapour at the thermometer (°C), and the volume of distillate collected",
      ctrl="steady heating rate (same heater setting); thermometer bulb level with the side arm; flow of cooling water; mixture composition",
      equip="round-bottomed flask, thermometer, Liebig condenser, heating mantle, anti-bumping granules, receiver flask, stopwatch",
      steps="Assemble the apparatus, heat with a mantle not a naked flame (ethanol is flammable), heat steadily, record the temperature every 2 minutes, collect different fractions separately in labelled flasks",
      rep="repeat the distillation at least twice with fresh mixture and compare temperature curves"),
 ("Calculate", "Calculate the mean rate of temperature rise over the first 6 minutes.",
  ["(77 − 22) ÷ 6 (1)", f"= {fmt(rr)} °C per minute (1)"], f"{fmt(rr)} °C per minute"),
 ("Describe", "Describe the trend in temperature over the 18 minutes.", ["Temperature rises quickly to about 77 °C, stays almost constant at 77 to 79 °C for around 6 minutes, then rises again towards 99 °C (1)"], "Rise, plateau near 78 °C, rise again."),
 ("Comment", "Comment on the validity and reliability of the investigation.",
  ["The temperature was measured only once at 2 minute intervals, and only one distillation was carried out (reliability) (1)", "The purity of the distillate was not tested, so the temperature alone does not show the separation was successful (validity) (1)", "The thermometer must be at the vapour outlet; otherwise the reading is wrong (1)"],
  "One run; purity not tested; thermometer position."),
 ("Justify", "Write a conclusion using the data and the boiling points.",
  ["The plateau at 77 to 79 °C matches the boiling point of ethanol (78 °C), so ethanol distils off first (1)", "Once most ethanol has gone the temperature rises toward 100 °C as water starts to distil (1)", "The liquids separate because they have different boiling points (1)"],
  "Ethanol distils at 78 °C then water near 100 °C."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: simple distillation gives incomplete separation because some water evaporates with the ethanol (1)", "Effect: the first fraction is not pure ethanol (1)", "Improvement: use a fractionating column, collect small fractions and test each by burning or density (1)"],
  "Use a fractionating column and test fractions."),
 ("Suggest", "Distillation of fermented sugar is used to make bioethanol. Suggest one environmental advantage and one disadvantage of the process.",
  ["Advantage: ethanol is a renewable fuel that can replace some petrol (1)", "Disadvantage: distillation uses a lot of energy (often from fossil fuels), and growing crops uses land (1)"],
  "Renewable fuel; energy-intensive."))

# ---------------- C10 gas volume
mgm = [0.05, 0.10, 0.15, 0.20, 0.25]; vh = [48, 97, 146, 190, 244]
rows = [[mgm[i], vh[i]] for i in range(5)]
nMg = 0.20 / 24; vth = nMg * 24000; pcy = 190 / vth * 100
pcs = [vh[i] / (mgm[i] / 24 * 24000) * 100 for i in range(5)]
bcd(T_CC, "HARD",
 "Magnesium reacts with dilute hydrochloric acid: Mg + 2HCl → MgCl₂ + H₂. A student adds different masses of magnesium ribbon to an excess of 1.0 mol/dm³ acid (50 cm³) in a conical flask connected to a gas syringe, and records the total volume of hydrogen collected when the reaction has finished. The room temperature was 20 °C. At room temperature 1 mol of gas occupies 24 000 cm³. The relative atomic mass of magnesium is 24.",
 ["Mass of magnesium (g)", "Volume of hydrogen (cm³)"], rows,
 "find how the mass of magnesium affects the volume of hydrogen produced",
 dict(iv="mass of magnesium ribbon, e.g. 0.05, 0.10, 0.15, 0.20, 0.25 g",
      dv="total volume of hydrogen collected in a gas syringe (cm³) after the reaction has finished",
      ctrl="volume and concentration of acid (in excess); temperature; same apparatus; ribbon cleaned of oxide",
      equip="balance (0.001 g), conical flask, gas syringe, bung, measuring cylinder, thermometer",
      steps="Weigh the ribbon, place acid in the flask, connect the gas syringe, add the magnesium and quickly replace the bung, read the final volume when the reaction stops",
      rep="at least 3 repeats for each mass and a mean"),
 ("Calculate", "Calculate the theoretical volume of hydrogen for 0.20 g of magnesium, and the percentage of this theoretical volume that was collected.",
  [f"Moles Mg = 0.20 ÷ 24 = {nMg:.5f} mol (1)", f"1 mol Mg gives 1 mol H₂, so volume = {nMg:.5f} × 24 000 = {vth:.0f} cm³ (1)", f"Percentage = 190 ÷ {vth:.0f} × 100 = {pcy:.0f}% (1)"], f"{vth:.0f} cm³; {pcy:.0f}%"), None,
 ("Comment", "Comment on the validity and reliability of the results.",
  ["Only one set of results is shown, so no repeats to assess reliability (1)", "All volumes are slightly lower than the theoretical values, suggesting gas escapes before the bung is replaced (1)", "Using an excess of acid and the same volume ensures that the magnesium is the limiting reactant (valid) (1)"],
  "No repeats; gas lost; excess acid ensures valid test."),
 ("Justify", "Write a conclusion using the data and the theoretical values.",
  [f"The volume of hydrogen is directly proportional to the mass of magnesium (about 960 to 980 cm³ per gram) (1)", f"Measured volumes are {min(pcs):.0f}% to {max(pcs):.0f}% of the theoretical volume (1000 cm³ per gram), consistent with a small loss of gas (1)", "Each mole of magnesium produces one mole of hydrogen, so more magnesium means more hydrogen (1)"],
  f"Proportional; {min(pcs):.0f} to {max(pcs):.0f}% of theory."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: some hydrogen escapes before the bung is fitted; hydrogen is slightly soluble (1)", "Effect: measured volumes are lower than theoretical (1)", "Improvement: put the magnesium in a small tube inside the flask and tilt it after the bung is on (1)"],
  "Seal before reaction starts."),
 ("Suggest", "Suggest one environmental advantage and one problem of using hydrogen as a fuel.",
  ["Advantage: burns to form only water, so no carbon dioxide is released at the point of use (1)", "Problem: producing hydrogen needs energy (for example from fossil fuels), and storing it is difficult and hazardous (1)"],
  "No CO2 from burning; energy needed to make it."))

# ---------------- C11 chalk and acid rain
ph = [2, 3, 4, 5, 6]; mfin = [3.20, 4.05, 4.60, 4.85, 4.95]
lost = [round(5.00 - x, 2) for x in mfin]
rows = [[ph[i], 5.00, mfin[i]] for i in range(5)]
bcd(T_EE, "EASY",
 "Acid rain damages statues and buildings made of limestone. To model this, a student places a 5.00 g piece of chalk (calcium carbonate) in 100 cm³ of dilute acid of different pH. After 24 hours she removes each piece, dries it thoroughly and weighs it again.",
 ["pH of the solution", "Starting mass (g)", "Final mass (g)"], rows,
 "find how the pH of acid rain affects the mass lost by chalk",
 dict(iv="pH of the dilute acid solution, e.g. pH 2, 3, 4, 5, 6",
      dv="mass lost by the chalk after 24 hours (g)",
      ctrl="starting mass and shape of chalk; volume of solution; time; temperature",
      equip="chalk pieces, balance (0.01 g), pH meter or indicator, beakers, measuring cylinder, dilute acid, oven or paper for drying",
      steps="Weigh the chalk, place it in each solution for 24 hours, remove, dry fully, reweigh and calculate the loss",
      rep="at least 3 pieces of chalk at each pH and a mean loss"),
 ("Calculate", "Calculate the mass lost and the percentage of mass lost for the chalk in the pH 4 solution.",
  [f"Mass lost = 5.00 − 4.60 = {lost[2]:.2f} g (1)", f"Percentage = {lost[2]:.2f} ÷ 5.00 × 100 = {lost[2]/5*100:.1f}% (1)"], f"{lost[2]:.2f} g; {lost[2]/5*100:.1f}%"),
 ("Describe", "Describe the trend shown in the results.", ["The lower the pH (the more acidic the solution), the greater the mass lost by the chalk (1)"], "More mass lost at lower pH."),
 ("Comment", "Comment on the reliability and validity of the investigation.",
  ["Only one piece of chalk was used at each pH, so reliability cannot be judged (1)", "Chalk pieces may not have the same surface area, and incomplete drying changes the final mass (validity) (1)", "Using the same time, volume and starting mass keeps the comparison fair (1)"],
  "One piece; surface area and drying; fair controls."),
 ("Justify", "Write a conclusion using the data.",
  [f"Mass lost increases as pH decreases: {lost[0]:.2f} g ({lost[0]/5*100:.0f}%) at pH 2 compared with {lost[4]:.2f} g ({lost[4]/5*100:.0f}%) at pH 6 (1)", "Hydrogen ions in the acid react with calcium carbonate: CaCO₃ + 2H⁺ → Ca²⁺ + H₂O + CO₂, removing the solid (1)", "A lower pH means a higher concentration of hydrogen ions, so the reaction is faster (1)"],
  f"{lost[0]:.2f} g at pH 2 to {lost[4]:.2f} g at pH 6."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: pieces of chalk may crumble, losing fragments, and are not dried equally (1)", "Effect: mass change may not be due to reaction alone (1)", "Improvement: use identical marble chips, dry them in an oven for the same time, and repeat (1)"],
  "Use identical chips and dry properly."),
 ("Suggest", "Suggest how acid rain from burning fossil fuels could be reduced and why this matters for historic buildings.",
  ["Fit scrubbers (flue gas desulfurisation) or use low-sulfur fuel and cleaner energy to cut sulfur dioxide emissions (1)", "This slows the dissolving of limestone, protecting cultural heritage and avoiding costly repairs (1)"],
  "Reduce SO2 emissions to protect buildings."))


# =========================== BCD: PHYSICS ===========================
# ---------------- P1 specific heat capacity
mets = ["Aluminium", "Iron", "Copper"]; t_end = [32.5, 45.0, 49.0]
dTm = [x - 20.0 for x in t_end]; E = 50 * 240
cs = [E / (1.0 * x) for x in dTm]
rows = [[mets[i], 1.0, 20.0, t_end[i]] for i in range(3)]
bcd(T_EN, "HARD",
 "A cookware company compares three metals for pan bases. Identical 1.0 kg blocks of aluminium, iron and copper, each with a hole for a heater and a hole for a thermometer, are wrapped in thick insulation. A 50 W electric heater is switched on for 240 s in each block. The temperature of each block is recorded before heating and just after the heater is switched off.",
 ["Metal", "Mass (kg)", "Starting temperature (°C)", "Final temperature (°C)"], rows,
 "compare the specific heat capacities of different metals using an electric heater",
 dict(iv="type of metal (aluminium, iron, copper)",
      dv="temperature rise of the block (°C), used with energy supplied to find specific heat capacity",
      ctrl="mass of each block (1.0 kg); power of the heater and heating time (240 s); starting temperature; insulation; thermometer position",
      equip="metal blocks, 50 W heater, joulemeter or power supply, thermometer, stopwatch, balance, insulation, a few drops of oil in the thermometer hole",
      steps="Weigh the block, insert heater and thermometer, record the start temperature, heat for 240 s, record the highest temperature",
      rep="at least 3 trials for each block (cooling to room temperature each time) and a mean temperature rise"),
 ("Calculate", "The energy supplied = power × time. Calculate the specific heat capacity of copper, using c = E ÷ (m × ΔT).",
  [f"Energy = 50 × 240 = {E} J and ΔT = 49.0 − 20.0 = {fmt(dTm[2])} °C (1)", f"c = {E} ÷ (1.0 × {fmt(dTm[2])}) (1)", f"= {cs[2]:.0f} J/kg/°C (414 J/kg/°C) (1)"], f"{cs[2]:.0f} J/kg/°C"), None,
 ("Comment", "Comment on the validity and reliability of the results.",
  ["Only one result per metal is shown, so reliability cannot be judged (1)", "Some energy is lost to the surroundings, so ΔT is lower than expected and the calculated c is too high (validity) (1)", "Heat may not spread evenly through a block, so the thermometer reading may not be the average temperature (1)"],
  "No repeats; heat loss; uneven heating."),
 ("Justify", "Write a conclusion using the data. Data-book values are aluminium 900, iron 450 and copper 385 J/kg/°C.",
  [f"Aluminium has the highest specific heat capacity ({cs[0]:.0f} J/kg/°C), then iron ({cs[1]:.0f}), then copper ({cs[2]:.0f}) (1)", "Aluminium needs most energy per kg for each °C and so shows the smallest temperature rise (1)", "All results are 7 to 8% above the data-book values, consistent with heat loss making ΔT too small (1)"],
  f"c: Al {cs[0]:.0f}, Fe {cs[1]:.0f}, Cu {cs[2]:.0f} J/kg/°C; about 7% above book values."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: energy is lost to the surroundings, and the heater power may be less than 50 W (1)", "Effect: c is overestimated (1)", "Improvement: use better insulation and a joulemeter to measure the energy supplied, and stir/allow time for even heating (1)"],
  "Insulate and measure energy with a joulemeter."),
 ("Suggest", "Suggest how the choice of metal for cookware affects energy use and the environment.",
  ["A low specific heat capacity metal such as copper heats up with less energy, so cooking uses less electricity or gas (1)", "Mining and making metals such as copper has environmental costs, so durable cookware that is recycled reduces impact (1)"],
  "Low c saves energy; mining has costs."))

# ---------------- P2 filament lamp
Vv = [1, 2, 3, 4, 5, 6]; Ia = [0.10, 0.19, 0.26, 0.31, 0.35, 0.38]
Rr = [Vv[i] / Ia[i] for i in range(6)]
rows = [[Vv[i], Ia[i]] for i in range(6)]
bcd(T_WL, "HARD",
 "A student investigates a 6 V filament lamp. She connects the lamp in series with an ammeter and a variable resistor, and connects a voltmeter across the lamp. By adjusting the variable resistor she changes the potential difference across the lamp and reads the current. Resistance is calculated using R = V ÷ I.",
 ["Potential difference V (V)", "Current I (A)"], rows,
 "find how the potential difference across a filament lamp affects the current through it",
 dict(iv="potential difference across the lamp, e.g. 1, 2, 3, 4, 5, 6 V (using the variable resistor)",
      dv="current through the lamp (A) read from the ammeter",
      ctrl="same lamp; room temperature; time between readings (switch off to cool); same meters and range",
      equip="6 V lamp, power supply, variable resistor, ammeter, voltmeter, connecting wires, switch",
      steps="Build a series circuit with the voltmeter across the lamp, set the voltage, read the current and voltage, switch off, repeat for each voltage",
      rep="repeat each reading three times (also in the reverse order) and use the mean"),
 ("Calculate", "Calculate the resistance of the lamp at 3 V and at 6 V.",
  [f"3 V: R = 3 ÷ 0.26 = {Rr[2]:.1f} Ω (1)", f"6 V: R = 6 ÷ 0.38 = {Rr[5]:.1f} Ω (1)"], f"{Rr[2]:.1f} Ω; {Rr[5]:.1f} Ω"),
 ("Describe", "Describe how the resistance of the lamp changes as the potential difference increases.", ["The resistance increases as the potential difference increases (from 10.0 Ω to 15.8 Ω) (1)"], "Resistance increases."),
 ("Comment", "Comment on the validity and reliability of the investigation.",
  ["Only one reading at each voltage, so there is no check on reliability (1)", "Analogue meters read to about 0.01 A introduce errors, particularly for small currents (1)", "Leaving the lamp on between readings lets it heat up, so the lamp's temperature is not controlled (validity) (1)"],
  "No repeats; meter precision; lamp heating."),
 ("Justify", "Write a conclusion using the data and the particle model of electricity.",
  ["Current increases as potential difference increases, but not in direct proportion, so the lamp is not an ohmic conductor (1)", "Resistance rises from 10.0 Ω at 1 V to 15.8 Ω at 6 V (1)", "The filament heats up, so metal ions vibrate more and collide with electrons more often, impeding charge flow (1)"],
  "Non-ohmic; resistance 10.0 to 15.8 Ω; filament heats."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: the lamp heats during measurement and readings are taken by eye (1)", "Effect: the readings drift and the temperature is not controlled (1)", "Improvement: use digital meters or a data logger taking readings quickly, with repeats in both directions (1)"],
  "Digital meters or data logger; repeats."),
 ("Suggest", "Filament lamps are being replaced by LED lamps. Suggest why this helps the environment.",
  ["Filament lamps waste most of their energy as thermal energy; LED lamps are more efficient (1)", "Less electricity is needed, reducing fuel burnt in power stations and carbon dioxide emissions (1)"],
  "LEDs are efficient; less fossil fuel."))

# ---------------- P3 spring
mass = [0, 100, 200, 300, 400, 500, 600]
Fn = [m / 100 for m in mass]
ln = [12.0, 16.0, 20.1, 24.0, 28.0, 31.0, 33.5]
ex = [round(x - 12.0, 1) for x in ln]
rows = [[mass[i], fmt(Fn[i]), ln[i]] for i in range(7)]
k = 3.0 / 0.120
bcd(T_FM, "MEDIUM",
 "A bicycle seat uses a spring in its support. A student tests a spring by hanging masses from it one at a time and measuring its length against a ruler fixed beside it. The force is calculated from the mass using 1 N = 100 g. The original length of the spring with no mass was 12.0 cm.",
 ["Mass (g)", "Force (N)", "Length of spring (cm)"], rows,
 "find how the extension of a spring depends on the force applied",
 dict(iv="force applied (by adding 100 g masses up to 600 g)",
      dv="extension of the spring (length − original length), measured with a ruler (cm)",
      ctrl="same spring; same ruler and starting position; temperature; read with the eye level with the pointer; wait for the spring to settle",
      equip="spring, stand and clamp, 100 g masses with hanger, metre rule or ruler with pointer",
      steps="Measure the original length, add 100 g, wait until still, measure the new length, repeat adding masses; also record while unloading",
      rep="repeat the whole loading series at least three times (new readings) and use means"),
 ("Calculate", "Use the result for a force of 3.0 N to calculate the spring constant in N/m (k = F ÷ x).",
  ["Extension = 24.0 − 12.0 = 12.0 cm = 0.120 m (1)", f"k = 3.0 ÷ 0.120 = {k:.0f} N/m (1)"], f"{k:.0f} N/m"),
 ("Describe", "Describe the relationship between force and extension shown in the data.", ["Extension is directly proportional to force up to 4 N (4.0 cm per N), but above 4 N the extension per newton increases/is less than proportional (1)"], "Proportional up to 4 N, then not."),
 ("Comment", "Comment on the validity and reliability of the results.",
  ["There are no repeats, so reliability is unknown (1)", "Reading the position of the bottom of the spring by eye above or below the pointer adds parallax error (1)", "Weights above 4 N may permanently stretch the spring, so later readings may differ if repeated (validity) (1)"],
  "No repeats; parallax; permanent stretching."),
 ("Justify", "Write a conclusion using the data.",
  ["Hooke's law holds up to 4.0 N: each extra 1 N adds about 4.0 cm (k = 25 N/m) (1)", "Beyond 4 N the spring stretches less proportionally, so the limit of proportionality has been passed (1)", "Above this limit the spring may not return to its original length (elastic limit exceeded) (1)"],
  "Hooke's law to 4 N; k = 25 N/m."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: reading the length by eye and only one set of readings (1)", "Effect: random errors of ±1 mm or more affect k (1)", "Improvement: add a pointer and set square, repeat loading and unloading and plot a graph to find the line of best fit (1)"],
  "Pointer, repeats, line of best fit."),
 ("Suggest", "Suggest why engineers designing bicycle seats need to know the limit of proportionality of a spring.",
  ["Above the limit the spring is permanently deformed and no longer absorbs shocks properly (1)", "This could cause the seat to fail and injure the rider, so safe working loads must be well below this limit (1)"],
  "Permanent deformation causes failure and safety risk."))

# ---------------- P4 friction
surf = ["Carpet", "Wooden floor", "Dry tile", "Wet tile"]
F = [[8.0, 8.4, 8.2], [5.1, 5.0, 5.2], [4.0, 4.2, 3.8], [2.5, 2.3, 2.4]]
rows = [[surf[i]] + F[i] for i in range(4)]
fm = [mean(x) for x in F]
bcd(T_FM, "EASY",
 "A school wants to choose a new floor for a corridor. A student attaches a newton meter to a rubber-soled shoe loaded with a 1.0 kg mass, and pulls it at a steady slow speed across a flat sample of each flooring. The reading on the newton meter while the shoe moves steadily is the force of friction. Three readings were taken for each surface.",
 ["Floor surface", "Force 1 (N)", "Force 2 (N)", "Force 3 (N)"], rows,
 "compare the friction between a shoe and different floor surfaces",
 dict(iv="type of floor surface (carpet, wooden floor, dry tile, wet tile)",
      dv="force needed to pull the shoe at a steady speed (N), read from a newton meter",
      ctrl="same shoe and sole; same mass on the shoe (1.0 kg); same speed of pulling; same size of sample; pulled in the same direction",
      equip="shoe, 1.0 kg mass, newton meter (0 to 10 N), samples of flooring, string or hook",
      steps="Place the loaded shoe on the surface, pull steadily in a straight line with the meter parallel to the surface and read the force while moving",
      rep="at least 3 pulls on each surface and a mean"),
 ("Calculate", "Calculate the mean force for the carpet and for the wet tile.",
  [f"Carpet: (8.0 + 8.4 + 8.2) ÷ 3 = {fm[0]:.1f} N (1)", f"Wet tile: (2.5 + 2.3 + 2.4) ÷ 3 = {fm[3]:.1f} N (1)"], f"Carpet {fm[0]:.1f} N; wet tile {fm[3]:.1f} N"),
 ("State", "State which surface gave the greatest friction and which gave the least.", ["Greatest on carpet and least on wet tile (1)"], "Greatest carpet; least wet tile."),
 ("Comment", "Comment on the validity and reliability of the investigation.",
  ["The three forces for each surface are close (within 0.4 N), so results are reliable (1)", "It is hard to pull at a perfectly steady speed, so the meter reading fluctuates, adding error (1)", "Using the same shoe and mass for each surface makes the comparison valid (1)"],
  "Repeats close; steady speed difficult; same shoe and mass."),
 ("Justify", "Write a conclusion using the data.",
  [f"Friction was greatest on carpet ({fm[0]:.1f} N) and least on wet tile ({fm[3]:.1f} N) (1)", "Rough or fibrous surfaces grip the shoe more, so more force is needed to slide it (1)", "Water forms a thin layer between the shoe and the tile, which reduces contact and friction (1)"],
  f"Carpet {fm[0]:.1f} N > wood > dry tile > wet tile {fm[3]:.1f} N."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: the shoe is pulled by hand at an uneven speed (1)", "Effect: force readings fluctuate and are not exact (1)", "Improvement: use a motor or a force sensor with a data logger to pull at constant speed and record the force (1)"],
  "Use a force sensor and constant speed."),
 ("Suggest", "Suggest what the school should do to reduce the risk of slipping in the corridor.",
  ["Use a flooring with high friction (such as textured non-slip tile or carpet) in wet areas (1)", "Place warning signs and mats at the doors and clean spills quickly to reduce injuries (1)"],
  "Non-slip flooring and warning signs."))

# ---------------- P5 solar heater
bt = ["Matt black", "Matt white", "Shiny silver", "Clear (no paper)"]; tfin = [38.5, 28.0, 25.5, 30.5]
rows = [[bt[i], 20.0, tfin[i]] for i in range(4)]
rises = [x - 20.0 for x in tfin]
bcd(T_EN, "EASY",
 "A company designs a solar water heater. A student models it using four identical clear plastic bottles, each holding 300 cm³ of water at 20.0 °C. Three of the bottles are wrapped in paper of a different colour (leaving a clear window for a thermometer) and the fourth is left clear. The bottles are placed side by side on a table in direct sunshine for 30 minutes and the water temperature is then measured.",
 ["Bottle surface", "Starting temperature (°C)", "Temperature after 30 min (°C)"], rows,
 "compare how well surfaces of different colours absorb the Sun's energy to heat water",
 dict(iv="colour or surface of the bottle (matt black, matt white, shiny silver, clear)",
      dv="temperature rise of the water after 30 minutes (°C)",
      ctrl="volume and starting temperature of water; position and angle to the Sun; time of exposure; type of bottle",
      equip="four identical bottles, coloured paper or foil, thermometers or temperature probes, measuring cylinder, stopwatch",
      steps="Fill each bottle with water, record the temperature, place side by side in the sun, record the temperature after 30 minutes",
      rep="repeat on at least three sunny days (or with three sets of bottles) and calculate means"),
 ("Calculate", "Calculate the temperature rise for the matt black bottle and for the shiny silver bottle.",
  [f"Matt black: 38.5 − 20.0 = {fmt(rises[0])} °C (1)", f"Shiny silver: 25.5 − 20.0 = {fmt(rises[2])} °C (1)"], f"{fmt(rises[0])} °C; {fmt(rises[2])} °C"),
 ("State", "State the order of the surfaces from the largest to the smallest temperature rise.", ["Matt black, clear, matt white, shiny silver (1)"], "Black > clear > white > silver"),
 ("Comment", "Comment on the validity and reliability of the investigation.",
  ["Only one trial on one day, so reliability is unknown (1)", "Clouds and shadows could change the energy received by each bottle, and bottles side by side may shade each other (1)", "Water at the centre may be cooler than at the edge, so thermometer position affects results (validity) (1)"],
  "One trial; cloud and shadow; position of thermometer."),
 ("Justify", "Write a conclusion using the data.",
  [f"The matt black bottle warmed most ({fmt(rises[0])} °C), the shiny silver the least ({fmt(rises[2])} °C) (1)", "Dark, matt surfaces absorb more infrared and visible radiation, so more energy is transferred to the water (1)", "Shiny silver surfaces reflect more radiation, so less energy is absorbed (1)"],
  f"Black {fmt(rises[0])} °C; silver {fmt(rises[2])} °C."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: the energy from the Sun varies with cloud and time (1)", "Effect: results from different days cannot be compared (1)", "Improvement: use a lamp at a fixed distance in a lab, or use a light meter and repeat measurements (1)"],
  "Use a fixed lamp or a light meter."),
 ("Suggest", "Suggest how solar water heaters could reduce a household's carbon emissions, and one limitation.",
  ["They provide hot water from the Sun, replacing gas or electricity from fossil fuels, so cutting carbon dioxide emissions (1)", "Limitation: less effective in cloudy places or at night, and the panels have an installation cost (1)"],
  "Replace fossil fuels; depends on sunshine."))

# ---------------- P6 echo
dd = [20, 40, 60, 80, 100]; techo = [0.12, 0.23, 0.35, 0.47, 0.58]
vs = [2 * dd[i] / techo[i] for i in range(5)]
rows = [[dd[i], techo[i]] for i in range(5)]
bcd(T_WL, "MEDIUM",
 "A class measures the speed of sound in air on a sports field at 20 °C. One student stands at a measured distance from a large wall and claps a pair of wooden blocks. A microphone and electronic timer next to the student measure the time between the clap and the echo. The timer shows times to the nearest 0.01 s.",
 ["Distance to wall (m)", "Time for echo (s)"], rows,
 "find the speed of sound in air using echoes",
 dict(iv="distance from the student to the wall, e.g. 20, 40, 60, 80, 100 m",
      dv="time between the clap and the echo (s), from an electronic timer, used to find speed",
      ctrl="same clap loudness and blocks; air temperature; wind conditions; same wall; microphone position",
      equip="trundle wheel or tape, wooden blocks, microphone with timer or data logger, large flat wall",
      steps="Measure the distance to the wall, clap the blocks, record the time to the echo, repeat at each distance",
      rep="at least 3 claps at each distance and a mean time"),
 ("Calculate", "Calculate the speed of sound from the results at 100 m, using speed = 2 × distance ÷ time.",
  ["Total distance = 2 × 100 = 200 m (1)", f"Speed = 200 ÷ 0.58 = {vs[4]:.0f} m/s (1)"], f"{vs[4]:.0f} m/s"),
 ("Describe", "Describe the relationship between distance to the wall and time for the echo.", ["The time increases in proportion to the distance (doubling the distance roughly doubles the time) (1)"], "Time proportional to distance."),
 ("Comment", "Comment on the validity and reliability of the results.",
  [f"At 20 m the echo time is only 0.12 s, so a 0.01 s resolution is about 8% of the time, while at 100 m it is under 2% (1)", f"The five speeds calculated range from {min(vs):.0f} to {max(vs):.0f} m/s, which is a fairly small spread (1)", "Only one clap at each distance was used; wind and the wall's shape could affect the timing (1)"],
  "Timing resolution matters most at short distances; no repeats."),
 ("Justify", "Write a conclusion using the data.",
  [f"The mean speed from the five results is {mean(vs):.0f} m/s (1)", "This agrees with the accepted value of about 343 m/s in air at 20 °C, so sound travels at a constant speed in air (1)", "The time is proportional to distance, as expected for a constant speed (1)"],
  f"Mean {mean(vs):.0f} m/s, close to 343 m/s."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: short times have a large percentage uncertainty and the clap may be unclear (1)", "Effect: the speed at 20 m is less accurate (1)", "Improvement: use longer distances, repeat each distance several times, and plot distance against time to get the speed from the gradient (1)"],
  "Longer distances and a graph of d against t."),
 ("Suggest", "Suggest one use of reflected sound (sonar or ultrasound) and one possible disadvantage.",
  ["Use: ultrasound scans of unborn babies (safer than X-rays) or sonar mapping the seabed/finding fish (1)", "Disadvantage: loud sonar can harm marine mammals such as whales and dolphins, or fishing with sonar can lead to overfishing (1)"],
  "Ultrasound scans/sonar; may harm sea mammals."))

# ---------------- P7 lens
u_ = [15.0, 20.0, 25.0, 30.0, 40.0]; v_ = [30.0, 20.5, 16.5, 15.2, 13.1]
fl = [u_[i] * v_[i] / (u_[i] + v_[i]) for i in range(5)]
rows = [[u_[i], v_[i]] for i in range(5)]
bcd(T_WL, "HARD",
 "A student wants to find the focal length of a convex lens. She places a lit bulb (the object) at a measured distance u from the lens and moves a white screen until a sharp image of the bulb appears on it. She measures the distance v from the lens to the screen. The lens equation is 1/f = 1/u + 1/v, where f is the focal length.",
 ["Object distance u (cm)", "Image distance v (cm)"], rows,
 "find the focal length of a convex lens from measured object and image distances",
 dict(iv="object distance u, e.g. 15, 20, 25, 30, 40 cm (all more than the focal length)",
      dv="image distance v (cm) at which a sharp image forms, used to calculate focal length",
      ctrl="same lens; same object and screen set up on the same line (optical bench); lens perpendicular to the axis; room darkened",
      equip="convex lens, illuminated object (bulb), white screen, metre rule/optical bench, lens holder",
      steps="Fix the lens, place the object at u, slide the screen until the image is sharp, measure v, repeat for each u",
      rep="repeat each sharp-image position three times (approaching from each side) and take a mean v"),
 ("Calculate", "Use the results for u = 25.0 cm to calculate the focal length of the lens.",
  ["1/f = 1/u + 1/v = 1/25.0 + 1/16.5 (1)", f"1/f = {1/25+1/16.5:.4f} cm⁻¹ (1)", f"f = {fl[2]:.1f} cm (1)"], f"{fl[2]:.1f} cm"),
 None,
 ("Comment", "Comment on the validity and reliability of the results.",
  ["The image looks sharp over a range of screen positions (±1 cm), so finding the true position is difficult (1)", f"The five calculated focal lengths range from {min(fl):.1f} to {max(fl):.1f} cm, a spread of about 0.3 cm, which shows reasonably reliable results (1)", "Measuring distances from the edge of the holder instead of the centre of the lens adds a systematic error (1)"],
  "Sharpness judged by eye; small spread; measuring from lens centre."),
 ("Justify", "Write a conclusion using your calculations.",
  [f"The calculated focal lengths are all close to 10 cm (mean {mean(fl):.1f} cm) (1)", "As the object moves further from the lens the image moves closer to the lens (v falls from 30.0 to 13.1 cm) (1)", "The lens equation fits the data because f is constant (accept: each value is within about 0.2 cm of the mean) (1)"],
  f"f about {mean(fl):.1f} cm; v decreases as u increases."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: judging the sharpest image by eye and measuring from a ruler held by hand (1)", "Effect: uncertainty in v of about ±1 cm (1)", "Improvement: use an optical bench with a scale, a bright cross-wire object and repeat from both directions (1)"],
  "Optical bench with scale and repeats."),
 ("Suggest", "Suggest how lenses help people in developing countries and one limitation.",
  ["Low-cost adjustable-focus glasses correct poor vision, helping people to learn and work (1)", "Limitation: access to trained eye-care and the cost of lenses can still be a barrier (1)"],
  "Low-cost glasses help; access limits."))


# ---------------- P8 light intensity
dl = [20, 30, 40, 50, 60]; lux = [2450, 1120, 630, 395, 280]
prod = [lux[i] * dl[i] ** 2 for i in range(5)]
rows = [[dl[i], lux[i]] for i in range(5)]
bcd(T_WL, "MEDIUM",
 "A lighting engineer wants to know how the brightness of a small lamp changes with distance. In a darkened room she places a light meter (which reads in lux) facing a small LED lamp and moves the lamp to different distances measured from the lamp to the meter's sensor. The readings are shown in the table.",
 ["Distance from lamp (cm)", "Light intensity (lux)"], rows,
 "find how the intensity of light from a small lamp depends on the distance from the lamp",
 dict(iv="distance from the lamp to the light meter, e.g. 20, 30, 40, 50, 60 cm",
      dv="light intensity reading on the light meter (lux)",
      ctrl="same lamp and its brightness; sensor facing the lamp directly; darkened room (no other light); same height and alignment",
      equip="small lamp, light meter, metre rule or tape, dark room or screens, stand to hold the lamp",
      steps="Place the meter facing the lamp at the first distance, record the reading, move the lamp along the ruler, record again",
      rep="at least 3 readings at each distance (re-measuring the distance each time) and a mean"),
 ("Calculate", "For the reading at 40 cm, calculate light intensity × distance², in lux cm².",
  ["630 × 40² = 630 × 1600 (1)", f"= {prod[2]:,.0f} lux cm² (about 1.0 × 10⁶) (1)"], f"{prod[2]:,.0f} lux cm²"),
 ("Describe", "Describe the trend in light intensity as the distance increases.", ["Light intensity decreases as distance increases, quickly at first and then more slowly (1)"], "Decreases; non-linear."),
 ("Comment", "Comment on the validity and reliability of the investigation.",
  ["Stray light reaching the meter (windows, reflections from walls) adds to the readings, particularly at greater distances (1)", "A lamp with a large body is not a true point source, so distance measurement from the sensor is uncertain (1)", "Only one reading at each distance was taken, so reliability cannot be judged (1)"],
  "Stray light; lamp size; no repeats."),
 ("Justify", "Write a conclusion using the data.",
  [f"Intensity × distance² is almost constant (from {min(prod):,.0f} to {max(prod):,.0f} lux cm², about 1.0 × 10⁶) (1)", "So intensity is inversely proportional to the square of the distance: doubling the distance from 20 cm to 40 cm cuts the intensity to about a quarter (2450 to 630) (1)", "Light spreads over an area proportional to distance², so the same energy is shared over a larger area (1)"],
  "Intensity ∝ 1/d²."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: stray light and uncertainty in the distance to the lamp's filament (1)", "Effect: readings are too high at large distances and the product is not exactly constant (1)", "Improvement: use black screens, measure the background reading and subtract it, and plot intensity against 1/d² to check for a straight line (1)"],
  "Black screens, subtract background, graph against 1/d²."),
 ("Suggest", "Suggest how this idea helps planners to design street lighting that saves energy and reduces light pollution.",
  ["Place lamps at a suitable height and spacing so enough light reaches the road without using brighter bulbs (1)", "Use shielded lamps pointing downwards to cut light pollution that disturbs wildlife and hides stars (1)"],
  "Lamp spacing and shielding."))

# ---------------- P9 kettle efficiency
Vk = [0.25, 0.50, 0.75, 1.00, 1.25]; tk = [47, 95, 142, 190, 236]
Ein = [2000 * t for t in tk]; Eus = [v * 4200 * 80 for v in Vk]
eff = [Eus[i] / Ein[i] * 100 for i in range(5)]
rows = [[Vk[i], tk[i]] for i in range(5)]
bcd(T_EN, "HARD",
 "A household electric kettle has a power of 2000 W. A student fills it with different volumes of cold tap water at 20 °C, switches it on, and records the time taken for it to boil (reach 100 °C). The kettle was allowed to cool to room temperature between trials. Assume 1.00 dm³ of water has a mass of 1.00 kg and the specific heat capacity of water is 4200 J/kg/°C.",
 ["Volume of water (dm³)", "Time to boil (s)"], rows,
 "find how the volume of water affects the time a kettle takes to boil, and the efficiency of the kettle",
 dict(iv="volume of water in the kettle, e.g. 0.25, 0.50, 0.75, 1.00, 1.25 dm³",
      dv="time to reach 100 °C (s), measured with a stopwatch",
      ctrl="starting temperature of the water; starting temperature of the kettle (cool it between trials); same kettle and mains supply; lid closed",
      equip="electric kettle, measuring jug or cylinder, thermometer, stopwatch, power meter (optional)",
      steps="Measure the volume of cold water and its temperature, switch on, start the stopwatch, stop when the kettle switches off or water boils",
      rep="at least 3 trials for each volume and a mean time"),
 ("Calculate", "Calculate the efficiency of the kettle for 1.00 dm³ of water, using efficiency = useful energy ÷ energy supplied × 100.",
  [f"Useful energy = 1.00 × 4200 × 80 = {Eus[3]:,.0f} J (1)", f"Energy supplied = 2000 × 190 = {Ein[3]:,.0f} J (1)", f"Efficiency = {Eus[3]:,.0f} ÷ {Ein[3]:,.0f} × 100 = {eff[3]:.1f}% (1)"], f"{eff[3]:.1f}%"), None,
 ("Comment", "Comment on the validity and reliability of the investigation.",
  ["Only one time per volume, so reliability cannot be assessed (1)", "A kettle that is already warm from a previous trial needs less energy, so cooling it between trials keeps the test valid (1)", "Water may boil before the switch-off or the thermometer may read slightly low, affecting the time (1)"],
  "No repeats; kettle temperature controlled; boiling point."),
 ("Justify", "Write a conclusion using the data and your efficiency calculation.",
  [f"The time to boil increases in direct proportion to the volume of water (e.g. 95 s for 0.50 dm³ and 190 s for 1.00 dm³) (1)", f"The efficiency is about {min(eff):.0f} to {max(eff):.0f}% for all volumes, so about 11 to 12% of the energy is wasted (1)", "Wasted energy heats the kettle body and surroundings and is lost as heat and sound (accept: thermal energy to the surroundings) (1)"],
  f"Time proportional to volume; efficiency {min(eff):.0f} to {max(eff):.0f}%."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: reading of the stopwatch by eye and the true power may not be exactly 2000 W (1)", "Effect: error in the energy supplied and so the efficiency (1)", "Improvement: use a plug-in energy meter to measure the actual electrical energy, and a temperature probe to confirm the final temperature (1)"],
  "Energy meter and probe."),
 ("Suggest", "Suggest how boiling only the amount of water that is needed helps households and the environment.",
  ["Less water to heat means less electrical energy is used, lowering bills (1)", "Using less electricity reduces fuel burnt at power stations and so carbon dioxide emissions (1)"],
  "Lower bills and emissions."))

# ---------------- P10 braking distance
sp = [30, 50, 70, 90, 110]; bd = [5.8, 16.1, 31.5, 52.1, 77.8]
rows = [[sp[i], bd[i]] for i in range(5)]
ratio = bd[3] / bd[0]
bcd(T_FM, "MEDIUM",
 "A road safety team tests a car on a closed dry test track. The car reaches a set speed, and then the driver applies the brakes as hard as possible when the front of the car passes a marker. The distance from the marker to the point where the car stops (the braking distance) is measured with a laser distance meter. The table shows the results.",
 ["Speed when braking begins (km/h)", "Braking distance (m)"], rows,
 "find how the speed of a car affects its braking distance on a test track",
 dict(iv="speed of the car when braking begins, e.g. 30, 50, 70, 90, 110 km/h, measured with a radar gun or speed sensor",
      dv="braking distance from the marker to the point of stopping (m), measured with a laser meter or tape",
      ctrl="same car and load; same dry tarmac; same tyres and tyre pressure; same braking force/system (automatic brake); same direction",
      equip="test car, radar speed gun or speed sensor, markers/cones, tape or laser distance meter, safety barriers and helmet",
      steps="Mark the braking point, reach the target speed, brake hard at the marker, measure the distance to the stop, repeat at each speed",
      rep="at least 3 runs for each speed and a mean braking distance"),
 ("Calculate", "Calculate how many times greater the braking distance is at 90 km/h than at 30 km/h.",
  ["52.1 ÷ 5.8 (1)", f"= {ratio:.1f} times (about 9) (1)"], f"{ratio:.1f} times"),
 ("Describe", "Describe how the braking distance changes as the speed increases.", ["The braking distance increases faster than the speed: tripling the speed from 30 to 90 km/h increases braking distance about nine times (1)"], "Increases much faster than speed."),
 ("Comment", "Comment on the validity and reliability of the data.",
  ["Only one measurement at each speed is shown, so reliability cannot be judged (1)", "Using the same car, tyres, dry surface and braking method makes the test valid for comparing speeds (1)", "Test-track values apply only to dry roads and may be shorter than real conditions with worn tyres or wet roads (1)"],
  "One run; controls valid; not typical roads."),
 ("Justify", "Write a conclusion using the data and the idea of kinetic energy.",
  ["Braking distance is proportional to the square of the speed: tripling the speed multiplies the distance by about 9 (1)", f"Speed ratio squared (90 ÷ 30)² = 9 matches the measured ratio of {ratio:.1f} (1)", "Kinetic energy = ½mv² so the braking force must remove nine times as much energy, over a longer distance (1)"],
  "Distance ∝ speed²; KE = ½mv²."),
 ("Evaluate", "Evaluate the method and suggest one improvement.",
  ["Weakness: one driver, so braking reaction and force vary; speed read from a radar gun has uncertainty (1)", "Effect: the distance could differ from one run to another (1)", "Improvement: use an automatic braking system and repeat each speed at least three times, calculating a mean (1)"],
  "Automatic braking and repeats."),
 ("Suggest", "Suggest how this evidence supports lower speed limits near schools.",
  ["At lower speeds the car stops in a much shorter distance, so a child stepping out is less likely to be hit (1)", "If a collision does happen, the lower kinetic energy leads to less severe injuries (1)"],
  "Shorter stopping and less energy."))

write("pp-integrated-sciences-b.json")
