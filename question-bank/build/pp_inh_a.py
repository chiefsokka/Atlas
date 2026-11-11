import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write

SUBJ = "Integrated Humanities"
DIFFS = ["EASY", "MEDIUM", "HARD"]

# ---------------------------------------------------------------- H-Q1
def q1(i, topic, ctx, a_q, a_ex, b_q, b_pts, b_ans, gc=None):
    diff = DIFFS[(i + 0) % 3]
    pa = part("Identify", a_q, 2,
              [f"One valid example, e.g. {'; '.join(a_ex)} (1)", "A second, different valid example (1)"], "A",
              "; ".join(a_ex[:2]))
    labels = ["Identifies a valid consequence: ", "Development: ", "Further development or reason: ", "Link to the context: "]
    pb = part("Explain", b_q, 4, [l + t + " (1)" for l, t in zip(labels, b_pts)], "A", b_ans)
    PP(SUBJ, "H-Q1", topic, diff, ctx, [pa, pb], global_context=gc)

Q1 = [
 ("Geography: Urban",
  "Curitiba, a city in southern Brazil, opened bus-only lanes and fast boarding stations in the 1970s while its population grew quickly. Today city managers in many large cities face heavy traffic congestion at peak hours.",
  "Identify two ways that city managers can reduce traffic congestion.",
  ["bus-only lanes", "congestion charge", "cycle lanes", "park-and-ride schemes", "improved metro or tram"],
  "Explain one consequence of reduced traffic congestion for the health of city residents.",
  ["Air pollution from vehicle exhausts falls", "Fewer cars idling in queues means lower levels of fine particles and nitrogen dioxide", "Residents breathe cleaner air, so fewer respiratory illnesses such as asthma", "In a city like Curitiba, fewer hospital visits and a healthier population"],
  "Cleaner air as fewer idling vehicles; fewer breathing illnesses; healthier residents."),
 ("Society: Migration",
  "Since the 1980s, hundreds of millions of people in China have moved from rural provinces to coastal cities such as Shenzhen to find factory work. Many villages now contain mainly older people and young children.",
  "Identify two push factors that encourage people to leave rural areas.",
  ["low farm incomes", "lack of jobs", "poor schools or health care", "land shortage", "poor infrastructure"],
  "Explain one consequence of large-scale rural-to-urban migration for the villages left behind.",
  ["The village population becomes older and the working-age population falls", "Fewer people are available to farm the land or run local businesses", "Some farmland is abandoned and local services such as schools may close", "Villages in the provinces depend on money sent home by workers in cities (remittances)"],
  "Ageing, labour shortage, abandoned land or service closure; reliance on remittances."),
 ("Geography: Environment",
  "From the 1960s, rivers feeding the Aral Sea in Central Asia were diverted to irrigate cotton fields. The sea lost most of its water and now covers a fraction of its former area, leaving a dry, salty seabed.",
  "Identify two human activities that increase the demand for fresh water.",
  ["irrigation for farming", "industrial production", "domestic use (drinking, washing)", "power generation", "population growth in cities"],
  "Explain one consequence of the shrinking Aral Sea for local fishing communities.",
  ["Fish stocks collapsed as water became too salty and shallow", "Fishers could no longer catch enough to sell or feed their families", "Fishing ports ended up many kilometres from the water and fish-processing jobs disappeared", "Many families moved away or became dependent on other work, damaging the local economy"],
  "Fish die as salinity rises; livelihoods lost; ports stranded; people leave."),
 ("Economics: Trade",
  "Twenty countries in the European Union share the euro as their currency, so a business in Spain can sell to a customer in Finland without changing money. Member countries cannot set their own interest rates.",
  "Identify two benefits of a shared currency for businesses that trade across borders.",
  ["no exchange-rate costs", "no currency fluctuation risk", "easier price comparison", "lower transaction fees", "simpler accounting"],
  "Explain one consequence of a member country not being able to set its own interest rates.",
  ["The country cannot lower interest rates alone to boost its economy", "In a recession, cheaper borrowing would normally encourage firms and households to spend", "The central bank sets one rate for all members that may not suit one country's conditions", "A weak member economy could stay in recession longer or inflation could rise in a booming one"],
  "One rate for all; country cannot tailor rates to its own recession or boom.", "Globalization and sustainability"),
 ("Economics: Trade",
  "A country introduces a 20% tariff on imported steel to protect its own steelworks. Car factories in the same country buy large amounts of steel to make vehicle bodies.",
  "Identify two types of trade barrier, other than tariffs, that governments use.",
  ["quotas", "subsidies to domestic producers", "embargoes", "licensing requirements", "strict product standards or regulations"],
  "Explain one consequence of the tariff for the country's car manufacturers.",
  ["The cost of steel for car makers rises", "Their production costs increase because steel is a major input", "Cars become more expensive to sell, or profits are squeezed", "Domestic cars become less competitive against imported cars, so sales and jobs may fall"],
  "Higher input cost; higher prices or lower profit; less competitive."),
 ("History: Cold War",
  "After 1945, Berlin was split into four sectors controlled by the USA, Britain, France and the Soviet Union. In August 1961 East Germany built a wall around West Berlin, and families were suddenly divided.",
  "Identify two reasons why East Germany built the Berlin Wall.",
  ["to stop skilled workers leaving for the West", "to stop emigration of citizens", "to stop Western influence and propaganda", "to protect the East German economy", "to strengthen communist control"],
  "Explain one consequence of the Berlin Wall for families living in Berlin.",
  ["Families and friends were separated overnight", "Crossing points were closed or tightly controlled so people could not easily visit relatives", "People living in the East could not work or study in the West", "Some tried to escape and risked arrest or being shot, increasing fear and resentment"],
  "Families split; travel banned; escape attempts and fear."),
 ("History: Ideas",
  "Around 1450, Johannes Gutenberg developed a printing press with movable metal type in the German city of Mainz. Within fifty years, printing workshops had opened in hundreds of European towns.",
  "Identify two groups of people who benefited from the invention of the printing press.",
  ["scholars", "students", "merchants", "religious reformers", "printers and booksellers", "ordinary readers"],
  "Explain one consequence of the printing press for the spread of new ideas in Europe.",
  ["Books became cheaper and more widely available", "Ideas could be copied exactly and reach many people quickly", "Reformers' writings, such as pamphlets criticising the Church, spread across borders", "This helped movements such as the Reformation and the Scientific Revolution to grow"],
  "Cheap, fast copying spread ideas widely, aiding the Reformation and science."),
 ("Industrial Revolution",
  "In the early 1800s, English textile towns grew rapidly as people moved to work in steam-powered mills. In 1833 a Factory Act banned children under nine from working in textile mills.",
  "Identify two problems caused by the rapid growth of industrial towns.",
  ["overcrowded housing", "poor sanitation", "spread of disease such as cholera", "air and water pollution", "long working hours"],
  "Explain one consequence of the 1833 Factory Act for child workers.",
  ["Children under nine could no longer legally work in textile mills", "They were no longer exposed to dangerous machinery and long hours", "Older children's hours were limited and they were required to have some schooling", "Over time this improved children's health and education, though enforcement by inspectors was limited at first"],
  "Youngest removed from mills; shorter hours; some schooling; slow enforcement."),
 ("History: Economic Crisis",
  "After the Wall Street Crash of October 1929, thousands of US banks failed and unemployment rose to about a quarter of the workforce by 1933. Many families lost their homes and savings.",
  "Identify two effects of the Great Depression on ordinary people.",
  ["mass unemployment", "loss of savings in bank failures", "homelessness or evictions", "falling wages", "poverty and hunger"],
  "Explain one consequence of bank failures for people who had savings.",
  ["Savers lost money because their deposits were not insured", "When a bank collapsed, the funds it held disappeared", "Families could not pay rent, mortgages or food bills", "People lost trust in banks and withdrew money, which caused more banks to fail"],
  "Deposits lost; could not pay bills; loss of confidence spread more failures."),
 ("History: Independence Movements",
  "In 1930, Indian independence campaigners led by Mohandas Gandhi walked about 390 km to the coast to make salt in defiance of the British salt tax. Thousands of people joined the march and later protests.",
  "Identify two methods of non-violent resistance used in independence movements.",
  ["marches", "boycotts of goods", "civil disobedience", "strikes", "petitions"],
  "Explain one consequence of the Salt March for British rule in India.",
  ["It gained huge national and international publicity", "Thousands were arrested yet remained peaceful, which made British actions look unjust", "Support for independence grew among many social groups across India", "It weakened British moral authority and put pressure on the government to negotiate"],
  "Publicity; peaceful mass arrests discredited Britain; more support for independence."),
 ("History: Rights and Equality",
  "In 1893 New Zealand became the first self-governing country in the world where women could vote in national elections. Campaigners had collected large petitions and held public meetings for several years.",
  "Identify two methods that campaigners used to win the vote for women.",
  ["petitions", "public meetings", "marches", "lobbying politicians", "newspaper articles and pamphlets"],
  "Explain one consequence of women gaining the vote for government policy.",
  ["Politicians had to take women voters' interests into account", "Women's concerns such as education, child welfare and alcohol laws received more attention", "Parties competed for women's votes by changing their policies", "Over time laws on family rights and working conditions improved, and other countries followed"],
  "Politicians court women's votes; women's issues enter policy."),
 ("Geography: Tourism",
  "The Maldives is a country of low-lying coral islands in the Indian Ocean. Tourism, based on beaches and coral reefs, provides most of the government's income and employs many islanders.",
  "Identify two economic benefits that tourism brings to a country.",
  ["jobs", "foreign currency earnings", "tax revenue", "growth of related businesses", "investment in infrastructure"],
  "Explain one consequence of coral reef damage for the Maldives' tourism industry.",
  ["Damaged or bleached reefs are less attractive to snorkellers and divers", "Fewer tourists choose to visit", "Hotels, boat operators and guides earn less income", "Government tax and currency income falls, harming the whole economy"],
  "Reefs are a main attraction; fewer visitors; lost jobs and income."),
 ("Geography: Climate Change",
  "Glaciers in the Himalayas supply meltwater to rivers such as the Indus and the Ganges, which millions of farmers use to irrigate crops. Scientists report that many of these glaciers are retreating as temperatures rise.",
  "Identify two human activities that contribute to climate change.",
  ["burning fossil fuels", "deforestation", "livestock farming", "industrial emissions", "car and air travel"],
  "Explain one consequence of glacier retreat for farmers living downstream.",
  ["At first meltwater increases, which can cause flooding", "In the longer term the glaciers shrink and river flow in the dry season falls", "Farmers have less water to irrigate crops", "Harvests fall and food supply and incomes are put at risk"],
  "Short-term floods then reduced dry-season flow; crop yields fall."),
 ("Geography: Pollution",
  "Researchers estimate that millions of tonnes of plastic enter the oceans each year. Much of it is carried by rivers from cities and breaks into tiny pieces called microplastics.",
  "Identify two sources of plastic pollution in the oceans.",
  ["litter carried by rivers", "fishing nets and gear", "poorly managed landfill", "shipping waste", "microbeads in cosmetics or washing synthetic clothes"],
  "Explain one consequence of plastic pollution for fishing communities.",
  ["Marine animals swallow plastic or are tangled in it", "Fish stocks may decline or become contaminated", "Fishers catch less or their catch is harder to sell", "Nets are damaged and incomes fall, and consumers may fear eating contaminated seafood"],
  "Fish harmed or contaminated; lower catch and sales; gear damaged."),
 ("Society: Media",
  "During a health emergency, false messages claiming that a common vaccine is dangerous spread across social media in a few hours. Many users shared the messages without checking where they came from.",
  "Identify two ways that information is shared quickly online.",
  ["social media sharing", "messaging apps", "video platforms", "news websites", "email chains"],
  "Explain one consequence of the spread of misinformation for public health.",
  ["Some people believe the false claims", "They may refuse the vaccine or ignore official advice", "Fewer people are protected, so the disease can spread more easily", "Health services become overloaded and trust in health authorities falls"],
  "People refuse vaccine; disease spreads; trust in authorities falls.", "Scientific and technical innovation"),
 ("Society: Work and Rights",
  "In 2013 the Rana Plaza building, which housed several garment factories in Bangladesh, collapsed and killed more than 1,100 workers. Many of the factories made clothes for international brands.",
  "Identify two rights that workers should expect from an employer.",
  ["a safe workplace", "fair wages", "reasonable working hours", "the right to join a trade union", "protection from discrimination"],
  "Explain one consequence of the Rana Plaza disaster for clothing brands that bought goods from Bangladesh.",
  ["Brands faced public criticism for poor safety in their supply chains", "Consumers and campaign groups demanded change and some boycotted brands", "Many companies signed agreements to inspect factories and pay for repairs", "Companies had to pay more attention to the working conditions of suppliers, raising costs"],
  "Public pressure; inspections agreements; supply-chain checks."),
 ("Economics: Money",
  "Mobile money services such as M-Pesa, launched in Kenya in 2007, allow people to send and store money using a basic mobile phone. Millions of people without bank accounts now use them.",
  "Identify two benefits of mobile money for people living in rural areas.",
  ["no need to travel to a bank", "safer than carrying cash", "cheap and fast transfers", "easy receipt of money from relatives", "access to savings"],
  "Explain one consequence of mobile money for small traders.",
  ["Traders can receive payments instantly from customers", "They no longer need to hold large amounts of cash, reducing the risk of theft", "They can record sales and show a payment history", "This can help them to get small loans and grow their business"],
  "Quick, safe payments; less cash risk; records support loans."),
 ("Economics: Agriculture",
  "In the 1960s India introduced high-yielding wheat and rice varieties as part of the Green Revolution. Farmers also needed irrigation water, fertiliser and pesticides to get the best harvests.",
  "Identify two inputs that farmers needed in order to benefit from high-yielding varieties.",
  ["fertiliser", "irrigation water", "pesticides", "new seeds", "machinery"],
  "Explain one consequence of the Green Revolution for small-scale farmers.",
  ["Yields and food production increased greatly", "However, seeds, fertiliser and water cost money that small farmers often lacked", "Some borrowed money and fell into debt", "Wealthier farmers gained most, increasing inequality between farmers"],
  "Higher yields but costly inputs; debt; inequality."),
 ("Economics: Development",
  "A remote village in northern India has no connection to the national electricity grid. An organisation installs a solar mini-grid that supplies power to homes, a school and a health clinic.",
  "Identify two renewable sources of energy other than solar.",
  ["wind", "hydroelectric", "geothermal", "biomass", "tidal or wave power"],
  "Explain one consequence of reliable electricity for the village school.",
  ["Classrooms and homes can have light after dark", "Students can study in the evenings and use computers", "Teachers can use digital resources and keep records", "Exam results and attendance may improve, which helps long-term development"],
  "Lighting and equipment; more study time; better learning."),
 ("History: Trade and Exchange",
  "From about the 2nd century BCE, the Silk Road linked China with the Mediterranean through a network of overland routes. Merchants carried goods, and travellers carried new ideas, religions and diseases.",
  "Identify two goods that were traded along the Silk Road.",
  ["silk", "spices", "porcelain", "tea", "horses", "glassware", "precious metals"],
  "Explain one consequence of long-distance trade routes for the spread of disease.",
  ["Merchants, soldiers and animals travelled long distances between cities", "Disease could be carried in their goods, on fleas or in crowded caravans", "Trading towns where people from many regions met were centres of infection", "Epidemics such as the Black Death in the 1340s are thought to have spread along trade routes into Europe"],
  "Travel connected populations; disease moved with merchants; Black Death."),
]
assert len(Q1) == 20
for i, t in enumerate(Q1):
    gc = t[7] if len(t) > 7 else None
    q1(i, t[0], t[1], t[2], t[3], t[4], t[5], t[6], gc=gc)

# ---------------------------------------------------------------- H-RESEARCH
def X_src(prim, sec, text):
    return part("State", text, 2, [f"A suitable primary source, e.g. {prim} (1)", f"A suitable secondary source, e.g. {sec} (1)"], "B", f"Primary: {prim}. Secondary: {sec}.")
def X_int(a, b, text):
    return part("Identify", text, 2, [f"First suitable interviewee with a clear link to the topic, e.g. {a} (1)", f"Second, different suitable interviewee, e.g. {b} (1)"], "B", f"{a}; {b}")
def X_out(text, i1, i2):
    return part("Outline", text, 2, [f"First piece of relevant information: {i1} (1)", f"Second piece of relevant information: {i2} (1)"], "B", f"{i1}; {i2}")
def X_chal(text, pts, marks):
    return part("Explain", text, marks, [p + " (1)" for p in pts[:marks]], "B", " ".join(pts[:marks]))

JUST_Q = ["Justify the relevance of your research question to the statement of inquiry.",
          "Justify why your research question is a good choice for this investigation.",
          "Justify how answering your research question would help the intended audience."]
RQ_Q = ["Formulate one clear and focused research question that could guide this investigation.",
        "Formulate a research question that the investigators could use to address the statement of inquiry.",
        "Write one focused research question for this project."]

R = [
 ("Society: Migration", "Statement of inquiry: Migration changes both the places that people leave and the places they reach.",
  "A town museum is planning an exhibition about how migration has shaped the town since 1990. Visitors will include local families, newcomers and school groups.",
  "How has migration since 1990 changed the population, jobs and shops of our town?",
  ["It links directly to the statement of inquiry by focusing on change in the place people reach", "It is focused on specific, researchable features: population, jobs and shops", "It sets a clear time frame so that evidence can be compared before and after", "It will help visitors, including newcomers, to understand their town's history and see the exhibition as relevant to them"],
  [X_int("a long-serving town councillor", "the owner of a business started by a migrant", "Identify two people whom the museum team should interview.")]),
 ("Geography: Environment", "Statement of inquiry: Managing scarce resources requires cooperation between individuals and institutions.",
  "A school environment club wants to find out how water is used in the school and how it could be reduced. The club has two months and no money for equipment.",
  "How could students and the school management work together to reduce water use in the school?",
  ["It links to the statement through cooperation between individuals (students) and an institution (management)", "It focuses on one resource, water, which makes the project manageable in two months", "It is action-oriented, so the club can make practical recommendations", "The results could save money for the school and teach other students about sustainable use of water"],
  [X_src("a record of the school's water meter readings", "a government leaflet about saving water", "State one primary source and one secondary source that the club could use.")]),
 ("Geography: Urban", "Statement of inquiry: Urban management decisions create benefits for some groups and costs for others.",
  "A local government is deciding whether to turn one lane of a busy road into a bus lane. It will hold a public meeting before it votes.",
  "How would a new bus lane affect different groups of road users, such as drivers, cyclists, bus passengers and shop owners?",
  ["It reflects the statement of inquiry by looking at different groups who gain or lose", "It is specific to one decision, so evidence can be collected locally", "It helps councillors to weigh costs and benefits fairly, rather than relying on one group's opinion", "It allows residents attending the meeting to compare how they are affected with others"],
  [X_chal("Explain one challenge of using a survey of bus passengers only to answer your research question.",
          ["Bus passengers are only one of the groups affected, so the survey is biased", "The results would probably favour the bus lane, so drivers' and shop owners' views would be missing", "The conclusion would not be reliable for the whole community"], 3)]),
 ("Industrial Revolution", "Statement of inquiry: New inventions change how people live and work.",
  "A museum in a former canal town is preparing an exhibition about how mills and canals changed daily life in the 1800s. It has census records, old photographs and a diary written by a mill worker.",
  "In what ways did the building of mills and canals change the work and housing of local families in the 1800s?",
  ["It connects to the statement of inquiry by asking how inventions changed work and living conditions", "It is focused on two aspects of daily life that records can show", "The museum has sources such as census records that can answer it", "It will help visitors to connect national history to the history of their own town"],
  [X_out("Outline two pieces of information that a census record from 1851 could give the museum.", "the number of people living in each house", "the occupations of household members, such as mill worker")]),
 ("Economics: Trade", "Statement of inquiry: Trade connects people, but it can create winners and losers.",
  "A community radio station will broadcast a programme on how imported goods affect traders in the town's weekly market. Most traders sell fruit, vegetables and clothes.",
  "How has the arrival of cheaper imported goods affected the incomes of local market traders?",
  ["It reflects the statement of inquiry by looking for winners and losers of trade", "It focuses on one group, market traders, and one effect, income", "It can be investigated using interviews and price comparisons", "Listeners, who are likely to be local shoppers and traders, will be able to relate the programme to their own lives"],
  []),
 ("History: Cold War", "Statement of inquiry: Fear of conflict shapes the decisions of governments and the lives of ordinary people.",
  "A youth council is making a display about a concrete civil defence shelter, built in 1962 beside a local park, that is now used for storage. Older residents of the town remember the period.",
  "How did fears of nuclear war during the Cold War affect everyday life in our town?",
  ["It is linked to the statement of inquiry through the impact of fear on ordinary people", "It focuses on a local community, allowing direct evidence from residents' memories", "It has a clear historical context, the Cold War, that can be researched in books and archives", "The display will help young people to understand how a global conflict affected people like them"],
  [X_src("an interview with a resident who remembers the 1960s", "a history book about the Cold War in Europe", "State one primary source and one secondary source that the youth council could use."),
   X_chal("Explain one challenge of relying on residents' memories as evidence.",
          ["Memories may have faded or be inaccurate after sixty years", "People may remember events selectively or exaggerate"], 2)]),
 ("Geography: Environment", "Statement of inquiry: People who take action can improve the environment for their communities.",
  "A school club is inspired by the work of Wangari Maathai, who founded the Green Belt Movement in Kenya in 1977 to plant trees and support rural women. The club wants to plan a tree-planting project in its own neighbourhood.",
  "How could planting native trees on school and neighbourhood land benefit the environment and the community?",
  ["It reflects the statement of inquiry by linking action to benefits for the environment and community", "It asks about two types of benefit, so the club can gather varied evidence", "It is practical, allowing the club to decide where to plant", "The results could encourage residents to join in, as in the movement that inspired the club"],
  [X_int("a local park manager", "a member of an environmental organisation", "Identify two people whom the club should interview."),
   X_out("Outline two pieces of information that a map of the school's grounds could provide for the plan.", "which areas are open space suitable for trees", "the location of buildings and pipes where trees should not be planted")]),
 ("Geography: Tourism", "Statement of inquiry: Tourism can bring development, but it can also put pressure on places and people.",
  "A town council in a coastal village wants to know whether the growing number of summer visitors is good for the village. Hotels, cafes and fishing families all have different views.",
  "To what extent has the increase in summer visitors benefited or harmed the village's economy and environment?",
  ["It reflects the statement of inquiry by considering both development and pressure", "It is focused on two clear aspects, economy and environment", "It leads to a balanced judgement because the words 'benefited or harmed' invite evidence on both sides", "The council can use the answer to plan sustainable tourism"],
  [X_chal("Explain one challenge of collecting reliable evidence about the effects of tourism in the summer only.",
          ["The village is at its busiest in summer, so effects may seem more extreme than the yearly average", "The council would not see conditions during the rest of the year, giving a biased picture"], 2)]),
 ("History: Ideas", "Statement of inquiry: Pioneers can change ideas and systems that affect many people.",
  "A museum is planning an exhibition on Florence Nightingale and nursing reform in the 1850s. A teacher group will use it to teach pupils about health and hospitals.",
  "How did Florence Nightingale's reforms change hospital care for soldiers and later for the public?",
  ["It links to the statement of inquiry as it focuses on how one pioneer changed a system", "It has a clear focus on reforms and their effects", "It allows the museum to compare care before and after her work", "It will help pupils to understand why hygiene and trained nursing matter today"],
  [X_src("a letter or report written by Nightingale in the 1850s", "a modern biography of her", "State one primary source and one secondary source that the museum could use."),
   X_out("Outline two pieces of information about hospital conditions that a hospital death record from the 1850s could provide.", "the number of deaths in each month", "the cause of death, such as infection rather than wounds"),
   X_chal("Explain one challenge of using a source written by Nightingale herself.",
          ["She was campaigning for reform, so she may emphasise the problems", "Her opinions may not represent the views of the army or the doctors"], 2)]),
 ("Geography: Pollution", "Statement of inquiry: Technology creates new products, and societies must manage the waste they produce.",
  "A school science and humanities club wants to reduce electronic waste such as old phones and chargers. The club plans to run a collection campaign.",
  "How do students and families in our school community dispose of old electronic devices, and what could encourage recycling?",
  ["It is linked to the statement of inquiry because it examines how a society manages waste from technology", "It asks about two things, current behaviour and ways to change it", "It can be investigated by a survey of the school community", "It will help the club to design a collection campaign that is realistic"],
  []),
 ("Geography: Climate Change", "Statement of inquiry: Communities adapt to environmental risk in different ways.",
  "A local government plans to improve flood protection along a river that has flooded twice in ten years. Some residents want a flood wall; others prefer to restore wetlands upstream.",
  "How effective are flood walls compared with wetland restoration in protecting homes along the river?",
  ["It is linked to the statement of inquiry because it compares two ways of adapting to flood risk", "It is focused on effectiveness, which can be judged using evidence", "It asks for a comparison, allowing the government to choose between options", "Residents with different preferences will find the answer relevant to their homes"],
  [X_src("a river-level record kept by the local government", "a scientific article on wetlands and flood control", "State one primary source and one secondary source that could be used."),
   X_int("a resident whose home has flooded", "an engineer working for the river authority", "Identify two people whom the investigators should interview."),
   X_chal("Explain one challenge of comparing the two flood protection options.",
          ["They are different in cost and take different lengths of time to work", "Wetlands may only be effective in some flood types, so comparison is hard"], 2)]),
 ("Society: Media", "Statement of inquiry: Technology can connect people, but not everyone has equal access to it.",
  "A library service wants to run digital skills classes for older residents. It is unsure how many people would attend or what they would want to learn.",
  "Which digital skills do residents over 65 want to learn, and what stops them from using online services at the moment?",
  ["It links to the statement of inquiry because it examines access and barriers", "It is a two-part question that is focused on one age group", "The answer can directly shape the classes the library offers", "It makes sure that older residents' needs are heard rather than assumed"],
  [X_out("Outline two pieces of information that a questionnaire given to older residents could collect.", "whether they own a smartphone, tablet or computer", "which tasks they would like help with, such as email or online banking")]),
 ("Economics: Trade", "Statement of inquiry: Regional cooperation can open markets, but it also changes how local businesses compete.",
  "A chamber of commerce in a border town wants to understand how a free-trade agreement between neighbouring countries has affected its members. Many members are small family firms.",
  "How has the removal of tariffs between the two countries affected the sales and costs of small businesses in the border town?",
  ["It links to the statement of inquiry by considering how businesses' competition changed", "It focuses on sales and costs, which can be measured", "It focuses on small businesses, who may be most vulnerable to competition", "The chamber can use the findings to support members or lobby the government"],
  [X_int("the owner of a shop that imports goods from the neighbouring country", "the owner of a local factory that exports across the border", "Identify two members of the chamber who should be interviewed."),
   X_chal("Explain one challenge of using the chamber's own members as the only source of information.",
          ["Members may over-state problems to get support", "They may not represent businesses that have closed", "The sample is small and only from one border town, so findings may not apply elsewhere"], 3)]),
 ("Economics: Development", "Statement of inquiry: Fair rules in trade can improve the lives of producers.",
  "A school club wants to start a tuck shop selling Fairtrade chocolate and bananas. Some students think that Fairtrade products are too expensive.",
  "How would students' buying decisions change if the shop sold Fairtrade products at a higher price?",
  ["It is linked to the statement of inquiry because it tests whether fair trade can be sustained by consumers", "It is focused on one choice, price, and on buying decisions that can be surveyed", "It is a question that the club can answer before starting the shop", "The results will reduce the risk that the shop makes a loss"],
  []),
 ("History: Economic Crisis", "Statement of inquiry: Economic crises affect how families live and how governments respond.",
  "A local history society has been given a box of 1930s family letters from a mining town. The society plans a small exhibition on the Great Depression for the town library.",
  "How did the Great Depression affect work, income and family life in our mining town?",
  ["It links to the statement of inquiry by looking at the effects on families", "It focuses on three clear themes that letters can illustrate", "It has a strong local focus, which makes the exhibition meaningful to visitors", "It helps younger visitors to connect with an event that is often studied only at national level"],
  [X_out("Outline two pieces of information that a family letter from 1932 might give about the crisis.", "whether the writer's job or hours had been lost", "how the family was coping, for example by taking in lodgers or relying on charity"),
   X_chal("Explain one challenge of using the letters as the main evidence.",
          ["The letters only show the views of a few families", "Writers may have avoided describing hardship to protect the feelings of relatives"], 2)]),
 ("Economics: Agriculture", "Statement of inquiry: Cities and farms depend on each other for food, land and jobs.",
  "A local government wants to support urban farming by turning unused plots of land into community vegetable gardens. It needs evidence before it spends public money.",
  "How would community vegetable gardens affect food access and neighbourhood life in areas with few shops selling fresh food?",
  ["It is linked to the statement of inquiry by exploring how an urban area meets its food needs", "It focuses on two effects, food access and neighbourhood life, which can be evaluated", "It targets areas of greatest need, where public money would have most impact", "The council can use the answer to decide whether the project is worth funding"],
  [X_src("a survey of residents living near the proposed plots", "a report on urban farming projects in other cities", "State one primary source and one secondary source that the council could use.")]),
 ("History: Independence Movements", "Statement of inquiry: Remembering the past shapes how a nation sees itself.",
  "A museum in a country that gained independence in 1960 is planning an exhibition for the national day. Visitors will be school groups and families.",
  "How do different generations of citizens remember the struggle for independence?",
  ["It links to the statement of inquiry because it examines how memory shapes national identity", "It compares generations, so it can reveal how memory changes over time", "It can be answered by oral history and archives", "School groups and families will see their own views reflected in the exhibition"],
  [X_chal("Explain one challenge of presenting different memories of independence in one exhibition.",
          ["People's memories may conflict, so the museum must decide which to show", "The museum could be accused of bias if it favoured one political view"], 2)]),
 ("Society: Work and Rights", "Statement of inquiry: Consumers' choices can influence the conditions of workers far away.",
  "A school club wants to find out whether the company that makes the school uniform checks the working conditions in its factories. The uniform is produced overseas.",
  "How does the uniform supplier make sure that the people who make our uniform work in safe and fair conditions?",
  ["It links to the statement of inquiry by asking how consumer choices relate to workers' conditions", "It focuses on one product and one company, so it is manageable", "It can be answered by contacting the supplier and reading its published policies", "The answer will help the school to decide whether to change supplier"],
  [X_chal("Explain one challenge of relying on the supplier's website for evidence.",
          ["The company wants to attract customers, so it may only publish positive information", "The website may not show whether the policies are actually followed in factories"], 2)]),
 ("History: Trade and Exchange", "Statement of inquiry: Trade routes move goods, but they also move ideas.",
  "A regional museum is creating a gallery on the Silk Road. It owns coins, pieces of pottery and a copy of a traveller's account written in the 13th century.",
  "In what ways did the Silk Road spread new ideas as well as goods between Asia and Europe?",
  ["It is linked to the statement of inquiry by looking at goods and ideas", "It asks about the spread of ideas, which the museum's objects can illustrate", "It is limited to one trade route, making it manageable for a gallery", "It will help visitors to see how historical connections influence the world today"],
  [X_src("a coin or piece of pottery from the museum's collection", "a modern history book about the Silk Road", "State one primary source and one secondary source that the museum could use."),
   X_out("Outline two pieces of information that the traveller's account could give about trade.", "the goods that were bought and sold in the towns he visited", "the routes and the length of time taken to travel")]),
 ("Economics: Money", "Statement of inquiry: New forms of money change how people save, spend and trust.",
  "A local government wants to place mobile-money agent kiosks in rural villages. Some villages are far from banks and many residents prefer to use cash.",
  "What factors would encourage or discourage villagers from using mobile-money kiosks?",
  ["It links to the statement of inquiry by exploring how people change their saving and spending", "It is focused on factors, which can be listed and ranked from interviews", "The local government can use the answer to decide where kiosks would be used most", "It protects public money by checking demand before building kiosks"],
  [X_int("a village shopkeeper who currently takes cash only", "a resident who already uses a mobile-money account", "Identify two people whom the investigators should interview."),
   X_chal("Explain one challenge of interviewing only people who already use mobile money.",
          ["They are likely to be positive about the service", "They do not represent people who do not use it, so the findings would be biased", "The government would not learn why others are discouraged"], 3)]),
]
assert len(R) == 20
for i, (topic, soi, scen, rq, just, extras) in enumerate(R):
    diff = DIFFS[(i + 1) % 3]
    parts = [part("Formulate", RQ_Q[i % 3], 2,
                  ["The question is focused and open-ended, not answerable by yes or no (1)",
                   "The question is clearly linked to the statement of inquiry and the scenario (1)"], "B", rq),
             part("Justify", JUST_Q[i % 3], 4, [j + " (1)" for j in just], "B", " ".join(just[:2]))] + extras
    PP(SUBJ, "H-RESEARCH", topic, diff, soi + " " + scen, parts)

# ---------------------------------------------------------------- H-SOURCES
def src(i, topic, lead, text, origin, purpose, focus, value, vm, limit, lm, calc=False):
    diff = DIFFS[(i + 2) % 3]
    parts = [
        part("Identify", "Identify the origin of the source.", 1, [f"Origin: {origin} (1)"], "D", origin),
        part("State", "State one purpose of the source.", 1, [f"Purpose: {purpose} (1)"], "D", purpose),
        part("Explain", f"Explain the value of the source for {focus}.", vm, [v + " (1)" for v in value[:vm]], "D", " ".join(value[:vm])),
        part("Explain", f"Explain one limitation of the source for {focus}.", lm, [l + " (1)" for l in limit[:lm]], "D", " ".join(limit[:lm])),
    ]
    PP(SUBJ, "H-SOURCES", topic, diff, lead + "\n\n" + text, parts)

S = []
def add(*a): S.append(a)

add("Geography: Urban",
 "Study the source below, which is part of a video made to explain a city programme on sustainable development to residents. Then answer all parts of the question.",
 "Source: transcript of a promotional video made by a city environment department, 2023.\n\"Our city has run a green roof programme for five years. Owners of large buildings receive a grant if they cover at least half of their roof with plants. Plants soak up rainwater, so less water rushes into the drains during storms. They also keep buildings cooler in summer, which cuts the use of air conditioning. So far 140 roofs have been planted, and we aim for 400 by 2030. Residents say the neighbourhoods feel greener and quieter. Join us: apply for a grant on our website and help us build a cooler, cleaner city.\"",
 "a city environment department, in a promotional video made in 2023", "to encourage building owners to apply for green roof grants (accept: to promote the programme)",
 "a student investigating how a city can pursue sustainable development",
 ["It gives clear details of how the programme works, such as the grant and the 50% roof coverage requirement", "It states specific benefits, such as less storm water and lower cooling costs, which can be used as evidence", "It is made by the department running the programme, so it shows the officials' aims and targets (140 roofs now, 400 by 2030)"], 3,
 ["It is a promotional video, so it only gives positive information and may exaggerate benefits", "It gives no data on the cost of the grants or how many applicants were rejected", "It reports residents' views without saying how many were asked, so claims that neighbourhoods feel quieter cannot be checked"], 2)

add("Economics: Development",
 "Study the data table below, which compares the sources of electricity in one country in two years. Then answer all parts of the question.",
 "Source: table compiled from figures published by a national statistics office, 2021.\nElectricity generation by source (% of total) | 2010 | 2020\nCoal | 52 | 31\nGas | 20 | 24\nHydroelectric | 18 | 17\nSolar and wind | 4 | 22\nOther | 6 | 6\nCarbon dioxide emitted per person (tonnes) | 7.9 | 5.6\nNote: the figures are for the whole country and do not include electricity imported from other countries.",
 "a national statistics office, in a table published in 2021 (figures for 2010 and 2020)", "to inform the public and policy makers about how electricity generation has changed (accept: to present statistics)",
 "a student investigating progress towards sustainable energy",
 ["It shows a clear change over time, with coal falling from 52% to 31% and solar and wind rising from 4% to 22%", "It is produced by an official statistics office, so the data are likely to be collected systematically and be reliable", "It links energy sources to carbon dioxide emissions per person, which fell from 7.9 to 5.6 tonnes, indicating environmental benefit"], 3,
 ["It only has two years, so it does not show whether the trend was steady or sudden", "It covers the whole country and does not show regional differences, for example between rural and urban areas", "It does not include imported electricity or explain why the changes happened, such as government policy or cost"], 3)

add("Society: Migration",
 "Read the newspaper extract below, which describes what is happening in one rural region of a country, and then answer all parts of the question.",
 "Source: extract from a regional newspaper article, published in 2019.\n\"When the area's only furniture factory closed last spring, 320 people lost their jobs. Since then the school roll has fallen by a fifth, and two of the three village shops have shut. 'Anyone under thirty is looking at the capital,' said one shopkeeper. Local officials say that nearly 2,000 residents have moved to the city in two years, many to jobs in construction and call centres. Those who stay worry about the clinic, which may lose its doctor. The regional government has promised a business fund, but no date has been set.\"",
 "a regional newspaper, in an article published in 2019", "to inform readers about the effects of a factory closure and out-migration on a rural area (accept: to raise concern about the region)",
 "a student investigating the causes and effects of rural-to-urban migration",
 ["It gives a specific cause of migration, the closure of the only factory with 320 jobs lost", "It describes effects on the origin area, such as a falling school roll, shop closures and a threat to the clinic", "It includes the voice of a local shopkeeper and officials' figures, giving more than one perspective"], 3,
 ["It is about one region, so the situation may not be typical of other rural areas", "The newspaper may choose dramatic details to attract readers, and the shopkeeper's remark is one opinion", "It does not say where the migrants' figures come from or what happens to the migrants in the city, so it only shows one side of migration"], 2)

add("Society: Migration",
 "Study the policy statement below, which was written by a city council about how it will support people who arrive from other countries. Then answer all parts of the question.",
 "Source: extract from a city council policy statement on newcomers, 2022.\n\"The city welcomes people who move here to work, study or find safety. Our aims are: (1) every child to be in school within one month of arrival; (2) free language classes for adults, with at least 500 places a year; (3) a job-advice centre in each of the three districts most affected; and (4) a yearly report on how newcomers and long-term residents feel about their neighbourhoods. The council recognises that newcomers strengthen our economy and culture, and that services must grow as our population grows.\"",
 "a city council, in a policy statement published in 2022", "to set out the city's aims for supporting newcomers (accept: to inform residents and reassure the public)",
 "a student investigating how cities respond to migration",
 ["It lists specific aims, such as school places within a month and 500 language-class places, which show what the city plans to do", "It comes from the council that will carry out the policy, so it is an official statement of intentions", "It acknowledges that services must grow with the population, showing awareness of pressure on the city"], 3,
 ["It states aims, not results, so it does not show whether the council has achieved them", "It is written to present the council in a positive light and does not mention criticism or funding problems", "It does not include the views of newcomers or long-term residents, so we cannot tell if the policy meets their needs"], 2)

add("Geography: Urban",
 "Study the data table below, which shows how travel in a city changed after a congestion charge was introduced in 2019. Then answer all parts of the question.",
 "Source: table adapted from a transport authority report, published in 2022.\nYear | Cars entering centre per day | Bus passengers per day | Average traffic speed (km/h)\n2018 | 120,000 | 310,000 | 14\n2019 (charge introduced in March) | 98,000 | 355,000 | 17\n2021 | 91,000 | 372,000 | 18\nNote: figures are annual averages for weekdays. The charge is paid by drivers entering the central zone between 7 a.m. and 6 p.m. Revenue is used to improve bus services.",
 "a transport authority, in a report published in 2022", "to show the effects of the congestion charge on travel (accept: to inform the public or to assess the policy)",
 "a student investigating how well the congestion charge has managed traffic",
 ["It shows clear change after the charge, with cars falling from 120,000 to 91,000 and traffic speed rising from 14 to 18 km/h", "It includes bus use, which rose from 310,000 to 372,000, supporting the claim that people switched to public transport", "It is a report by the transport authority using official counts, so it is likely to be based on detailed data"], 3,
 ["The authority introduced the charge, so it may present the results in a positive way", "It only covers weekdays and the central zone, so it does not show the effects on weekends or on streets around the zone", "It does not show other possible causes of the change, such as population change or remote working, so we cannot be sure the charge caused it"], 3)

add("Geography: Urban",
 "Read the transcript below of a video about the upgrading of an informal settlement, which was made by an official working for a city. Then answer all parts of the question.",
 "Source: transcript of a video interview with a housing official from a city government, 2020.\n\"For years the neighbourhood had no piped water and no formal addresses. Instead of moving families out, the city has worked with residents. We have laid water pipes, built a drainage channel and given families certificates that show they can stay on their plots. Nearly 800 households now have a tap in their street. Residents chose the position of the new clinic. There is still much to do: toilets are shared and the road to the main market floods in the rainy season. We will continue, but our budget is limited.\"",
 "a housing official from a city government, in a video interview recorded in 2020", "to explain the work to upgrade the settlement (accept: to inform the public about the city's approach)",
 "a student investigating how cities manage informal settlements",
 ["It gives specific examples of improvements, such as pipes, drainage, land certificates and 800 households with water", "It explains the approach of working with residents rather than moving them, which is an important strategy in urban management", "It is honest about remaining problems, such as shared toilets and flooding, which makes it more balanced"], 3,
 ["It is the view of an official, so it may overstate the city's success", "It does not include the opinions of residents, so we do not know whether they are satisfied", "It describes only one neighbourhood, so it may not apply to other settlements"], 2)

add("Geography: Environment",
 "Read the newspaper extract below, which reports on a drought affecting a large city, and then answer all parts of the question.",
 "Source: extract from a national newspaper, published in a dry season.\n\"The city's main reservoir has fallen to 21% of its capacity, the lowest level in 40 years, after two years of below-average rain. Households now receive running water for only four hours every second day. Richer families fill rooftop tanks or buy water from private tankers at five times the usual price, while many poorer households queue at public taps. The water board blames the weather, but residents point to leaking pipes, which a recent audit estimated waste around one third of treated water.\"",
 "a national newspaper, published during a drought", "to inform readers about the water shortage and its causes (accept: to criticise the water board)",
 "a student investigating the causes and effects of water stress in cities",
 ["It gives a clear measure of the shortage, a reservoir at 21% of capacity, and the rationing in place", "It shows an unequal effect, with richer families paying for tankers while poorer families queue", "It offers two explanations, rainfall and leaking pipes, and refers to an audit estimate of one third lost"], 3,
 ["It does not name the newspaper, the date or the city, so it is hard to check", "It reports opinion (residents) as well as fact, and does not give evidence for the claim that poorer households suffer most", "A newspaper may emphasise dramatic details and may not report what the water board is doing to solve the problem"], 2)

add("Geography: Environment",
 "Study the policy statement below, which comes from a regional water authority, and then answer all parts of the question.",
 "Source: extract from a regional water authority's pricing policy, published in 2021.\n\"From next year households will pay for water on a tiered scale. The first 10 cubic metres each month will be charged at the basic rate. The next 10 cubic metres will cost twice the basic rate, and any further use will cost four times the basic rate. Households on low incomes may apply for a free allowance. We believe that fair prices encourage careful use of a scarce resource. Money raised will pay for leak repairs and for a new storage reservoir. Large farms and factories will pay under a separate agreement.\"",
 "a regional water authority, in a pricing policy published in 2021", "to explain a new water pricing system and persuade households that it is fair (accept: to inform customers)",
 "a student investigating how water use can be managed in an area with water stress",
 ["It describes a clear method, tiered pricing at one, two and four times the basic rate, designed to reduce high use", "It shows the authority's reasoning and how it will use the money, such as repairing leaks", "It mentions protection for low-income households, showing awareness of fairness"], 3,
 ["It states intentions and gives no evidence that tiered prices actually reduce water use", "It is written by the authority, so it gives only the benefits and not the criticism of households or farmers", "Large farms and factories pay separately, so the policy does not say how the biggest users are managed"], 3)

add("Economics: Trade",
 "Read the extract below from a policy statement on a regional trade agreement and then answer all parts of the question.",
 "Source: summary from a regional trade organisation, published in 2018.\n\"Under the agreement, the six member countries will remove tariffs on 90% of goods traded between them within eight years. Citizens will be able to work in any member country without a visa. Goods will be checked once, at the first border, and not again. A shared court will settle trade disputes. Members agree to keep one common tariff on goods from outside the region. We expect trade between members to double and living standards to rise. Countries that wish to leave must give three years' notice.\"",
 "a regional trade organisation, in a summary published in 2018", "to explain the terms of the agreement and promote economic integration (accept: to inform members and the public)",
 "a student investigating economic integration between countries",
 ["It sets out clear features of integration, such as removing tariffs on 90% of goods and a common external tariff", "It covers more than trade in goods, including free movement of workers and a shared court, giving a full picture", "It comes from the organisation itself, so it is an accurate description of what was agreed"], 3,
 ["It gives expectations (trade will double) without evidence", "It is written by supporters of integration and does not mention costs such as lost jobs or lost government income from tariffs", "It does not show how different members, such as a small country, will be affected"], 2)

add("Economics: Trade",
 "Study the newspaper extract below, which describes how a customs union has affected one town on the border between two countries, and then answer all parts of the question.",
 "Source: extract from a business newspaper, published in 2020.\n\"Five years ago trucks queued for hours at the border crossing. Since the two countries joined a customs union, goods cross in minutes. Hassan's Bakery, which supplies flour-based goods to shops on both sides, says delivery costs have fallen by a quarter. But the town's clothing factory has closed, unable to compete with cheaper imports. A local official estimates that 90 jobs have been created in warehousing and 150 lost in manufacturing. The chamber of commerce says the town must train workers for new industries.\"",
 "a business newspaper, in an article published in 2020", "to report on the effects of the customs union on a border town (accept: to inform business readers)",
 "a student investigating the effects of economic integration on local communities",
 ["It shows both benefits (faster crossings, delivery costs down by a quarter) and costs (factory closure, 150 manufacturing jobs lost)", "It includes numerical evidence from an official, such as 90 jobs created and 150 lost", "It provides several viewpoints, including a business owner, an official and the chamber of commerce"], 3,
 ["It focuses on one border town and may not represent other areas of the union", "The owner's claims about costs are not checked, and he may be speaking for his own interest", "It does not say who the official is or how the estimate was made, so the job figures may be unreliable"], 3)

add("Economics: Trade",
 "Study the data table below, which shows the exports of a small country, and then answer all parts of the question.",
 "Source: table adapted from a government trade ministry report, 2022.\nExport | Share of total export earnings (%) | Main buyer\nCoffee | 38 | European Union\nCut flowers | 17 | United Kingdom\nTextiles | 14 | United States\nTourism services | 21 | Various\nOther goods | 10 | Various\nNote: total export earnings in 2022 were 2.4 billion US dollars. World coffee prices fell by 12% in 2022.",
 "a government trade ministry, in a report published in 2022", "to inform readers about the country's export earnings (accept: to show which products the economy depends on)",
 "a student investigating whether trade helps or harms a developing economy",
 ["It shows that the economy depends heavily on a few products, with coffee giving 38% of export earnings", "It identifies the main trading partners, such as the European Union and the United States", "It gives the total (2.4 billion dollars) and a price change, so the effect of price falls on income can be estimated"], 3,
 ["It shows one year only, so it does not show how exports have changed over time", "It is from the government, which might choose to present the figures positively", "It does not show how the income is shared between big companies, workers and small farmers, which matters for development"], 3)

add("Economics: Development",
 "Read the transcript below of a video about a farmers' cooperative that sells coffee through a fair-trade scheme, and then answer all parts of the question.",
 "Source: transcript of a video made by a fair-trade organisation, 2021.\n\"This cooperative has 600 members, who each farm less than two hectares. Before joining, many sold their coffee to travelling buyers at whatever price was offered. Now the cooperative sells directly to roasters abroad and receives a guaranteed minimum price, plus a bonus. Last year the bonus paid for a new school roof and clean water for two villages. Farmers also attend training on growing coffee without damaging the soil. When you buy a fair-trade label, you help families like these to plan their future.\"",
 "a fair-trade organisation, in a promotional video made in 2021", "to encourage consumers to buy fair-trade products (accept: to promote the scheme)",
 "a student investigating whether fair trade improves the lives of producers",
 ["It describes concrete benefits, such as a guaranteed minimum price, a bonus, a new school roof and clean water", "It contrasts the situation before and after joining, which helps to judge the effect", "It describes how the system works, with direct sales to roasters, and training on soil protection"], 3,
 ["It is a promotional video, so it is designed to persuade rather than to give a balanced view", "It does not include the views of farmers or members who are not benefiting", "It gives no figures about income, so we cannot judge how big the effect is"], 2)

add("History: Cold War",
 "Read the newspaper extract below, which is an original report written to illustrate how a newspaper might have described a crisis in October 1962, and then answer all parts of the question.",
 "Source: extract from a newspaper published in a western country, late October 1962.\n\"Tension rose today as warships took up positions around the island, with orders to stop vessels carrying weapons. Government officials said that photographs from the air show missile sites being built only a short distance from the mainland. Shops in several cities report that families are buying tinned food and candles. Schools have held drills. In the capital, crowds gathered outside the government buildings, and diplomats met through the night in search of a way to avoid war. Many readers wrote to the newspaper asking whether the nation is safe.\"",
 "a newspaper from a western country, in a report published in late October 1962", "to inform readers about the crisis and its effects on the public (accept: to report events during the missile crisis)",
 "a student investigating the effects of the Cuban Missile Crisis on ordinary people",
 ["It shows the public reaction, such as buying tinned food and holding school drills", "It describes the main events, the warships and the discovery of missile sites, which shows why people were afraid", "It was written at the time, so it gives an immediate impression of the atmosphere"], 3,
 ["It is written from a western viewpoint and gives no information about how people in the Soviet Union or Cuba felt", "Newspapers rely on government officials for information, which may not be complete or neutral during a crisis", "It reports the public mood with only a few examples, so it may exaggerate the fear"], 2)

add("Economics: Development",
 "Read the policy statement below, which was issued by an international organisation after a civil conflict had ended, and then answer all parts of the question.",
 "Source: extract from a policy statement on reconstruction, published by an international development organisation, 2016.\n\"Following the end of the conflict, the organisation will fund the rebuilding of 120 schools, three hospitals and the main road network. Former fighters will be offered training and loans to start small businesses. Local communities will choose which projects are built first. Funds will be released in stages, and each stage will be inspected. The organisation will also support a commission to hear the accounts of those who suffered. We believe that lasting peace depends on jobs, fair institutions and trust between groups.\"",
 "an international development organisation, in a policy statement published in 2016", "to explain how it plans to help rebuild the country after the conflict (accept: to reassure donors and citizens)",
 "a student investigating how societies recover after conflict",
 ["It gives specific actions, such as rebuilding 120 schools and three hospitals and providing training and loans for former fighters", "It explains the reasoning behind the plan, linking peace to jobs, fair institutions and trust", "It describes safeguards, such as staged payments with inspections and community choice of projects"], 3,
 ["It states plans, not what actually happened, so success cannot be judged", "It is written by the organisation that is funding the plan, so it is likely to be positive", "It does not mention costs, risks or disagreements among the groups involved"], 2)

add("Society: Media",
 "Study the transcript below of a video about how farmers in one region use mobile phones, and then answer all parts of the question.",
 "Source: transcript of a video made by a mobile phone company, 2022.\n\"Three years ago, Amina, a farmer, had to travel two hours to the market to learn the price of her tomatoes. Now she receives a text message each morning with the prices in five markets. She decides where to sell and avoids traders who underpay. Our service has 90,000 farmers in the region. In a survey of 1,200 users, 7 in 10 said that their income had risen. We are launching a weather alert service next month, which will also warn farmers about storms and drought.\"",
 "a mobile phone company, in a video made in 2022", "to promote the company's text message service to farmers (accept: to advertise its services)",
 "a student investigating how technology changes farmers' lives",
 ["It gives a specific example of the benefit, with Amina receiving price information without travelling two hours", "It includes numerical evidence, 90,000 users and 7 in 10 of 1,200 surveyed reporting higher income", "It describes new developments, the weather alert service, showing how the technology is expanding"], 3,
 ["It is made by a company that sells the service, so it is advertising and presents only positive results", "It uses one farmer as an example, and does not say if she is typical", "It does not explain how the survey was done or whether income rose because of the service, as other factors could be involved"], 2)

add("Society: Media",
 "Study the data table below, which presents the results of a survey on young people's use of social media, and then answer all parts of the question.",
 "Source: table adapted from a survey carried out by a university research group among 2,000 young people in one country, 2023.\nAge group | Use social media daily (%) | Average hours per day | Say they trust news on social media (%)\n11-13 | 58 | 2.1 | 41\n14-16 | 84 | 3.6 | 33\n17-19 | 91 | 4.2 | 27\nNote: the sample was selected at random from households with internet access. Hours are self-reported.",
 "a university research group, in a survey table published in 2023", "to show how social media use and trust vary with age (accept: to present research findings)",
 "a student investigating the influence of technology on young people",
 ["It shows a clear pattern, with daily use rising from 58% to 91% and hours from 2.1 to 4.2 as age rises", "It also shows that trust in news falls with age, from 41% to 27%, which is useful for studying media literacy", "It is produced by a university research group using a random sample of 2,000, so it is likely to be reliable"], 3,
 ["Hours are self-reported, so respondents may over- or under-estimate their use", "Only households with internet access were included, so the findings might not apply to all young people", "It does not explain why trust falls with age or what type of media they use"], 3)

add("Industrial Revolution",
 "Read the invented newspaper obituary below, which describes a fictional engineer from an industrial town in the 1870s, and then answer all parts of the question.",
 "Source: extract from a local newspaper, published in an English industrial town, 1879.\n\"Mr Hallam, who died on Tuesday aged 61, began as an apprentice in an ironworks. He is remembered for the sewer system that he designed for our town, which was built between 1862 and 1868. Before it, the river was an open drain and fevers were common each summer. The death rate in the streets that were connected has since fallen markedly. Mr Hallam refused payment for his advice to the council. Many hundreds of residents lined the streets for his funeral, and the council has announced that a drinking fountain will be named in his memory.\"",
 "a local newspaper in an English industrial town, in an obituary published in 1879", "to honour the life and achievements of an engineer (accept: to inform readers of his contribution to public health)",
 "a student investigating pioneers who improved living conditions in industrial towns",
 ["It describes his main achievement, the sewer system built between 1862 and 1868, and explains the problem it solved", "It gives evidence of its impact, such as fewer fevers and a falling death rate in connected streets", "It shows how local people regarded him, with large crowds at the funeral and a fountain to be named after him"], 3,
 ["An obituary is meant to praise him, so it is unlikely to mention any failures or criticisms", "It does not give actual figures for the fall in the death rate", "It is a local view, and does not show how the pioneer's ideas spread elsewhere"], 2)

add("Geography: Environment",
 "Read the transcript below of a video about a fictional woman who pioneered the use of solar cookers in her community, and then answer all parts of the question.",
 "Source: transcript of a video made by a community environment charity, 2020.\n\"Grace started with one box cooker made from cardboard and foil. Her neighbours laughed, until she boiled water in it in forty minutes. Now more than 300 households in her district use solar cookers that she helped them to build. They save an hour a day that they used to spend collecting firewood, and there is less smoke in their kitchens. Grace trains one new group each month. The charity pays for materials, but each family keeps the cooker. She says the next challenge is to make cookers that work on cloudy days.\"",
 "a community environment charity, in a video made in 2020", "to show how one person's idea helped her community and to inspire viewers (accept: to promote the charity's work)",
 "a student investigating how pioneers contribute to sustainable development",
 ["It shows how an idea grew from one cooker to more than 300 households, which shows a pioneer's impact", "It describes benefits to the community, such as saved time and less smoke", "It names a limitation of the technology, cooking on cloudy days, giving a realistic view"], 3,
 ["It was made by the charity that supports Grace, so it is designed to inspire and to encourage donations", "It uses only the opinion of Grace and a few neighbours and gives no independent data", "It does not say how much the cookers cost or whether families keep using them over time"], 2)

add("Geography: Tourism",
 "Study the policy statement below, which was written by the management of a national park, and then answer all parts of the question.",
 "Source: extract from a management policy of a national park authority, 2021.\n\"To protect the park's lakes and forests, the number of day visitors will be limited to 5,000 per day from next summer. Visitors must book online in advance. Private cars will not be allowed beyond the main car park, and a shuttle bus will carry visitors to trailheads. Income from the booking fee will be spent on path repair and on wardens. Local guides will be given priority for licences to lead groups. We recognise that tourism supports the local economy, and we aim to find a balance between visitors and nature.\"",
 "a national park authority, in a management policy published in 2021", "to inform visitors about the new limits and explain the reasons (accept: to promote sustainable tourism)",
 "a student investigating how tourism can be managed sustainably",
 ["It describes several strategies, including a daily limit of 5,000, advance booking, a shuttle bus and booking fees", "It explains how income will be used to protect the park, on paths and wardens", "It shows concern for the local economy through priority for local guides, which shows a sustainable approach"], 3,
 ["It states a plan and not results, so it cannot show if damage has been reduced", "It is written by the authority, so it presents the policy as positive and does not mention opposition from businesses", "It does not say how the limit of 5,000 was decided, or whether this number is sustainable"], 2)

add("Geography: Climate Change",
 "Read the newspaper extract below, which reports on a flood in a coastal city and the response of local people, and then answer all parts of the question.",
 "Source: extract from a local newspaper, published after a flood.\n\"Heavy rain and a high tide combined on Friday to flood the low-lying district, leaving some 2,400 people without power. The council says that it was the third such flood in six years, with the river rising 1.8 metres above its normal level. The mayor blamed climate change and called for new sea walls, which are expected to cost 60 million dollars. A local trader, whose shop was damaged, said: 'We were told it would not happen again.' Scientists at the nearby university warn that rising sea levels will make such floods more frequent.\"",
 "a local newspaper, in an article published after a flood", "to report on the flood and discuss the causes and responses (accept: to inform residents)",
 "a student investigating how communities respond to the risks of climate change",
 ["It gives specific facts, such as 2,400 people without power, a river 1.8 metres above normal and the third flood in six years", "It presents several perspectives, the council, the mayor, a trader and scientists", "It identifies a possible cause, a combination of rain, high tide and sea-level rise, and a proposed response costing 60 million dollars"], 3,
 ["The mayor's claim that the flood was due to climate change is an opinion and the article does not show evidence", "Newspapers may use a dramatic example, such as the trader's words, to attract readers", "It does not say how the sea walls would be funded or whether they would work"], 2)

for i, a in enumerate(S):
    src(i, *a)
assert len(S) == 20
# word-count check of the source parts
for q in __import__("pp_common").BANK:
    if q["format"] == "H-SOURCES":
        pass
write("pp-integrated-humanities-a.json")
