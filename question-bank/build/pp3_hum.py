import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write

def q(subject, topic, diff, ctx, a_text, a_ms, a_ans, b_text, b_ms, b_ans, sub):
    PP(subject, "H-Q1", topic, diff, ctx,
       [part("List", a_text, 2, a_ms, "A", a_ans), part("Explain", b_text, 4, b_ms, "A", b_ans)], sub=sub)

H, G = "History", "Geography"
q(H, "Printing and the spread of ideas", "EASY",
  "In 1454 Johannes Gutenberg began printing books in Mainz using movable metal type. Within fifty years printing presses operated in more than 200 European towns.",
  "List two ways that printed books differed from hand-copied manuscripts.", ["Cheaper to produce (1)", "Produced in large numbers or more quickly (1)"], "Cheaper; made in larger quantities (or identical copies, quicker)",
  "Explain one consequence of the spread of printing for ordinary people.", ["Identifies a consequence, e.g. more people learned to read (1)", "Explains why: books became cheaper and available (1)", "Develops: people could read texts for themselves rather than rely on the Church or elite (1)", "Links to a wider effect, e.g. ideas such as the Reformation spread quickly (1)"], "Reading and literacy grew because cheaper books were available, so ideas spread beyond the elite.", "Printing press")
q(H, "Partition of Bengal 1905", "MEDIUM",
  "In 1905 the British Viceroy Lord Curzon divided the province of Bengal into two parts. The new province of Eastern Bengal and Assam had its capital at Dhaka and a Muslim majority.",
  "List two reasons the British gave for dividing Bengal.", ["Bengal was too large to administer efficiently (1)", "To develop the neglected eastern districts (1)"], "Size/administration; development of the east",
  "Explain one consequence of the partition for relations between communities in Bengal.", ["Identifies a consequence, e.g. protests and the Swadeshi movement (1)", "Explains who objected and why (many Hindus saw a divide-and-rule strategy) (1)", "Develops: boycotts of British goods spread across India (1)", "Links to later communal tension or the 1911 annulment (1)"], "Opposition grew (Swadeshi boycott), seen as divide and rule, and it deepened communal politics until 1911.", "Partition of Bengal")
q(H, "Language Movement 1952", "MEDIUM",
  "On 21 February 1952 students at the University of Dhaka marched to demand that Bengali be recognised as a state language of Pakistan. Police opened fire on the procession.",
  "List two groups of people who took part in the Language Movement.", ["University students (1)", "Teachers, writers or political activists (1)"], "Students; teachers/intellectuals/political parties",
  "Explain one long-term consequence of the Language Movement for East Pakistan.", ["Identifies a consequence, e.g. Bengali was recognised as a state language in 1956 (1)", "Explains how the movement achieved it through sustained protest (1)", "Develops: it strengthened Bengali national identity (1)", "Links to the independence movement of 1971 (1)"], "Bengali was recognised (1956), a shared identity formed, and it fed into later demands for autonomy and independence.", "Language Movement")
q(H, "The Silk Road", "EASY",
  "From about 130 BCE a network of trade routes linked China with the Mediterranean. Merchants carried silk, spices and glassware, and also carried religious beliefs and new technologies.",
  "List two goods that were traded along the Silk Road.", ["Silk (1)", "Spices, glassware, paper, precious metals or horses (1)"], "Silk and spices (or similar)",
  "Explain one consequence of the Silk Road for the cities along it.", ["Identifies a consequence, e.g. cities such as Samarkand grew rich (1)", "Explains how taxes and trade brought wealth (1)", "Develops: wealth paid for markets, caravanserais and learning (1)", "Links to cultural exchange, for example the spread of Buddhism or paper-making (1)"], "Trade wealth built cities and caravanserais and brought religions and technologies.", "Silk Road")
q(H, "The Mughal Empire", "HARD",
  "Under the emperor Akbar (ruled 1556-1605) the Mughal Empire introduced a land-revenue system based on measuring fields and fixing tax according to the crop and its price over ten years.",
  "List two features of Akbar's land-revenue system.", ["Land was measured (1)", "Tax was set from crop yields and prices (1)"], "Measured land; tax from average yields and prices",
  "Explain one consequence of this system for peasants.", ["Identifies a consequence, e.g. taxes became more predictable (1)", "Explains how a fixed assessment replaced arbitrary demands (1)", "Develops: peasants could plan and invest in farming (1)", "Evaluates a limit, e.g. harsh in bad harvests or collected in cash (1)"], "Predictable tax helped planning, but cash demands could be hard in a poor harvest.", "Mughal Empire")
q(H, "The Industrial Revolution", "MEDIUM",
  "Between 1760 and 1840 the number of people living in Manchester grew from about 20,000 to over 250,000 as factories opened and workers moved from the countryside.",
  "List two reasons people moved to industrial towns.", ["Work in factories (1)", "Higher or more regular wages than farming (1)"], "Factory jobs; wages",
  "Explain one consequence of rapid urban growth for living conditions.", ["Identifies a consequence, e.g. overcrowded housing (1)", "Explains why houses were built quickly and cheaply near factories (1)", "Develops: poor sanitation led to disease such as cholera (1)", "Links to later reforms, e.g. Public Health Act 1848 (1)"], "Overcrowding and poor sanitation spread disease and prompted public health reforms.", "Urban growth")

q(G, "Monsoon flooding in Bangladesh", "EASY",
  "Every year the monsoon brings heavy rain to Bangladesh, and the Ganges, Brahmaputra and Meghna rivers overflow across the delta. In 2022 floods in the north-east affected about 7 million people.",
  "List two human causes that can make flooding worse.", ["Deforestation upstream (1)", "Building on floodplains or blocking drainage (1)"], "Deforestation; building on floodplains / poor drainage",
  "Explain one impact of severe flooding on farmers.", ["Identifies an impact, e.g. crops destroyed (1)", "Explains how water covers fields before harvest (1)", "Develops: loss of income and food shortages (1)", "Links to longer-term effects, e.g. debt or migration (1)"], "Crops are lost, so income and food fall and families may take on debt or migrate.", "Floods")
q(G, "Urbanisation of Dhaka", "MEDIUM",
  "Dhaka has grown from 3 million people in 1980 to over 20 million today. Many migrants arrive from rural areas hit by river erosion and live in informal settlements.",
  "List two push factors that cause people to leave rural areas.", ["River erosion or flooding destroying land (1)", "Lack of jobs or income (1)"], "Erosion/flooding; unemployment",
  "Explain one problem caused by rapid urban growth in Dhaka.", ["Identifies a problem, e.g. traffic congestion (1)", "Explains cause: road capacity has not kept up with population (1)", "Develops: lost working hours and air pollution (1)", "Links to health or the economy (1)"], "Congestion wastes time, raises pollution and slows the economy.", "Urbanisation")
q(G, "Coral reefs and climate change", "MEDIUM",
  "Between 2014 and 2017 a prolonged marine heatwave caused mass coral bleaching on the Great Barrier Reef, killing about half of the shallow-water corals in its northern section.",
  "List two natural benefits of healthy coral reefs.", ["Habitat for fish and marine life (1)", "Protects coasts from waves (1)"], "Habitats; coastal protection",
  "Explain one effect of coral bleaching on local people.", ["Identifies an effect, e.g. fewer tourists (1)", "Explains: reefs are less attractive to divers (1)", "Develops: loss of jobs and income (1)", "Links to fishing: fewer fish for communities (1)"], "Less tourism and fewer fish reduce incomes and jobs.", "Coral bleaching")
q(G, "Glacier retreat in the Himalayas", "HARD",
  "Satellite images show that Himalayan glaciers lost about 0.3 metres of ice thickness per year between 2000 and 2016. Meltwater feeds the rivers on which about 240 million people depend.",
  "List two reasons glaciers are retreating.", ["Rising global temperatures (1)", "Soot or black carbon darkening the ice, so it absorbs more heat (1)"], "Warming; soot/black carbon",
  "Explain one consequence of glacier retreat for people living downstream.", ["Identifies a consequence, e.g. flood risk increases at first (1)", "Explains: more meltwater and glacial lakes may burst (1)", "Develops: later, less water in dry seasons (1)", "Links to farming and drinking water supplies (1)"], "More meltwater floods at first, then dry-season shortages harm farming and drinking water.", "Glacier retreat")
q(G, "Plastic pollution", "EASY",
  "Scientists estimate that around 8 million tonnes of plastic enter the oceans each year. A turtle in the Bay of Bengal was found with 21 plastic items in its stomach.",
  "List two ways plastic can reach the ocean.", ["Washed from rivers or drains (1)", "Dumped or lost from ships and fishing gear (1)"], "Rivers/drains; ships and nets",
  "Explain one effect of plastic pollution on marine life.", ["Identifies an effect, e.g. animals eat plastic (1)", "Explains: they mistake it for food (1)", "Develops: blocked stomachs cause starvation (1)", "Links to the food chain or microplastics (1)"], "Animals swallow plastic, which blocks digestion and enters the food chain.", "Plastic pollution")
q(G, "Deforestation in the Amazon", "MEDIUM",
  "Between 2000 and 2020 about 10% of the Amazon rainforest in Brazil was cleared, mostly for cattle ranching and soy farming.",
  "List two reasons forests are cleared.", ["Cattle ranching (1)", "Crop farming, logging or roads (1)"], "Cattle ranching; soy farming/logging",
  "Explain one environmental consequence of deforestation.", ["Identifies a consequence, e.g. soil erosion (1)", "Explains: roots no longer hold the soil (1)", "Develops: heavy rain washes nutrients away (1)", "Links to river sediment or climate change (1)"], "Without roots the soil is washed away, which reduces fertility and silts rivers.", "Deforestation")
write("hum-q1-extra.json")
