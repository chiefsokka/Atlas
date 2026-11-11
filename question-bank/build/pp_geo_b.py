"""Geography past-paper style set B: H-EVALUATE-PLAN x20 and H-EXTENDED x20 -> pp-geography-b.json"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write

G = "Geography"


def plan(topic, diff, ctx, parts):
    PP(G, "H-EVALUATE-PLAN", topic, diff, ctx, parts, sub="Evaluate an investigation plan")


def longpart(cmd, text, crit, content, quality, answer):
    """Extended-response part: content = [(text, marks)], quality = [(text, marks)]. Marks are summed automatically."""
    ms = [f"{t} ({n})" for t, n in content] + [f"{t} ({n})" for t, n in quality]
    marks = sum(n for _, n in content) + sum(n for _, n in quality)
    return part(cmd, text, marks, ms, crit, answer)


# ----------------------------------------------------------------------------------------------
# H-EVALUATE-PLAN
# ----------------------------------------------------------------------------------------------

# P1 Globalization - Bangladesh garments (EASY)
plan("Globalization", "EASY",
"A consultancy has been hired by the Government of Bangladesh to investigate how the growth of the garment industry around Dhaka affects local people. "
"Research question: How has the growth of the garment industry affected the people of Dhaka?\n"
"Sub-questions: (1) How many garment factories have opened around Dhaka since 2000? (2) How have wages and working conditions changed for garment workers? "
"(3) What is the average July rainfall in Dhaka? (4) How have workers' families changed their housing, education and health?\n"
"Data to collect: government employment statistics; a questionnaire to 150 workers outside factory gates; interviews with 5 factory owners.\n"
"Stages: Weeks 1-2 collect statistics; Weeks 3-4 questionnaires; Week 5 interviews; Week 6 analysis; Week 7 report.",
[
 part("Identify", "Identify the sub-question that is least useful for answering the research question and explain why.", 3,
      ["Identifies sub-question 3 (1)", "Rainfall is a physical factor with no link to the effects of the garment industry (1)", "Its answer would not help explain changes in people's jobs, incomes or living conditions (1)"], "B",
      "Sub-question 3: rainfall is unrelated to the impact of the industry on people."),
 part("Evaluate", "Evaluate the choice of data to be collected.", 4,
      ["Government statistics are reliable and cover the whole industry / many years, allowing trends to be shown (1)",
       "But they may miss informal workers or say little about working conditions (1)",
       "Interviews only with factory owners are one-sided: owners may exaggerate benefits (1)",
       "Worker questionnaires give first-hand evidence but 150 workers may not represent the whole industry; judgement linked to the research question (1)"], "D",
      "Statistics reliable but limited; owner-only interviews biased; questionnaire useful but small sample."),
 part("Suggest", "Suggest one improvement to the plan and justify it.", 3,
      ["Valid improvement, e.g. interview trade-union representatives or workers in their homes, or add a second sample of workers from different factories (1)",
       "Justification: gives the workers' view / reduces employer influence (1)",
       "Makes evidence more balanced / representative for sub-question 2 or 4 (1)"], "B", "Add worker or trade-union interviews to balance owners' views."),
 part("Explain", "Explain one limitation of questioning workers outside factory gates.", 2,
      ["Workers may fear their employer or supervisors are watching and give safe answers (1)",
       "Only workers leaving at that time are sampled / they are tired and rushed so answers are brief or unrepresentative (1)"], "D", "Fear of employers; unrepresentative, rushed sample."),
 part("Justify", "Justify one other stakeholder the consultancy should consult.", 2,
      ["Valid stakeholder, e.g. a garment workers' trade union, an NGO for labour rights, or international clothing buyers (1)",
       "Reason linked to sub-question 2 or 4, e.g. holds records of complaints or knowledge of workers' conditions (1)"], "B", "Trade union: knows workers' conditions."),
])

# P2 Food security - Niger millet (MEDIUM)
plan("Food security", "MEDIUM",
"Niger's Ministry of Agriculture wants to know whether drought-tolerant millet seed is helping smallholder farmers in the Maradi region. "
"Research question: How effective is improved millet seed in strengthening household food security in Maradi?\n"
"Sub-questions: (1) How do yields in kg per hectare compare between improved and traditional seed? (2) For how many months a year do households run short of food? "
"(3) Do farmers like the new millet? (4) What extra costs do farmers face for seed and fertiliser?\n"
"Data to collect: logbooks kept by 40 farmers for three seasons; a survey of 200 households carried out in weeks 9-10 (the dry season after harvest); satellite rainfall estimates.\n"
"Stages: Weeks 1-2 select villages; Weeks 3-8 collect logbooks and rainfall data; Weeks 9-10 household survey; Weeks 11-12 analysis.",
[
 part("Identify", "Identify the weakest sub-question and explain why it is weak.", 3,
      ["Identifies sub-question 3 (1)", "Vague/subjective: 'like' is an opinion and is not a measure of food security (1)", "Closed yes/no question that gives no evidence about yield, hunger or income (1)"], "B",
      "Sub-question 3: vague, opinion-based, not linked to food security."),
 part("Evaluate", "Evaluate the use of farmers' logbooks and satellite rainfall estimates as sources of data.", 4,
      ["Logbooks give detailed first-hand yield data over three seasons so trends can be seen (1)",
       "Self-recorded so may contain errors or exaggeration, and depends on farmers' literacy/record keeping (1)",
       "Satellite rainfall is objective and covers all villages, allowing weather differences between seasons to be taken into account (1)",
       "But estimates are coarse in resolution and may not match rainfall in individual fields (1)"], "D",
      "Logbooks detailed but self-reported; satellite rainfall objective but coarse."),
 part("Suggest", "Suggest one improvement to the way yields are compared and justify it.", 3,
      ["Compare with a control group of farmers using traditional seed in the same villages / same soil (1)",
       "Justification: other factors such as soil, rainfall and farm size are kept similar (1)",
       "So differences in yield can more reliably be attributed to the seed (1)"], "D", "Use matched control farms."),
 part("Explain", "Explain one limitation of carrying out the household survey in weeks 9-10.", 2,
      ["The dry season follows harvest, when food stocks are highest (1)",
       "So households may under-report shortages that occur in the 'hungry season' before harvest (1)"], "D", "Timing misses the hungry season."),
 part("Justify", "Justify one other group the ministry should consult.", 3,
      ["Valid group, e.g. women's farming associations, agricultural extension officers or a local NGO (1)",
       "Women are often responsible for food preparation/storage and know when stocks run out (1)",
       "Adds information the logbooks do not give, improving sub-question 2 (1)"], "B", "Women's farming associations."),
])

# P3 Rivers and coasts - Holderness (EASY)
plan("Rivers and coasts", "EASY",
"A Year 10 student group is studying coastal erosion on the Holderness coast in eastern England, where the cliffs are made of soft boulder clay. "
"Research question: How effective are coastal defences at reducing erosion along a 2 km stretch of coastline?\n"
"Sub-questions: (1) How far has the cliff top retreated at defended and undefended sites since 2010? (2) How do beach profiles differ in front of groynes and where there are no groynes? "
"(3) What is the most popular holiday activity at the beach? (4) What type of rock forms the cliffs?\n"
"Data to collect: old and new maps; beach profiles at 5 sites measured on one fieldwork day using ranging poles and a clinometer; field sketches; a questionnaire to 30 residents.\n"
"Stages: Week 1 map research; Week 2 fieldwork day; Week 3 draw graphs; Week 4 write-up.",
[
 part("Identify", "Identify the sub-question that is irrelevant to the research question and explain why.", 3,
      ["Identifies sub-question 3 (1)", "Holiday activities have no link to erosion or to how well defences work (1)", "Answer would not provide evidence about cliff retreat or beach shape (1)"], "B",
      "Sub-question 3: not related to erosion or defences."),
 part("Evaluate", "Evaluate the use of beach profiles and a residents' questionnaire as data sources.", 3,
      ["Beach profiles give measured, quantitative data that can be compared between sites (1)",
       "Measured on only one day so show a snapshot and are affected by tide and recent storms (1)",
       "Questionnaire of only 30 residents gives opinions, not measurements of erosion; small and possibly biased sample (1)"], "D",
      "Profiles quantitative but one-day snapshot; questionnaire opinion-based and small."),
 part("Suggest", "Suggest one improvement to the data collection and justify it.", 3,
      ["Repeat the beach profiles at a different time, e.g. after a winter storm, or add more sites (1)",
       "Justification: shows how profiles change over time / allows averages (1)",
       "Improves reliability and helps judge how well defences work (1)"], "B", "Repeat profiles at different times."),
 part("Explain", "Explain one limitation of using old and new maps to measure cliff retreat.", 2,
      ["Maps may be at different scales or accuracy, so small changes are hard to measure (1)",
       "Maps only show the position at the dates surveyed, not erosion between them (1)"], "D", "Different scale/accuracy; only snapshots in time."),
 part("Justify", "Justify one other person or organisation the group could consult.", 2,
      ["Valid example, e.g. coastal engineers at the local council, or landowners/farmers who have lost land (1)",
       "Reason: holds records of erosion rates or defence costs / first-hand experience of land loss (1)"], "B", "Council coastal engineers hold erosion records."),
])

# P4 Climate change - Maldives (HARD)
plan("Climate change", "HARD",
"A consultant is advising the Government of the Maldives, where most islands lie only 1-2 metres above sea level. "
"Research question: To what extent can the Maldives adapt to sea level rise by 2050?\n"
"Sub-questions: (1) What is the elevation of each inhabited island? (2) Which adaptation measures (sea walls, raising islands with dredged sand, mangrove protection) exist or are planned, and what do they cost? "
"(3) How much has the global average temperature risen since 1900? (4) How willing are islanders to move to another island?\n"
"Data to collect: LiDAR elevation surveys; government budget documents; interviews with 30 island council members; sea level projections for three emissions scenarios.\n"
"Stages: Weeks 1-3 desk research; Weeks 4-6 interviews; Weeks 7-8 modelling of flood risk; Week 9 report.",
[
 part("Identify", "Identify the weakest sub-question and explain why it is poorly designed for this investigation.", 3,
      ["Identifies sub-question 3 (1)", "It is a global-scale question, not focused on the Maldives or its ability to adapt (1)", "Knowing past global temperature rise does not show how much land will flood or what measures can protect it (1)"], "B",
      "Sub-question 3: global scale, does not help judge adaptation in the Maldives."),
 part("Evaluate", "Evaluate the choice of sea level projections and interviews with island council members as sources.", 4,
      ["Projections for three scenarios show a range of possible futures, so planning can allow for uncertainty (1)",
       "But projections are global or regional averages and uncertain; local sea level and storm surge may differ (1)",
       "Council members have local knowledge and know the budget priorities (1)",
       "But they are officials with vested interests and from easily reached islands, so views may not represent all islanders (1)"], "D",
      "Projections show range but uncertain; council members knowledgeable but unrepresentative."),
 part("Suggest", "Suggest one improvement to the plan and justify it.", 3,
      ["Valid improvement, e.g. add a household survey on outer atolls, or add a cost-benefit analysis of each measure (1)",
       "Justification: gives views of ordinary residents / compares value for money (1)",
       "Linked to sub-question 2 or 4 and to the extent of adaptation (1)"], "D", "Add household survey on outer atolls."),
 part("Explain", "Explain one limitation of using government budget documents.", 3,
      ["Budgets show planned spending, not actual spending or whether projects were completed (1)",
       "Documents may be out of date or may not include costs paid by foreign donors/private resorts (1)",
       "So the real cost and effectiveness of adaptation could be misjudged (1)"], "D", "Planned not actual spending; may be incomplete."),
 part("Justify", "Justify one other stakeholder the consultant should consult.", 3,
      ["Valid stakeholder, e.g. tourist resort operators, marine biologists, or international funders (1)",
       "Resorts provide a large share of income and pay for their own protection (1)",
       "Their views show whether economic activity can continue / whether funds are available for adaptation (1)"], "B", "Resort operators: income and funding."),
 part("Suggest", "Suggest a better sub-question to replace sub-question 3.", 2,
      ["Focused question, e.g. 'How much of the land area of inhabited islands would be flooded by 0.5 m and 1 m of sea level rise?' (1)",
       "Linked to the Maldives and adaptation and answerable with the elevation data (1)"], "B", "Maldives-specific flood-area question."),
])

# P5 Urbanisation - Lagos Makoko (MEDIUM)
plan("Urbanisation", "MEDIUM",
"Lagos State has asked a planning consultancy to study Makoko, an informal settlement of houses on stilts along the Lagos lagoon in Nigeria. "
"Research question: How can living conditions in Makoko be improved?\n"
"Sub-questions: (1) What are the quality of housing, water supply and sanitation? (2) What do residents say are their most urgent needs? "
"(3) How does income vary between households? (4) Should the government demolish Makoko?\n"
"Data to collect: a survey of 100 households chosen from the edge and centre of the settlement; observation of toilets and water points; interviews with community leaders; satellite images.\n"
"Stages: Weeks 1-2 satellite mapping; Weeks 3-5 survey and observation; Week 6 leader interviews; Week 7 recommendations.",
[
 part("Identify", "Identify the weakest sub-question and explain why.", 3,
      ["Identifies sub-question 4 (1)", "Leading/opinion-based question: it assumes only two outcomes and invites a yes/no answer (1)", "Does not collect evidence about conditions or ways to improve them; the plan is to improve, not demolish (1)"], "B",
      "Sub-question 4: closed, leading and opinion-based."),
 part("Evaluate", "Evaluate the sampling method used for the household survey.", 3,
      ["Choosing households from both the edge and centre allows comparison of different parts of the settlement (1)",
       "100 households may be too few to represent a large, dense settlement / sampling method is not fully random (1)",
       "Judgement: reasonable but could be improved with a systematic or stratified sample (1)"], "D", "Edge/centre sampling good but small and not random."),
 part("Suggest", "Suggest one improvement to the plan and justify it.", 3,
      ["Valid improvement, e.g. include women's groups and tenants as well as landlords, or repeat the survey in the rainy season (1)",
       "Justification: groups may have different needs / flooding changes conditions (1)",
       "Gives a fuller picture for improvement proposals (1)"], "D", "Include women/tenants or rainy-season survey."),
 part("Explain", "Explain one limitation of relying on interviews with community leaders.", 3,
      ["Leaders may represent only some residents, e.g. landlords or men (1)",
       "They may want to emphasise problems to attract aid or avoid criticism of themselves (1)",
       "So results may be biased and not show the needs of all residents (1)"], "D", "Leaders biased/unrepresentative."),
])

# P6 Population and migration - Kerala (MEDIUM)
plan("Population and migration", "MEDIUM",
"The Kerala State Planning Board is researching how international out-migration, mainly of workers to Gulf countries, affects village life in Kerala, India. "
"Research question: What are the social and economic effects of out-migration on Kerala's villages?\n"
"Sub-questions: (1) How much money do households receive as remittances and how is it spent? (2) How has out-migration changed the age and gender structure of villages? "
"(3) What changes have occurred in schools, health care and land use? (4) What will the population of Kerala be in 2100?\n"
"Data to collect: census age-sex data; a questionnaire to 120 households in 4 villages (2 high and 2 low out-migration); interviews with 6 returned migrants; bank remittance records.\n"
"Stages: Weeks 1-3 census analysis; Weeks 4-7 questionnaires and interviews; Week 8 bank records; Week 9 report.",
[
 part("Identify", "Identify the sub-question that is poorly designed for this investigation and explain why.", 3,
      ["Identifies sub-question 4 (1)", "It asks for a long-term prediction that the planned data cannot answer (1)", "It is about total population, not the effects of out-migration on villages (1)"], "B",
      "Sub-question 4: prediction not answerable and not about effects."),
 part("Evaluate", "Evaluate the choice of census data and bank remittance records.", 4,
      ["Census data are comprehensive and reliable and show changes in age and gender structure (1)",
       "But census is taken every 10 years so may be out of date for recent migration (1)",
       "Bank records give precise amounts of remittances (1)",
       "But they are confidential and may not be released, and do not show money sent through informal channels or how it is spent (1)"], "D",
      "Census reliable but dated; bank records accurate but confidential and incomplete."),
 part("Suggest", "Suggest one improvement to the plan and justify it.", 3,
      ["Valid improvement, e.g. interview older people left behind and family members of current migrants (1)",
       "Justification: they experience the social effects directly (1)",
       "Gives evidence for sub-question 3 that returned migrants cannot give (1)"], "B", "Interview those left behind."),
 part("Explain", "Explain one limitation of using only four villages.", 2,
      ["Four villages are too few to represent all of Kerala (1)",
       "Results may be affected by local factors such as distance to a city or religion, so conclusions cannot be generalised (1)"], "D", "Not representative of Kerala."),
 part("Justify", "Justify one other stakeholder the Board should consult.", 2,
      ["Valid stakeholder, e.g. village council (panchayat) officials or the state labour department (1)",
       "Reason linked to the research question, e.g. they know local service changes or migrant numbers (1)"], "B", "Panchayat officials know local changes."),
])

# P7 Biodiversity - Indonesian mangroves (MEDIUM)
plan("Biodiversity and ecosystems", "MEDIUM",
"An environmental consultancy is studying the Mahakam Delta in East Kalimantan, Indonesia, where mangrove forest has been cleared for shrimp ponds. "
"Research question: How is shrimp farming threatening biodiversity in the delta's mangroves?\n"
"Sub-questions: (1) How much mangrove has been converted to ponds since 1990? (2) How do numbers of crabs, fish and birds differ between intact mangrove and mangrove next to ponds? "
"(3) How much profit does a hectare of shrimp pond earn? (4) What do local fishers say about changes in catches?\n"
"Data to collect: satellite images from 1990 to 2024; quadrat and transect counts at 12 sites; salinity and oxygen readings; interviews with 15 fishers.\n"
"Stages: Weeks 1-2 satellite analysis; Weeks 3-5 fieldwork at all 12 sites in the dry season; Week 6 interviews; Week 7 report.",
[
 part("Identify", "Identify the sub-question that does not directly help answer the research question and explain why.", 3,
      ["Identifies sub-question 3 (1)", "Profit is an economic measure, not a measure of biodiversity or threat (1)", "It may explain why ponds are built, but does not show effects on species or habitats (1)"], "B",
      "Sub-question 3: economic, not biodiversity."),
 part("Evaluate", "Evaluate the use of satellite images and field counts at 12 sites.", 4,
      ["Satellite images are consistent and objective and show change over 34 years (1)",
       "But they cannot show species and may be blocked by cloud cover (1)",
       "Counts at 12 sites give first-hand evidence of species numbers (1)",
       "But counts in one season only miss migratory birds and breeding cycles, and results depend on the observer (1)"], "D",
      "Satellite objective but no species data; counts direct but seasonal and variable."),
 part("Suggest", "Suggest one improvement to the field sampling and justify it.", 3,
      ["Match each pond-edge site with a similar intact site, or sample in both wet and dry seasons (1)",
       "Justification: other variables such as tide and depth are controlled / seasonal change is captured (1)",
       "Differences in species counts can better be linked to the ponds (1)"], "D", "Matched sites / two seasons."),
 part("Explain", "Explain one limitation of sampling species in mangrove forest using quadrats and transects.", 3,
      ["Deep mud and tides make access hard, so sites may not be randomly chosen (1)",
       "Mobile or nocturnal species are missed by daytime counts (1)",
       "So the counts may underestimate biodiversity / disturbance changes behaviour (1)"], "D", "Access and mobile species make counts incomplete."),
])

# P8 Natural hazards - Tacloban typhoon preparedness (EASY)
plan("Natural hazards", "EASY",
"A Year 10 class in Tacloban, a coastal city in the Philippines that is often hit by typhoons, is studying how prepared their neighbourhood is. "
"Research question: How well prepared is our community for typhoons?\n"
"Sub-questions: (1) How many households know their evacuation route? (2) Where are the nearest evacuation centres and how many people can they hold? "
"(3) Why do typhoons form over warm seas? (4) Which warning methods (siren, radio, text message) do people receive and trust?\n"
"Data to collect: a survey of 60 households in one coastal neighbourhood, done on a weekday afternoon; a map of evacuation centres from the city government; an interview with the neighbourhood captain.\n"
"Stages: Week 1 planning; Week 2 survey; Week 3 mapping; Week 4 report.",
[
 part("Identify", "Identify the sub-question that does not help answer the research question and explain why.", 3,
      ["Identifies sub-question 3 (1)", "It asks about the physical cause of typhoons, not about preparedness (1)", "Knowing how typhoons form would not show whether people can evacuate or receive warnings (1)"], "B",
      "Sub-question 3: physical cause, not preparedness."),
 part("Evaluate", "Evaluate the use of the household survey and the map from the city government.", 3,
      ["Survey gives first-hand evidence about knowledge of routes and warnings (1)",
       "60 households on a weekday afternoon may miss working adults and give a biased sample (1)",
       "Official map is reliable and shows locations, but may not show whether centres are open, safe or full (1)"], "D", "Survey first-hand but biased timing; map reliable but incomplete."),
 part("Suggest", "Suggest one improvement to the survey and justify it.", 3,
      ["Survey at different times, including evenings/weekends, or choose households at different distances from the coast (1)",
       "Justification: includes working adults / compares high- and low-risk households (1)",
       "Gives a more representative picture of preparedness (1)"], "B", "Vary time and location of survey."),
 part("Explain", "Explain one limitation of asking people whether they know their evacuation route.", 2,
      ["People may say yes to look prepared even if they have never practised the route (1)",
       "Self-reported knowledge may not match behaviour in a real emergency (1)"], "D", "Claimed knowledge may not equal real preparedness."),
 part("Justify", "Justify one other person or organisation the class could consult.", 2,
      ["Valid example, e.g. city disaster risk reduction office, Red Cross volunteers or PAGASA weather staff (1)",
       "Reason linked to evidence, e.g. they run drills / hold records of past evacuations or forecasts (1)"], "B", "Disaster office has drill and evacuation records."),
])

# P9 Sustainable development - Rwanda plastic bag ban (HARD)
plan("Sustainable development", "HARD",
"Rwanda banned non-biodegradable plastic bags in 2008. A team of consultants is evaluating the policy for the Ministry of Environment. "
"Research question: To what extent has the ban on plastic bags contributed to sustainable development in Kigali?\n"
"Sub-questions: (1) How much plastic waste is found in streets and drains in 10 Kigali neighbourhoods compared with 10 neighbourhoods in a similar city without a ban? "
"(2) What are the effects on small shop owners and bag manufacturers? (3) Which alternatives do shoppers use and what do they cost? (4) How many tourists visited Rwanda last year?\n"
"Data to collect: litter counts on one day per neighbourhood; official waste statistics; interviews with 25 shopkeepers; a shopper survey in markets.\n"
"Stages: Weeks 1-2 official data; Weeks 3-4 litter counts; Weeks 5-6 interviews and surveys; Week 7 analysis; Week 8 report.",
[
 part("Identify", "Identify the sub-question that is poorly designed and explain why.", 3,
      ["Identifies sub-question 4 (1)", "Tourist numbers are not linked to the ban's environmental, social or economic effects (1)", "Even if tourism has grown, it cannot be shown that the ban caused it (1)"], "B",
      "Sub-question 4: no clear link to the ban's effects."),
 part("Evaluate", "Evaluate the comparison of Kigali with a city that has no ban.", 4,
      ["Strength: comparison gives a baseline for judging whether the ban has reduced litter (1)",
       "Cities may differ in population, income and waste collection, so differences may not be caused by the ban (1)",
       "Litter counts on one day per neighbourhood depend on collection days or rain (1)",
       "Judgement: useful but not conclusive; a before-and-after comparison would be stronger (1)"], "D", "Useful baseline but cities differ; one-day counts unreliable."),
 part("Suggest", "Suggest one improvement to the plan and justify it.", 3,
      ["Valid improvement, e.g. use pre-2008 waste data for Kigali, or repeat litter counts on several days (1)",
       "Justification: shows change over time within the same city / averages out daily variation (1)",
       "Strengthens evidence that the ban, not other factors, caused any change (1)"], "D", "Before-and-after data or repeated counts."),
 part("Explain", "Explain one limitation of interviewing 25 shopkeepers.", 3,
      ["Sample is small compared with the number of shops in a city (1)",
       "Shopkeepers may answer according to their own financial interests or fear of enforcement (1)",
       "So views may be biased and not show all social and economic effects (1)"], "D", "Small, interested sample."),
 part("Justify", "Justify one other stakeholder the consultants should consult.", 3,
      ["Valid stakeholder, e.g. waste-collection cooperatives, health officials or environmental NGOs (1)",
       "Waste collectors handle waste daily and see changes in volume and type (1)",
       "Adds practical evidence about sustainability (environmental and social) that surveys miss (1)"], "B", "Waste collectors see daily changes."),
])

# P10 Water and resources - Chennai households (EASY)
plan("Water and resources", "EASY",
"Chennai, India, faced a severe water shortage in 2019 when its main reservoirs almost dried up. A group of Year 10 students in the city decide to study water use in their own neighbourhood. "
"Research question: How can households in our neighbourhood reduce their water use?\n"
"Sub-questions: (1) How much water does a household use per day? (2) Which activities (bathing, toilets, laundry, gardens) use the most? "
"(3) Why is water important? (4) How would water-saving devices change use?\n"
"Data to collect: daily meter readings over 7 days from 20 households; a water-use diary kept by each household; a trial of low-flow shower heads in 5 homes.\n"
"Stages: Week 1 recruit households; Week 2 meter readings and diaries; Week 3 shower-head trial; Week 4 analysis and report.",
[
 part("Identify", "Identify the sub-question that is least useful and explain why.", 3,
      ["Identifies sub-question 3 (1)", "Too general/basic: the answer is obvious and needs no investigation (1)", "It produces no data that could show how to reduce water use (1)"], "B",
      "Sub-question 3: too general to give useful data."),
 part("Evaluate", "Evaluate the use of meter readings and water-use diaries.", 3,
      ["Meter readings are objective and accurate (1)",
       "Diaries rely on people remembering and honestly recording, so may be incomplete (1)",
       "Together they allow cross-checking, but 7 days in 20 households is a small sample for a neighbourhood (1)"], "D", "Meters accurate; diaries unreliable; small sample."),
 part("Suggest", "Suggest one improvement to the plan and justify it.", 3,
      ["Valid improvement, e.g. record for longer than a week, or include households of different size and income (1)",
       "Justification: reduces effects of unusual days / compares different groups (1)",
       "Makes results more reliable and representative (1)"], "B", "Longer period or more varied households."),
 part("Explain", "Explain one limitation of the shower-head trial in 5 homes.", 2,
      ["Only 5 homes so results may not apply to other households (1)",
       "Households may change behaviour because they are being studied (1)"], "D", "Small sample; behaviour change when observed."),
 part("Justify", "Justify one other person or organisation the students could consult.", 2,
      ["Valid example, e.g. the Chennai water supply board or a local plumber (1)",
       "Reason, e.g. holds data on supply hours and leakage / knows common causes of wastage (1)"], "B", "Water board holds supply and leakage data."),
])

# P11 Energy and development - Nepal micro-hydro (HARD)
plan("Energy and development", "HARD",
"The Alternative Energy Promotion Centre in Nepal has asked researchers to study micro-hydro schemes, small turbines built on mountain streams to supply electricity to remote villages. "
"Research question: How have micro-hydro schemes changed development in remote Nepali villages?\n"
"Sub-questions: (1) How many households are connected and for how many hours is electricity available? (2) How have incomes and small businesses such as grain milling changed? "
"(3) How have study hours at school and health-clinic services changed? (4) How does the cost of micro-hydro compare with nuclear power?\n"
"Data to collect: scheme operators' records; a survey of 90 households in 6 villages (3 with a scheme, 3 without); interviews with teachers and health workers.\n"
"Stages: Weeks 1-3 operators' records; Weeks 4-6 village fieldwork in July; Week 7 interviews; Week 8 report.",
[
 part("Identify", "Identify the sub-question that is poorly aligned with the research question and explain why.", 3,
      ["Identifies sub-question 4 (1)", "Nuclear power is not used in remote villages / the comparison is at a national scale (1)", "It does not show changes in development for villagers, which is what the research question asks (1)"], "B",
      "Sub-question 4: wrong scale and not about village development."),
 part("Evaluate", "Evaluate the decision to survey three villages with a scheme and three without.", 4,
      ["Strength: comparison shows differences that may be due to electricity (1)",
       "Villages may differ in other ways such as road access, size or income, so differences may not be due to the scheme (1)",
       "90 households over 6 villages is about 15 per village, a small sample per village (1)",
       "Judgement: good design if villages are matched for similar size and access (1)"], "D", "Comparison useful if villages matched; small sample."),
 part("Suggest", "Suggest one improvement and justify it.", 3,
      ["Valid improvement, e.g. include baseline data from before the scheme, or select matched pairs of villages (1)",
       "Justification: shows change rather than just difference (1)",
       "Strengthens the link between the scheme and development (1)"], "D", "Baseline data or matched villages."),
 part("Explain", "Explain one limitation of the timing of the fieldwork in July.", 3,
      ["July is in the monsoon season, when landslides and flooded trails can block access to remote villages (1)",
       "Sample villages may be reached only if easily accessible, so choices become biased towards roadside villages (1)",
       "Heavy rain also changes people's activities and electricity supply, so results may not be typical of the whole year (1)"], "D", "Monsoon limits access and gives atypical conditions."),
 part("Justify", "Justify one other stakeholder to consult.", 2,
      ["Valid stakeholder, e.g. women's groups, local entrepreneurs, or the village electricity committee (1)",
       "Reason linked to development effects, e.g. women's time saved or new businesses created (1)"], "B", "Women's groups: time saved and new work."),
])

# P12 Globalization - Iceland tourism (MEDIUM)
plan("Globalization", "MEDIUM",
"The number of foreign visitors to Iceland rose rapidly in the 2010s, and a research firm has been asked by a regional council to study the effect on communities in southern Iceland. "
"Research question: How has rapid growth in international tourism affected local communities in southern Iceland?\n"
"Sub-questions: (1) How have visitor numbers changed since 2010? (2) How have local jobs, rents and house prices changed? (3) What damage has been done to paths and vegetation near waterfalls? (4) Do tourists enjoy Iceland?\n"
"Data to collect: border-control visitor statistics; house price records; a questionnaire to 100 tourists at a waterfall car park; interviews with 8 local business owners.\n"
"Stages: Weeks 1-2 statistics; Weeks 3-4 tourist questionnaire in July; Weeks 5-6 interviews; Week 7 analysis.",
[
 part("Identify", "Identify the weakest sub-question and explain why.", 3,
      ["Identifies sub-question 4 (1)", "It is about tourists' opinions, not the effects on local communities (1)", "Likely to give a one-sided, positive answer and does not help explain jobs, prices or damage (1)"], "B",
      "Sub-question 4: about tourists, not communities."),
 part("Evaluate", "Evaluate the choice of the tourist questionnaire and the interviews with business owners as sources of data.", 4,
      ["Tourist questionnaire shows visitor numbers and behaviour but not how locals are affected (1)",
       "Sample taken in July at one site is seasonal and biased towards visitors who go to famous waterfalls (1)",
       "Business owners know local employment and costs (1)",
       "But they benefit from tourism and may be biased, and do not include residents who are not business owners (1)"], "D", "Tourist survey mismatched to RQ; owners biased."),
 part("Suggest", "Suggest one improvement to the plan and justify it.", 3,
      ["Survey or interview ordinary residents, e.g. farmers and renters, instead of or in addition to tourists (1)",
       "Justification: they experience rents, crowding and noise directly (1)",
       "Directly answers the research question about communities (1)"], "B", "Add resident survey."),
 part("Explain", "Explain one limitation of using average house prices to judge the effect of tourism.", 2,
      ["Prices may be influenced by other factors such as interest rates, national economic growth or incomes (1)",
       "Average prices hide differences between areas and between purchases by tourists and by locals (1)"], "D", "Other factors affect prices; averages hide variation."),
 part("Justify", "Justify one other stakeholder the research firm should consult.", 3,
      ["Valid stakeholder, e.g. farmers whose land is crossed by tourists, rangers or the municipal planners (1)",
       "Reason linked to a sub-question, e.g. rangers know about path damage (1)",
       "Their evidence is first-hand and independent of tourism profit (1)"], "B", "Rangers/farmers give independent first-hand evidence."),
])

# P13 Urbanisation - Melbourne urban heat island (EASY)
plan("Urbanisation", "EASY",
"A Year 10 group in Melbourne, Australia, is investigating the urban heat island effect. "
"Research question: How much warmer is the city centre than the suburbs on a summer afternoon?\n"
"Sub-questions: (1) What are the air temperatures at 10 sites between the central business district and the outer suburbs? (2) How do ground surfaces (concrete, grass, trees) affect temperature? "
"(3) Why are city centres always too hot because of too many skyscrapers? (4) How do wind speed and cloud cover affect the readings?\n"
"Data to collect: air temperature with the group's own thermometers (different makes) at 10 sites; a survey of ground surfaces at each site; a wind-speed estimate.\n"
"Stages: Week 1 plan; Week 2 each pair measures their site at a time that suits them on the same day; Week 3 map data; Week 4 write-up.",
[
 part("Identify", "Identify the weakest sub-question and explain why.", 3,
      ["Identifies sub-question 3 (1)", "Leading/biased: it assumes the cause (skyscrapers) and that the answer is 'always too hot' (1)", "It is not measurable and does not give data to answer the research question (1)"], "B",
      "Sub-question 3: leading and assumes a cause."),
 part("Evaluate", "Evaluate the way temperature data will be collected.", 3,
      ["Collecting temperatures from 10 sites across the city gives a range showing change from centre to suburbs (1)",
       "Different thermometers may give different readings, and readings at different times of the afternoon are not comparable (1)",
       "Results would be more reliable if all readings were at the same time with calibrated equipment (1)"], "D", "Good spread of sites, but uncalibrated equipment and timing differ."),
 part("Suggest", "Suggest one improvement and justify it.", 3,
      ["Take all readings at the same time, or use the same type of thermometer in the shade at the same height (1)",
       "Justification: removes differences caused by time or equipment (1)",
       "Makes the temperature differences genuinely due to location (1)"], "B", "Same time, same equipment, same height."),
 part("Explain", "Explain one limitation of collecting data on only one day.", 2,
      ["Weather conditions on that day (wind, cloud) may be unusual (1)",
       "So the urban heat island effect may be larger or smaller than normal and results cannot be generalised (1)"], "D", "One day may be atypical."),
])

# P14 Food security - Toronto school canteen (EASY)
plan("Food security", "EASY",
"Food loss and waste reduce the amount of food available for people. A Year 10 group at a school in Toronto, Canada, investigates waste in the school canteen. "
"Research question: How much edible food is wasted in our canteen and how could this be reduced?\n"
"Sub-questions: (1) What mass of food waste (kg per day) is thrown away from plates and from the kitchen? (2) Which foods are thrown away most often? "
"(3) Why do students not finish their meals? (4) Should the school switch to a vegetarian menu?\n"
"Data to collect: weighing sorted waste for 10 school days; a survey of 50 students at lunch; an interview with the canteen manager.\n"
"Stages: Week 1 get permission; Weeks 2-3 weigh waste; Week 4 survey and interview; Week 5 report.",
[
 part("Identify", "Identify the weakest sub-question and explain why.", 3,
      ["Identifies sub-question 4 (1)", "It is an opinion/closed yes-no question and goes beyond the research question (1)", "It does not measure waste, and the plan collects no data that could answer it (1)"], "B",
      "Sub-question 4: opinion question not linked to the plan's data."),
 part("Evaluate", "Evaluate the use of weighing waste and a lunchtime survey.", 3,
      ["Weighing waste gives objective, quantitative data over 10 days (1)",
       "10 days is short and may include unusual menus or events, so may not be typical (1)",
       "A survey of 50 students gives reasons, but students may be embarrassed or give answers they think are expected (1)"], "D", "Weighing objective but short; survey reasons may be unreliable."),
 part("Suggest", "Suggest one improvement and justify it.", 3,
      ["Valid improvement, e.g. weigh waste over a longer period or photograph plates, or survey students from every year group (1)",
       "Justification: gives a more typical average / more detail on foods wasted (1)",
       "More reliable results for sub-questions 1 and 2 (1)"], "B", "Longer period or more varied sample."),
 part("Explain", "Explain one limitation of the data collection method that could change the results.", 2,
      ["People may change their behaviour and waste less when they know they are being monitored (1)",
       "So the amount measured may be lower than normal wastage (1)"], "D", "Observer effect lowers measured waste."),
 part("Justify", "Justify one other organisation the group could consult.", 2,
      ["Valid example, e.g. a local food bank, compost scheme or the canteen's catering company (1)",
       "Reason, e.g. can use surplus food / knows portion planning (1)"], "B", "Food bank can redistribute surplus."),
])

# P15 Rivers and coasts - Mekong sand mining (HARD)
plan("Rivers and coasts", "HARD",
"Sand is dredged from the Mekong River in southern Vietnam for construction. The provincial government has asked scientists to investigate the effect on the delta's erosion. "
"Research question: How is sand mining contributing to riverbank and coastal erosion in the Mekong Delta?\n"
"Sub-questions: (1) What volume of sand is extracted each year? (2) Has the river changed? (3) What are the rates of bank and coastal erosion near and far from mining sites? "
"(4) How do dams upstream reduce the sediment supplied to the delta?\n"
"Data to collect: dredging licence records; sonar surveys of river-bed depth at 8 sites; satellite images from 2000 to 2024; interviews with 10 mining company managers.\n"
"Stages: Weeks 1-4 records and satellite analysis; Weeks 5-8 sonar surveys; Weeks 9-10 interviews; Weeks 11-12 report.",
[
 part("Identify", "Identify the weakest sub-question and explain why it is poorly designed.", 3,
      ["Identifies sub-question 2 (1)", "Vague: no measurable variable such as depth, width or erosion rate (1)", "No location or time period is given, so it cannot be answered precisely or compared with mining activity (1)"], "B",
      "Sub-question 2: vague, no measurable focus, place or period."),
 part("Evaluate", "Evaluate the choice of dredging licence records and sonar surveys.", 4,
      ["Licence records show legal extraction quantities over many years (1)",
       "But illegal mining is not recorded so volumes are underestimated (1)",
       "Sonar gives accurate measurements of river-bed depth change (1)",
       "But surveys at only 8 sites are expensive and cover a small part of the delta, so the findings may not be typical (1)"], "D", "Licences incomplete; sonar accurate but limited coverage."),
 part("Suggest", "Suggest one improvement to the plan and justify it.", 3,
      ["Measure sediment load upstream and downstream, or use extra sites far from mining (1)",
       "Justification: separates the effect of dams from the effect of mining (1)",
       "Shows how much of the erosion is due to mining specifically (1)"], "D", "Measure sediment supply to separate dams and mining."),
 part("Explain", "Explain one limitation of concluding that erosion near mining sites is caused by sand mining.", 3,
      ["Correlation does not prove cause: other factors also cause erosion (1)",
       "Sediment trapped by upstream dams, groundwater extraction and sea level rise all reduce delta land (1)",
       "Without a control area or baseline, the share caused by mining cannot be identified (1)"], "D", "Correlation not causation; other factors."),
 part("Justify", "Justify one other stakeholder to consult.", 3,
      ["Valid stakeholder, e.g. the Mekong River Commission, farmers on the riverbank or fishing communities (1)",
       "The Commission monitors sediment and dams across several countries (1)",
       "Its data would help explain causes beyond the delta (1)"], "B", "Mekong River Commission: cross-border sediment data."),
])

# P16 Climate change - Aletsch glacier (MEDIUM)
plan("Climate change", "MEDIUM",
"A group of Year 10 students in Switzerland is studying the Aletsch Glacier, the largest glacier in the Alps, as an example of the effects of warming. "
"Research question: How has the Aletsch Glacier changed since 1900 and what are the consequences for nearby communities?\n"
"Sub-questions: (1) How has the glacier's length changed according to long-term records? (2) How do old and recent photographs from the same viewpoint compare? "
"(3) How are glaciers changing everywhere in the world? (4) How are tourism and water supply in the valley being affected?\n"
"Data to collect: online records of glacier length; historic and new photographs; interviews with 5 hotel owners; vegetation counts at 3 locations in front of the glacier on a one-day trip.\n"
"Stages: Week 1 desk research; Week 2 photographs; Week 3 field trip; Week 4 interviews; Week 5 report.",
[
 part("Identify", "Identify the sub-question that is too broad for this investigation and explain why.", 3,
      ["Identifies sub-question 3 (1)", "It is global in scale, but the investigation is focused on a single glacier (1)", "It could not be answered with the planned data within five weeks (1)"], "B",
      "Sub-question 3: global scale, too broad."),
 part("Evaluate", "Evaluate the use of historic and recent photographs as evidence.", 3,
      ["Photographs show clearly visible change in glacier size and are easy to compare (1)",
       "Viewpoint, season and snow cover may differ, so comparison may be unreliable and is qualitative (1)",
       "They are best used alongside measured records of length or thickness (1)"], "D", "Visually clear but not quantitative and may differ in season/angle."),
 part("Suggest", "Suggest one improvement to the plan and justify it.", 3,
      ["Valid improvement, e.g. add an interview with a mountain guide or water-company manager, or add temperature data from a weather station (1)",
       "Justification: gives evidence on consequences / links change to warming (1)",
       "Covers the second half of the research question (1)"], "B", "Add guide or water company interview or temperature data."),
 part("Explain", "Explain one limitation of the vegetation counts made on a one-day trip.", 2,
      ["Only a snapshot, with no evidence of how vegetation has changed or how long ground has been ice-free (1)",
       "Weather or season on the day may affect what is visible, and only 3 locations are sampled (1)"], "D", "Snapshot; small sample."),
 part("Justify", "Justify one other stakeholder the students should consult.", 2,
      ["Valid stakeholder, e.g. a hydroelectric company or the local water authority (1)",
       "Reason, e.g. meltwater affects river flow and electricity production (1)"], "B", "Hydroelectric company: meltwater affects supply."),
])

# P17 Population and migration - Akita (MEDIUM)
plan("Population and migration", "MEDIUM",
"Akita Prefecture in north-west Japan has one of the country's oldest and fastest-shrinking populations. The prefecture government has commissioned a study. "
"Research question: What are the causes and consequences of population decline in rural Akita?\n"
"Sub-questions: (1) How has the age structure of each municipality changed since 1990? (2) Do young people leave Akita because of jobs and the weather? (3) Which public services, such as schools and bus routes, have closed? (4) What are the opinions of local leaders on the future of their towns?\n"
"Data to collect: census data; an online questionnaire sent to 18-25-year-olds through one university's alumni email list; interviews with 5 town mayors.\n"
"Stages: Weeks 1-2 census analysis; Weeks 3-6 questionnaire; Weeks 7-8 interviews; Week 9 report.",
[
 part("Identify", "Identify the sub-question that is poorly designed and explain why.", 3,
      ["Identifies sub-question 2 (1)", "It asks two things at once (jobs and weather), so an answer cannot be interpreted (1)", "It is a closed yes/no question that suggests the reasons instead of letting respondents give their own, so gives little detail (1)"], "B",
      "Sub-question 2: double question, closed and leading."),
 part("Evaluate", "Evaluate the choice of an online questionnaire sent through a university alumni list.", 4,
      ["Online questionnaires are cheap, fast and can reach people in many places (1)",
       "Alumni lists include only people who attended that university, so many young people are not included (1)",
       "Those who have already left Akita may not respond, or the list may include few from rural areas (1)",
       "Results will be biased and unrepresentative of 18-25-year-olds, so conclusions about causes will be limited (1)"], "D", "Quick and cheap but unrepresentative sample."),
 part("Suggest", "Suggest one improvement to the plan and justify it.", 3,
      ["Survey young people who have moved to Tokyo or other cities, and those who stayed, using several channels (1)",
       "Justification: includes both migrants and non-migrants (1)",
       "Gives a better understanding of the reasons for leaving (1)"], "B", "Survey leavers and stayers."),
 part("Explain", "Explain one limitation of interviewing town mayors.", 3,
      ["Mayors are politicians and may downplay problems to protect their town's image (1)",
       "Only 5 of the prefecture's mayors are asked, so results are not representative (1)",
       "They give official, not everyday, views of residents (1)"], "D", "Political bias; small sample."),
 part("Justify", "Justify one other stakeholder to consult.", 2,
      ["Valid stakeholder, e.g. elderly residents, care-home managers or local business owners (1)",
       "Reason linked to consequences, e.g. they experience closing services or labour shortages (1)"], "B", "Elderly residents experience service loss."),
])

# P18 Biodiversity - school grounds Ontario (EASY)
plan("Biodiversity and ecosystems", "EASY",
"A Year 10 class in Ontario, Canada, wants to compare the biodiversity of their mown school field with a nearby deciduous woodland. "
"Research question: Is the school field less biodiverse than the woodland?\n"
"Sub-questions: (1) How many plant species are found in 1 m² quadrats placed at 10 random points in each habitat? (2) How many invertebrate species are caught in pitfall traps left for 24 hours? "
"(3) How do light levels and soil moisture compare? (4) What is the most beautiful plant in the woodland?\n"
"Data to collect: quadrat counts; pitfall trap catches; light meter readings; soil moisture probe readings.\n"
"Stages: Week 1 choose sites; Week 2 quadrats and traps in the field; Week 3 same in the woodland; Week 4 analysis.",
[
 part("Identify", "Identify the sub-question that is unsuitable for this investigation and explain why.", 3,
      ["Identifies sub-question 4 (1)", "It is subjective, based on opinion and cannot be measured (1)", "Beauty does not measure biodiversity, so it cannot help compare habitats (1)"], "B",
      "Sub-question 4: subjective and not about biodiversity."),
 part("Evaluate", "Evaluate the use of 10 random quadrats and pitfall traps.", 3,
      ["Random quadrats avoid bias and give quantitative counts in each habitat (1)",
       "Pitfall traps only catch ground-active invertebrates, and 24 hours is short (1)",
       "So the data underestimates total biodiversity, but both habitats are treated the same, allowing comparison (1)"], "D", "Random quadrats unbiased; traps limited; fair comparison."),
 part("Suggest", "Suggest one improvement and justify it.", 3,
      ["Leave traps for longer, or use more quadrats, or sample in two seasons (1)",
       "Justification: captures more species / reduces effect of chance (1)",
       "More reliable comparison of species richness (1)"], "B", "More quadrats or longer traps."),
 part("Explain", "Explain one limitation of the field being sampled in week 2 and the woodland in week 3.", 2,
      ["Weather or season could differ between weeks (1)",
       "So differences in species counts may be partly due to timing rather than habitat (1)"], "D", "Sampling at different times affects comparison."),
])

# P19 Natural hazards - Merapi (HARD)
plan("Natural hazards", "HARD",
"Mount Merapi in Central Java, Indonesia, is one of the country's most active volcanoes, and farming villages lie on its slopes. A consultancy is assessing risk management for the national disaster agency. "
"Research question: How effective is the current management of volcanic risk around Mount Merapi?\n"
"Sub-questions: (1) Do residents in each hazard zone understand the alert levels? (2) How long would it take each village to evacuate by road? (3) How accurately have monitoring data predicted past eruptions? (4) Is Merapi the most dangerous volcano in the world?\n"
"Data to collect: a survey of 200 residents in 3 hazard zones, arranged through village heads; a GIS model of evacuation times based on road maps; seismic and ground-deformation records.\n"
"Stages: Weeks 1-3 records; Weeks 4-6 survey; Weeks 7-8 GIS modelling; Week 9 report.",
[
 part("Identify", "Identify the weakest sub-question and explain why.", 3,
      ["Identifies sub-question 4 (1)", "It is a global comparison and its answer is subjective, with no agreed measure of 'most dangerous' (1)", "It does not help judge how effective management around Merapi is (1)"], "B",
      "Sub-question 4: global, subjective, not about management."),
 part("Evaluate", "Evaluate the GIS model of evacuation times.", 4,
      ["Strength: models many villages quickly and compares times with the capacity of shelters (1)",
       "Based on road maps, so assumes roads are open and people travel at normal speeds (1)",
       "Ash, lahars and traffic during a real eruption could block routes (1)",
       "Judgement: useful for relative risk but should be validated with real drill times (1)"], "D", "Useful but assumes ideal conditions."),
 part("Suggest", "Suggest one improvement to the plan and justify it.", 3,
      ["Observe or time a real evacuation drill, or compare with the 2010 eruption evacuation records (1)",
       "Justification: gives real data on delays and behaviour (1)",
       "Allows the model to be checked and improved (1)"], "D", "Use drill or past evacuation data to validate model."),
 part("Explain", "Explain one limitation of arranging the survey through village heads.", 3,
      ["Village heads may select residents who support official plans or are easiest to find (1)",
       "Residents may not feel free to give critical answers in front of officials (1)",
       "So the survey may overestimate understanding of alert levels (1)"], "D", "Selection and response bias."),
 part("Justify", "Justify one other stakeholder to consult.", 3,
      ["Valid stakeholder, e.g. farmers with livestock, the volcanology monitoring agency or local volunteers (1)",
       "Farmers may refuse to evacuate because of their livestock and livelihoods (1)",
       "Their views show barriers to effective evacuation not captured by alert-level questions (1)"], "B", "Farmers: livelihoods block evacuation."),
])

# P20 Water and resources - Ogallala aquifer (HARD)
plan("Water and resources", "HARD",
"Farmers in south-west Kansas, USA, pump groundwater from the Ogallala Aquifer to irrigate crops, but the aquifer is refilled only very slowly by rain. The state water office has commissioned a study. "
"Research question: How sustainable is irrigation from the Ogallala Aquifer in south-west Kansas?\n"
"Sub-questions: (1) How has the water-table depth changed since the 1960s? (2) How much water do corn, wheat and sorghum use per hectare, and what income do they earn? "
"(3) How much water do farmers actually pump? (4) Is irrigated farming bad for America?\n"
"Data to collect: records from 200 monitoring wells; a postal survey of 80 irrigators; crop-water-use figures from agricultural extension services.\n"
"Stages: Weeks 1-4 well records; Weeks 5-8 survey; Weeks 9-10 crop data; Weeks 11-12 report.",
[
 part("Identify", "Identify the weakest sub-question and explain why.", 3,
      ["Identifies sub-question 4 (1)", "It is vague and value-laden ('bad') and at national scale (1)", "It cannot be answered with local well and farm data and does not address sustainability in south-west Kansas (1)"], "B",
      "Sub-question 4: vague, value-laden, national scale."),
 part("Evaluate", "Evaluate the use of monitoring well records and a postal survey of irrigators.", 4,
      ["Well records are objective, long-term and cover many locations, showing decline in the water table (1)",
       "Wells may be sited where irrigation is heaviest, so may overstate average decline (1)",
       "Postal survey gives farmers' pumping and crop choices (1)",
       "Self-reported figures may be inaccurate or understated, and postal surveys often have low response rates (1)"], "D", "Wells objective but possibly unrepresentative; survey self-reported with low response."),
 part("Suggest", "Suggest one improvement to the plan and justify it.", 3,
      ["Add recharge-rate data or scenario modelling of how long the water would last at current pumping rates (1)",
       "Justification: sustainability depends on comparing use with recharge (1)",
       "Allows a clear judgement on how long irrigation can continue (1)"], "D", "Add recharge data and scenario modelling."),
 part("Explain", "Explain one limitation of using crop-water-use figures from extension services.", 3,
      ["Figures are averages and differ between farms because of soil, weather and irrigation method (1)",
       "Figures may be based on experiments not real farm conditions (1)",
       "So estimates of total water use per crop could be inaccurate (1)"], "D", "Averages hide farm-level variation."),
 part("Justify", "Justify one other stakeholder to consult.", 3,
      ["Valid stakeholder, e.g. local groundwater management districts, towns that rely on the aquifer, or crop-insurance firms (1)",
       "Groundwater districts regulate pumping and hold local data (1)",
       "Their views show what management options are realistic for sustainability (1)"], "B", "Groundwater districts regulate pumping."),
])

# ----------------------------------------------------------------------------------------------
# H-EXTENDED
# ----------------------------------------------------------------------------------------------

def ext(topic, diff, ctx, a_parts, b_text, b_pts, b_src, c_text, c_judge, c_terms, c_place, b_ans, c_ans):
    b = longpart(["Evaluate"] if b_text.startswith("Evaluate") else ["Discuss"], b_text, "D",
                 b_pts, [(b_src, 2), ("Balanced argument: weighs strengths against limitations/different views and reaches a supported judgement (2)".rsplit(" (2)", 1)[0], 2)], b_ans)
    c = longpart(["Justify"] if c_text.startswith("Justify") else ["Write"], c_text, "C",
                 [(c_judge, 3)],
                 [("Clear, logical structure with an introduction/conclusion and linked paragraphs", 2),
                  (f"Accurate use of geographical terminology, e.g. {c_terms}", 2),
                  (c_place, 1)], c_ans)
    PP(G, "H-EXTENDED", topic, diff, ctx, a_parts + [b, c], sub="Extended response with sources")


def pct(a, b):
    return round((b - a) / a * 100)


# E1 Globalization - Vietnam (EASY)
x10, x22 = 70, 370
ctx = ("Vietnam has become a major manufacturing centre for electronics and clothing as foreign transnational corporations (TNCs) have opened factories there. "
"Source A: Exports of goods from Vietnam (illustrative, rounded figures for classroom use).\n"
"Year | Exports (US$ billion) | Share of exports from electronics and phones (%)\n"
f"2010 | {x10} | 10\n2015 | 160 | 30\n2022 | {x22} | 35\n"
"Source B: Linh, 24, a worker in an electronics assembly plant near Hanoi (fictional): 'On my family's farm in the north I earned very little. In the factory I earn about three times as much, "
"and I send money home. But we work ten-hour shifts and my contract is renewed every year, so I could lose my job if orders fall.'\n"
"Source C: An economist (fictional): 'TNCs locate here because wages are low and the government offers tax breaks. The factories create jobs, but most of the design, branding and profit remains with the foreign company.'")
ext("Globalization", "EASY", ctx,
 [part("Calculate", "Calculate the percentage increase in Vietnam's exports between 2010 and 2022. Give your answer to the nearest whole number.", 2,
       [f"({x22} - {x10}) / {x10} × 100 (1)", f"{pct(x10, x22)}% (accept 428.6%) (1)"], "D", f"{pct(x10, x22)}%"),
  part("State", "Using Source B, state two ways in which working for a TNC has affected Linh and her family.", 2,
       ["Higher income, about three times farm income (1)", "Able to send money home, OR insecurity of one-year contracts/long hours (1)"], "D", "Higher income and remittances; insecure contracts.")],
 "Evaluate the extent to which globalisation has benefited the people of Vietnam.",
 [("Jobs and higher incomes for workers moving from farming to factories; rural-urban shift and remittances reduce rural poverty (Source B)", 2),
  ("Rapid economic growth: exports increased more than fivefold, and electronics' growing share shows industrial upgrading (Source A); government income from taxes", 2),
  ("Costs: long hours, insecure contracts, low wages by global standards; workers have little bargaining power (Source B)", 2),
  ("Profits and design remain with foreign TNCs; economy is dependent on overseas firms and tax breaks reduce government income (Source C); regional inequality", 2)],
 "Uses data and quotations accurately, e.g. exports rising from 70 to 370 billion dollars or TNC profits leaving the country",
 "Justify one policy the Vietnamese government should adopt so that more of the benefits from TNCs stay in the country.",
 "A clearly justified policy, e.g. requiring local suppliers, training and technology transfer, a minimum wage or improved worker protections, linked to evidence from Sources B and C and showing why it works",
 "TNC, foreign direct investment, multiplier effect, economic development, technology transfer, trade",
 "Specific place or company detail, e.g. Hanoi, Ho Chi Minh City or an industrial park",
 "Benefits: jobs, incomes, exports; costs: insecurity, profit leakage.", "Local sourcing and training policy justified with evidence.")

# E2 Food security - Ethiopia highland woreda (MEDIUM)
ctx = ("Gudina is a fictional highland district (woreda) in Oromia, Ethiopia, where most families grow maize on small farms. In 2018 an irrigation scheme, improved seed and terracing were introduced. "
"Source A: Rainfall, yields and food aid (fictional data).\n"
"Year | Rainfall (mm) | Maize yield (tonnes per hectare) | Households needing food aid (%)\n"
"2015 | 920 | 2.8 | 12\n2016 | 610 | 1.6 | 41\n2017 | 880 | 2.9 | 11\n2018 | 900 | 3.4 | 8\n2019 | 560 | 2.7 | 15\n"
"Source B: A district agriculture officer: 'The new small dam lets farmers irrigate a dry-season crop. Terraces hold soil and water on the slopes. However, many farmers still sell their maize straight after harvest when prices are lowest, and the road to the market is poor.'\n"
"Source C: A humanitarian agency: 'Food aid saves lives in a drought, but it does not by itself build resilience and can discourage local markets if it continues year after year.'")
ratio = round(41 / 8, 1)
ext("Food security", "MEDIUM", ctx,
 [part("Calculate", "Calculate how many times larger the percentage of households needing food aid was in 2016 than in 2018. Give your answer to 1 decimal place.", 2,
       ["41 ÷ 8 (1)", f"{ratio} times (1)"], "D", f"{ratio} times"),
  part("Describe", "Describe the evidence in Source A that the new measures made households less vulnerable to drought.", 2,
       ["2019 rainfall (560 mm) was lower than 2016 (610 mm) (1)", "but yield was higher (2.7 compared with 1.6 t/ha) and fewer households needed aid (15% compared with 41%) (1)"], "D",
       "Less rain in 2019 than 2016 but higher yield and lower aid need.")],
 "Evaluate the strategies that can be used to improve food security in highland Ethiopia.",
 [("Irrigation and improved seed raise and stabilise yields, shown by Source A where yield only fell to 2.7 t/ha in 2019 (accept other valid yield evidence)", 2),
  ("Soil and water conservation such as terraces reduces erosion and keeps moisture; long-term and low-cost, but needs labour and maintenance", 2),
  ("Food aid saves lives in emergencies but does not build resilience and can distort markets (Source C)", 2),
  ("Markets, roads and storage: improving transport and storage lets farmers sell at better prices and reduces post-harvest losses (Source B); credit and education also help", 2)],
 "Uses data such as 41% to 15% needing aid, or the sources' comments on market and aid, accurately",
 "Justify which one strategy the district government should prioritise over the next five years.",
 "A clearly justified choice of one strategy with reasons and a reasoned rejection or lower priority for at least one other, using evidence",
 "food security, resilience, yield, irrigation, food aid, smallholder, drought",
 "Specific reference to Ethiopia, Oromia or Gudina rather than generic Africa",
 "Combined measures improve resilience; aid is only short-term.", "One prioritised strategy justified, with others compared.")

# E3 Rivers and coasts - fictional Marram Bay (EASY)
cost_wall, homes, yrs_wall = 24_000_000, 320, 50
per_home_yr = cost_wall / (homes * yrs_wall)
ctx = ("Marram Bay is a fictional coastal town in eastern England, where soft clay cliffs are eroding by about 1.5 metres a year. The council is choosing between three options. "
"Source A: Options for Marram Bay (fictional costs).\n"
"Option | Cost (£ million) | Years of protection | Homes protected\n"
"1 Sea wall and rock armour | 24 | 50 | 320\n2 Beach nourishment and groynes | 9 | 15 | 320\n3 Managed retreat (no new defences; compensation and moving 85 homes) | 6 | not applicable | 0\n"
"Source B: A resident: 'I have lived in this house for forty years. The sea is now 20 metres from the back garden. We need a wall, not a lecture about nature.'\n"
"Source C: An Environment Agency note: 'Hard defences protect the land behind them but can increase erosion further along the coast, and they stop cliffs supplying sand to the beach. Managed retreat allows saltmarsh and wildlife habitats to develop.'")
ext("Rivers and coasts", "EASY", ctx,
 [part("Calculate", "Calculate the cost per home protected per year for Option 1 (sea wall and rock armour).", 2,
       [f"£24 000 000 ÷ (320 × 50) (1)", f"£{per_home_yr:,.0f} per home per year (1)"], "D", f"£{per_home_yr:,.0f}"),
  part("State", "Using Source C, state two disadvantages of hard engineering such as a sea wall.", 2,
       ["Can increase erosion further along the coast (1)", "Stops cliffs supplying sand/sediment to the beach (1)"], "D", "Erosion elsewhere; reduces sediment supply.")],
 "Evaluate the three options for managing the coast at Marram Bay.",
 [("Sea wall: long protection (50 years) for 320 homes at a lower yearly cost per home than nourishment, but high capital cost and visually intrusive", 2),
  ("Beach nourishment and groynes: cheaper to build but protection lasts only 15 years, needs repeated costs, and groynes may starve the coast beyond", 2),
  ("Managed retreat: lowest cost, creates habitats (Source C), but homes are lost and residents are upset (Source B); compensation may not be fair", 2),
  ("Impact beyond the town: down-drift erosion, sustainability and long-term sea level rise; judgement based on cost-benefit and social impacts", 2)],
 "Uses figures from Source A, e.g. 24 million for 50 years against 9 million for 15 years, in the argument",
 "Justify which option the council should choose.",
 "A clearly justified choice of one option, with explanation of why the other options were rejected, using evidence from Sources A to C",
 "hard engineering, soft engineering, managed retreat, longshore drift, sediment, cost-benefit",
 "Specific reference to Marram Bay or a real example such as Holderness or Happisburgh",
 "Cost, protection, erosion and residents' views are weighed.", "One option justified against the others.")

# E4 Climate change - Kiribati (MEDIUM)
ctx = ("Kiribati is a country of low coral atolls in the Pacific Ocean; most land on the main atoll, Tarawa, is less than 3 metres above sea level. "
"Source A: Projected rise in global average sea level compared with 2000 (illustrative values for three emissions scenarios).\n"
"Scenario | By 2050 (metres) | By 2100 (metres)\nLow emissions | 0.2 | 0.4\nMedium emissions | 0.3 | 0.7\nHigh emissions | 0.4 | 1.1\n"
"Source B: A government statement: 'We will build sea walls and raise key roads, but we must also plan for migration with dignity. Kiribati has bought land on another Pacific island that could be used for farming or, if necessary, settlement.'\n"
"Source C: A villager on Tarawa (fictional): 'High tides now flood the road to the school. The well water has become salty, so we depend on rainwater tanks, and our breadfruit trees are dying.'")
ext("Climate change", "MEDIUM", ctx,
 [part("Calculate", "Calculate the difference between the projected sea level rise in 2100 under the high and the low emissions scenarios.", 1,
       ["1.1 - 0.4 = 0.7 metres (1)"], "D", "0.7 m"),
  part("Explain", "Using Source C, explain how sea level rise is already affecting people in Kiribati other than by flooding the land permanently.", 3,
       ["Higher tides flood roads and disrupt services such as travel to school (1)", "Saltwater enters the freshwater lens/wells, making water salty (1)", "Salty soil/water kills crops and trees, harming food supply (1)"], "D",
       "Tidal flooding, salty wells, dying crops.")],
 "Evaluate whether adaptation or migration is the better long-term response to sea level rise for the people of Kiribati.",
 [("Adaptation: sea walls, raised roads, rainwater tanks and mangrove planting protect homes and culture, are used now, but are costly and have limits at high-end scenarios (up to 1.1 m by 2100)", 2),
  ("Migration: moving people offers security if atolls become uninhabitable (Source B) but causes loss of culture, community and identity, and needs host-country agreement", 2),
  ("Uncertainty: projections range from 0.4 to 1.1 m by 2100 (Source A), so a flexible response is needed; the low scenario favours adaptation, the high scenario favours migration", 2),
  ("Other factors: cost to a poor country, reliance on foreign aid, freshwater loss and storm surges that make atolls uninhabitable before they are submerged", 2)],
 "Uses Source A scenario values and Source C evidence accurately",
 "Write a recommendation to the government of Kiribati on how it should respond, justifying your choice.",
 "A clear recommendation (adaptation, migration or a combined phased approach) with reasons that refer to evidence and consider the likely objections",
 "sea level rise, adaptation, mitigation, saltwater intrusion, atoll, climate refugee",
 "Specific reference to Tarawa, Kiribati or the Pacific",
 "Adaptation limited at high scenarios; migration costly socially.", "Phased approach with justification.")

# E5 Urbanisation - Dharavi (MEDIUM)
area, pop, mumbai = 2.4, 700_000, 20_000
dens = pop / area
ctx = ("Dharavi, in the centre of Mumbai, India, is one of the world's largest informal settlements. Source A: Dharavi and Mumbai (approximate figures for classroom use).\n"
"Dharavi: area about 2.4 km²; estimated population 700 000. Mumbai city average population density: about 20 000 people per km².\n"
"Source B: Summary of a redevelopment plan: 'A private developer will rebuild Dharavi as high-rise blocks. Eligible families receive a free flat of about 30 m². The developer is allowed to build and sell additional apartments on part of the land to pay for the project.'\n"
"Source C: A resident who runs a small pottery workshop (fictional): 'My house is also my workshop. If we move into a flat on the fifth floor, where do I put the kiln and the pots? Thousands of us make our living here.'")
d2 = float(f"{dens:.2g}")
ext("Urbanisation", "MEDIUM", ctx,
 [part("Calculate", "Calculate the population density of Dharavi. Give your answer to 2 significant figures.", 2,
       ["700 000 ÷ 2.4 (1)", f"{d2:,.0f} people per km² (1)"], "D", f"{d2:,.0f} per km²"),
  part("Calculate", "Calculate how many times greater the density of Dharavi is than the Mumbai average. Give your answer to the nearest whole number.", 2,
       [f"{d2:,.0f} ÷ 20 000 (1)", "14.5, so about 15 times (accept 14.6 or 15 if unrounded 291 667 is used) (1)"], "D", "About 15 times")],
 "Evaluate the redevelopment plan for Dharavi compared with improving the existing settlement in place (in-situ upgrading).",
 [("Redevelopment gives formal flats with water and sanitation, reduces health risk, and releases land value for the city", 2),
  ("But it ends work-home premises and informal businesses (Source C), and only 'eligible' families may qualify, so many tenants may be excluded", 2),
  ("In-situ upgrading (piped water, toilets, paved lanes, secure tenure) keeps communities and livelihoods and costs less, but may not tackle very high density or fire risk", 2),
  ("Role of developers' profit motives (Source B), social cohesion, and whether the plan is sustainable for the city's economy", 2)],
 "Uses density data from Source A and quotations from Sources B and C",
 "Justify which approach you would recommend to the Mumbai city authority and describe what safeguards are needed.",
 "A clearly justified recommendation with safeguards, e.g. rights to work space, relocation close by, consultation with residents; uses evidence from the sources",
 "informal settlement, squatter, in-situ upgrading, redevelopment, density, informal economy, tenure",
 "Specific reference to Dharavi or Mumbai",
 "Redevelopment versus upgrading weighed up.", "Upgrading with safeguards recommended (or equivalent).")

# E6 Population and migration - Philippines (HARD)
r05, r22 = 10.7, 38.0
chg = round((r22 - r05) / r05 * 100)
ctx = ("About one in ten Filipinos works abroad, as nurses, seafarers, domestic workers and engineers, and money sent home is a large source of income for the Philippines. "
"Source A: Remittances to the Philippines (approximate values).\n"
"Year | Remittances (US$ billion) | Remittances as a share of GDP (%)\n"
f"2005 | {r05} | 10\n2015 | 25 | 9\n2022 | {r22:.0f} | 9\n"
"Source B: A rural hospital administrator in the Philippines (fictional): 'We train many nurses, but half the posts in my district hospital are vacant because they leave for the Gulf, the UK and the USA once they are qualified. Experienced staff are hardest to replace.'\n"
"Source C: Maria, aged 9 (fictional): 'My parents work in Dubai. I live with my grandmother. The money pays for my school, but I see my parents only once a year.'")
ext("Population and migration", "HARD", ctx,
 [part("Calculate", "Calculate the percentage increase in remittances between 2005 and 2022. Give your answer to the nearest whole number.", 2,
       [f"({r22:.0f} - {r05}) ÷ {r05} × 100 (1)", f"{chg}% (1)"], "D", f"{chg}%"),
  part("Explain", "Explain why the share of GDP from remittances in Source A changed little between 2005 and 2022 even though the value rose so much.", 2,
       ["GDP (the total size of the economy) also grew strongly over the period (1)", "so remittances grew at about the same rate as the economy, keeping the share roughly constant (1)"], "D", "GDP grew at a similar rate to remittances.")],
 "Evaluate the extent to which international migration benefits the Philippines as a source country.",
 [("Economic benefits: remittances fund consumption, education and housing, reduce poverty and provide foreign exchange; reduces unemployment at home", 2),
  ("Skills gained abroad and savings, with returning migrants bringing capital and skills (return flows) — links to Source A's scale", 2),
  ("Brain drain: loss of trained nurses and doctors reduces services in rural areas (Source B), and the country pays for the training of workers who leave", 2),
  ("Social costs: family separation and children raised by relatives (Source C); migrants' vulnerability to exploitation; dependence on remittances", 2)],
 "Uses data from Source A and the evidence of Sources B and C accurately",
 "Justify one policy that the Philippine government could adopt to increase the benefits and reduce the costs of migration.",
 "A clearly justified policy, e.g. rural service bonds or bonding of nurses, protecting migrant workers, incentives for returning workers or investment of remittances, with reasoning linked to the costs and benefits",
 "remittances, brain drain, push and pull factors, source country, dependency, return migration",
 "Specific reference to the Philippines or a destination such as the Gulf states",
 "Remittance gains weighed against brain drain and family costs.", "Policy such as bonding and migrant protection.")

# E7 Biodiversity - gorilla conservation (EASY)
g05, g23 = 400, 600
ctx = ("Mountain gorillas live only in national parks in the volcanic mountains of Rwanda, Uganda and the Democratic Republic of the Congo and are endangered. "
"Source A: A conservation programme in a fictional park (illustrative figures).\n"
"Year | Gorillas counted | Visitor permits sold per year | Income from permits (US$ million)\n"
f"2005 | {g05} | 4 000 | 1.6\n2015 | 480 | 9 000 | 5.4\n2023 | {g23} | 14 000 | 14.0\n"
"Source B: A park manager: 'Ten percent of permit income goes to nearby communities to build schools and clinics. Rangers patrol daily to remove snares and protect the groups.'\n"
"Source C: A conservation scientist: 'Gorillas can catch human diseases such as colds. Visitors must stay seven metres away and wear masks, but visits still carry some risk. Farmland keeps expanding up to the park boundary.'")
ext("Biodiversity and ecosystems", "EASY", ctx,
 [part("Calculate", "Calculate the percentage increase in the number of gorillas counted between 2005 and 2023.", 2,
       [f"({g23} - {g05}) ÷ {g05} × 100 (1)", f"{pct(g05, g23)}% (1)"], "D", f"{pct(g05, g23)}%"),
  part("Explain", "Using Source B, explain how income from tourism can help to conserve gorillas.", 2,
       ["Income pays for rangers/patrols that remove snares and prevent poaching (1)", "Sharing income with communities gives them a reason to protect the park rather than clear or hunt in it (1)"], "D", "Funds patrols; gives communities benefits.")],
 "Evaluate how successful conservation based on tourism is in protecting the mountain gorillas.",
 [("Gorilla numbers have risen by 50% (Source A) alongside rising permit income, suggesting a successful link between tourism income and protection", 2),
  ("Community benefits (schools, clinics) build local support and reduce illegal activity (Source B)", 2),
  ("Risks: disease transmission from visitors and increased disturbance (Source C); dependence on tourism income that could fall during crises", 2),
  ("Long-term threats remain: expanding farmland and small population, plus the need for cooperation between countries; success depends on enforcement", 2)],
 "Uses figures from Source A such as 400 to 600 gorillas or 1.6 to 14.0 million dollars income",
 "Justify one further action that managers should take to protect the gorillas in the long term.",
 "A justified action such as buffer zones with agroforestry, health checks for visitors or increased community benefit sharing, with reasons linked to the threats in Source C",
 "biodiversity, endangered species, habitat, conservation, ecotourism, poaching, national park",
 "Specific place reference such as the Virunga Mountains or Rwanda",
 "Tourism funding is linked to rising numbers; threats remain.", "Buffer zones and health controls justified.")

# E8 Natural hazards - Haiti and Chile 2010 (MEDIUM)
d_h, d_c = 100_000, 525
ratio_d = d_h / d_c
ctx = ("Two major earthquakes struck in early 2010. Source A: The Haiti and Chile earthquakes (approximate figures).\n"
"Feature | Haiti, 12 January | Chile, 27 February\n"
"Moment magnitude | 7.0 | 8.8\nFocus depth | about 13 km (shallow) | about 35 km\n"
"Distance of epicentre from a large city | about 25 km from Port-au-Prince | offshore, more than 100 km from Concepción\n"
"Deaths | over 100 000 | about 525\nGDP per person (US$) | under 1 000 | over 12 000\n"
"Source B: An engineer: 'Chile's building regulations, tightened after earlier earthquakes, require reinforced structures and are enforced. In Port-au-Prince many homes and public buildings were built from unreinforced concrete block with no inspection.'\n"
"Source C: A Haitian survivor: 'The government buildings fell and the hospitals were damaged. For days we had no doctors, no water and no way to reach the injured.'")
ext("Natural hazards", "MEDIUM", ctx,
 [part("Calculate", "Calculate approximately how many times more deaths there were in Haiti than in Chile. Give your answer to the nearest 10.", 2,
       [f"100 000 ÷ 525 (1)", f"About {round(ratio_d, -1):.0f} times (accept 190) (1)"], "D", f"About {round(ratio_d,-1):.0f} times"),
  part("Identify", "Using Source A, identify two physical factors that made the Haiti earthquake more destructive for its size than might be expected.", 2,
       ["Shallow focus, about 13 km, so more intense shaking at the surface (1)", "Epicentre very close to a large city, Port-au-Prince (about 25 km) (1)"], "D", "Shallow focus; near a big city.")],
 "Evaluate the view that the impact of an earthquake depends more on human factors than on its magnitude.",
 [("Magnitude matters: Chile's earthquake released far more energy (8.8 against 7.0), and caused a destructive tsunami, but fewer deaths", 2),
  ("Poverty and development level (under 1 000 against over 12 000 dollars per person) affect building quality, emergency services and recovery", 2),
  ("Building codes and enforcement (Source B) and preparedness or education reduce deaths; weak governance and unplanned housing raise them; services damaged (Source C)", 2),
  ("Physical factors also matter: shallow focus and proximity to a large dense city in Haiti, population density and ground conditions; both interact", 2)],
 "Uses data from Source A in comparison, e.g. magnitudes, depths and deaths",
 "Write a conclusion that judges how much human and physical factors each contributed to the difference in deaths and justify your view.",
 "A clear judgement on the relative importance of human against physical factors, with reasons and evidence",
 "magnitude, focus, epicentre, building codes, vulnerability, risk, development",
 "Specific reference to Haiti, Chile or a named city",
 "Human vulnerability outweighs magnitude, with physical factors interacting.", "Judgement on the relative importance of factors.")

# E9 Sustainable development - Bhutan (HARD)
le00, le20 = 63, 72
ctx = ("Bhutan, a small Himalayan kingdom, measures progress using Gross National Happiness (GNH), which includes sustainable development, conservation of the environment, culture and good governance. "
"Its constitution requires that at least 60% of the country stays forested. "
"Source A: Bhutan (illustrative values).\n"
"Indicator | 2000 | 2020\nForest cover (% of land) | 72 | 71\nHouseholds with electricity (%) | 60 | 100\n"
f"Life expectancy (years) | {le00} | {le20}\nPublic debt (% of GDP) | 60 | 120\n"
"Source B: Most electricity is produced by hydropower and a large share is exported to India. Dams have been built with loans from India, so debt has grown.\n"
"Source C: A newspaper report: 'Growing numbers of young, educated Bhutanese are leaving to work abroad, saying that jobs at home are scarce and wages low, even as the country is praised internationally.'")
ext("Sustainable development", "HARD", ctx,
 [part("Calculate", "Calculate the percentage increase in life expectancy between 2000 and 2020. Give your answer to 1 decimal place.", 2,
       [f"({le20} - {le00}) ÷ {le00} × 100 (1)", f"{(le20-le00)/le00*100:.1f}% (1)"], "D", f"{(le20-le00)/le00*100:.1f}%"),
  part("Describe", "Describe what Source A shows about the relationship between development and forest cover in Bhutan.", 2,
       ["Forest cover stayed almost constant (72% to 71%) (1)", "while electricity access and life expectancy rose, so development happened with very little forest loss (1)"], "D", "Forest steady while other indicators improved.")],
 "To what extent is Bhutan's approach to development a model of sustainable development for other countries?",
 [("Environmental sustainability: forest protected by law, hydropower is a renewable energy, very low carbon emissions; evidence from Source A", 2),
  ("Social progress: electricity for all households and a 9-year rise in life expectancy; GNH includes culture and wellbeing, not just GDP", 2),
  ("Economic sustainability concerns: public debt doubled to 120% of GDP; reliance on exports of electricity to one country (Source B); drought and monsoon risks to hydropower", 2),
  ("Limits as a model: Bhutan is small, with low population and mountain forests; youth emigration and unemployment (Source C) suggest social sustainability issues; may not transfer to larger, more densely populated countries", 2)],
 "Uses data from Source A and evidence from Sources B and C to support points",
 "Write a conclusion that judges whether Bhutan is more sustainable environmentally, economically or socially, and justify your view.",
 "A clear judgement ranking the three dimensions with reasoning and evidence, recognising that they interact",
 "sustainable development, GNH, renewable energy, debt, conservation, quality of life, interdependence",
 "Specific reference to Bhutan or India",
 "Environmental sustainability strongest; economic and social weaker.", "Ranking of three dimensions with justification.")

# E10 Water - Aral Sea (EASY)
a60, a07 = 68_000, 6_800
ctx = ("The Aral Sea in Central Asia was once the fourth-largest lake in the world. Its two feeder rivers, the Amu Darya and Syr Darya, were diverted from the 1960s to irrigate cotton and other crops. "
"Source A: The Aral Sea (approximate values).\n"
"Year | Area (km²) | Salinity (grams per litre)\n"
f"1960 | {a60:,} | 10\n1990 | 37 000 | 30\n2007 | {a07:,} | over 100 in the southern part\n"
"Source B: A fisher from the former port of Moynaq (fictional): 'When I was a boy the harbour was full of boats and the factory canned fish. Now the water is 100 kilometres away and rusting ships stand in sand. Dust storms carry salt and farm chemicals and many people fall ill.'\n"
"Source C: A Kazakh engineer: 'In 2005 a dam was completed to keep water in the northern part of the sea. The water level rose and fish catches have returned in the north, but the southern sea continues to shrink.'")
loss = round((a60 - a07) / a60 * 100)
ext("Water and resources", "EASY", ctx,
 [part("Calculate", "Calculate the percentage decrease in the area of the Aral Sea between 1960 and 2007.", 2,
       [f"({a60:,} - {a07:,}) ÷ {a60:,} × 100 (1)", f"{loss}% (1)"], "D", f"{loss}%"),
  part("Explain", "Explain why the salinity of the Aral Sea increased as its area decreased.", 2,
       ["Less water remained in the lake as inflow was diverted and evaporation continued (1)", "Salts stayed behind and became more concentrated in the smaller volume of water (1)"], "D", "Salts concentrated in less water.")],
 "Discuss the causes and consequences of the shrinking of the Aral Sea and the extent to which the damage can be reversed.",
 [("Cause: large-scale diversion of rivers for irrigating cotton; leaky unlined canals and wasteful flood irrigation; evaporation in a dry climate", 2),
  ("Economic consequences: collapse of the fishing industry and port towns such as Moynaq, unemployment and migration (Source B)", 2),
  ("Environmental and health consequences: salt and chemical dust storms, salinisation of farmland, loss of biodiversity, local climate change (Source B)", 2),
  ("Reversal: the northern dam shows partial recovery (Source C), but the southern sea is too large and too dependent on upstream irrigation; international cooperation among several countries is difficult", 2)],
 "Uses data from Source A such as the 68 000 to 6 800 km² fall and the salinity rise",
 "Justify one management strategy that countries sharing the Amu Darya and Syr Darya should adopt to prevent a similar disaster elsewhere.",
 "A justified strategy such as efficient irrigation (drip), international water-sharing agreements or crop changes, with reasons and evidence",
 "irrigation, evaporation, salinisation, water scarcity, desertification, sustainable management, transboundary",
 "Specific reference to the Aral Sea, Central Asia or Moynaq",
 "Drip irrigation and treaties justified.", "Strategy justified with evidence.")

# E11 Energy and development - Morocco (HARD)
r10, r22, t30 = 30, 38, 52
need = (t30 - r22) / 8
done = (r22 - r10) / 12
ctx = ("Morocco imports about 90% of its energy but has strong sun and wind. It built the Noor Ouarzazate solar complex, with a capacity of about 580 megawatts, and aims for 52% of its electricity capacity to come from renewables by 2030. "
"Source A: Renewable energy in Morocco (approximate, rounded values).\n"
"Year | Renewables' share of electricity capacity (%) | Energy needs met by imports (%)\n"
f"2010 | {r10} | 96\n2022 | {r22} | 90\n2030 target | {t30} | not set\n"
"Source B: Noor III stores heat in molten salt so that it can generate electricity after sunset. Concentrated solar plants in dry regions use large amounts of water for cooling and cleaning mirrors, and the first Noor plants were built with loans from international banks.\n"
"Source C: A policy analyst: 'Morocco could become an exporter of green electricity to Europe by cable, creating jobs and income, but only if grid connections, investment and local skills are developed.'")
ext("Energy and development", "HARD", ctx,
 [part("Calculate", f"Calculate how many times faster the share of renewables must rise each year between 2022 and 2030 than it did between 2010 and 2022. Give your answer to 1 decimal place.", 4,
       [f"2010 to 2022: ({r22} - {r10}) ÷ 12 = {done:.2f} percentage points per year (1)", f"2022 to 2030: ({t30} - {r22}) ÷ 8 = {need:.2f} percentage points per year (1)",
        f"{need:.2f} ÷ {done:.2f} (1)", f"{need/done:.1f} times (1)"], "D", f"{need/done:.1f} times faster")],
 "Evaluate the extent to which solar power can improve energy security and support development in Morocco.",
 [("Energy security: replacing imports (90% of needs) with local sun and wind reduces exposure to fuel prices and improves the balance of payments", 2),
  ("Storage with molten salt (Source B) allows evening supply, solving the daily problem of solar power; skills and jobs created in construction and maintenance", 2),
  ("Costs and risks: very high capital cost, foreign loans, water use in a dry country (Source B); the target needs faster growth than before (part a)", 2),
  ("Development opportunities and limits: potential exports to Europe (Source C) depend on grid links and investment; benefits may not reach poorer rural areas", 2)],
 "Uses data on renewable shares or the sources' details accurately",
 "Justify the single most important action Morocco should take to meet its 2030 renewable energy target.",
 "A reasoned choice such as expanding wind and solar quickly, grid and storage investment or skills training; considers feasibility and why it is more important than alternatives",
 "renewable energy, energy security, concentrated solar power, grid, intermittent, economic development, imports",
 "Specific reference to Morocco, Ouarzazate or the Sahara",
 "Solar can improve security but must be funded, stored and distributed.", "Most important action chosen with comparisons.")

# E12 Globalization - Kenyan cut flowers (HARD)
k, nl = 6_000, 35_000
ctx = ("Kenya grows roses and other cut flowers around Lake Naivasha and flies them to Europe. Some people argue that buying flowers from Kenya is more sustainable than buying Dutch flowers. "
"Source A: Carbon emissions for 12 000 roses delivered to the UK (adapted from a published study; rounded values).\n"
f"Origin | Production | Transport | Total emissions (kg CO₂ equivalent)\nKenya | mainly natural sunlight | air freight | {k:,}\nNetherlands | heated greenhouses | road and ferry | {nl:,}\n"
"Source B: The Kenyan flower industry employs tens of thousands of workers directly, many of them women, and many more indirectly. Pay is low and some farms provide housing and health care. Fairtrade certification helps raise wages on some farms.\n"
"Source C: A report on Lake Naivasha: 'Water is drawn from the lake and its aquifers for irrigation, and fertiliser and pesticide runoff pollute the lake. Rapid population growth around the lake has increased pressure on water, land and sanitation.'")
ratio_k = nl / k
ext("Globalization", "HARD", ctx,
 [part("Calculate", "Calculate how many times greater the emissions of Dutch roses are than Kenyan roses. Give your answer to 1 decimal place.", 2,
       [f"{nl:,} ÷ {k:,} (1)", f"{ratio_k:.1f} times (1)"], "D", f"{ratio_k:.1f} times"),
  part("Explain", "Explain why the Kenyan flowers have lower total emissions even though they are transported by air.", 2,
       ["Kenyan production uses natural sunlight and warmth, so no fossil fuel is needed for heating (1)", "Dutch greenhouses burn fossil fuels for heating and lighting, which outweighs the transport emissions saved (1)"], "D", "No greenhouse heating in Kenya.")],
 "Evaluate whether buying cut flowers from Kenya is a sustainable choice for consumers in Europe.",
 [("Environmental advantage: lower carbon emissions in production than heated Dutch greenhouses (Source A), supported by sun-based growing", 2),
  ("Social benefits: jobs for tens of thousands, especially women; services provided; Fairtrade improves pay (Source B); links to development and trade", 2),
  ("Environmental costs locally: water use, pollution of Lake Naivasha (Source C) and air freight emissions; carbon is not the only measure of sustainability", 2),
  ("Social and economic costs: low wages, dependence on foreign markets and supermarkets, vulnerability to shocks such as the 2020 transport disruption; weak unions", 2)],
 "Uses data from Source A and evidence from Sources B and C",
 "Justify what a supermarket buyer in the UK should decide about sourcing roses, using your evaluation.",
 "A justified decision (e.g. source certified Kenyan flowers and require water/pollution standards, or a mixed sourcing policy) with reasoning about carbon, social and local environmental impacts",
 "globalisation, transnational corporation, carbon footprint, air freight, Fairtrade, sustainability, trade",
 "Specific reference to Kenya, Lake Naivasha or the Netherlands",
 "Carbon favours Kenya; local water and pay issues complicate it.", "Certified sourcing with conditions.")

# E13 Urbanisation - Jakarta (HARD)
rate, yrs = 7, 20
ctx = ("Jakarta, Indonesia, has a population of about 10 million, and about 30 million live in its wider urban area. Large parts of North Jakarta are sinking because groundwater is pumped from beneath the city; about 40% of the city lies below sea level. "
"In 2022 Indonesia passed a law to move its capital to a new city, Nusantara, in East Kalimantan, with an estimated cost of about US$32 billion. "
f"Source A: Subsidence in North Jakarta (approximate): the land is sinking by an average of {rate} cm per year in some districts, while global sea level is rising by about 0.4 cm per year.\n"
"Source B: A government official: 'The capital's move will reduce pressure on Jakarta, spread development to other islands, and create a smart, green city for about 1.9 million people by 2045.'\n"
"Source C: A critic: 'Moving government offices will not stop Jakarta sinking. Millions of people still live there and many are not connected to piped water, so they dig wells. Building a sea wall without ending groundwater pumping will only slow the problem.'")
sub20 = rate * yrs / 100
ext("Urbanisation", "HARD", ctx,
 [part("Calculate", f"Calculate how far the land would sink in North Jakarta over {yrs} years at the rate in Source A. Give your answer in metres.", 2,
       [f"{rate} × {yrs} = {rate*yrs} cm (1)", f"{sub20:.1f} m (1)"], "D", f"{sub20:.1f} m"),
  part("Explain", "Explain why pumping groundwater makes the land sink.", 2,
       ["Removing water from the aquifer lowers pressure in the pore spaces of the sediments (1)", "The soft sediments compact and the ground surface sinks (subsidence) (1)"], "D", "Compaction of aquifer sediments.")],
 "Evaluate whether moving the capital to Nusantara is the best response to the problems of Jakarta.",
 [("Potential benefits: reduces congestion and pressure on housing and services; spreads development beyond Java; new city planned as green and compact (Source B)", 2),
  ("Does not solve the main hazard: about 30 million people remain in the wider urban area, and subsidence continues if groundwater pumping continues (Source C)", 2),
  ("Alternatives: piped water supply to stop groundwater pumping, a coastal sea wall, flood management and public transport; cheaper per resident but long-term and politically difficult", 2),
  ("Costs and risks of Nusantara: about 32 billion dollars, environmental impact on East Kalimantan forests and indigenous people, uncertain private investment and slow job creation", 2)],
 "Uses figures such as 7 cm per year, 40% below sea level or 32 billion dollars",
 "Write a recommendation to the Indonesian government that combines actions in both Jakarta and Nusantara and justify the priorities.",
 "A clear, prioritised recommendation, e.g. first stop groundwater extraction with piped water, then flood defences, with Nusantara as a longer-term option, justified by evidence",
 "urbanisation, megacity, subsidence, aquifer, sustainable urban management, relocation, infrastructure",
 "Specific reference to Jakarta, Java or East Kalimantan",
 "Fix the cause (groundwater) first; capital move is a partial response.", "Prioritised plan.")

# E14 Climate change - Arctic (MEDIUM)
s80, s23 = 7.7, 4.2
dec = round((s80 - s23) / s80 * 100)
ctx = ("The Arctic is warming about three to four times faster than the global average. Source A: Arctic sea ice extent at its yearly minimum in September (approximate, rounded).\n"
f"Year | Extent (million km²)\n1980 | {s80}\n2000 | 6.3\n2012 | 3.4\n2023 | {s23}\n"
"Source B: An Inuit hunter in northern Canada (fictional): 'The ice forms later and breaks up earlier. It is thinner, so it is dangerous to travel by snowmobile to the seal hunting grounds. Our elders' knowledge of safe routes is no longer reliable.'\n"
"Source C: A shipping company representative: 'Less summer ice opens the Northwest Passage and the Northern Sea Route, saving days between Europe and Asia. Mining and oil companies are also looking at Arctic resources, including minerals in Greenland.'")
ext("Climate change", "MEDIUM", ctx,
 [part("Calculate", "Calculate the percentage decrease in the sea ice extent between 1980 and 2023. Give your answer to the nearest whole number.", 2,
       [f"({s80} - {s23}) ÷ {s80} × 100 (1)", f"{dec}% (1)"], "D", f"{dec}%"),
  part("Explain", "Explain why the loss of sea ice causes the Arctic to warm even faster.", 2,
       ["Sea ice reflects most sunlight (high albedo), but dark open water absorbs it (1)", "so more heat is absorbed, melting more ice in a positive feedback loop (1)"], "D", "Albedo feedback.")],
 "Discuss the view that Arctic warming brings more problems than opportunities for people in the Arctic.",
 [("Problems for indigenous communities: thinner, shorter-lasting ice makes hunting and travel more dangerous and threatens food, traditions and culture (Source B)", 2),
  ("Physical impacts: coastal erosion as permafrost thaws, damage to infrastructure and homes, and risk to polar bears and marine ecosystems; feedback loops accelerate change", 2),
  ("Opportunities: shorter shipping routes (Source C), access to oil, gas and minerals, new fishing areas and tourism; jobs and income for some", 2),
  ("Who benefits: much of the opportunity goes to outside companies and governments, while local communities carry the costs; environmental risks of spills in remote waters", 2)],
 "Uses data from Source A and views from Sources B and C",
 "Justify one international action that should be taken to protect Arctic communities and ecosystems.",
 "A justified action such as stronger emissions cuts, shipping regulations or inclusion of indigenous peoples in decision-making, with reasons and consideration of obstacles",
 "positive feedback, albedo, permafrost, adaptation, mitigation, indigenous, sea ice",
 "Specific reference to the Arctic, Canada or Greenland",
 "Cutting emissions or regulating shipping justified.", "International action justified.")

# E15 Population and migration - China (MEDIUM)
f70, f22 = 5.8, 1.1
ctx = ("China introduced a one-child policy in 1980, replaced it with a two-child policy in 2016 and allowed three children from 2021. "
"Source A: Population data for China (approximate).\n"
f"Year | Total fertility rate (children per woman) | Population aged 65 and over (%)\n1970 | {f70} | 4\n2000 | 1.6 | 7\n2022 | {f22} | 14\n"
"Source B: In 2022 China's total population (about 1.41 billion) began to fall for the first time in about 60 years, and the working-age population has been falling since the mid-2010s.\n"
"Source C: A young couple in Shanghai (fictional): 'Even with the new rules we will probably have only one child, because housing, education and childcare are so expensive. We also have four grandparents to look after.'")
drop = round((f70 - f22) / f70 * 100)
ext("Population and migration", "MEDIUM", ctx,
 [part("Calculate", "Calculate the percentage fall in the total fertility rate between 1970 and 2022. Give your answer to the nearest whole number.", 2,
       [f"({f70} - {f22}) ÷ {f70} × 100 (1)", f"{drop}% (1)"], "D", f"{drop}%"),
  part("State", "The replacement fertility rate is about 2.1 children per woman. State what Source A shows about fertility in 2022 compared with this level and what it means for future population size.", 2,
       ["Fertility (1.1) is far below replacement level (1)", "so, without migration, the population will shrink in the future (1)"], "D", "Below replacement: population decline.")],
 "Evaluate the success and consequences of China's population policies.",
 [("Success in reducing fertility and population growth: the rate fell by more than 80% (Source A), easing pressure on resources, and contributed to rising living standards (but other factors such as urbanisation and education also mattered)", 2),
  ("Ageing population: the share aged 65 and over has risen to 14%, increasing pension and health costs and creating the pressure of a 4-2-1 family structure (Source C)", 2),
  ("Shrinking workforce and total population (Source B) reduce labour supply and could slow economic growth; gender imbalance linked to the policy", 2),
  ("Policy change to two and then three children has had little effect because of cost of living (Source C); other responses include raising the retirement age, automation and immigration", 2)],
 "Uses data from Source A and the evidence of Sources B and C",
 "Write advice to the Chinese government on the most effective policy to manage its ageing population and justify your choice.",
 "A reasoned choice of policy, e.g. childcare support and cheaper housing, later retirement or pension reform, with reasons and likely limits",
 "total fertility rate, ageing population, dependency ratio, pro-natalist, replacement level, workforce, one-child policy",
 "Specific reference to China or a city such as Shanghai",
 "Support for families and pension reform argued.", "Policy advice justified.")

# E16 Natural hazards - Bangladesh cyclones (EASY)
b70, s07 = 300_000, 3_400
rat = b70 / s07
ctx = ("Bangladesh lies on a low, densely populated delta on the Bay of Bengal and is often struck by tropical cyclones. Source A: Two cyclones in Bangladesh (approximate figures).\n"
f"Cyclone | Year | Deaths\nBhola | 1970 | about {b70:,}\nSidr | 2007 | about {s07:,}\n"
"Source B: Since the 1970s the Cyclone Preparedness Programme has trained tens of thousands of volunteers who raise warning flags and use megaphones to tell villagers when to move. Before Sidr in 2007, more than three million people moved to shelters or safer places. Thousands of raised concrete shelters have been built.\n"
"Source C: A villager (fictional): 'Many people do not leave until the water rises because they worry about their cattle and their house being robbed. The shelters are overcrowded and the women's toilets are poor.'")
ext("Natural hazards", "EASY", ctx,
 [part("Calculate", "Calculate approximately how many times greater the number of deaths was in the 1970 Bhola cyclone than in Sidr in 2007. Give your answer to the nearest whole number.", 2,
       [f"{b70:,} ÷ {s07:,} (1)", f"{round(rat)} times (1)"], "D", f"About {round(rat)} times"),
  part("Identify", "Using Source B, identify two reasons why far fewer people died in the 2007 cyclone.", 2,
       ["Volunteers gave effective warnings (1)", "Millions evacuated to shelters/safer places, supported by built shelters (1)"], "D", "Volunteer warnings and shelters.")],
 "Evaluate how effective the strategies used in Bangladesh have been in reducing the impact of tropical cyclones.",
 [("Prediction, warning and community preparedness (volunteers, flags, drills) have cut death tolls dramatically, as Source A shows", 2),
  ("Protection and evacuation: cyclone shelters, raised ground and embankments protect people and sometimes livestock; coastal mangroves reduce storm surge", 2),
  ("Weaknesses: reluctance to evacuate, overcrowded shelters, lack of facilities for women (Source C); embankments may fail; livelihoods and property are still lost", 2),
  ("Changing risk: sea level rise, population growth and stronger storms may overwhelm existing measures; long-term economic losses; need for international support", 2)],
 "Uses data from Source A and Source B in the argument",
 "Justify which improvement the Bangladesh government should prioritise to protect coastal people from future cyclones.",
 "A justified priority such as more and better shelters, livestock refuges, stronger embankments or mangrove planting, with reasons and comparison with alternatives, based on Sources B and C",
 "tropical cyclone, storm surge, evacuation, preparedness, mitigation, vulnerability, delta",
 "Specific reference to Bangladesh, the Bay of Bengal or Cyclone Sidr",
 "Shelters/livestock refuges justified.", "One priority justified against alternatives.")

# E17 Rivers and coasts - Mekong dams (HARD)
sed00, sed20 = 160, 70
ctx = ("The Mekong River flows about 4 350 km through six countries to the delta in Vietnam, and more than 60 million people in the lower basin depend on it for fish, rice and water. Many hydroelectric dams have been built, mostly in China and Laos. "
"Source A: Dams, sediment and fish on the Mekong (illustrative, rounded values).\n"
"Year | Dams built (number) | Sediment reaching the delta (million tonnes per year) | Fish catch (index, 2000 = 100)\n"
f"2000 | 5 | {sed00} | 100\n2010 | 20 | 120 | 95\n2020 | 70 | {sed20} | 80\n"
"Source B: A Laotian government official: 'Hydropower is clean energy. Our country wants to become the battery of Southeast Asia, earning export income to reduce poverty.'\n"
"Source C: A fisher on Tonle Sap lake, Cambodia (fictional): 'The river's flood pulse used to push water back into the lake each year and the fish came with it. Now the floods are weaker and unpredictable and the fish catch has fallen. Our children cannot live as we did.'")
dsed = round((sed00 - sed20) / sed00 * 100)
ext("Rivers and coasts", "HARD", ctx,
 [part("Calculate", "Calculate the percentage decrease in sediment reaching the delta between 2000 and 2020. Give your answer to the nearest whole number.", 2,
       [f"({sed00} - {sed20}) ÷ {sed00} × 100 (1)", f"{dsed}% (1)"], "D", f"{dsed}%"),
  part("Describe", "Describe the relationship between the number of dams and sediment reaching the delta shown in Source A.", 2,
       ["As the number of dams increased (5 to 70), the sediment reaching the delta decreased (160 to 70) (1)", "an inverse/negative relationship, with the largest fall after 2010 (accept data support) (1)"], "D", "Inverse relationship.")],
 "Evaluate the view that building more dams on the Mekong is the best way for upstream countries to develop.",
 [("Benefits: hydroelectricity is renewable, can supply national demand, earns export income and supports development in Laos (Source B), also helps flood and irrigation control", 2),
  ("Costs downstream: reduced sediment starves the delta of land-building material, causing erosion and increased risk from sea level rise and salinity intrusion", 2),
  ("Fisheries and livelihoods: weaker floods and blocked fish migrations reduce catches (Source A and C), affecting food security for millions", 2),
  ("Alternatives and governance: solar, wind and smaller dams or better dam operation; cooperation through bodies such as the Mekong River Commission; conflict between upstream and downstream countries", 2)],
 "Uses data from Source A and the views in Sources B and C",
 "Write a recommendation on how the six Mekong countries should manage the river and justify your approach.",
 "A clear and realistic recommendation, such as binding information sharing, dam operating rules for sediment and flood pulses, compensation or alternative energy, justified with reference to different countries' interests",
 "sediment, hydroelectric power, transboundary, flood pulse, delta, sustainable management, stakeholder",
 "Specific reference to the Mekong, Laos, Cambodia or Vietnam",
 "Cooperation and operating rules justified.", "Recommendation justified.")

# E18 Water - Cape Town (MEDIUM)
before, after = 1_100, 500
pop_ct, per = 4_500_000, 50
ctx = ("Between 2015 and 2018 Cape Town, South Africa, suffered a severe drought and its dams fell so low that the city planned for 'Day Zero', the day taps would be turned off. "
"Source A: Cape Town's water use (approximate).\n"
f"Average daily use of the city before the crisis: about {before:,} million litres. Average daily use in early 2018: about {after} million litres. Population: about 4.5 million. In 2018 residents were limited to 50 litres per person per day.\n"
"Source B: A city official: 'Residents and businesses cut use dramatically by fixing leaks, shortening showers and reusing water. We have also added groundwater and small desalination plants and cleared thirsty invasive trees from catchments.'\n"
"Source C: A community worker in an informal settlement (fictional): 'Many of us already live on fewer than 50 litres a day and queue at a communal tap. Restrictions fall hardest on those who have little water. Wealthier households have swimming pools and boreholes.'")
red = pct(before, after)
tot = pop_ct * per / 1_000_000
ext("Water and resources", "MEDIUM", ctx,
 [part("Calculate", "Calculate the percentage reduction in the city's daily water use between before the crisis and early 2018. Give your answer to the nearest whole number.", 2,
       [f"({before:,} - {after}) ÷ {before:,} × 100 (1)", f"{abs(red)}% (1)"], "D", f"{abs(red)}%"),
  part("Calculate", "Calculate the total volume of water, in million litres per day, that 4.5 million people would use if each used exactly 50 litres.", 2,
       ["4 500 000 × 50 = 225 000 000 litres (1)", f"{tot:.0f} million litres (1)"], "D", f"{tot:.0f} million litres")],
 "Evaluate the strategies that cities can use to improve water security.",
 [("Demand management: restrictions, pricing, leak repair and public education reduced use by more than half in Cape Town (Source A and B); quick and cheap but need public cooperation and may cause hardship", 2),
  ("Supply diversification: groundwater, desalination and water reuse reduce reliance on rain-fed dams but are expensive, energy-intensive and can harm the environment (Source B)", 2),
  ("Catchment management: removing invasive trees increases runoff, and better management benefits long-term supply; slow results", 2),
  ("Equity: restrictions affect poorer households more (Source C), so the effects of strategies must be fair; climate change makes drought more likely", 2)],
 "Uses data from Source A and the views of Sources B and C",
 "Justify the combination of strategies that you would recommend to the city's mayor, with reasons for the order of priority.",
 "A justified combination with priorities (e.g. demand management first, then diversifying supply, with attention to equity) and reasoned comparison of costs",
 "water security, demand management, desalination, groundwater, catchment, drought, equity",
 "Specific reference to Cape Town or the Western Cape",
 "Combination and order justified.", "Prioritised combination.")

# E19 Energy and development - rural Sub-Saharan Africa (EASY)
cg, cm, cs, hh = 1_200, 700, 250, 10_000
ctx = ("About 600 million people in Sub-Saharan Africa have no electricity, most of them in rural areas. A district government in Kenya is deciding how to bring power to 10 000 rural households. "
"Source A: Options for the district (illustrative costs).\n"
f"Option | Cost per household connected (US$) | Time to set up | What it can power\nGrid extension | {cg:,} | 3-5 years | lights, appliances, small businesses\nSolar mini-grid | {cm} | about 1 year | lights, phones, small machines\nSolar home system | {cs} | days | lights, phone charging, radio, small TV\n"
"Source B: A mother in the district (fictional): 'Since we bought a solar home system my children can study after dark and I charge phones for a small fee. But we cannot run a fridge or the grain mill.'\n"
"Source C: A district planner: 'Grid extension is costly, and the national utility may not be able to supply reliable power. Mini-grids allow local businesses to use electricity, but need maintenance and a way to pay.'")
ext("Energy and development", "EASY", ctx,
 [part("Calculate", "Calculate the total cost of providing the 10 000 households with a solar home system.", 2,
       [f"{cs} × {hh:,} (1)", f"US$ {cs*hh:,} (1)"], "D", f"US$ {cs*hh:,}"),
  part("State", "Using Source B, state one benefit and one limitation of a solar home system.", 2,
       ["Benefit: lights for study/income from charging phones (1)", "Limitation: cannot power a fridge or grain mill (1)"], "D", "Lights and phone charging; limited power.")],
 "Evaluate the options for bringing electricity to rural households in Sub-Saharan Africa.",
 [("Grid extension: reliable potential and powers businesses, but has the highest cost per household and takes years; delay (Source A)", 2),
  ("Solar mini-grids: moderate cost, quick and can power small businesses and clinics, but need maintenance, payment and technical skills (Source C)", 2),
  ("Solar home systems: cheapest and fastest but low power (Source B), which limits economic development, although helping education and communication", 2),
  ("Development impacts: electricity improves education, health and incomes, but the benefits depend on affordability and fit with local needs; may combine options", 2)],
 "Uses cost and time figures from Source A correctly",
 "Justify which option or combination of options you would recommend for the district.",
 "A justified option or combination, comparing costs and time with the amount of power needed and the development benefits, using evidence from Sources A to C",
 "off-grid, renewable energy, grid extension, rural electrification, energy access, development, mini-grid",
 "Specific reference to Kenya or Sub-Saharan Africa",
 "A combination such as mini-grids for towns and home systems for remote households.", "Option(s) justified with evidence.")

# E20 Biodiversity - Amazon deforestation (HARD)
d04, d12, d22 = 27_800, 4_600, 11_600
ctx = ("The Amazon rainforest contains about 10% of the world's known species and stores large amounts of carbon. Source A: Annual deforestation in the Brazilian Amazon (approximate satellite estimates).\n"
f"Year | Area cleared (km²)\n2004 | {d04:,}\n2012 | {d12:,}\n2022 | {d22:,}\n"
"Source B: Between 2004 and 2012 Brazil expanded protected areas and indigenous territories, used satellite monitoring to find illegal clearing, fined offenders and refused credit to farms that were not legal. Several major buyers also agreed not to purchase soy grown on newly cleared land.\n"
"Source C: A scientist: 'Cattle ranching and soy are the main drivers. In recent years enforcement has been weakened and fires have increased. If 20-25% of the forest is lost, parts of the Amazon could tip into dry savanna because the forest recycles its own rainfall.'")
dd = pct(d04, d12)
ext("Biodiversity and ecosystems", "HARD", ctx,
 [part("Calculate", "Calculate the percentage decrease in the area cleared between 2004 and 2012. Give your answer to the nearest whole number.", 2,
       [f"({d04:,} - {d12:,}) ÷ {d04:,} × 100 (1)", f"{abs(dd)}% (1)"], "D", f"{abs(dd)}%"),
  part("Describe", "Describe the change in deforestation shown in Source A between 2012 and 2022.", 2,
       ["The area cleared increased (1)", f"from {d12:,} to {d22:,} km², an increase of about {pct(d12, d22)}% (accept 'more than doubled') (1)"], "D", f"Increased about {pct(d12, d22)}%.")],
 "Evaluate how effectively deforestation in the Amazon can be controlled.",
 [("Evidence that control works: the area cleared fell by more than 80% in 2004-2012 with satellite monitoring, fines, protected areas and credit rules (Source A and B)", 2),
  ("Why it can fail: the rise after 2012 (Source A) shows that results depend on political will and enforcement (Source C), and illegal clearing is hard to police", 2),
  ("Drivers: demand for beef and soy, land speculation and roads; market-based action such as buyer agreements reduces demand but may move clearing elsewhere (Source B)", 2),
  ("Consequences and tipping point: loss of biodiversity and carbon storage, and possible change to savanna (Source C); indigenous territories help protection; international funding and demand-side action matter", 2)],
 "Uses data from Source A and the evidence of Sources B and C",
 "Justify the most important single action that should be taken to protect the Amazon rainforest over the next ten years.",
 "A reasoned choice (e.g. enforcement of existing laws, supply-chain rules, recognition of indigenous land or international payments for forest protection), compared with alternatives and with likely obstacles",
 "deforestation, biodiversity, tipping point, carbon sink, supply chain, indigenous territories, enforcement",
 "Specific reference to the Brazilian Amazon, a state such as Pará or a commodity such as soy or cattle",
 "Enforcement with market pressure justified.", "Single action justified.")

write("pp-geography-b.json")
