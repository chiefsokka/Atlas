"""Data-handling and evaluation questions (MYP Sciences Criterion C: Processing and evaluating).
All values are invented for these questions; means and gradients are computed in code."""
from common import add, fmt
from critb import table


def mean(xs):
    return sum(xs) / len(xs)


def Q(subject, topic, sub, diff, title, intro, parts):
    lines, ms, total = [intro.strip(), ""], [], 0
    for label, text, pts in parts:
        m = sum(p[0] for p in pts)
        total += m
        t = text.strip()
        if t.splitlines()[-1].startswith("|") and "\n\n" in t:
            h, r = t.split("\n\n", 1)
            t = f"{h} [{m}]\n\n{r}"
        else:
            t += f" [{m}]"
        lines.append(f"({label}) {t}")
        for i, (mk, x) in enumerate(pts, 1):
            ms.append(f"({label}) BP{i} ({mk}): {x}")
    add(subject, topic, sub, diff, total, "\n".join(lines), ms, "see mark scheme", qtype="STRUCTURED", title=title,
        command=["Analyse", "Evaluate", "Calculate"], criterion="C", tags=["data-analysis", "criterion-C"])


def build(subject):
    # ----------------------------------------------------------------- PHYSICS
    if subject == "Physics":
        loads = [0, 2, 4, 6, 8, 10]
        length = [10.0, 12.1, 14.0, 16.1, 18.0, 22.5]
        ext = [round(x - 10.0, 1) for x in length]
        Q(subject, "Forces and motion", "Hooke's law data", "MEDIUM", "Analysing spring extension data",
          "A student hangs different loads from a spring and measures its length. The original length is 10.0 cm.",
          [("a", "Calculate the extension for each load and complete the table.\n\n" + table(["Load (N)", "Length (cm)", "Extension (cm)"], [(l, x, "") for l, x in zip(loads, length)]),
            [(1, "extensions 0, 2.1, 4.0, 6.1, 8.0, 12.5"), (1, "all six values correct")]),
           ("b", "State the trend shown by the results for loads up to 8 N and calculate the gradient (extension ÷ load) from the data.",
            [(1, "extension increases in proportion to load"), (1, "gradient = 8.0/8 ≈ 1.0 cm/N")]),
           ("c", "Identify the result that does not follow the trend and suggest a reason for it, using the data.",
            [(1, "10 N result (extension 12.5 cm, expected about 10 cm)"), (1, "spring went past its limit of proportionality")]),
           ("d", "Write a conclusion that is supported by the results.", [(1, "extension is directly proportional to load up to the limit of proportionality (Hooke's law)"), (1, "refers to data (e.g. 2 N → 2.1 cm, 8 N → 8.0 cm)")]),
           ("e", "Evaluate the method and suggest two improvements to improve reliability.", [(1, "reading a ruler by eye has uncertainty"), (1, "repeat each load and calculate a mean"), (1, "use a pointer/fixed scale at eye level; more loads between 8 and 10 N")])])
        temps = [90, 78, 69, 62, 56, 52, 48]
        Q(subject, "Thermal physics", "Cooling data", "MEDIUM", "Analysing a cooling curve",
          "A beaker of hot water cools in a room at 20°C. The temperature is recorded every 2 minutes.",
          [("a", "Use the data to complete the table of temperature fall in each 2-minute interval.\n\n" + table(["Time (min)", "Temperature (°C)", "Fall (°C)"], [(t * 2, T, "" if t == 0 else temps[t - 1] - T) for t, T in enumerate(temps)]),
            [(1, "falls 12, 9, 7, 6, 4, 4"), (1, "all correct")]),
           ("b", "Describe the trend in the results and explain it using heat transfer.", [(1, "temperature falls but more slowly each interval"), (1, "rate of loss depends on the temperature difference with the surroundings")]),
           ("c", "Calculate the average cooling rate over the whole 12 minutes.", [(1, "(90 − 48)/12"), (1, "3.5 °C/min")]),
           ("d", "Evaluate the reliability of the experiment and suggest one improvement.", [(1, "only one run, so cannot check repeatability"), (1, "repeat and average; insulate/lid; use a data logger")])])
        V = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0]
        I = [0.10, 0.21, 0.29, 0.41, 0.50, 0.61]
        R = [v / i for v, i in zip(V, I)]
        Q(subject, "Electricity and magnetism", "Ohm's law data", "MEDIUM", "Analysing a resistor investigation",
          "A student investigates how current through a resistor changes with voltage.",
          [("a", "Calculate the resistance (V ÷ I) for each reading in the table.\n\n" + table(["V (V)", "I (A)", "R (Ω)"], [(v, i, "") for v, i in zip(V, I)]),
            [(2, "R values: " + ", ".join(fmt(r, dp=1) for r in R))]),
           ("b", "Calculate the mean resistance and state a conclusion about the relationship between V and I.", [(1, f"mean ≈ {fmt(mean(R), dp=1)} Ω"), (1, "V is directly proportional to I (ohmic); R is constant")]),
           ("c", "Identify the reading that is the least reliable and justify your choice using the data.", [(1, "e.g. 1.5 V (R = 5.2 Ω) differs most from the mean"), (1, "justification with numbers")]),
           ("d", "Suggest two ways to improve the accuracy of the investigation.", [(1, "repeat readings and average"), (1, "use a variable resistor for more evenly spaced values / check the meters for zero error")])])
        L = [0.20, 0.40, 0.60, 0.80, 1.00]
        Tp = [0.90, 1.27, 1.55, 1.79, 2.00]
        Q(subject, "Waves, light and sound", "Pendulum data", "HARD", "Analysing a pendulum investigation",
          "A pendulum's time for one swing (period T) is measured for different lengths L.",
          [("a", "Calculate T² for each length and complete the table.\n\n" + table(["L (m)", "T (s)", "T² (s²)"], [(l, t, "") for l, t in zip(L, Tp)]),
            [(2, "T²: " + ", ".join(fmt(t * t, dp=2) for t in Tp))]),
           ("b", "Plot a graph of T² against L (describe it) and state what the shape of the graph shows.", [(1, "points lie close to a straight line through the origin"), (1, "T² is directly proportional to L")]),
           ("c", "Calculate the gradient of the line using the first and last data points.", [(1, f"({fmt(Tp[-1]**2, dp=2)} − {fmt(Tp[0]**2, dp=2)}) / (1.00 − 0.20)"), (1, f"≈ {fmt((Tp[-1]**2 - Tp[0]**2) / 0.8, dp=1)} s²/m")]),
           ("d", "Write a conclusion and evaluate one source of error in the method.", [(1, "T² ∝ L (so T ∝ √L)"), (1, "timing one swing by hand has large reaction-time error"), (1, "improve: time 20 swings and divide")])])

    # ----------------------------------------------------------------- CHEMISTRY
    if subject == "Chemistry":
        t = [0, 20, 40, 60, 80, 100]
        v1 = [0, 12, 21, 28, 33, 36]
        v2 = [0, 20, 34, 42, 46, 47]
        Q(subject, "Chemical reactions and energy", "Rate data", "MEDIUM", "Analysing rate of reaction data",
          "Magnesium reacts with 0.5 mol/dm³ and 1.0 mol/dm³ hydrochloric acid. The volume of hydrogen collected (cm³) is measured every 20 s.",
          [("a", "Use the data to calculate the average rate over the first 20 s for each acid.\n\n" + table(["Time (s)", "0.5 mol/dm³ (cm³)", "1.0 mol/dm³ (cm³)"], list(zip(t, v1, v2))),
            [(1, "0.5: 12/20 = 0.60 cm³/s"), (1, "1.0: 20/20 = 1.0 cm³/s")]),
           ("b", "Describe the trend in the results for each acid.", [(1, "gas produced faster at the start then slows"), (1, "1.0 mol/dm³ is faster at every interval and levels off higher")]),
           ("c", "Write a conclusion linking concentration to rate, supported by the data, and explain using collision theory.", [(1, "higher concentration gives a faster rate (1.0 vs 0.5 mol/dm³)"), (1, "more particles per volume so more frequent collisions")]),
           ("d", "The final volumes differ (36 and 47 cm³). Suggest a reason and an improvement to the method.", [(1, "more acid or not all of the magnesium reacted, or gas escaped before collection"), (1, "use excess acid and a gas syringe with a bung fitted immediately")])])
        titres = [24.3, 23.6, 23.5, 23.7, 25.1]
        conc = [x for x in titres if 23.4 <= x <= 23.8]
        Q(subject, "Chemical calculations", "Titration data", "HARD", "Analysing titration results",
          "A student titrates 25.0 cm³ of sodium hydroxide with 0.100 mol/dm³ hydrochloric acid. The titres are 24.3, 23.6, 23.5, 23.7 and 25.1 cm³.",
          [("a", "Identify the results that should be rejected when calculating the mean and give a reason.", [(1, "24.3 and 25.1 cm³ are anomalous"), (1, "not concordant (within 0.2 cm³)")]),
           ("b", "Calculate the mean titre from the data and the concentration of the sodium hydroxide.", [(1, f"mean = {fmt(mean(conc), dp=2)} cm³"), (1, f"moles HCl = 0.100 × 0.02360 = 0.00236"), (1, "1:1 ratio, concentration = 0.00236/0.0250 = 0.0944 mol/dm³")]),
           ("c", "Evaluate the accuracy of the result and suggest two improvements.", [(1, "the first titre was probably a rough run or the end-point overshot"), (1, "add acid dropwise near the end-point"), (1, "repeat until three concordant titres are obtained")])])
        Tt = [(0, 21.0), (5, 24.5), (10, 28.0), (15, 31.5), (20, 33.0), (25, 31.0)]
        Q(subject, "Chemical reactions and energy", "Neutralisation temperature data", "MEDIUM", "Analysing a neutralisation experiment",
          "Sodium hydroxide solution is added to hydrochloric acid and the temperature is measured after each 5 cm³ addition.",
          [("a", "Use the data to describe the trend and state the maximum temperature rise.\n\n" + table(["Volume NaOH (cm³)", "Temperature (°C)"], Tt),
            [(1, "temperature rises then falls after the peak"), (1, "maximum rise = 33.0 − 21.0 = 12.0°C")]),
           ("b", "State the conclusion about the volume of alkali needed for neutralisation and explain why the temperature falls afterwards.", [(1, "neutralisation at about 20 cm³"), (1, "excess cold solution dilutes and cools the mixture")]),
           ("c", "Evaluate the method and suggest an improvement to reduce heat loss.", [(1, "heat lost to the surroundings means the rise is under-estimated"), (1, "use a polystyrene cup with a lid")])])
        sol = [(10, 22), (30, 35), (50, 52), (70, 74), (90, 99)]
        Q(subject, "Particles and separation", "Solubility data", "MEDIUM", "Analysing solubility data",
          "The mass of a salt that dissolves in 100 g of water was measured at different temperatures.\n\n" + table(["Temperature (°C)", "Solubility (g/100 g)"], sol),
          [("a", "Describe the trend in the results and calculate the average increase in solubility per 20°C.", [(1, "solubility increases with temperature"), (1, "(99 − 22)/4 ≈ 19 g per 20°C")]),
           ("b", "Use the data to estimate the solubility at 60°C and explain how reliable this is.", [(1, "between 52 and 74, about 63 g"), (1, "interpolation within the range is fairly reliable but the line may not be straight")]),
           ("c", "Suggest how the reliability of the data could be improved.", [(1, "repeat each temperature and average"), (1, "control the volume of water and stirring time")])])

    # ----------------------------------------------------------------- BIOLOGY
    if subject == "Biology":
        conc = [0.0, 0.2, 0.4, 0.6, 0.8]
        start = [3.0, 3.0, 3.0, 3.0, 3.0]
        end = [3.6, 3.3, 3.0, 2.8, 2.6]
        pc = [(e - s) / s * 100 for s, e in zip(start, end)]
        Q(subject, "Transport in cells", "Osmosis data", "MEDIUM", "Analysing potato osmosis data",
          "Potato cylinders of mass 3.0 g are left in sucrose solutions of different concentrations. The final masses are recorded.",
          [("a", "Calculate the percentage change in mass for each concentration.\n\n" + table(["Sucrose (mol/dm³)", "Final mass (g)", "% change"], [(c, e, "") for c, e in zip(conc, end)]),
            [(2, "% change: " + ", ".join(fmt(p, dp=1) for p in pc))]),
           ("b", "Describe the trend in the results and use the data to estimate the concentration of the potato cell sap.", [(1, "mass decreases as concentration increases"), (1, "no change at 0.4 mol/dm³, so cell sap ≈ 0.4 mol/dm³")]),
           ("c", "Write a conclusion explaining the results using water movement.", [(1, "below 0.4 water enters by osmosis"), (1, "above 0.4 water leaves the cells")]),
           ("d", "Evaluate the method and suggest two improvements.", [(1, "surface water was not blotted or removed equally"), (1, "repeat and calculate a mean; use more concentrations")])])
        ph = [2, 4, 6, 7, 8, 10, 12]
        tm = [None, 280, 95, 60, 85, 240, None]
        Q(subject, "Enzymes and nutrition", "Enzyme data", "HARD", "Analysing enzyme activity data",
          "Amylase breaks down starch. A student measures the time for the starch to disappear at different pH values (– means no change after 300 s).\n\n" + table(["pH", "Time (s)"], [(p, "–" if t is None else t) for p, t in zip(ph, tm)]),
          [("a", "Calculate the rate (1000 ÷ time) at pH 6, 7 and 8.", [(2, f"pH 6: {fmt(1000/95, dp=1)}, pH 7: {fmt(1000/60, dp=1)}, pH 8: {fmt(1000/85, dp=1)}")]),
           ("b", "Describe the trend and identify the optimum pH from the data.", [(1, "rate rises to a peak then falls"), (1, "optimum around pH 7")]),
           ("c", "Write a conclusion and explain the result at pH 2 and 12.", [(1, "enzyme activity depends on pH"), (1, "extreme pH denatures the enzyme so no reaction")]),
           ("d", "Evaluate the reliability of the investigation and suggest one improvement.", [(1, "single run per pH, so no check on repeatability"), (1, "repeat and mean; test pH 6.5 and 7.5 for a better optimum")])])
        qd = [4, 7, 6, 5, 8, 6, 7, 5, 6, 6]
        Q(subject, "Ecology and the environment", "Quadrat data", "MEDIUM", "Analysing quadrat sampling data",
          "A student counts daisies in ten 1 m² quadrats placed randomly in a field of area 600 m²: 4, 7, 6, 5, 8, 6, 7, 5, 6, 6.",
          [("a", "Calculate the mean number of daisies per quadrat and estimate the population in the field.", [(1, f"mean = {fmt(mean(qd), dp=1)}"), (1, f"estimate = {fmt(mean(qd)*600, dp=0)}")]),
           ("b", "State one conclusion from the data and suggest why the result is only an estimate.", [(1, "the population is about 3600 daisies"), (1, "only a small sample of the field was counted")]),
           ("c", "Evaluate the sampling method and suggest two improvements.", [(1, "random placement reduces bias"), (1, "use more quadrats"), (1, "check different areas e.g. shade and sun")])])
        dist = [10, 20, 30, 40, 50]
        bub = [34, 22, 14, 8, 6]
        Q(subject, "Plant nutrition and transport", "Photosynthesis data", "MEDIUM", "Analysing a pondweed experiment",
          "Bubbles released by pondweed in one minute were counted at different distances from a lamp.\n\n" + table(["Distance (cm)", "Bubbles per minute"], list(zip(dist, bub))),
          [("a", "Describe the trend shown by the results and calculate the percentage fall between 10 cm and 50 cm.", [(1, "bubbles decrease as distance increases"), (1, f"(34 − 6)/34 × 100 = {fmt(28/34*100, dp=1)}%")]),
           ("b", "Write a conclusion that links light intensity to the rate of photosynthesis.", [(1, "greater light intensity (shorter distance) increases rate"), (1, "light is a limiting factor")]),
           ("c", "Identify one limitation of counting bubbles and suggest an improvement to the method.", [(1, "bubble size varies, so counts are inaccurate"), (1, "collect and measure the gas volume in a syringe; repeat and average")])])

    # ----------------------------------------------------------------- INTEGRATED SCIENCES
    if subject == "Integrated Sciences":
        red = [12.1, 11.8, 12.5, 12.0]
        blue = [14.3, 13.9, 14.6, 14.2]
        white = [16.0, 15.6, 16.3, 16.1]
        Q(subject, "Scientific inquiry and measurement", "Plant growth data", "MEDIUM", "Analysing plant growth under coloured light",
          "Four seedlings were grown for two weeks under red, blue and white light. Heights (cm) are shown.\n\n" + table(["Seedling", "Red", "Blue", "White"], [(i + 1, r, b, w) for i, (r, b, w) in enumerate(zip(red, blue, white))]),
          [("a", "Calculate the mean height for each colour.", [(2, f"red {fmt(mean(red), dp=2)}, blue {fmt(mean(blue), dp=2)}, white {fmt(mean(white), dp=2)}")]),
           ("b", "Describe the trend in the data and state a conclusion.", [(1, "white light gave the tallest plants and red the shortest"), (1, "light colour affects growth (data support)")]),
           ("c", "Evaluate the reliability and suggest two improvements.", [(1, "only four seedlings per colour"), (1, "use more plants and repeat the experiment"), (1, "control temperature, water and light intensity")])])
        runs = {"Steep ramp": [1.2, 1.1, 1.3, 2.0], "Shallow ramp": [2.4, 2.5, 2.3, 2.4]}
        sm = mean(runs["Steep ramp"][:3])
        Q(subject, "Forces and motion", "Trolley data", "MEDIUM", "Analysing trolley times on ramps",
          "A trolley travels 1.0 m down two ramps. Times (s) for four runs are given.\n\n" + table(["Run", "Steep ramp (s)", "Shallow ramp (s)"], [(i + 1, a, b) for i, (a, b) in enumerate(zip(runs["Steep ramp"], runs["Shallow ramp"]))]),
          [("a", "Identify the anomalous result and calculate the mean time for each ramp, ignoring it.", [(1, "2.0 s on the steep ramp"), (1, f"steep mean = {fmt(sm, dp=2)} s"), (1, f"shallow mean = {fmt(mean(runs['Shallow ramp']), dp=2)} s")]),
           ("b", "Calculate the average speed for each ramp.", [(1, f"steep: 1.0/{fmt(sm, dp=2)} = {fmt(1/sm, dp=2)} m/s"), (1, f"shallow: {fmt(1/mean(runs['Shallow ramp']), dp=2)} m/s")]),
           ("c", "Write a conclusion about ramp angle and speed, and evaluate one source of error.", [(1, "steeper ramp gives a greater speed"), (1, "timing by hand has reaction-time error"), (1, "use light gates")])])
        temps = [10, 20, 30, 40, 50]
        times = [95, 62, 41, 28, 19]
        Q(subject, "Chemical change", "Dissolving data", "MEDIUM", "Analysing dissolving time data",
          "The time for a sugar cube to dissolve in water was measured at different temperatures.\n\n" + table(["Temperature (°C)", "Time to dissolve (s)"], list(zip(temps, times))),
          [("a", "Describe the trend in the data and calculate the percentage decrease in time from 10°C to 50°C.", [(1, "time decreases as temperature increases"), (1, f"(95 − 19)/95 × 100 = {fmt(76/95*100, dp=0)}%")]),
           ("b", "Write a conclusion and explain it using particles.", [(1, "higher temperature dissolves sugar faster"), (1, "particles move faster and collide more often with the sugar")]),
           ("c", "Evaluate the method and suggest two improvements.", [(1, "stirring was not controlled"), (1, "use the same size of cube"), (1, "repeat and calculate a mean")])])
        reaction = [("Water", [0.22, 0.24, 0.21, 0.23]), ("Caffeine drink", [0.19, 0.20, 0.18, 0.21])]
        Q(subject, "Science, health and society", "Reaction time data", "HARD", "Analysing reaction times and drawing conclusions",
          "A class measures reaction times (s) of a student after drinking water and after drinking a caffeine drink.\n\n" + table(["Drink", "Run 1", "Run 2", "Run 3", "Run 4"], [(n, *v) for n, v in reaction]),
          [("a", "Calculate the mean reaction time for each drink.", [(2, f"water {fmt(mean(reaction[0][1]), dp=3)} s, caffeine {fmt(mean(reaction[1][1]), dp=3)} s")]),
           ("b", "Write a conclusion from the data and state whether it is reliable.", [(1, "caffeine appears to shorten reaction time slightly"), (1, "one student only, so not reliable")]),
           ("c", "Evaluate the ethical and health implications of testing caffeine on students and discuss the impact of the findings on society.", [(1, "need informed consent and parental permission"), (1, "caffeine has health risks for young people"), (1, "findings may influence driver safety or sports rules")])])
