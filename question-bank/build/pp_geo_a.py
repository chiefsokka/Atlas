import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write

GL, FS, RC, CC, UR, PM, BE, NH, SD, WR, ED = ("Globalization", "Food security", "Rivers and coasts", "Climate change",
    "Urbanisation", "Population and migration", "Biodiversity and ecosystems", "Natural hazards",
    "Sustainable development", "Water and resources", "Energy and development")

def Q1(topic, diff, ctx, a, ams, aans, b, bms, bans, acmd="Identify"):
    PP("Geography", "H-Q1", topic, diff, context=ctx, parts=[
        part(acmd, a, 2, ams, "A", aans), part("Explain", b, 4, bms, "A", bans)])

# ---------------- H-Q1 (20) ----------------
Q1(GL, "EASY",
 "A factory in Shenzhen, China, assembles smartphones for a company headquartered in the USA. Screens are made in South Korea, processors in Taiwan and cameras in Japan, and the parts are shipped in containers to Shenzhen. The finished phones are sold in shops in more than 100 countries. Several US towns lost assembly jobs when the company moved production to China.",
 "Identify two features of globalization shown in the description.",
 ["Global supply chain / components sourced from several countries (1)", "Transnational corporation (TNC) producing in one country for a world market / offshoring or outsourcing of production / international container shipping (1)"],
 "Global supply chain with parts from several countries; a TNC offshoring production to China and selling worldwide.",
 "Explain one negative consequence of this offshoring for people in the USA.",
 ["Identifies a consequence, e.g. loss of manufacturing jobs / unemployment (1)", "Reason: factories in the USA close or cut staff because production is cheaper abroad (1)", "Further effect: less household income and spending, so local shops and suppliers lose customers (reverse multiplier effect) (1)", "Link to context: towns that depended on the assembly plants decline / workers must retrain or move away (1)"],
 "Job losses in US assembly towns lower incomes and local spending, causing wider decline.")

Q1(FS, "MEDIUM",
 "In the Maradi region of southern Niger, most families are subsistence farmers who grow millet and sorghum on small plots and depend on a single rainy season between June and September. In years when the rains end early, harvests are small and grain prices in local markets rise sharply. Aid agencies report that many young children in the region show signs of malnutrition.",
 "State two causes of food insecurity in Niger other than drought.",
 ["First valid cause, e.g. armed conflict/insecurity in the Sahel; rapid population growth; poverty and low incomes (1)", "Second valid cause, e.g. poor roads and storage; soil degradation/desertification; high food prices; lack of irrigation (1)"],
 "e.g. rapid population growth and poverty / conflict.",
 "Explain one way in which child malnutrition can affect a community's development in the longer term.",
 ["Identifies an effect of malnutrition, e.g. stunted growth / weak immune system (1)", "Development: children fall ill more often and miss school or cannot concentrate (1)", "Consequence: lower educational attainment and lower productivity as adults (1)", "Link to development: reduced income keeps families poor and puts pressure on health services (cycle of poverty) (1)"],
 "Stunting and illness reduce schooling and adult productivity, reinforcing poverty.")

Q1(RC, "EASY",
 "The Holderness coast in East Yorkshire, England, is made of soft boulder clay cliffs and is one of the fastest-eroding coastlines in Europe, losing on average more than 1 m of land each year. Powerful waves reach it from the north-east across the North Sea. Several villages and holiday caravan parks stand close to the cliff edge, and some farmland has already been lost.",
 "Identify two processes of marine erosion that could be removing the clay cliffs.",
 ["First process: hydraulic action (1)", "Second process: abrasion/corrasion or corrosion/solution (1). Do not accept attrition (it wears down the load, not the cliff)"],
 "Hydraulic action and abrasion.",
 "Explain one consequence of coastal erosion for people who live along this coast.",
 ["Identifies a consequence, e.g. loss of homes/farmland/caravan parks (1)", "Reason: cliff retreats and buildings fall into the sea or become unsafe (1)", "Further effect: property becomes hard to insure or sell, so owners lose their main asset / need compensation or relocation (1)", "Wider impact on the community, e.g. fewer tourists or jobs, villages abandoned (1)"],
 "Homes and farmland are lost as cliffs retreat, causing economic loss and displacement.")

Q1(CC, "MEDIUM",
 "Kiribati is a Pacific island country made up of 33 low-lying coral islands and atolls, most only a few metres above sea level. Families on South Tarawa depend on thin lenses of fresh groundwater under the islands and grow pandanus and breadfruit in sandy soil. High tides now sometimes wash over village roads and into homes.",
 "State two ways in which climate change threatens low-lying island countries such as Kiribati.",
 ["First valid threat, e.g. sea-level rise causing flooding and coastal erosion (1)", "Second valid threat, e.g. saltwater intrusion into groundwater; coral bleaching from warming seas; ocean acidification; more extreme weather (1)"],
 "Sea-level rise and flooding; saltwater intrusion into freshwater.",
 "Explain how saltwater intrusion could affect the people of South Tarawa.",
 ["Saltwater mixes with the freshwater lens when sea level rises or waves overwash the island (1)", "Wells become brackish, so drinking water becomes scarce or unsafe (1)", "Salty soil damages crops such as pandanus and breadfruit, reducing local food supply (1)", "Consequence: more imported food and bottled water, higher costs, health problems or migration (1)"],
 "Groundwater and soils turn salty, reducing water and food and forcing costly imports or migration.")

Q1(UR, "HARD",
 "Lagos, Nigeria, is one of Africa's largest cities and has grown very quickly as people arrive from rural areas looking for work. Many newcomers cannot afford formal housing and settle in informal communities such as Makoko, where houses stand on stilts over the lagoon with little access to piped water or sewers.",
 "Identify two pull factors that attract rural migrants to Lagos.",
 ["First valid pull factor, e.g. more jobs / higher wages (1)", "Second valid pull factor, e.g. schools and universities; hospitals; better services; family or friends already there (1)"],
 "Jobs and higher wages; access to education and healthcare.",
 "Explain why rapid urban growth in cities such as Lagos can lead to health problems in informal settlements.",
 ["Growth is faster than the city can plan or build infrastructure (1)", "Informal settlements lack clean piped water, sewers and waste collection (1)", "Overcrowding and contaminated water spread diseases such as cholera and typhoid (1)", "Residents often cannot afford clinics and the authorities may not recognise the settlement, so services stay poor (1)"],
 "Infrastructure cannot keep up; no clean water or sewers plus overcrowding spreads waterborne disease.")

Q1(PM, "MEDIUM",
 "Japan has one of the oldest populations in the world: more than a quarter of its people are aged 65 or over, the birth rate is low and the total population is falling. The country's population pyramid has a narrow base, a large middle section and a wide upper section. Life expectancy is among the highest in the world.",
 "Identify two features of Japan's population structure that show it is ageing.",
 ["First valid feature, e.g. narrow base / low proportion of children (1)", "Second valid feature, e.g. high proportion aged 65+ / wide top of pyramid / high life expectancy / falling population (1)"],
 "Narrow base (few children) and a large share of people aged 65 and over.",
 "Explain one economic consequence of an ageing population for Japan's government.",
 ["Identifies a consequence, e.g. rising spending on pensions and healthcare (1)", "Reason: more people are retired and need support for longer (1)", "Fewer working-age people means a smaller tax base / labour shortages (1)", "Result: government must raise taxes, borrow, raise the retirement age or encourage immigration/robots (1)"],
 "More pensioners and fewer taxpayers raise costs and reduce income, forcing difficult budget choices.")

Q1(BE, "EASY",
 "The Great Barrier Reef, off the coast of Queensland, Australia, is the world's largest coral reef system and is home to thousands of species of fish, molluscs and corals. In recent years large areas have suffered mass coral bleaching during marine heatwaves. Tourist boats take visitors to snorkel and dive, and many coastal towns depend on this income.",
 "Identify two threats to coral reefs.",
 ["First valid threat, e.g. rising sea temperatures causing bleaching (1)", "Second valid threat, e.g. ocean acidification; farm run-off and pollution; crown-of-thorns starfish; overfishing; damage by tourists/anchors (1)"],
 "Warming seas (bleaching) and pollution from farm run-off.",
 "Explain one consequence of coral reef loss for coastal communities.",
 ["Identifies a consequence, e.g. fewer fish or less tourism income (1)", "Reason: reefs are breeding habitats and the main attraction for divers and snorkellers (1)", "Effect on people: fishers and tour operators lose jobs and income (1)", "Further effect: loss of natural protection from waves and storms, so coasts erode and flood more (1)"],
 "Reef loss reduces fish and tourists, cutting incomes, and removes natural wave protection.")

Q1(NH, "HARD",
 "In April 2015 an earthquake of magnitude 7.8 struck central Nepal, killing thousands of people and destroying hundreds of thousands of homes. Nepal is a low-income country where many rural houses are built of unreinforced stone and mud brick, and mountain villages are reached by narrow roads. Earthquakes of similar size in high-income countries with strict building codes, such as Japan, usually cause far fewer deaths.",
 "State two primary effects of an earthquake.",
 ["First valid primary effect, e.g. ground shaking / ground rupture (1)", "Second valid primary effect, e.g. collapse of buildings and bridges; deaths and injuries. Do not accept landslides, fires or tsunamis, which are secondary (1)"],
 "Ground shaking; collapse of buildings leading to deaths.",
 "Explain why the impacts of the Nepal earthquake were more severe than those of similar earthquakes in high-income countries.",
 ["Poor building quality: unreinforced stone/mud houses collapse easily, whereas strict building codes protect buildings elsewhere (1)", "Remote mountain villages and damaged roads delayed rescue and medical help (1)", "Limited money for emergency services, hospitals and preparedness/warning systems (1)", "Recovery is slow and depends on foreign aid because the government and households have few savings or insurance (1)"],
 "Weak buildings, poor access, limited emergency resources and slow, aid-dependent recovery.")

Q1(SD, "MEDIUM",
 "Costa Rica generates almost all of its electricity from renewable sources, mainly hydroelectric dams, geothermal plants, wind farms and a growing share of solar power. The country has also protected about a quarter of its land as national parks and reserves, and ecotourism is an important source of income.",
 "Identify two renewable energy sources named in the description.",
 ["First valid source from hydroelectric, geothermal, wind, solar (1)", "Second different valid source (1)"],
 "Hydroelectric and geothermal (also wind, solar).",
 "Explain one way in which Costa Rica's use of renewable electricity supports sustainable development.",
 ["Identifies an environmental/social/economic benefit, e.g. lower greenhouse gas emissions (1)", "Reason: renewables do not burn fossil fuels, so they release little carbon dioxide (1)", "Link to sustainability: protects the climate and the forests that attract ecotourists, so future generations keep the resources (1)", "Further point, e.g. less dependence on imported oil, stable energy prices, cleaner air for health (1)"],
 "Little CO2 and less oil import dependence, protecting the environment and the economy for the future.")

Q1(WR, "EASY",
 "Between 2015 and 2018 the Western Cape in South Africa suffered a severe drought. Water levels in the dams serving Cape Town fell so low that officials warned of 'Day Zero', the day when taps in many areas might be turned off. Residents were asked to use no more than 50 litres of water per person per day.",
 "State two reasons why Cape Town faced a water shortage.",
 ["First valid reason, e.g. several years of low rainfall / drought (1)", "Second valid reason, e.g. growing population and demand; reliance on rain-fed dams; few alternative supplies (1)"],
 "Several years of drought and a growing population relying on rain-fed dams.",
 "Explain one impact of water restrictions on businesses in the Cape Town area.",
 ["Identifies an affected business type, e.g. hotels, restaurants, fruit farms, car washes (1)", "Reason: they need large amounts of water to operate, so they must cut use (1)", "Effect: lower output or fewer customers, so reduced profits (1)", "Further impact: job losses or higher prices/costs for investing in alternatives (e.g. boreholes, recycling) (1)"],
 "Water-using businesses had to cut output and customers, reducing profits and jobs.")

Q1(ED, "MEDIUM",
 "In rural Kenya, many homes are not connected to the national electricity grid because power lines are expensive to extend to remote villages. Families traditionally use kerosene lamps and charge phones at shops in town. Companies now sell small rooftop solar systems that households pay for in small instalments using mobile money.",
 "Identify two problems of using kerosene lamps for household lighting.",
 ["First valid problem, e.g. smoke/fumes harm health (1)", "Second valid problem, e.g. fire risk; ongoing fuel cost; poor light for studying (1)"],
 "Harmful fumes and risk of fire.",
 "Explain one way in which household solar systems can improve development in rural Kenya.",
 ["Identifies an improvement, e.g. children can study after dark (1)", "Reason: solar lights are brighter and safer than kerosene lamps (1)", "Effect: better school results, which increases future job opportunities (1)", "Other valid link, e.g. money saved on kerosene or charging is spent on food/health; phones charged at home support small businesses (1)"],
 "Solar light lets pupils study at night and saves money, improving education and income.")

Q1(GL, "MEDIUM",
 "Bengaluru in India has become a major centre for call centres and software companies, many run by or for transnational corporations based in the USA and Europe. Graduates fluent in English answer customer calls at night so that they are working during the daytime of the customers' countries.",
 "Identify two reasons why transnational corporations locate call centres in India.",
 ["First valid reason, e.g. lower wage costs than in the USA/Europe (1)", "Second valid reason, e.g. large English-speaking graduate workforce; time-zone difference allows 24-hour service; good telecom links (1)"],
 "Lower wages and many English-speaking graduates.",
 "Explain one consequence of this growth for Bengaluru's local economy.",
 ["Identifies a consequence, e.g. more jobs / higher incomes (1)", "Reason: companies employ thousands of graduates at wages above the local average (1)", "Multiplier effect: workers spend money in local shops, restaurants and housing, creating more jobs (1)", "Further impact, e.g. rising rents and living costs, or inequality with people outside the IT sector (1)"],
 "Many well-paid jobs raise local spending (multiplier), though housing costs and inequality can rise.")

Q1(FS, "HARD",
 "Egypt is one of the largest wheat importers in the world and buys much of its wheat from the Black Sea region. The government sells subsidised bread to millions of low-income households. When world wheat prices rose sharply in 2022, the cost of buying wheat for the bread programme increased.",
 "State two strategies that a government could use to improve national food security.",
 ["First valid strategy, e.g. increase domestic production (irrigation, improved seeds) (1)", "Second valid strategy, e.g. build food storage/reserves; reduce food waste; diversify import suppliers; subsidise staple foods (1)"],
 "Increase local production and build grain reserves.",
 "Explain one risk for a country that relies heavily on imported staple foods.",
 ["Identifies a risk, e.g. exposure to world price rises (1)", "Reason: the country cannot control prices, supply or conflict in exporting regions (1)", "Effect on government/households: higher subsidy bill or higher bread prices, putting pressure on budgets and low-income families (1)", "Wider consequence: hunger, protest/instability or less money for other services (1)"],
 "Price rises or supply disruption abroad raise bread costs and threaten low-income households and the budget.")

Q1(RC, "HARD",
 "In 2022 exceptionally heavy monsoon rains and glacier melt caused the Indus River in Pakistan to flood large areas of Sindh province, affecting millions of people. The flood water spread across flat plains and stayed for weeks because it could not drain away easily. In the northern hills upstream, forest cover has been reduced by logging.",
 "Identify two physical factors that increase the risk of river flooding.",
 ["First valid factor, e.g. heavy/prolonged rainfall (1)", "Second valid factor, e.g. snow or glacier melt; steep slopes; saturated or impermeable soil/rock; flat floodplain (1)"],
 "Heavy monsoon rainfall and glacier/snow melt.",
 "Explain how deforestation upstream can increase the flood risk downstream.",
 ["Fewer trees means less interception of rainfall by leaves (1)", "Roots no longer help water infiltrate; soil is bare and compacted, so more surface run-off (1)", "Water reaches the river faster (shorter lag time, higher peak discharge) (1)", "Soil erosion adds sediment that raises the river bed and reduces channel capacity downstream, so it overflows (1)"],
 "Less interception and infiltration give faster run-off and a higher peak; silt reduces channel capacity.")

Q1(CC, "HARD",
 "In Yakutia in north-eastern Russia, much of the ground is permafrost, soil that has stayed frozen for thousands of years. As the Arctic warms faster than the global average, the ground is beginning to thaw. In the city of Yakutsk, buildings have tilted and cracked, and scientists are measuring the gases released from the thawing soil.",
 "State two effects of permafrost thaw on settlements.",
 ["First valid effect, e.g. ground subsides so buildings tilt or crack (1)", "Second valid effect, e.g. roads, railways and pipelines are damaged; flooding from new thaw lakes (1)"],
 "Ground subsidence damages buildings; roads and pipelines are damaged.",
 "Explain how permafrost thaw can lead to a positive feedback loop that increases global warming.",
 ["Warming temperatures thaw the permafrost (1)", "Microbes break down the frozen organic matter and release carbon dioxide and methane (1)", "These are greenhouse gases that trap more heat, raising temperatures further (1)", "More warming thaws more permafrost, so the cycle reinforces itself (1)"],
 "Warming thaws permafrost, releasing CO2/methane that cause more warming and more thaw.")

Q1(UR, "EASY",
 "Curitiba in southern Brazil introduced a Bus Rapid Transit (BRT) system in the 1970s, with buses running in their own dedicated lanes and passengers paying before boarding at tube-shaped stations. Thousands of commuters use the system each day, and the city is often cited as an example of sustainable urban planning.",
 "Identify two features of a sustainable urban transport system.",
 ["First valid feature, e.g. dedicated lanes make it fast and reliable (1)", "Second valid feature, e.g. low fares / affordable; low emissions per passenger; integrated cycling and walking routes (1)"],
 "Fast, reliable dedicated lanes; affordable fares.",
 "Explain how a bus rapid transit system can reduce traffic congestion and air pollution in a large city.",
 ["Dedicated lanes make buses quicker and more reliable than driving (1)", "More commuters switch from cars to buses (1)", "A full bus carries many people on one vehicle, so fewer cars are on the road (1)", "Fewer vehicles burning fuel means less exhaust such as nitrogen oxides and particulates / lower CO2 (1)"],
 "Fast dedicated buses persuade drivers to switch, so fewer cars means less congestion and fewer emissions.")

Q1(PM, "MEDIUM",
 "Lebanon, a small country on the eastern shore of the Mediterranean Sea, hosts one of the largest numbers of refugees in the world compared with the size of its own population. Many fled the war in neighbouring Syria after 2011. Many refugees live in rented rooms or informal tented settlements, and some Lebanese schools run extra afternoon shifts for refugee children.",
 "State two push factors that cause people to leave their homes during a war.",
 ["First valid push factor, e.g. danger of violence/death (1)", "Second valid push factor, e.g. destruction of homes and services; loss of jobs; persecution; shortage of food (1)"],
 "Threat of violence; destruction of homes and jobs.",
 "Explain one problem that large numbers of refugees can cause for a host country such as Lebanon.",
 ["Identifies a problem, e.g. pressure on schools, healthcare or housing (1)", "Reason: services were built for the existing population and cannot expand quickly (1)", "Effect: overcrowded classrooms/clinics, rising rents, shortages of water or electricity (1)", "Wider impact: competition for jobs, lower wages or tension between communities / government spending rises (1)"],
 "Services and housing are overstretched, causing overcrowding, higher rents and social tension.")

Q1(BE, "EASY",
 "Large areas of the Amazon rainforest in Brazil have been cleared in recent decades. Trees are cut and burned to make pasture for cattle, to plant soya bean crops and to build roads and mines. The Amazon contains about one in ten of all known species on Earth.",
 "Identify two causes of deforestation in the Amazon.",
 ["First valid cause from cattle ranching, soya farming, roads, mining, logging (1)", "Second different valid cause (1)"],
 "Cattle ranching and soya bean farming.",
 "Explain one consequence of Amazon deforestation for biodiversity.",
 ["Identifies a consequence, e.g. loss of habitat (1)", "Reason: clearing trees destroys the homes and food sources of forest species (1)", "Effect: populations fall and some species may become extinct, especially those found nowhere else (endemic) (1)", "Further impact: food chains break down and fragmented forest isolates animals, reducing genetic diversity (1)"],
 "Habitat loss reduces populations and causes extinctions and broken food chains.")

Q1(NH, "HARD",
 "Montserrat is a small British Overseas Territory in the Caribbean. In 1995 the Soufrière Hills volcano began erupting after centuries of quiet. In 1997 pyroclastic flows destroyed the capital, Plymouth, and the southern two-thirds of the island became an exclusion zone. Before the eruption, roughly 11,000 people lived on the island.",
 "Identify two hazards produced by an explosive volcanic eruption.",
 ["First valid hazard, e.g. pyroclastic flows (1)", "Second valid hazard, e.g. ash fall; lahars (mudflows); volcanic bombs; toxic gases (1)"],
 "Pyroclastic flows and ash fall.",
 "Explain one long-term social or economic consequence of the eruption for the people of Montserrat.",
 ["Identifies a consequence, e.g. large-scale emigration / loss of the capital and port (1)", "Reason: the southern two-thirds of the island was unsafe, so homes, jobs and services were lost (1)", "Effect: the population fell sharply as many people moved overseas, leaving fewer workers and a smaller economy (1)", "Further effect: services and the tourist economy concentrated in the north, with high rebuilding costs and dependence on UK aid (1)"],
 "The exclusion zone destroyed the capital and economy, driving emigration and dependence on aid.")

Q1(WR, "EASY",
 "The Aral Sea in Central Asia, shared by Kazakhstan and Uzbekistan, was once one of the world's largest lakes. Since the 1960s, water from the two rivers that feed it, the Amu Darya and the Syr Darya, has been diverted through canals to irrigate cotton fields. The sea has shrunk dramatically, leaving fishing boats stranded on dry, salty ground.",
 "Identify two causes of the shrinking of the Aral Sea.",
 ["First valid cause, e.g. diversion of river water for irrigation (1)", "Second valid cause, e.g. growing water-hungry cotton; high evaporation in a dry climate; leaking canals (1)"],
 "River water diverted to irrigate cotton; high evaporation.",
 "Explain one consequence of the loss of the Aral Sea for local people.",
 ["Identifies a consequence, e.g. collapse of the fishing industry (1)", "Reason: the water became too salty and shallow for fish and the shoreline moved far from the ports (1)", "Effect: fishers and canning workers lost jobs, so communities became poor or migrated (1)", "Further impact, e.g. toxic salty dust storms from the dry seabed cause respiratory illness and damage crops (1)"],
 "Fishing collapsed, causing unemployment, and dust storms from the seabed harm health and farming.")

# ---------------- H-RESEARCH (20) ----------------
VARIANTS = [("a", "b", "c", "d"), ("a", "b", "c", "d", "e"), ("a", "b", "c", "e"), ("a", "b", "e"), ("a", "c", "d", "e")]
VMARKS = [dict(a=2, b=4, c=2, d=4), dict(a=2, b=3, c=2, d=3, e=2), dict(a=2, b=4, c=2, e=2), dict(a=2, b=4, e=2), dict(a=2, c=2, d=4, e=2)]
_ri = [0]

def _ms(lines, n):
    lines = list(lines)
    if n < len(lines):
        lines = lines[:n - 1] + ["Any one further valid point: " + " / ".join(lines[n - 1:])]
    return [l + " (1)" for l in lines[:n]]

def R(topic, diff, soi, scen, aprompt, rq, bl, cl, dl, eprompt, el):
    vi = _ri[0] % 5
    _ri[0] += 1
    keys, mk = VARIANTS[vi], VMARKS[vi]
    letter = {k: "abcde"[i] for i, k in enumerate(keys)}
    ctx = f"Statement of inquiry: \"{soi}\" {scen}"
    P = []
    for k in keys:
        if k == "a":
            P.append(part("Formulate", aprompt, 2, [f"Question is clearly focused on the topic and the statement of inquiry (1)", "Question names a specific place/group and an aspect that can be investigated with evidence (1)"], "B", "Sample: " + rq))
        elif k == "b":
            P.append(part("Justify", "Justify why your research question is relevant to the statement of inquiry.", mk["b"], _ms(bl, mk["b"]), "B", "Links the question to the statement of inquiry, the group and the place."))
        elif k == "c":
            P.append(part("Identify", "Identify two reliable sources of information that could be used to answer your research question.", 2, [cl[0] + " (1)", cl[1] + " (1)"], "B", "; ".join(cl)))
        elif k == "d":
            ref = f"from part ({letter['c']})" if "c" in letter else "of your choice"
            P.append(part("Explain", f"Explain how one of the sources {ref} would help to answer your research question.", mk["d"], _ms(dl, mk["d"]), "B", dl[0]))
        elif k == "e":
            P.append(part("Outline", eprompt, 2, [el[0] + " (1)", el[1] + " (1)"], "B", el[0]))
    PP("Geography", "H-RESEARCH", topic, diff, context=ctx, parts=P, global_context=None)

D = ["EASY", "MEDIUM", "HARD"]
_di = [0]
def nd():
    d = D[_di[0] % 3]; _di[0] += 1; return d

R(GL, nd(), "Global trade links people and places, but its benefits and costs are shared unequally.",
  "The Geography Club at a school in Nairobi, Kenya, wants to investigate the trade in imported second-hand clothing (known locally as mitumba) that is sold in markets such as Gikomba.",
  "Formulate a research question about the effects of this trade on local people that the club could investigate.",
  "How has the import of second-hand clothing affected tailors and clothing sellers in Gikomba market, Nairobi?",
  ["The question is about global trade because used clothes move from other countries to Kenya, which links to the statement of inquiry", "It focuses on effects on particular groups (sellers, tailors), so it shows who benefits and who loses, i.e. whether benefits and costs are shared unequally", "Cheap imports give jobs and low prices to sellers and customers but may undercut local tailors and manufacturers", "It is focused on one named market, so the club can collect data in a realistic time"],
  ["Official trade statistics, e.g. Kenya National Bureau of Statistics import data", "Interviews or questionnaires with traders and tailors (primary data), or a report from an organisation such as the World Bank / UN Comtrade"],
  ["Names a source, e.g. Kenya National Bureau of Statistics import data", "States the information it provides, e.g. tonnes of used clothing imported each year and countries of origin", "Explains how it helps, e.g. shows whether imports have grown over time, to compare with changes in tailors' numbers or incomes", "Comments on reliability: official data collected systematically, so trends can be trusted and compared year by year"],
  "Outline one challenge the club might face when interviewing traders in the market.",
  ["Traders may be busy or unwilling to share information about their income", "This could bias the answers or limit the sample size"])

R(FS, nd(), "Food security depends on how food is produced, stored and distributed.",
  "The Ministry of Food and Agriculture in Ghana has noticed that large quantities of tomatoes grown in the Upper East Region are lost before they reach the market. A team of geography students in Bolgatanga is asked to investigate.",
  "Formulate a research question that the team could investigate about tomato losses.",
  "To what extent do poor storage and transport cause post-harvest losses of tomatoes in the Upper East Region of Ghana?",
  ["Storage and transport are stages of the food chain, so the question links to how food is stored and distributed in the statement of inquiry", "Losses reduce the food available and farmers' incomes, so they directly affect food security", "The answer can help the Ministry choose practical solutions such as cold storage or better roads", "It is limited to one crop and one region, which makes it manageable"],
  ["Ministry of Food and Agriculture or FAO statistics on post-harvest losses", "Interviews/questionnaires with tomato farmers and market traders (primary data), or a published academic study of tomato supply chains"],
  ["Names a source, e.g. FAO or Ghana Statistical Service data on crop losses", "States what it gives, e.g. percentage of the tomato harvest lost at each stage", "Explains how it helps: shows whether most loss happens during storage or transport, which answers the question", "Notes that the figures are collected by a recognised organisation so they are reliable and comparable with other regions"],
  "Outline one challenge in collecting data from tomato farmers in rural areas.",
  ["Farms are spread over a large area with poor roads, so visiting many farmers takes time", "The team may only reach a few farmers, so results may not represent the whole region"])

R(RC, nd(), "People modify rivers to manage risk, and these changes have both benefits and costs.",
  "A regional water authority in Gelderland, the Netherlands, has lowered embankments and dug a new side channel along the River Waal near Nijmegen as part of the 'Room for the River' programme. A group of secondary school students is invited to help evaluate the project.",
  "Formulate a research question that the students could use to evaluate the project.",
  "How effective has widening the floodplain of the River Waal near Nijmegen been in lowering flood levels at times of high river discharge?",
  ["River management through the floodplain scheme is a modification of the river, which matches the statement of inquiry", "The question tests the benefit (lower flood risk), which is the purpose of the scheme", "It also lets the group consider costs such as the homes or farmland that had to be moved", "Findings can help judge whether similar schemes should be used on other rivers"],
  ["River discharge and water level records from the national water authority (Rijkswaterstaat)", "Flood risk maps or a scientific evaluation report on the 'Room for the River' programme"],
  ["Names a source, e.g. river gauge data from Rijkswaterstaat", "States what it gives, e.g. water levels at Nijmegen before and after the scheme during high-flow events", "Explains how it helps: comparing peak levels for similar discharge shows whether the channel lowers water levels", "Notes the data are measured continuously by an official agency so they are accurate"],
  "Outline one challenge in judging how effective the scheme has been.",
  ["Extreme floods are rare, so there may be few high-flow events since the scheme was completed", "It is hard to compare before and after if rainfall or discharge was different each time"])

R(CC, nd(), "Climate change has local consequences, and communities respond in different ways.",
  "The eco-club at a school in Malé, the capital of the Maldives, wants to investigate coastal flooding. Most of the Maldives' islands lie only one or two metres above sea level, and the city is protected by a sea wall.",
  "Formulate a research question about how people in Malé are responding to coastal flooding.",
  "How are residents and the city council of Malé adapting to coastal flooding, and how successful are these measures?",
  ["The question is about a local consequence of climate change (flooding linked to sea-level rise), matching the statement of inquiry", "It asks about responses by different groups (residents, council), which fits 'communities respond in different ways'", "'How successful' means evidence can be judged and compared", "Results could help other low-lying communities choose adaptation methods"],
  ["Tide-gauge or sea-level records from the Maldives Meteorological Service", "Interviews with city council engineers or a report by an organisation such as the UNDP or the Ministry of Environment"],
  ["Names a source, e.g. an interview with a council coastal engineer", "States what it gives, e.g. descriptions of the sea wall, costs and flood events", "Explains how it helps: shows what adaptation measures exist and how well they worked", "Notes that the person has expert, first-hand knowledge but might defend the council's decisions, so cross-check"],
  "Outline one challenge in deciding whether flooding in Malé is caused by climate change.",
  ["Flooding can also be caused by swell waves, storms and land reclamation, not only sea-level rise", "So the group cannot be sure how much of the flooding is due to climate change"])

R(UR, nd(), "Cities can improve people's access to services by changing how people move.",
  "A city planning office in Medellín, Colombia, has built the Metrocable, a system of cable cars that links steep hillside neighbourhoods to the city's metro line. A student intern is asked to design a small investigation of its effects.",
  "Formulate a research question that the intern could investigate.",
  "How has the Metrocable changed travel times and access to jobs and services for residents of hillside neighbourhoods in Medellín?",
  ["The Metrocable is a change in how people move, which links directly to the statement of inquiry", "Travel time and access to jobs and services are measurable ways of judging improved access", "The hillside neighbourhoods were previously isolated, so the question tests whether the project helps poorer residents", "The answer can guide planners in other cities with steep informal settlements"],
  ["Medellín metro company ridership and travel time data", "Questionnaire or interviews with residents of hillside neighbourhoods (primary), or Colombia's national statistics office (DANE) data on employment"],
  ["Names a source, e.g. a questionnaire of residents", "States what it gives, e.g. how long journeys to work took before and after and what jobs people reach", "Explains how it helps: lets the intern compare before and after for the same group and see changes in access", "Notes the intern can ask follow-up questions, but a sample must be large and varied to avoid bias"],
  "Outline one weakness of asking residents how long their journeys took before the Metrocable opened.",
  ["Residents may not remember travel times accurately from years ago", "So the 'before' data could be wrong and exaggerate or understate the improvement"])

R(PM, nd(), "Migration changes both the places people leave and the places they move to.",
  "The government of Moldova, where many working-age adults live and work abroad in countries such as Italy, Russia and Romania, has asked a team of university geography students to investigate what this means for rural villages.",
  "Formulate a research question that the team could investigate.",
  "What are the social and economic effects of the emigration of working-age adults on rural villages in Moldova?",
  ["The question is about the effects of out-migration on the place that people leave, which matches the statement of inquiry", "It considers both social effects (e.g. children raised by grandparents) and economic effects (remittances, fewer workers)", "Village communities are directly affected by the changes, so results are useful for government policy", "Focus on rural villages makes the study manageable"],
  ["National Bureau of Statistics of Moldova (census and migration data)", "Interviews with village mayors/residents, or National Bank of Moldova remittance figures"],
  ["Names a source, e.g. National Bureau of Statistics census data", "States what it gives, e.g. population and age structure of villages over time", "Explains how it helps: shows how fast working-age populations have fallen and the number of older residents and children left behind", "Notes the data are official and comparable between villages, though may not record people who left unofficially"],
  "Outline one challenge in interviewing people who have emigrated.",
  ["They live in other countries, so contacting them is difficult and may need online methods", "This could mean only a few respond or that their views are missing"])

R(BE, nd(), "Human activities change ecosystems and threaten biodiversity.",
  "A conservation NGO in Madagascar wants to find out whether farming has reduced the forest around Ranomafana National Park in the south-east of the island, home to rare lemurs such as the golden bamboo lemur.",
  "Formulate a research question that the NGO could investigate.",
  "To what extent has slash-and-burn farming reduced forest cover around Ranomafana National Park since 2000?",
  ["Slash-and-burn farming is a human activity that changes the ecosystem, matching the statement of inquiry", "Forest loss threatens lemurs and other species because it destroys habitat", "'Since 2000' gives a clear time frame that can be measured with data", "Results can help the NGO decide where to focus protection and alternatives for farmers"],
  ["Satellite forest-cover data from Global Forest Watch", "Records from the national park authority or interviews with local farmers"],
  ["Names a source, e.g. Global Forest Watch satellite data", "States what it gives, e.g. hectares of tree cover lost each year around the park", "Explains how it helps: compares forest cover in 2000 and now, and shows where loss is greatest near farmland", "Notes it is regularly updated and covers the whole area, so more reliable than a few site visits"],
  "Outline one limitation of using satellite images to measure forest cover in Madagascar.",
  ["Cloud cover in tropical regions can hide the ground in some images", "This may mean some areas or years cannot be compared accurately"])

R(NH, nd(), "Communities can reduce the risk from natural hazards through preparation.",
  "A community group in Kingston, Jamaica, which lies in the Atlantic hurricane belt, wants to find out how well households are prepared before the hurricane season begins in June.",
  "Formulate a research question that the group could use to investigate preparation in their community.",
  "How well prepared are households in the community for hurricane warnings, and which preparations are most common?",
  ["The question is about preparation, which is how a community reduces the risk from a hazard", "Hurricanes are a major recurring hazard in Jamaica, so the topic is relevant to local people", "Finding which preparations are common shows gaps, so the group can target advice", "Focusing on one community makes it possible to survey households"],
  ["Guidance and statistics from the Office of Disaster Preparedness and Emergency Management (ODPEM)", "A household questionnaire designed by the group, or warnings and reports from the Meteorological Service of Jamaica"],
  ["Names a source, e.g. a household questionnaire", "States what it gives, e.g. whether households have supplies, an evacuation plan or shutters", "Explains how it helps: results show how many are prepared and which preparations are missing", "Notes that a representative sample gives reliable data about the community"],
  "Outline one challenge with using a questionnaire to find out how prepared people are.",
  ["People may say they are prepared when they are not, to give a good impression", "This makes the answers less reliable than observation or checking supplies"])

R(SD, nd(), "Sustainable development requires everyday choices that meet present needs without harming the future.",
  "A student sustainability club at a school in Singapore wants to reduce food waste in the canteen. Most of Singapore's waste is burned, and the ash is taken to Semakau Landfill, an offshore island.",
  "Formulate a research question that the club could investigate.",
  "How much food is thrown away in the school canteen each day, and which measures could reduce it?",
  ["Reducing food waste meets present needs without wasting resources, which is sustainable development", "The question is based on everyday choices made by students and canteen staff", "Landfill space in Singapore is limited, so waste reduction helps the future", "The question can be measured by weighing food waste and tested with actions"],
  ["Weighing food waste in the canteen over several days (primary data)", "Singapore National Environment Agency statistics on food waste"],
  ["Names a source, e.g. National Environment Agency (NEA) statistics", "States what it gives, e.g. the amount of food waste generated and how much is recycled", "Explains how it helps: allows the club to compare its canteen with the national average and set a target", "Notes the data are official and published, so they are reliable"],
  "Outline one challenge in measuring food waste in a school canteen.",
  ["Waste varies from day to day depending on the menu and weather", "So a few days of measurements may not be typical"])

R(WR, nd(), "Water is a limited resource, and management decisions affect who has access to it.",
  "The Ministry of Water and Irrigation in Jordan, one of the most water-scarce countries in the world, wants to examine water losses from the pipe network in the capital, Amman.",
  "Formulate a research question that the Ministry could use for its investigation.",
  "To what extent do leaks and illegal connections in Amman's pipe network contribute to the loss of water before it reaches customers?",
  ["Water loss reduces the amount of a scarce resource that people can use, which links to the statement of inquiry", "Management decisions such as repairing pipes and enforcing rules affect who receives water", "Jordan has very limited water, so reducing losses is a high priority", "The question can be answered with data on supplied water and billed water"],
  ["Ministry of Water and Irrigation water audit reports", "Meter readings from the Amman water utility, Miyahuna"],
  ["Names a source, e.g. Ministry water audit reports", "States what it gives, e.g. the volume of water entering the network compared with the volume billed", "Explains how it helps: the difference shows how much is lost and which districts lose most", "Notes the data come from official audits, so they are reliable, although illegal use may not be recorded"],
  "Outline one challenge in measuring the amount of water lost through illegal connections.",
  ["Illegal connections are hidden and not recorded in official data", "So estimates may be too low or depend on guesswork"])

R(ED, nd(), "Access to energy affects people's opportunities and quality of life.",
  "A non-governmental organisation (NGO) in Uganda has given solar lanterns to families in villages in Kasese District, in the west of the country, where few homes have grid electricity. It now wants to find out whether the lanterns make a difference.",
  "Formulate a research question that the NGO could investigate.",
  "How has the use of solar lanterns changed household spending on lighting and children's study time in villages in Kasese District?",
  ["Lighting is part of access to energy, matching the statement of inquiry", "Study time and spending are measurable effects on opportunities and quality of life", "It focuses on families who have received lanterns, so changes can be compared with those who have not", "The answer will show whether the donor funding is worthwhile"],
  ["Household survey carried out before and after the lanterns were distributed", "Uganda Bureau of Statistics data on household energy use, or school attendance and exam records"],
  ["Names a source, e.g. a household survey", "States what it gives, e.g. weekly kerosene spending and hours children study after dark", "Explains how it helps: comparing before and after shows the change in costs and study time", "Notes that asking many households gives a representative picture, but answers are self-reported"],
  "Outline one challenge in showing that the solar lanterns caused any change.",
  ["Other things may have changed at the same time, such as family income or school improvements", "So the change cannot be linked only to the lanterns"])

R(GL, nd(), "Tourism connects distant places and changes local economies and cultures.",
  "A youth group in Bali, Indonesia, is concerned that international tourism is changing life around the Jatiluwih rice terraces, a UNESCO World Heritage Site, where families have farmed rice for generations.",
  "Formulate a research question that the group could investigate.",
  "How has the growth of international tourism affected rice farmers' incomes and land use around Jatiluwih?",
  ["International tourists connect Bali to distant countries, which links to the statement of inquiry", "Incomes and land use show economic and landscape changes", "Farmers may gain from tourism jobs or lose land to hotels and cafés", "The group can gather data from people directly affected"],
  ["Tourist arrival statistics for Bali from Statistics Indonesia (BPS)", "Interviews with farmers and tourism business owners, or UNESCO site management reports"],
  ["Names a source, e.g. interviews with local farmers", "States what it gives, e.g. changes in income, land sold or rented to tourism businesses", "Explains how it helps: shows personal experiences and details that statistics may not show", "Notes interviews need a range of farmers to avoid bias"],
  "Outline one challenge in interviewing farmers who speak a different language from the researchers.",
  ["Misunderstandings may occur if questions are translated poorly", "This could cause inaccurate answers or lead to some people declining to take part"])

R(CC, nd(), "Changes in climate alter the availability of resources in particular places.",
  "A regional government in Peru is concerned about glacier retreat in the Cordillera Blanca, the mountain range above the city of Huaraz. Farmers in the valley use glacial meltwater to irrigate crops during the dry season.",
  "Formulate a research question that the government could use for its investigation.",
  "How has glacier retreat in the Cordillera Blanca changed dry-season water availability for farming communities near Huaraz?",
  ["Glacier retreat is a change in climate and the question considers its effect on a resource (water)", "Dry-season water is critical for farmers' crops, so the question affects livelihoods", "It focuses on a particular place, matching 'in particular places'", "The government can use the answer to plan alternative water supplies"],
  ["Glacier area measurements published by Peru's National Water Authority (ANA) or a research institution", "River discharge records from gauging stations in the Santa River valley"],
  ["Names a source, e.g. river discharge records", "States what it gives, e.g. dry-season flow in the river over several decades", "Explains how it helps: if dry-season flow is falling as glaciers shrink, it shows the effect on water availability", "Notes data from measuring stations are continuous and quantitative, so reliable for trends"],
  "Outline one challenge in collecting data about glaciers in the Cordillera Blanca.",
  ["Glaciers are at high altitude and hard and dangerous to reach", "Therefore measurements may be infrequent or based only on remote images"])

R(UR, nd(), "Cities grow and decline, and these changes affect the people who live in them.",
  "A geography class in Michigan, USA, is studying Detroit, whose population fell from about 1.8 million in 1950 to under 700,000 today as car-manufacturing jobs moved away and many residents left for the suburbs.",
  "Formulate a research question that the class could investigate.",
  "How has population decline affected housing and public services in neighbourhoods of Detroit since 1950?",
  ["The question is about a city that has declined, which links directly to the statement of inquiry", "Housing and services are key parts of daily life for residents", "It asks about neighbourhoods, so differences between areas can be compared", "Findings can help cities facing decline decide how to use vacant land"],
  ["US Census Bureau population and housing data for Detroit", "City of Detroit maps of vacant properties, or interviews with residents"],
  ["Names a source, e.g. US Census Bureau data", "States what it gives, e.g. population and number of vacant homes by neighbourhood over time", "Explains how it helps: shows where decline has been greatest and links it to housing abandonment", "Notes the census is carried out regularly with the same methods, so it is reliable for comparison"],
  "Outline one challenge in comparing neighbourhoods in Detroit over 70 years.",
  ["Boundaries and definitions of neighbourhoods can change over time", "This makes it hard to compare like with like"])

R(BE, nd(), "Economic incentives can help to conserve ecosystems.",
  "Costa Rica pays landowners to protect or restore forest on their land through a national programme of payments for environmental services. A research team from a university in San José wants to evaluate it.",
  "Formulate a research question that the team could use to evaluate the programme.",
  "To what extent have payments for environmental services helped landowners in the Sarapiquí region to protect their forest?",
  ["Payments are an economic incentive, matching the statement of inquiry", "The question asks about effectiveness, so the evidence can show whether the incentive works", "Landowners decide what to do with their land, so their behaviour is central", "Results will tell the government whether to continue or change the programme"],
  ["Records from the National Forest Financing Fund (FONAFIFO) of payments made", "Land cover maps from satellite images, or interviews with landowners"],
  ["Names a source, e.g. FONAFIFO payment records", "States what it gives, e.g. which landowners received payments and the area of forest protected", "Explains how it helps: can be compared with forest cover maps to see whether paid land has kept its forest", "Notes that official records are detailed and consistent"],
  "Outline one challenge in proving that the payments caused forest to be protected.",
  ["Some landowners may have kept their forest anyway without payment", "So the payments may not be the only reason for the result"])

R(FS, nd(), "Food insecurity exists in all countries, including wealthy ones.",
  "A student club at a school in Manchester, England, plans to investigate why some families in their city use food banks, which are charities that give out free emergency food parcels.",
  "Formulate a research question that the club could investigate.",
  "Why do households in Manchester use food banks, and how has demand changed over the last five years?",
  ["Food banks are evidence of food insecurity in a wealthy country, which matches the statement of inquiry", "The question asks about reasons, so it can show causes such as low income or benefit delays", "Changes over five years show whether the problem is growing", "Findings can help the council or charities target help"],
  ["Trussell Trust statistics on food parcels given out", "Reports by Manchester City Council, or an interview with a food bank manager"],
  ["Names a source, e.g. Trussell Trust statistics", "States what it gives, e.g. number of parcels given each year and reasons for referral", "Explains how it helps: shows how demand has changed and the main reasons people need help", "Notes the data are collected systematically by a national charity, so trends are reliable"],
  "Outline one ethical challenge in researching why families use food banks.",
  ["The topic is sensitive and people may feel embarrassed or stigmatised", "So the club must get consent and keep answers anonymous, or users may refuse to take part"])

R(PM, nd(), "Population change creates opportunities and challenges for governments.",
  "The Ministry of Health and Welfare in South Korea, where the fertility rate is below one child per woman, wants to understand why many young adults are delaying or avoiding having children.",
  "Formulate a research question that the Ministry could use for its investigation.",
  "Why are young adults in Seoul delaying or avoiding having children?",
  ["Low fertility changes the age structure, which is a population change a government must manage", "Understanding causes helps the government decide how to respond", "It focuses on young adults, who are the group whose decisions determine birth rates", "A focus on Seoul makes the investigation manageable"],
  ["Statistics Korea (KOSTAT) birth and marriage data", "A survey of young adults in Seoul, or published academic studies on fertility"],
  ["Names a source, e.g. a survey of young adults", "States what it gives, e.g. their reasons such as cost of housing, long working hours or childcare", "Explains how it helps: directly shows the reasons that people give for their decisions", "Notes a large, random sample would make results more reliable"],
  "Outline one weakness of using a survey to find the real reasons for people's decisions.",
  ["People may not give honest answers on a personal topic", "Their stated reasons may differ from the real ones, or the sample may not represent all young adults"])

R(RC, nd(), "Coastal landscapes change over time and people respond to these changes.",
  "An NGO in Saint-Louis, Senegal, is concerned about erosion of the Langue de Barbarie, a narrow sand spit between the Atlantic Ocean and the Senegal River. A channel cut through the spit in 2003 has been followed by loss of land where fishing families live.",
  "Formulate a research question that the NGO could investigate.",
  "How fast has the Langue de Barbarie been eroding since 2003, and how have fishing families responded?",
  ["The question deals with change in a coastal landscape over time", "It also asks about responses by people, matching the statement of inquiry", "The year 2003 gives a clear starting point, so change can be measured", "The answer can help the NGO and authorities plan protection or relocation"],
  ["Satellite images or aerial photographs from different years", "Interviews with fishing families or reports by the local government"],
  ["Names a source, e.g. satellite images from different dates", "States what it gives, e.g. the position of the shoreline in 2003 and later years", "Explains how it helps: measuring the shoreline change shows how fast the land is eroding and which parts are most affected", "Notes that images provide an objective record of change over time"],
  "Outline one problem with comparing satellite images taken at different times.",
  ["Images may differ in scale, quality or tide level", "So the shoreline position may look different even if no erosion occurred"])

R(NH, nd(), "Hazard risk is influenced by both physical conditions and human decisions.",
  "A community council in the Yarra Ranges, Victoria, Australia, an area of forested hills close to Melbourne, wants to understand why some households are at higher risk of bushfire than others.",
  "Formulate a research question that the council could use for its investigation.",
  "Which physical and human factors make some households in the Yarra Ranges more at risk from bushfire than others?",
  ["The question asks about both physical and human factors, matching the statement of inquiry", "Bushfires are a serious recurring hazard in this region", "Understanding factors helps the council target advice and support", "Comparison between households makes the question researchable"],
  ["Fire danger maps and weather data from the Country Fire Authority and Bureau of Meteorology", "A household survey on property clearing, building materials and evacuation plans"],
  ["Names a source, e.g. Country Fire Authority bushfire risk maps", "States what it gives, e.g. areas of high fuel load and slope", "Explains how it helps: identifies physical factors such as steep slopes and dense forest near homes", "Notes that the agency is an official, expert source so it is reliable"],
  "Outline one challenge in using regional fire danger data to compare individual households.",
  ["The data cover large areas, not single properties", "So small differences between neighbouring households may be hidden"])

R(ED, nd(), "Demand for resources in one part of the world affects communities and environments elsewhere.",
  "A school geography club in Santiago, Chile, is investigating lithium mining in the Atacama Desert. Lithium is used in rechargeable batteries for phones and electric vehicles, and Chile is one of the world's largest producers.",
  "Formulate a research question that the club could investigate.",
  "How has lithium extraction in the Salar de Atacama affected water use and the livelihoods of nearby Indigenous communities?",
  ["Global demand for batteries creates demand for lithium from Chile, so the question links consumers elsewhere to local impacts", "It asks about water and livelihoods, which are the effects on communities and the environment", "Indigenous communities live next to the mines, so they are directly affected", "Results can help decide whether production methods should change"],
  ["Chilean Copper Commission (Cochilco) production data and national water authority records", "Reports by reputable researchers or interviews with community representatives"],
  ["Names a source, e.g. national water authority records", "States what it gives, e.g. water rights granted and extraction volumes", "Explains how it helps: shows how much water mining uses compared with local communities", "Notes official data are reliable, but companies may report their own figures"],
  "Outline one challenge for the club in finding out about the effects on local communities.",
  ["The Atacama is remote and far from Santiago, so visiting communities is difficult", "Therefore the club may depend on secondary sources that could be biased"])

# ---------------- H-SOURCES (20) ----------------
def SRC(topic, diff, lead, header, body, focus, label, origin, purpose, value, limit, v, l):
    ctx = f"{lead}\n\n{header}\n{body}"
    tail = " Accept other valid points linked to the origin and purpose of the source."
    vms = [p + " (1)" for p in value[:v]]
    vms[-1] = vms[-1][:-4] + tail + " (1)"
    lms = [p + " (1)" for p in limit[:l]]
    lms[-1] = lms[-1][:-4] + tail + " (1)"
    PP("Geography", "H-SOURCES", topic, diff, context=ctx, parts=[
        part("Identify", f"Identify the origin of {label}.", 1, [origin[0] + " (1)"], "D", origin[1]),
        part("State", f"State one purpose of {label}.", 1, [purpose[0] + " (1)"], "D", purpose[1]),
        part("Explain", f"Explain the value of {label} for a student investigating {focus}. Refer to its origin and purpose in your answer.", v, vms, "D", " ".join(value[:v])),
        part("Explain", f"Explain the limitations of {label} for this investigation. Refer to its origin and purpose in your answer.", l, lms, "D", " ".join(limit[:l])),
    ], sub="H-SOURCES")

SRC(GL, "EASY",
 "A geography student is investigating how global supply chains affect workers and consumers, and has found the following extract from a company website to use as evidence.",
 "Source A: Extract from the website of Lakeview Blooms, a fictional flower exporter near Lake Naivasha, Kenya, 2024.",
 "Every week, roses cut on our farms near Lake Naivasha are packed in cooled warehouses, driven to Nairobi airport and flown to Amsterdam. Within 48 hours they are in florists and supermarkets across Europe. Our farm employs 1,800 people, more than half of them women, and pays above the national minimum wage for agriculture. We also run a clinic and a primary school for workers' children. We recycle most of our irrigation water and believe our flowers show that global trade can lift communities out of poverty. Buyers who visit our farm are always welcome to see how we work.",
 "global supply chains and their effects on workers", "Source A",
 ("Company website of Lakeview Blooms, a (fictional) Kenyan flower exporter, 2024", "Company website of the exporter Lakeview Blooms, 2024."),
 ("To promote the company and attract buyers by showing it is a responsible employer", "To promote the company / attract buyers / improve its image."),
 ["Written by the company itself, so it gives first-hand detail of how the supply chain works (cooling, trucking, flights to Amsterdam, 48 hours)", "Gives specific information about employment (1,800 workers, mostly women, wages above the minimum, clinic and school) that is relevant to effects on workers", "Its purpose is to show the benefits of global trade, so it presents the producer's positive viewpoint, which can be compared with other views"],
 ["Its purpose is to promote the company, so it is likely to be biased and to leave out negative points such as working conditions or water use", "No independent evidence or data is given, e.g. no source for wage levels, so the claims cannot be checked", "It describes one farm only, so it may not be typical of the whole flower industry or of other global supply chains"], 2, 2)

SRC(FS, "EASY",
 "A student is investigating the link between food prices and hunger in rural Malawi, and uses the fictional monitoring table below to look for a pattern in the data.",
 "Source B: Table from a District Food Monitoring Bulletin (fictional), published by a district council in southern Malawi, 2023.",
 "Month | Maize flour price (kwacha per kg) | Households eating fewer than three meals a day (%)\nJanuary | 900 | 41\nFebruary | 1,050 | 48\nMarch | 1,200 | 57\nApril | 1,000 | 44\nNotes: Data come from a sample of 300 households visited by council workers each month. Most families run out of stored maize in January to March. The harvest begins in April. The council uses the bulletin to decide where to send emergency food and to inform charities working in the district.",
 "the causes of food insecurity in rural Malawi", "Source B",
 ("District Food Monitoring Bulletin published by a (fictional) district council in southern Malawi, 2023", "Bulletin of a district council in southern Malawi, 2023."),
 ("To inform the council and charities about hunger and help them decide where to send emergency food", "To monitor food insecurity / guide aid decisions."),
 ["Monthly data collected by council workers from 300 households, so the figures are regular and come from a local official source", "Shows a clear pattern: as the price of maize flour rises from January to March, the percentage of hungry households rises, and both fall after the April harvest", "The note about the harvest and stored maize helps explain why hunger peaks before the harvest, which is directly relevant to causes of food insecurity"],
 ["Covers only four months in one district, so it cannot show long-term patterns or whether other areas are the same", "Shows a link between price and hunger but not a cause; other factors such as income, rainfall or illness are not given", "The bulletin is meant to guide aid decisions, so households or officials may exaggerate need, and meals eaten are self-reported"], 2, 2)

SRC(RC, "MEDIUM",
 "A student is investigating the causes and impacts of river flooding in Europe and has selected this adapted news report about floods in western Germany in July 2021.",
 "Source C: Adapted extract from the Rheinische Courier, a regional newspaper (fictional), published one week after the floods.",
 "In mid-July 2021, several days of heavy rain fell on ground that was already saturated across western Germany. Small rivers such as the Ahr, which normally flow gently through narrow valleys, rose several metres within hours. Floodwater tore out bridges, damaged roads and railways and destroyed homes. More than 180 people died in Germany. Residents said that sirens and phone alerts were late or unclear. Scientists said that warmer air holds more moisture, which may make extreme rainfall more likely, but that building on floodplains and sealed surfaces also made the damage worse. The government promised billions of euros in reconstruction aid.",
 "the causes and impacts of river flooding", "Source C",
 ("Regional newspaper, the Rheinische Courier (fictional), a news report published one week after the July 2021 floods", "News report in a regional newspaper, one week after the floods."),
 ("To inform readers about what happened, why it happened and what the response was", "To inform the public about the floods."),
 ["Written a week after the event, so it describes the impacts (deaths, damage to bridges and homes) while they were fresh", "Gives both physical causes (heavy rain, saturated ground, narrow valleys) and human factors (building on floodplains, sealed surfaces, late warnings), matching the investigation", "Reports expert opinion on climate change and extreme rainfall, which gives evidence beyond one journalist's view"],
 ["It is a secondary source written by a journalist who may not have seen all the events, so details may be second-hand", "Written only a week after, so casualty and damage figures may have been incomplete or later revised", "A newspaper aims to attract readers and may focus on dramatic effects; it gives no rainfall or river measurements, and covers one event in one region, so it cannot show general patterns"], 2, 3)

SRC(CC, "EASY",
 "A student wants to find out how the concentration of carbon dioxide in the atmosphere has changed over time and has found the following table of rounded data.",
 "Source D: Table compiled by a school student in 2024 from published records of the Mauna Loa Observatory, Hawaii (approximate annual averages).",
 "Year | Carbon dioxide in the air (parts per million, ppm)\n1960 | 317\n1980 | 339\n2000 | 370\n2020 | 414\nStudent's notes: Values are rounded to the nearest whole number. The observatory is on a volcano about 3,400 metres above sea level, far from cities and factories, so local pollution has little effect on its air samples. I made this table for a class presentation on greenhouse gases.",
 "changes in greenhouse gases in the atmosphere", "Source D",
 ("A table compiled by a school student in 2024 using Mauna Loa Observatory records", "Student-made table from Mauna Loa Observatory data, 2024."),
 ("To show how carbon dioxide levels have changed for a class presentation on greenhouse gases", "To show the change in CO2 over time for a class presentation."),
 ["Based on records from a scientific observatory, so the underlying measurements are likely to be accurate", "The remote, high location means the samples show the background global level rather than local pollution", "Clear numerical values over sixty years show a steady rise of about 97 ppm, which directly answers the question about change over time"],
 ["Only four years are shown, so year-to-year changes and the speed of change are hidden", "It was compiled and rounded by a student for a presentation, so copying or rounding errors are possible", "The table only shows carbon dioxide, not its causes (e.g. burning fossil fuels) or effects (e.g. temperature), and it is one location"], 2, 2)

SRC(UR, "MEDIUM",
 "A student is investigating the quality of life in informal settlements and has found the following fictional interview extract from a radio programme about city growth in the Philippines.",
 "Source E: Extract from a radio interview with Marites, a fictional resident of an informal settlement in Manila, broadcast by a fictional community radio station, 2022.",
 "I came from a farming village in Samar when I was nineteen because the typhoons kept destroying our rice fields. In Manila I found work cleaning offices, but rents in the city are too high, so we built our house beside the creek. We have electricity from a shared line and I pay a neighbour for water. When the monsoon comes, the creek floods our floor. Still, my children go to school nearby and I earn five times more than at home. Some people say we should leave, but where would we go? The city needs cleaners and drivers, and we need a place to live.",
 "the reasons for and the effects of rural-to-urban migration", "Source E",
 ("A radio interview with a (fictional) resident of an informal settlement in Manila, broadcast by a community radio station in 2022", "Community radio interview with a resident of Manila, 2022."),
 ("To let a resident describe daily life and the challenges in informal settlements so listeners understand them", "To give a resident's voice / inform listeners about life in informal settlements."),
 ["First-hand account by someone who lives in the settlement, so it gives authentic detail of living conditions (shared electricity, paid water, flooding)", "Explains push factors (typhoons destroying rice fields) and pull factors (jobs, better income, nearby schools) for migration", "Shows the viewpoint of a migrant on the city's need for workers, adding a human perspective that statistics cannot"],
 ["The extract is one person's experience, so it cannot be generalised to all informal settlements or migrants", "It was edited and broadcast by a radio station, which may have selected emotional parts to interest listeners", "It contains no data and the claim of earning five times more cannot be checked; memories and opinions are subjective"], 2, 3)

SRC(PM, "HARD",
 "A student is evaluating different viewpoints on immigration as a response to population ageing in Japan and has found this leaflet published by a fictional employers' organisation.",
 "Source F: Extract from a leaflet published in 2023 by the Kanto Employers' Forum, a fictional business association in Japan.",
 "Japan's population peaked at about 128 million in 2008 and has been falling since. Today almost 29 percent of Japanese people are aged 65 or older, and the number of people of working age shrinks every year. Factories, farms, care homes and construction firms struggle to find staff. Our members believe that welcoming more foreign workers, with fair pay and language support, is the quickest way to protect jobs, keep services running and pay for pensions. Other countries have shown that migrants can strengthen local economies. We ask the government to simplify visa rules this year.",
 "responses to population ageing in Japan", "Source F",
 ("A leaflet published in 2023 by the Kanto Employers' Forum, a (fictional) business association in Japan", "Leaflet of an employers' association in Japan, 2023."),
 ("To persuade the government and the public to accept more foreign workers and simplify visas", "To persuade / lobby for more immigration."),
 ["Written by employers who experience labour shortages directly, so it gives insight into the economic effects of ageing in key sectors", "The demographic figures (peak of about 128 million in 2008, almost 29 percent aged 65 or over) match official statistics, so the facts about population change are reliable", "It presents a clear business viewpoint in the policy debate and suggests a specific response (more migrant workers and language support), which can be compared with other responses"],
 ["Its purpose is to lobby for a policy that benefits employers (a larger labour supply), so it is one-sided and may leave out the costs of immigration", "No evidence is given for the claims that migration is the 'quickest' solution or that other countries' economies were strengthened", "It does not include the views of workers, local residents or migrants, nor other responses such as higher birth rates, automation or later retirement"], 3, 3)

SRC(BE, "EASY",
 "A student researching threats to endangered species has found the following appeal leaflet from a fictional conservation charity about the vaquita, a small porpoise.",
 "Source G: Extract from a donation leaflet of the Gulf Porpoise Fund, a fictional charity, 2023.",
 "The vaquita is the world's most endangered marine mammal. This small porpoise lives only in the northern Gulf of California, Mexico, and fewer than 20 individuals may remain. They are not hunted, yet they drown after becoming tangled in illegal gillnets set to catch totoaba fish, whose swim bladders are sold at high prices abroad. Our patrols remove nets and work with fishing families to find other ways to earn a living. Every donation helps. For the price of a coffee a week you can help us save a species from vanishing forever. Do not let the vaquita disappear on our watch.",
 "threats to endangered species", "Source G",
 ("A donation leaflet issued in 2023 by the Gulf Porpoise Fund, a (fictional) conservation charity", "Leaflet of a conservation charity, 2023."),
 ("To raise donations and support for the charity's conservation work", "To get people to donate money."),
 ["Issued by a charity working in the area, so it has expert knowledge and gives specific facts such as location and population size", "Identifies a clear cause of decline: bycatch in illegal gillnets set for totoaba, linked to high prices abroad (a global trade link)", "Shows what is being done (net removal patrols, alternative livelihoods), which is useful for evaluating conservation responses"],
 ["Its purpose is to raise money, so it uses emotional language and may exaggerate urgency or be one-sided", "The figure 'fewer than 20' has no source or method given, so it cannot be checked", "It gives no evidence that the patrols work or what other threats may exist, and it only covers one species"], 2, 2)

SRC(NH, "MEDIUM",
 "A student is investigating how communities can reduce the risk from tsunamis and has found a leaflet that a fictional city council gave to residents of a coastal town.",
 "Source H: Extract from a leaflet issued by the Civil Defence Office of Port Marlow, a fictional coastal city, 2022.",
 "If you feel an earthquake that lasts longer than a minute, or one so strong that you cannot stand, do not wait for an official warning. Move at once to high ground, at least 35 metres above sea level, or as far inland as you can. A tsunami is a series of waves, and the first wave is often not the largest. Stay away from the shore until the Civil Defence Office announces that it is safe, which can take many hours. Know your nearest evacuation route, keep a bag with water, a torch and a radio, and practise your route with your family every year.",
 "how communities prepare for tsunamis", "Source H",
 ("A leaflet issued by the Civil Defence Office of Port Marlow, a (fictional) coastal city, in 2022", "Leaflet from a city civil defence office, 2022."),
 ("To instruct residents what to do in an earthquake and tsunami so that they are better prepared and safer", "To instruct/educate residents about tsunami safety."),
 ["Issued by the authority responsible for emergency planning, so it is a reliable source of official advice", "Gives practical, specific preparation steps (natural warning signs, height above sea level, emergency kit, yearly practice), which show how a community prepares", "Contains accurate scientific points such as a tsunami being a series of waves, so it is useful evidence of how risk is reduced through education"],
 ["It is written to instruct, not to give evidence, so it does not show whether people follow the advice or whether it saves lives", "It covers one fictional city, so the guidance may not apply to other places with different coastlines or warning systems", "It contains no data on past events or costs, and it does not mention the needs of elderly or disabled people or how warning systems work"], 2, 3)

SRC(SD, "HARD",
 "A student is evaluating whether small countries can be models of sustainable development and has found this opinion column from a fictional newspaper about Bhutan.",
 "Source I: Extract from an opinion column in the Eastern Herald, a fictional newspaper, written by a columnist who supports environmental policies, 2023.",
 "Bhutan, a Himalayan kingdom of fewer than one million people, absorbs more carbon dioxide through its forests than it releases, which makes it carbon negative. Its constitution requires that at least 60 percent of the land stays forested, and about 70 percent is currently covered. Most electricity comes from hydropower, and the surplus is sold to India. Bhutan measures progress with Gross National Happiness, not only income. Every wealthy country should copy this approach. If a poor mountain nation can protect nature while improving lives, there is no excuse for the rest of us.",
 "whether small countries can be models of sustainable development", "Source I",
 ("An opinion column in the Eastern Herald, a (fictional) newspaper, written by a columnist who supports environmental policies, 2023", "Newspaper opinion column, 2023."),
 ("To persuade readers that other countries should follow Bhutan's approach to sustainability", "To persuade readers that Bhutan's approach should be copied."),
 ["Contains checkable facts on environmental, economic and social dimensions of sustainability (60 percent forest rule, carbon negative, hydropower exports, Gross National Happiness)", "Recent (2023) and written by a columnist who has researched the topic, so it is up to date", "Shows a view held by environmental supporters, which can be compared with other views when evaluating whether Bhutan is a model"],
 ["It is an opinion piece with persuasive language ('no excuse for the rest of us'), so it is biased and one-sided", "It does not mention challenges such as the effects of dams, dependence on exports of electricity to India or limited economic opportunities", "It overgeneralises: Bhutan is small, with a small population and a unique culture and geography, so it may not be a model for large or industrial countries; no sources are cited"], 3, 3)

SRC(WR, "EASY",
 "A student is investigating unequal access to water and has chosen a cartoon from a school magazine to show how young people view the issue, which is described below.",
 "Source J: Description of a cartoon drawn by a 16-year-old student for the magazine of an international school in Dubai, 2024.",
 "In the foreground a man in a suit stands on a bright green golf course in a desert and waters the grass with a hose while the spray splashes into the air. In the background a woman and a child walk beside a dry riverbed, carrying large plastic containers. A sign above the golf course reads 'Welcome to Paradise'. The word 'Paradise' is written in gold letters, while the dry riverbed is drawn in grey. The caption reads: 'Water for everyone?'",
 "unequal access to water", "Source J",
 ("A cartoon by a 16-year-old student in a school magazine of an international school in Dubai, 2024", "Student cartoon in a school magazine in Dubai, 2024."),
 ("To criticise unfair water use and make readers think about unequal access to water", "To criticise unequal access/raise awareness of water inequality."),
 ["Shows how young people perceive water inequality, which is useful for studying attitudes to the issue", "Uses clear contrast (green golf course versus dry riverbed; gold versus grey) to show that some people use water for leisure while others lack it", "Written by a student in a desert city where water is scarce, so it may reflect real local concerns"],
 ["It is an opinion made to persuade, so it exaggerates and simplifies the issue", "It gives no data on water use or a real location, so the inequality cannot be measured or confirmed", "It shows one student's view and cannot be used as evidence of real water use or of other views, such as the reasons for golf courses"], 2, 2)

SRC(ED, "MEDIUM",
 "A student is investigating whether small-scale energy projects help rural development and has found the following data and notes from a fictional district report.",
 "Source K: Data from a District Energy Report (fictional) published by a regional development office in northern Uganda, 2024, showing the share of rural households with electricity.",
 "Year | Households with electricity (%)\n2015 | 12\n2019 | 34\n2024 | 61\nNotes: A solar mini-grid programme began in 2018. Shops, a health clinic and a secondary school are now connected, and mobile phone charging businesses have opened in six trading centres. Surveys were carried out by development office staff using a random sample of households in each year. The programme is funded by donors who receive this report each year.",
 "the effects of small-scale energy projects on rural development", "Source K",
 ("A District Energy Report published by a (fictional) regional development office in northern Uganda, 2024", "Report of a regional development office in Uganda, 2024."),
 ("To report progress of the electrification programme to funders and the public", "To report on the programme's progress / inform donors."),
 ["Official data covering nine years show a clear rise in electrification (12 percent to 61 percent)", "A random sample of households was used, so the figures are more likely to be representative of the district", "The notes link electricity to development outcomes (shops, a clinic, a school, new phone-charging businesses)"],
 ["It was published by the office that runs the programme and sent to donors, so it may present the results positively", "It does not show whether electricity is affordable or reliable, or whether the poorest households are connected", "Only three data points from one district are given, and it does not prove that the mini-grid caused the changes in development"], 2, 3)

SRC(GL, "HARD",
 "A student is investigating the effects of globalisation on manufacturing towns and has found this statement from a fictional trade union after a factory closure.",
 "Source L: Statement issued in 2019 by the Millfield Textile Workers' Union, a fictional trade union in northern England, after a clothing factory closed.",
 "Last Friday the board of Hartley Garments announced that the Millfield factory will close in March and that production will move to a supplier in Southeast Asia. Four hundred and twenty people will lose their jobs. Many have worked here for more than twenty years and have few other options in a town where the mill was the main employer. The company says it must cut costs to compete with cheaper imports and that shareholders expect higher profits. We say this decision benefits distant investors while local shops, pubs and schools lose out. We demand retraining, support for families and a fair redundancy package.",
 "the effects of globalisation on manufacturing towns", "Source L",
 ("A statement issued in 2019 by the Millfield Textile Workers' Union, a (fictional) trade union in northern England", "Trade union statement from a textile town in England, 2019."),
 ("To protest against the closure and press the company and the government to support the workers affected", "To protest the closure and demand support for workers."),
 ["Written by a union close to the workers, so it gives specific local detail (420 jobs lost, long-serving workers, the mill as the main employer)", "Shows the wider effects on the local economy (shops, pubs, schools), which is evidence of a negative multiplier effect", "Includes the company's reasons (competing with cheaper imports, shareholder profits) as well as the union's view, so it presents more than one perspective on offshoring"],
 ["The union represents the workers, so it is biased and may emphasise the harm to the town and leave out the benefits of globalisation (cheaper clothing, jobs created abroad)", "No evidence or figures are given for the claims about local shops and schools, and the company's views are reported second-hand", "It describes one factory in one town, written at a moment of anger just after the announcement, so it may not represent other manufacturing towns"], 3, 3)

SRC(FS, "EASY",
 "A student is investigating how drought threatens food security in East Africa and has found the following early-warning bulletin from a fictional regional agency.",
 "Source M: Extract from a food security early warning bulletin issued by the Eastern Horn Monitoring Agency (fictional), March 2024.",
 "Rainfall between October and December was only 55 percent of the long-term average across northern districts, and the March rains have started late. Maize and sorghum planting has been delayed, and satellite images show vegetation below normal over large areas. Livestock owners report that animals are weak because pasture and water points are drying up. Prices of staple grains have risen by about one quarter in two months. If the rains fail in April, an estimated 1.2 million people could need food assistance by July. Aid agencies are asked to prepare now.",
 "how drought threatens food security", "Source M",
 ("A food security bulletin issued by the Eastern Horn Monitoring Agency, a (fictional) regional agency, in March 2024", "Early warning bulletin from a regional monitoring agency, March 2024."),
 ("To warn governments and aid agencies about a possible food crisis so that they can prepare", "To warn aid agencies/governments and prompt preparation."),
 ["Produced by a specialist monitoring agency using measured evidence (rainfall percentage, satellite images, price changes), so it is a reliable source", "Shows the chain of effects of drought on crops, livestock and food prices", "Gives an estimate of the number of people at risk (1.2 million), which shows the scale of the threat to food security"],
 ["It is a forecast ('if the rains fail'), so it shows a possible, not an actual, outcome and may turn out wrong", "Written to prompt aid funding, so it may emphasise the worst-case situation", "It covers only northern districts in one month and does not explain other causes of food insecurity such as poverty or conflict"], 2, 2)

SRC(RC, "HARD",
 "A student carried out fieldwork on a river to investigate how it changes downstream and presents the following fictional data table collected by a group on one afternoon.",
 "Source N: Table of fieldwork results recorded by a group of students at three sites on a small river in Wales (fictional data), October 2023.",
 "Site | Distance from source (km) | Channel width (m) | Average depth (cm) | Velocity (m/s)\nSite 1 | 1.0 | 1.8 | 12 | 0.25\nSite 2 | 4.5 | 3.6 | 21 | 0.42\nSite 3 | 9.0 | 6.1 | 35 | 0.61\nNotes: Each value is the average of three readings. Velocity was measured by timing an orange floating over 10 metres. It had rained heavily the night before. The results were recorded for a geography assessment.",
 "how a river changes downstream", "Source N",
 ("Table of fieldwork results recorded by a group of students on a small river in Wales, October 2023", "Student fieldwork results from a river in Wales, October 2023."),
 ("To record and present data to show how the river's width, depth and velocity change downstream for a geography assessment", "To show how a river changes downstream / for school assessment."),
 ["The data were collected first-hand by the students at the river, so the group knows how the measurements were made", "Each value is an average of three readings, which reduces the effect of a single error", "Results show clear increases in width, depth and velocity with distance from the source, which matches the expected pattern and answers the question"],
 ["Only three sites were measured on one day, so there is too little data to be certain about the pattern", "Velocity was measured with a floating orange, which shows only surface speed and is not very precise; students may make measuring errors", "Heavy rain the night before means that the river may have been unusually high and fast, so the results may not be typical, and no explanation is given for the pattern"], 3, 3)

SRC(CC, "HARD",
 "A student is evaluating how businesses respond to climate change and has found this extract from the annual sustainability summary of a fictional energy company.",
 "Source O: Extract from the 2024 Sustainability Summary of Petra Energy, a fictional oil and gas company, addressed to investors.",
 "Petra Energy is committed to a low-carbon future. In 2024 we reduced the carbon intensity of our operations by 20 percent compared with 2015, measured as emissions per barrel of oil equivalent produced. We have invested in solar projects and carbon capture technology, and 8 percent of our capital spending now goes to low-carbon energy. We continue to supply the oil and gas that people need for transport, heating and industry, and we expect demand to remain strong. Our ambition is to be a trusted partner in the energy transition and to deliver strong returns for shareholders.",
 "how businesses respond to climate change", "Source O",
 ("The 2024 Sustainability Summary of Petra Energy, a (fictional) oil and gas company, addressed to investors", "Company sustainability summary for investors, 2024."),
 ("To reassure investors and the public that the company is responding to climate change while remaining profitable", "To reassure investors / improve the company's image."),
 ["Written by the company with access to its own data, so it gives specific information on actions (carbon intensity down 20 percent, solar and carbon capture projects, 8 percent of spending)", "Shows how a fossil fuel company publicly frames its role in the energy transition, which is useful for understanding business attitudes", "Recent (2024) and gives a time comparison (2015), so it can be used to judge change over time"],
 ["Its purpose is to reassure investors, so it presents the company positively (possible greenwashing) and leaves out criticism", "Carbon intensity is measured per barrel, so total emissions may still have risen if production has grown; absolute emissions are not given", "92 percent of capital spending still goes to other activities and the company expects strong oil and gas demand; the claims are not independently verified"], 3, 3)

SRC(UR, "MEDIUM",
 "A student investigating urban growth in a lower-income country has found the following census table about the capital city of a fictional country, Zandria.",
 "Source P: Table from the national census summary published by the Zandrian Statistics Office (fictional), 2021.",
 "Year | Population of the capital city | Share of national population living in cities (%)\n1991 | 0.9 million | 27\n2001 | 1.6 million | 35\n2011 | 2.7 million | 44\n2021 | 4.1 million | 52\nNotes: Population counts are taken every ten years by visiting every household. Figures for informal settlements are estimated. The Statistics Office provides the data to government departments and the public for planning services and housing.",
 "the speed and causes of urban growth", "Source P",
 ("A census summary table published by the Zandrian Statistics Office, a (fictional) government agency, in 2021", "Government statistics office census table, 2021."),
 ("To give accurate population figures to government departments and the public for planning housing and services", "To provide official population data for planning."),
 ["Official census data collected from every household, so it should be comprehensive and reliable", "Regular ten-year intervals over thirty years show clearly that the city has grown rapidly and that the share of urban population has increased from 27 to 52 percent", "Produced for planning, so it is designed to be accurate and unbiased"],
 ["It gives no causes, e.g. whether growth results from rural-urban migration or natural increase, so it cannot explain growth", "Informal settlements are estimated, so the population of the city may be under- or over-counted", "Only four years are shown for one country; it does not show conditions such as housing or services, and the ten-year gap hides changes within decades"], 2, 3)

SRC(PM, "MEDIUM",
 "A student is investigating the effects of skilled migration on health systems and has found the following fictional blog post written by a nurse who moved from the Philippines to the United Kingdom.",
 "Source Q: Extract from a personal blog by Ana, a fictional nurse working in the United Kingdom, 2023.",
 "Three years ago I left my hospital in Cebu because the salary could not support my parents and my two younger brothers. In Leeds I earn about four times as much. Every month I send money home, and my brothers are now at university. But it is hard. I miss my family, and the ward where I used to work is short of nurses; three of my colleagues left in the same year. Sometimes I feel guilty. My plan is to work here for five more years, then go home and open a small clinic.",
 "the effects of skilled migration on health systems", "Source Q",
 ("A personal blog post written in 2023 by Ana, a (fictional) nurse from the Philippines working in the United Kingdom", "Personal blog by a Filipino nurse working in the UK, 2023."),
 ("To share her personal experience of migrating for work, describing the benefits and the difficulties", "To share her experience of migrating."),
 ["Written first-hand by a migrant nurse, so it shows both push factors (low pay in the Philippines) and pull factors (higher pay in the UK)", "Shows benefits for the home country (remittances, brothers' university education) and a possible cost (a shortage of nurses in her old hospital, i.e. brain drain)", "Includes personal costs such as separation from family and guilt, which statistics cannot show"],
 ["It is a personal blog describing one person's experience, so it is subjective and cannot be generalised to all migrant nurses", "The claims (four times the salary, three colleagues left) cannot be verified, and it provides no data on the health system as a whole"], 3, 2)

SRC(BE, "HARD",
 "A student is evaluating evidence about the value of mangrove forests and has found this press release from a fictional university research team about a study using fictional data.",
 "Source R: Extract from a press release issued by the Department of Marine Science at the University of Kestrel (fictional), 2024, about a study of 12 mangrove sites along a tropical coast.",
 "Our team surveyed 12 mangrove sites over three years. Sites with dense, undisturbed mangroves had on average 3.4 times more juvenile fish than sites where mangroves had been cleared for shrimp ponds. Dense mangroves also reduced wave height by about half during a storm that passed through the study area. We conclude that protecting mangroves benefits both biodiversity and coastal communities. The study was funded by a coastal conservation foundation, and the full results will appear in a scientific journal later this year. Interviews with local fishers support our findings.",
 "the value of mangrove ecosystems", "Source R",
 ("A press release issued in 2024 by the Department of Marine Science at the University of Kestrel, a (fictional) university", "University press release about a mangrove study, 2024."),
 ("To publicise the research findings and show that protecting mangroves is valuable for wildlife and people", "To publicise the research / promote mangrove protection."),
 ["Produced by university researchers with expertise, based on a systematic survey of 12 sites over three years", "Gives quantified results (3.4 times more juvenile fish; wave height reduced by about half), showing benefits for biodiversity and coastal protection", "Includes supporting interviews with fishers and the intention to publish in a scientific journal, which suggests that the results will be checked"],
 ["A press release promotes the university and simplifies the results, so important details and uncertainties may be left out", "The funder is a conservation foundation with an interest in protecting mangroves, so there may be bias", "Results are not yet peer reviewed, come from only 12 sites in one area and do not show whether other differences between sites (not mangroves) explain the results; the method is not described"], 3, 3)

SRC(WR, "HARD",
 "A student is investigating the causes and effects of shrinking lakes and has found this letter written by a fisher to a newspaper about Lake Chad in Africa.",
 "Source S: Letter to the editor from Moussa, a fictional fisher on Lake Chad, printed in a fictional Chadian newspaper, 2021.",
 "My father fished from a canoe a short walk from our village. Today I must carry my nets across more than two kilometres of dry, cracked ground to reach the water. Fish are fewer and smaller. Some neighbours have given up and moved to the city; others farm the dry lake bed, but there is little rain. Government people say that the lake is shrinking because of drought. Others say that farms upstream take too much water. I am not a scientist, but I know that my family's income has fallen by half. I ask the authorities to listen to fishers before it is too late.",
 "the causes and effects of shrinking lakes", "Source S",
 ("A letter to the editor by Moussa, a (fictional) fisher on Lake Chad, printed in a (fictional) Chadian newspaper in 2021", "Letter from a fisher on Lake Chad to a newspaper, 2021."),
 ("To draw attention to the problems of fishing communities and persuade the authorities to listen to them", "To persuade authorities to listen to fishers / raise awareness."),
 ["First-hand evidence from a person living at the lake, showing how the lake's retreat has affected fishing (greater distance, fewer and smaller fish)", "Shows human effects: income halved, migration to cities, farming on the lake bed", "Reports the debate about causes (drought versus upstream irrigation), which is useful for evaluating different explanations"],
 ["It is the opinion of one fisher in one village, so it is not typical of everyone around the lake", "A letter to persuade authorities may exaggerate hardship; the figures (two kilometres, income halved) cannot be verified", "The writer admits he is not a scientist and provides no measurements of lake size, rainfall or water use, so the causes cannot be proven"], 3, 3)

SRC(ED, "HARD",
 "A student is evaluating the social impact of large renewable energy projects and has found this transcript from a fictional podcast about a fictional wind farm in northern Kenya.",
 "Source T: Extract from the podcast 'Power and People' (fictional), presented by a journalist who visited the area of the Kaskazi wind farm (fictional), 2022.",
 "The Kaskazi wind farm, which opened in 2019, has 300 turbines and can supply enough electricity for about one million homes. It sells clean power to the national grid and has built a road and funded two boreholes. But when I walked through nearby villages, several herders told me that they were not properly consulted about land used for the turbines, and that they lost access to some grazing areas. A company spokesperson said that compensation and a community fund had been provided. The people I met were not against the project. They wanted a fair share of its benefits, as most still cook with firewood and have no electricity at home.",
 "the social impacts of large renewable energy projects", "Source T",
 ("An episode of the podcast 'Power and People' (fictional), 2022, presented by a journalist who visited northern Kenya", "Journalist's podcast recorded after a visit to northern Kenya, 2022."),
 ("To inform listeners about the benefits and the problems of a large wind farm for nearby communities", "To inform listeners / present both sides of the wind farm's impact."),
 ["Recorded by a journalist who visited the villages, so it contains first-hand evidence from local people", "Includes more than one perspective (herders, the company spokesperson), which allows a balanced evaluation", "Shows both benefits (clean power, road, boreholes) and costs (loss of grazing, limited consultation, local families still without electricity), linking to development and energy access"],
 ["Only a few herders were interviewed, so their views may not represent all villages; the journalist chose whom to include", "A podcast aims to entertain and interest listeners, so the story may be selective or emotional and gives no figures for land lost or compensation paid", "The company's claim of compensation is not checked and the date (2022) means it may not show current conditions"], 3, 3)

write("pp-geography-a.json")
