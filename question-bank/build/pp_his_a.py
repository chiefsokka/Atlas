import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write, BANK

S = "History"


def P(cmd, text, marks, lines, crit, ans):
    assert len(lines) == marks, (text[:40], len(lines), marks)
    return part(cmd, text, marks, [l + " (1)" for l in lines], crit, ans)


def Q1(topic, diff, ctx, a_text, a_lines, a_ans, b_text, b_lines, b_ans, gc=None):
    PP(S, "H-Q1", topic, diff, ctx, [
        P("List", a_text, 2, a_lines, "A", a_ans),
        P("Explain", b_text, 4, b_lines, "A", b_ans)], global_context=gc)


def RES(topic, diff, ctx, parts, gc=None):
    PP(S, "H-RESEARCH", topic, diff, ctx, parts, global_context=gc)


def SRC(topic, diff, ctx, parts, gc=None):
    PP(S, "H-SOURCES", topic, diff, ctx, parts, global_context=gc)


def RQ(text, example, lines=None):
    return P("Formulate", text, 2, lines or [
        "The question is clear and focused on a specific event, group, place or period from the scenario",
        "The question is open (not answerable by yes/no) and can be investigated using historical sources, e.g. " + example], "B", example)

# ---------------- H-Q1 (20) ----------------
Q1("Industrial Revolution", "EASY",
   "In the 1840s, Manchester grew from a market town into a crowded cotton-manufacturing city. Thousands of families moved from the countryside to work in the mills and lived in cramped terraced housing built close to the factories.",
   "List two problems faced by workers who lived in industrial towns such as Manchester.",
   ["Any valid problem, e.g. overcrowded housing; poor sanitation or dirty water; disease outbreaks; air pollution; long working hours; low wages; dangerous machinery",
    "A second, different valid problem from the list above"],
   "e.g. overcrowded housing; disease from poor sanitation",
   "Explain why many mill owners employed children.",
   ["Children could be paid much lower wages than adults, so costs fell",
    "Their small hands and bodies let them clean and repair machinery or work between moving parts",
    "Poor families needed every wage, so parents sent children to work",
    "There were few laws before the 1830s limiting child labour, and children were easy to discipline"],
   "Cheap labour, small size for machines, family poverty, weak regulation")

Q1("World War I", "EASY",
   "By the end of 1914 the armies on the Western Front had dug lines of trenches stretching from the Swiss border to the North Sea. For most of the next four years, neither the Allies nor Germany could make a lasting breakthrough.",
   "List two dangers faced by soldiers living in the trenches.",
   ["Any valid danger, e.g. machine-gun fire; artillery shelling; snipers; poison gas; disease such as trench foot; rats and lice; flooding and mud",
    "A second, different valid danger"],
   "e.g. artillery shelling; trench foot",
   "Explain why the fighting on the Western Front remained a stalemate for so long.",
   ["Machine guns and barbed wire gave defenders a big advantage over attacking infantry",
    "Attackers had to cross open ground (no man's land), so assaults caused huge casualties for little gain",
    "Defenders could use railways to bring reserves quickly to a threatened point, while attackers advanced slowly across shell-damaged ground",
    "Early artillery barrages warned the enemy of an attack, and tanks were too few and unreliable until late in the war"],
   "Defence stronger than attack; heavy casualties; reserves moved faster; weapons not yet able to break lines")

Q1("World War II", "MEDIUM",
   "From September 1940 to May 1941, German aircraft bombed London and other British cities night after night. The government wanted to protect civilians and keep factories working while the attacks continued.",
   "List two measures taken in Britain to protect civilians during the Blitz.",
   ["Any valid measure, e.g. Anderson or Morrison shelters; use of Underground stations as shelters; the blackout; evacuation of children; barrage balloons; air-raid wardens and sirens",
    "A second, different valid measure"],
   "e.g. blackout; evacuation of children to the countryside",
   "Explain why the Blitz failed to force Britain to seek peace.",
   ["Germany hoped heavy bombing would break civilian morale and destroy industry",
    "Instead, shared hardship strengthened community spirit, and the government and press promoted a determined 'carry on' attitude",
    "Factories dispersed, rebuilt quickly and kept producing aircraft and weapons, so production was not crippled",
    "The RAF survived the 1940 air battles, so Germany could not invade and Britain kept fighting"],
   "Morale held; industry recovered; RAF survived so no invasion")

Q1("Cold War", "MEDIUM",
   "Between 1949 and 1961, large numbers of East Germans left for West Berlin and then West Germany. In August 1961 the East German government, with Soviet support, sealed the border in Berlin with barbed wire, later replaced by a concrete wall.",
   "List two reasons why many East Germans chose to move to the West before 1961.",
   ["Any valid reason, e.g. higher living standards or better wages in West Germany; more political freedom; fear of or opposition to communist control; to join family; better career opportunities",
    "A second, different valid reason"],
   "e.g. higher wages in the West; more political freedom",
   "Explain one effect of building the Berlin Wall on East Germany or on relations between the superpowers.",
   ["Identifies a valid effect, e.g. it stopped the loss of skilled workers from East Germany",
    "Develops it with accurate detail, e.g. the East German economy stabilised because people could no longer leave",
    "OR: the USA protested but did not use force, showing it accepted Soviet control of its own sector, reducing the risk of direct war",
    "Links to the wider consequence, e.g. the Wall became a symbol of division that the West used in propaganda"],
   "Stopped emigration and stabilised East Germany; US accepted the division; Wall became a propaganda symbol")

Q1("Civil rights movements", "EASY",
   "In December 1955, Black residents of Montgomery, Alabama, began a boycott of the city's buses after a woman was arrested for refusing to give up her seat to a white passenger. The boycott lasted for over a year.",
   "List two methods used by the boycott organisers to keep the protest going.",
   ["Any valid method, e.g. organised car pools; walking; mass meetings in churches; a court case challenging segregation; fundraising; non-violent discipline",
    "A second, different valid method"],
   "e.g. car pools; mass meetings in churches",
   "Explain why the Montgomery bus boycott succeeded.",
   ["Black passengers were the majority of riders, so the bus company lost a large amount of money",
    "Car pools and walking showed strong organisation and unity, so the protest could last",
    "A legal challenge reached the US Supreme Court, which ruled that bus segregation was unconstitutional",
    "National press attention brought sympathy and support from outside the South"],
   "Economic pressure, organisation, court ruling, media attention")

Q1("Colonialism and independence", "HARD",
   "In 1884-1885 representatives of fourteen European countries and the USA met in Berlin to discuss trade and territory in Africa. No African ruler was invited. Within thirty years almost the whole continent had been divided between European powers.",
   "List two reasons why European powers wanted colonies in Africa.",
   ["Any valid reason, e.g. raw materials such as rubber, gold or cotton; new markets for manufactured goods; national prestige; strategic naval and trade routes; spreading Christianity",
    "A second, different valid reason"],
   "e.g. raw materials; national prestige",
   "Explain how the way Africa was divided in the 1880s contributed to later conflicts.",
   ["Borders were drawn to suit European interests, without consulting African peoples",
    "Some ethnic and language groups were split between colonies",
    "Rival groups were joined inside one colony, so later independent states contained deep divisions",
    "Disputes over these inherited borders and over resources caused tensions between and within states after independence"],
   "Arbitrary borders split or combined groups, leaving long-term tensions")

Q1("French Revolution", "MEDIUM",
   "By 1788 the French government was close to bankruptcy and a poor harvest had pushed up the price of bread. King Louis XVI called a meeting of the Estates-General, which had not met since 1614, to approve new taxes.",
   "List two causes of France's financial crisis before 1789.",
   ["Any valid cause, e.g. the cost of wars, including support for the American Revolution; spending by the royal court; a tax system in which nobles and clergy were largely exempt; poor harvests reducing tax income; high debt interest",
    "A second, different valid cause"],
   "e.g. cost of wars; nobles and clergy exempt from many taxes",
   "Explain how the meeting of the Estates-General in 1789 led to revolution.",
   ["The Third Estate, representing most people, wanted voting by head, but the other estates wanted voting by order, which would outvote it",
    "The deadlock led the Third Estate to declare itself the National Assembly in June 1789",
    "The Tennis Court Oath showed they would not disband until France had a constitution, challenging royal authority",
    "The king's attempt to use troops and dismiss ministers led Parisians to attack the Bastille in July"],
   "Voting dispute -> National Assembly -> Tennis Court Oath -> Bastille")

Q1("Renaissance and exploration", "HARD",
   "Around 1450, a goldsmith in the German city of Mainz developed a printing press using movable metal type. Within fifty years, printing workshops had been set up in hundreds of European towns.",
   "List two kinds of text that were printed in Europe in the fifteenth century.",
   ["Any valid text type, e.g. Bibles; religious works; classical Greek and Roman texts; school textbooks; legal documents; pamphlets; indulgences",
    "A second, different valid text type"],
   "e.g. Bibles; classical texts",
   "Explain how the printing press helped spread Renaissance ideas.",
   ["Books could be produced much faster and more cheaply than copying by hand",
    "Identical copies allowed scholars in different cities to read and compare the same texts",
    "More people could afford books, so literacy and the audience for new ideas grew",
    "Ideas travelled quickly along trade routes between cities, so humanist learning spread across Europe within decades"],
   "Cheaper, faster, identical copies, wider readership, rapid spread")

Q1("Ancient civilisations", "EASY",
   "Ancient Egyptian civilisation developed along the Nile, where the river flooded each summer and then retreated. Most Egyptians lived within a few kilometres of its banks.",
   "List two ways ancient Egyptians used the River Nile.",
   ["Any valid use, e.g. irrigating crops; drinking water; fishing; transport and trade by boat; moving stone for building; papyrus reeds for writing material",
    "A second, different valid use"],
   "e.g. transport by boat; irrigation",
   "Explain why the yearly flood of the Nile was important to Egyptian society.",
   ["The flood left a layer of fertile silt on the fields, so crops grew well",
    "Farmers could produce a surplus of food, which supported people who were not farmers, such as scribes, priests and craftworkers",
    "The predictable timing helped Egyptians develop a calendar and plan farming",
    "The harvest could be measured and taxed, giving rulers wealth to run the state and build monuments"],
   "Fertile silt, surplus, calendar, taxation")

Q1("Partition of India", "HARD",
   "In 1947 British rule in India ended and the subcontinent was divided into two states, India and Pakistan. The boundary lines through Punjab and Bengal were drawn by a commission led by a British lawyer and were published only after independence.",
   "List two reasons why religious tensions increased in India in the 1940s.",
   ["Any valid reason, e.g. the Muslim League's demand for a separate state; fear among minorities of being outnumbered in a united India; communal violence such as in Calcutta in 1946; political competition in the 1945-46 elections; the collapse of talks on power-sharing",
    "A second, different valid reason"],
   "e.g. demand for a separate state; communal violence in 1946",
   "Explain why Partition led to one of the largest forced migrations in history.",
   ["The new border divided the provinces of Punjab and Bengal, leaving millions of people on the 'wrong' side according to their religion",
    "The boundary was announced only after independence, so many people did not know which country they lived in",
    "Fear of violence and rumours of massacres made families flee towards the state where their community was a majority",
    "There were too few soldiers and police to protect the people, so attacks continued and more left"],
   "Border split communities; late announcement; fear and violence; weak protection")

Q1("Social change and technology", "EASY",
   "In the 1840s, telegraph wires began to be strung beside railway lines in Britain and the USA. A message that once took days by post or horse could now be sent between towns in minutes.",
   "List two groups of people who benefited from the telegraph.",
   ["Any valid group, e.g. merchants and businesses; railway companies; newspapers and journalists; governments and armies; the police; ordinary families sending urgent news",
    "A second, different valid group"],
   "e.g. merchants; newspapers",
   "Explain how the telegraph changed the way businesses operated.",
   ["Traders could learn prices in distant markets within minutes, so they could buy and sell at better prices",
    "Orders could be placed and confirmed quickly, so businesses could trade over longer distances",
    "Railway companies used it to control train movements, making timetables safer and more reliable",
    "By the 1860s undersea cables linked Europe and North America, so international trade could be coordinated much faster"],
   "Price information, quick orders, railways, cables")

Q1("Industrial Revolution", "MEDIUM",
   "The first public railway to use steam locomotives for passengers, between Liverpool and Manchester, opened in 1830. By 1850 Britain had thousands of miles of track.",
   "List two industries that grew because of railway building.",
   ["Any valid industry, e.g. iron and steel; coal mining; engineering and locomotive building; construction and brickmaking; timber",
    "A second, different valid industry"],
   "e.g. coal mining; iron and engineering",
   "Explain how railways changed daily life in Britain.",
   ["Faster travel let people move to find work and take day trips, including to seaside resorts",
    "Fresh food such as milk and fish could reach growing towns quickly",
    "Railway companies introduced a standard time across the country, replacing local times",
    "Newspapers, letters and parcels reached all regions faster, so news and goods circulated more widely"],
   "Mobility, food supply, standard time, faster mail and news")

Q1("World War I", "HARD",
   "The Treaty of Versailles was signed in June 1919 between Germany and the Allied powers. Germany was not allowed to take part in the negotiations and had to accept the terms.",
   "List two terms of the Treaty of Versailles that applied to Germany.",
   ["Any valid term, e.g. accepting responsibility for the war (Article 231); paying reparations; army limited to 100 000 men; loss of territory such as Alsace-Lorraine; loss of overseas colonies; demilitarisation of the Rhineland; ban on an air force and conscription",
    "A second, different valid term"],
   "e.g. war guilt clause; army limited to 100 000",
   "Explain why many Germans resented the Treaty of Versailles.",
   ["It was imposed on Germany, which was excluded from the talks, so it was seen as a 'diktat'",
    "The war guilt clause blamed Germany alone for the war, which many Germans thought unfair",
    "Reparations and the loss of land and colonies damaged the economy and national pride",
    "Limits on the army were seen as humiliating, and later nationalist politicians used this resentment to gain support"],
   "Imposed; war guilt; economic and territorial losses; humiliation exploited by politicians")

Q1("World War II", "MEDIUM",
   "On 6 and 9 August 1945, the USA dropped atomic bombs on the Japanese cities of Hiroshima and Nagasaki. Japan announced its surrender on 15 August. Leaders in Washington had been advised that an invasion of Japan could cost many lives.",
   "List two reasons given by American leaders for using atomic bombs on Japan.",
   ["Any valid reason, e.g. to end the war quickly; to avoid heavy casualties in an invasion of Japan; Japan had rejected the Potsdam Declaration; to justify the cost of the Manhattan Project; to demonstrate US power, including to the USSR",
    "A second, different valid reason"],
   "e.g. avoid an invasion; end the war quickly",
   "Explain how the use of atomic weapons affected international relations after 1945.",
   ["It showed the USA possessed a devastating new weapon, increasing Soviet fear and suspicion",
    "The USSR developed its own bomb by 1949, starting a nuclear arms race",
    "Both superpowers built larger arsenals, so the idea of deterrence shaped Cold War strategy",
    "Fear of nuclear war led to crises and later arms control talks and treaties"],
   "Arms race; Soviet bomb 1949; deterrence; later arms control")

Q1("Cold War", "EASY",
   "In October 1957 the Soviet Union launched Sputnik, the first artificial satellite. The USA responded by creating NASA in 1958 and spending more on science education. Both superpowers competed to reach new goals in space.",
   "List two achievements of the space race between 1957 and 1969.",
   ["Any valid achievement, e.g. Sputnik 1 (1957); first animal in orbit (1957); Yuri Gagarin as first human in space (1961); first American in orbit (1962); Apollo 11 Moon landing (1969)",
    "A second, different valid achievement"],
   "e.g. Sputnik 1 in 1957; Apollo 11 landing in 1969",
   "Explain why the space race mattered to the United States and the Soviet Union.",
   ["Success in space brought international prestige and was used to show the superiority of each country's political and economic system",
    "Governments used achievements as propaganda to win support at home and among undecided countries",
    "Rockets that carried satellites could also carry nuclear warheads, so space technology had military importance",
    "Failure risked appearing weak, which led governments to invest heavily in science and engineering"],
   "Prestige, propaganda, military link, investment")

Q1("Colonialism and independence", "HARD",
   "In 1947 India and Pakistan became independent from Britain. In 1957 the Gold Coast became Ghana, the first country in sub-Saharan Africa to win independence from British rule. Over the next decade many other colonies followed.",
   "List two methods used by nationalist leaders to challenge colonial rule.",
   ["Any valid method, e.g. forming political parties; strikes and boycotts; non-violent protest or civil disobedience; newspapers and speeches; petitions; mass rallies; negotiations with colonial officials",
    "A second, different valid method"],
   "e.g. strikes and boycotts; forming political parties",
   "Explain why Britain moved towards granting independence to colonies after 1945.",
   ["The Second World War had weakened Britain's economy, so running an empire was costly",
    "Nationalist movements had grown stronger and better organised, and soldiers returning from the war had new skills and expectations",
    "The USA and USSR, and the new United Nations, put pressure on European states to end colonial rule",
    "British leaders concluded it was better to negotiate independence than to fight costly colonial wars"],
   "Weakened economy; stronger nationalism; international pressure; cost of repression")

Q1("Renaissance and exploration", "MEDIUM",
   "In 1498 a Portuguese fleet reached Calicut in India after sailing around the southern tip of Africa. Portugal had been sending expeditions down the African coast for over seventy years.",
   "List two navigation technologies or tools that made long sea voyages possible in the fifteenth century.",
   ["Any valid item, e.g. the magnetic compass; the astrolabe or quadrant; the caravel ship design; portolan charts; improved sails and rudders",
    "A second, different valid item"],
   "e.g. magnetic compass; caravel",
   "Explain why European rulers paid for voyages of exploration.",
   ["Asian spices and silks sold for high prices in Europe, so a direct sea route promised large profits",
    "After the Ottomans took Constantinople in 1453, European states wanted routes that avoided Ottoman and Italian middlemen",
    "Rulers wished to spread Christianity to new lands",
    "Competition between European states for power and prestige encouraged them to claim new territories"],
   "Profit from trade; avoiding middlemen; religion; rivalry and prestige")

Q1("Ancient civilisations", "MEDIUM",
   "Around 2500 BCE, the cities of Harappa and Mohenjo-daro in the Indus Valley were laid out on regular street patterns. Excavations show that many houses were built with standard-sized bricks and had their own bathrooms.",
   "List two features of Indus Valley cities that show careful planning.",
   ["Any valid feature, e.g. streets in a grid pattern; covered drains and sewers; standardised brick sizes; public buildings such as the Great Bath and granaries; houses with bathrooms and wells",
    "A second, different valid feature"],
   "e.g. grid streets; covered drains",
   "Explain what the drainage systems of Indus Valley cities suggest about their society.",
   ["Building drains across a whole city suggests some central authority able to plan and organise labour",
    "Standard brick sizes and similar layouts suggest agreed rules or standards across cities",
    "The systems suggest concern for public health and cleanliness",
    "They suggest engineering knowledge and enough wealth and resources to build and maintain public works"],
   "Central planning, standards, health concern, engineering skill")

Q1("Civil rights movements", "HARD",
   "On 21 March 1960 police in the township of Sharpeville, South Africa, opened fire on a crowd protesting against the pass laws, which controlled where Black South Africans could live and work. Sixty-nine people were killed.",
   "List two laws or policies of apartheid South Africa.",
   ["Any valid law or policy, e.g. Population Registration Act 1950; Group Areas Act 1950; pass laws; Bantu Education Act 1953; Separate Amenities Act 1953; the homelands policy",
    "A second, different valid law or policy"],
   "e.g. Group Areas Act; pass laws",
   "Explain how the Sharpeville massacre affected the struggle against apartheid.",
   ["It caused international condemnation, including a United Nations Security Council resolution criticising South Africa",
    "The government banned the ANC and PAC, removing legal ways to protest",
    "Many activists concluded peaceful protest was no longer possible, and the ANC formed Umkhonto we Sizwe, an armed wing, in 1961",
    "It increased foreign pressure, including boycotts and later sanctions, on the South African government"],
   "Condemnation; banning of ANC and PAC; shift to armed struggle; foreign pressure")

Q1("French Revolution", "EASY",
   "In August 1789 the National Assembly of France approved the Declaration of the Rights of Man and of the Citizen. It was printed and read aloud across the country.",
   "List two rights or principles set out in the Declaration of the Rights of Man and of the Citizen.",
   ["Any valid right, e.g. liberty; equality before the law; property; security; resistance to oppression; freedom of speech and opinion; freedom of religion (within the law)",
    "A second, different valid right"],
   "e.g. equality before the law; freedom of speech",
   "Explain how the Declaration challenged the old system of government in France.",
   ["It said all men were equal before the law, which challenged the special privileges of the nobility and clergy",
    "It said sovereignty belonged to the nation, not to the king, challenging absolute monarchy",
    "It said public jobs should be open to all based on ability, not birth",
    "It said taxes should be shared according to means, challenging the unfair tax exemptions of the privileged"],
   "Equality, national sovereignty, careers open to talent, fair taxation")

# ---------------- H-RESEARCH (20) ----------------
def JUST(text, lines, ans):
    return P("Justify", text, 4, lines, "B", ans)


def SRCID(text, marks, lines, ans):
    return P("Identify", text, marks, lines, "B", ans)


def HOW(text, marks, lines, ans):
    return P("Explain", text, marks, lines, "B", ans)


def CHAL(text, ans):
    return P("Outline", text, 2, ["Identifies a valid challenge linked to the investigation",
                                  "Gives a brief, relevant account of why it makes the research harder"], "B", ans)


RES("Industrial Revolution", "EASY",
    "Statement of inquiry: Technological innovation can transform where and how people live and work. Amira is studying how the opening of large cotton mills changed the Lancashire town of Preston in the early 1800s, including its population, housing and the daily lives of its workers.",
    [RQ("Formulate a clear and focused research question that Amira could use to investigate this statement of inquiry.",
        "How did the opening of cotton mills change housing and working life for families in Preston between 1800 and 1850?"),
     JUST("Justify the relevance of your research question to the statement of inquiry.",
          ["Links the question to the statement of inquiry by showing that mills were a new technology that changed work",
           "Explains that Preston's housing and work patterns changed as people moved to the town",
           "Explains that the question helps show wider effects of industrialisation on society",
           "Uses specific detail from the scenario, e.g. population, housing or daily life of workers"],
          "Mills were new technology that changed where people lived (towns) and how they worked (factory shifts)")])

RES("World War I", "MEDIUM",
    "Statement of inquiry: Governments use propaganda to shape how citizens understand war. Leo's class is building a museum exhibit about the posters used to encourage men in Britain to enlist as volunteers in 1914 and 1915, before conscription began in 1916.",
    [RQ("Formulate a clear and focused research question for Leo's exhibit.",
        "How effectively did British recruitment posters persuade men to volunteer between 1914 and 1915?"),
     JUST("Justify the relevance of your research question to the statement of inquiry.",
          ["Links the question to propaganda shaping how citizens understand war",
           "Explains that posters were a main way the government spoke to the public before mass media such as television",
           "Explains that the question helps show how war was presented, e.g. as a duty or an adventure",
           "Explains the value of the topic for understanding why so many men volunteered"],
          "Posters were a direct tool of persuasion; they show the messages used to encourage enlistment"),
     CHAL("Outline one challenge Leo might face when investigating how effective the posters were.",
          "Hard to prove that a poster, rather than other pressures, persuaded a man to enlist; surviving posters show what was intended, not what people felt")])

RES("World War II", "HARD",
    "Statement of inquiry: War can change the roles that people are expected to play in society. Priya plans to record interviews with elderly relatives who worked in factories in Britain during the Second World War, and to compare their stories with other evidence.",
    [RQ("Formulate a clear and focused research question for Priya's project.",
        "To what extent did factory work during the Second World War change the roles of women in Britain?"),
     JUST("Justify the relevance of your research question to the statement of inquiry.",
          ["Links the question to roles of people changing because of war",
           "Explains that many women took jobs previously held by men, so the shift was large",
           "Explains that the question allows evaluation of whether changes were lasting or temporary after 1945",
           "Explains that interviews give personal perspectives on this change"],
          "War created labour shortages so women entered new jobs; the question asks how far roles really changed"),
     SRCID("Identify one secondary source Priya could use to find background information on women's work in wartime Britain.", 1,
           ["A valid secondary source, e.g. a history textbook; an academic book or article; a museum website; a documentary"],
           "e.g. a history textbook on the British home front"),
     HOW("Explain how this secondary source would help Priya answer her research question.", 3,
         ["Identifies what the source provides, e.g. an overview of the number of women in war work",
          "Links this to the question, e.g. gives context against which to compare her relatives' stories",
          "Develops, e.g. historians' analysis can show whether roles changed permanently after the war"],
         "Provides context, statistics and analysis to compare with personal memories")])

RES("Cold War", "MEDIUM",
    "Statement of inquiry: Rivalry between powers can bring the world close to conflict without direct war. In October 1962 the United States discovered Soviet missile sites being built in Cuba. After thirteen tense days the crisis ended. Tomas must write a report on how leaders avoided war.",
    [RQ("Formulate a clear and focused research question for Tomas's report.",
        "Why did the United States and the Soviet Union avoid war during the Cuban Missile Crisis of October 1962?"),
     JUST("Justify the relevance of your research question to the statement of inquiry.",
          ["Links the question to rivalry that did not lead to direct war",
           "Explains that both sides had nuclear weapons, so a mistake could have been catastrophic",
           "Explains that studying the choices of leaders shows how crises can be managed",
           "Explains that the question is relevant to understanding later arms-control efforts"],
          "Shows how rival powers stepped back from the brink and why that mattered"),
     SRCID("Identify two primary sources Tomas could use.", 2,
           ["One valid primary source, e.g. letters exchanged between the leaders; government meeting records; a US reconnaissance photograph; a diary of an official",
            "A second, different valid primary source, e.g. speeches; newspapers from 1962; memoirs written by participants"],
           "e.g. letters between the two leaders; US reconnaissance photographs"),
     HOW("Explain how one of these sources would help Tomas answer his research question.", 4,
         ["Identifies the source and what it shows",
          "Links it to why war was avoided, e.g. it shows what each side was willing to offer",
          "Develops with detail, e.g. letters show the agreement that missiles would leave Cuba and the USA would not invade",
          "Explains its usefulness, e.g. it gives direct evidence of leaders' thinking at the time"],
         "e.g. leaders' letters reveal the compromise that ended the crisis")])

RES("Civil rights movements", "EASY",
    "Statement of inquiry: Non-violent protest can force governments to change laws. In March 1965, civil rights marchers set out from Selma, Alabama, to demand the right to vote for Black citizens. Jamal is investigating how these marches led to a change in national law.",
    [RQ("Formulate a clear and focused research question for Jamal's investigation.",
        "How did the 1965 Selma marches help bring about the Voting Rights Act?"),
     JUST("Justify the relevance of your research question to the statement of inquiry.",
          ["Links the question to non-violent protest and law change",
           "Explains that the marches drew national attention to the denial of voting rights",
           "Explains that the Voting Rights Act 1965 was a major legal change",
           "Explains that the question is relevant to later campaigns for rights"],
          "Marches exposed injustice and pressured Congress to pass the Voting Rights Act in 1965"),
     CHAL("Outline one challenge Jamal might face in showing that the marches caused the change in law.",
          "Other factors, such as political pressure, earlier campaigns and the President's decisions, also influenced the law, so it is hard to isolate the effect of the marches")])

RES("Colonialism and independence", "MEDIUM",
    "Statement of inquiry: Colonial rulers often organised economies for their own benefit. Fatima is investigating how British trade policies affected Indian handloom weavers in Bengal during the 1800s, when machine-made cloth from Lancashire was increasingly sold in India.",
    [RQ("Formulate a clear and focused research question for Fatima's investigation.",
        "How did British trade policies affect the livelihoods of Bengal's handloom weavers in the 1800s?"),
     JUST("Justify the relevance of your research question to the statement of inquiry.",
          ["Links to colonial economies serving the ruler's interests",
           "Explains that cheap imported cloth competed with local products",
           "Explains that weavers lost income, showing human impact of the policies",
           "Explains that the question shows long-term effects on India's economy and later independence demands"],
          "Shows how trade rules favoured British manufacturers and harmed local weavers"),
     SRCID("Identify one primary source Fatima could use.", 1,
           ["A valid primary source, e.g. East India Company trade records; customs statistics; official reports of the period; letters or accounts by weavers or merchants; newspapers"],
           "e.g. customs records of cloth exports and imports"),
     HOW("Explain how this source would help Fatima answer her research question.", 3,
         ["Identifies what the source records",
          "Links to the question, e.g. falling exports of Indian cloth and rising imports of British cloth over time",
          "Develops, e.g. gives evidence of scale and timing of the change"],
         "Records show the change in trade over time and so help prove the effect"),
     CHAL("Outline one challenge in using this source.",
          "Records were kept by the colonial authorities, so may leave out the weavers' own experiences or be incomplete")])

RES("French Revolution", "HARD",
    "Statement of inquiry: People can act together to demand change when their basic needs are not met. On 5 October 1789, thousands of Parisian women marched to the palace at Versailles to demand bread. By the next day the royal family had been brought to Paris. Sana is investigating this event.",
    [RQ("Formulate a clear and focused research question for Sana's investigation.",
        "To what extent did bread shortages cause the women's march on Versailles in October 1789?"),
     JUST("Justify the relevance of your research question to the statement of inquiry.",
          ["Links the question to groups acting together when needs are unmet",
           "Explains that bread was the main food of ordinary people, so shortages caused anger",
           "Explains that the march changed the balance of power by moving the king to Paris",
           "Explains that the question separates economic causes from political causes"],
          "Food shortage drove collective action, which then had major political effects"),
     SRCID("Identify two sources Sana could use, one primary and one secondary.", 2,
           ["A valid primary source, e.g. an eyewitness account; a newspaper from October 1789; a petition or political pamphlet; a contemporary print",
            "A valid secondary source, e.g. a history book or academic article about the French Revolution"],
           "e.g. a newspaper from 1789 and a history book"),
     CHAL("Outline one challenge in using eyewitness accounts of the march.",
          "Accounts were often written by people who supported or opposed the revolution, so they may exaggerate or leave out details")])

RES("Renaissance and exploration", "EASY",
    "Statement of inquiry: Wealthy patrons can shape the culture of a city. In the 1400s the Medici family, who were bankers, were the most powerful family in Florence. They paid artists, architects and scholars to produce paintings, buildings and books. Ibrahim wants to investigate their influence.",
    [RQ("Formulate a clear and focused research question for Ibrahim's investigation.",
        "How did the Medici family's support for artists and scholars shape the culture of Florence in the 1400s?"),
     JUST("Justify the relevance of your research question to the statement of inquiry.",
          ["Links to patrons shaping a city's culture",
           "Explains that the Medici's money allowed artists to create major works",
           "Explains that Florence became a centre of Renaissance learning as a result",
           "Explains that the question helps explain why the Renaissance began in particular places"],
          "Patronage funded art and learning, making Florence a Renaissance centre")])

RES("Ancient civilisations", "MEDIUM",
    "Statement of inquiry: Geography shapes how early civilisations organise their societies. The Sumerian city-states of Mesopotamia, such as Ur and Uruk, grew between the Tigris and Euphrates rivers, where floods were unpredictable and rainfall was low. Hana is investigating how people there managed water.",
    [RQ("Formulate a clear and focused research question for Hana's investigation.",
        "How did the need to control river water shape the way the Sumerian city-states were governed?"),
     JUST("Justify the relevance of your research question to the statement of inquiry.",
          ["Links to geography shaping social organisation",
           "Explains that irrigation canals needed organised labour and rules",
           "Explains that this encouraged rulers, officials and record-keeping such as writing",
           "Explains that the question helps explain why cities developed in this region"],
          "Managing unpredictable rivers required cooperation and authority, shaping government"),
     SRCID("Identify one source from the period that could help Hana.", 1,
           ["A valid source, e.g. a cuneiform clay tablet recording irrigation or grain; a legal text; archaeological remains of canals; a king's inscription"],
           "e.g. cuneiform tablets recording canal work"),
     HOW("Explain how this source would help Hana answer her research question.", 3,
         ["Identifies what the source shows",
          "Links to water management, e.g. who organised the work",
          "Develops, e.g. shows rules or officials in charge of canals, supporting the idea of central control"],
         "Tablets show organised administration of water and labour")])

RES("Partition of India", "HARD",
    "Statement of inquiry: Decisions made quickly can have lasting consequences for ordinary people. In 1947 the border between India and Pakistan was drawn in about five weeks. Oral history projects have since recorded memories from people who lived through Partition. Nadia wants to investigate this period using these records.",
    [RQ("Formulate a clear and focused research question for Nadia's investigation.",
        "How did the speed of the 1947 boundary decisions affect families living in Punjab?"),
     JUST("Justify the relevance of your research question to the statement of inquiry.",
          ["Links to quick decisions and lasting consequences",
           "Explains that many people did not know on which side of the border they lived until after independence",
           "Explains that this contributed to displacement, violence and separation of families",
           "Explains that the effects are still felt in memory, politics and relations between the two states"],
          "Rushed decisions left millions displaced; effects continue today"),
     SRCID("Identify one primary source Nadia could use.", 1,
           ["A valid primary source, e.g. an oral history interview; a letter or diary; a 1947 newspaper; official reports; a photograph from 1947"],
           "e.g. a recorded interview with a survivor"),
     HOW("Explain how this source would help Nadia answer her research question.", 3,
         ["Identifies what the source gives, e.g. a personal account of leaving home",
          "Links to the question, e.g. shows how people experienced the sudden change of borders",
          "Develops, e.g. offers details of fear, loss and journeys that official documents lack"],
         "Gives first-hand human experience"),
     CHAL("Outline one challenge in using oral history for this investigation.",
          "Memories recorded decades later may be inaccurate or influenced by later events, and each person tells only their own story")])

RES("Social change and technology", "MEDIUM",
    "Statement of inquiry: New communication technologies change how quickly ideas and entertainment reach ordinary people. During the 1930s, millions of families in Britain and the USA bought radio sets and listened to news, music and speeches at home. Chen is investigating how radio changed daily life.",
    [RQ("Formulate a clear and focused research question for Chen's investigation.",
        "How did the spread of home radio change the way people in Britain received news and entertainment in the 1930s?"),
     JUST("Justify the relevance of your research question to the statement of inquiry.",
          ["Links to communication technology changing how ideas and entertainment spread",
           "Explains that radio reached homes directly, including people who read little",
           "Explains that governments and broadcasters could address a whole nation at once",
           "Explains that the question helps understand later developments such as television"],
          "Radio created shared national audiences and changed how news and leisure were consumed"),
     CHAL("Outline one challenge Chen might face when investigating how people used radio at home.",
          "Few broadcasts were recorded and listeners rarely wrote down their habits, so evidence about ordinary listening is limited")])

RES("Industrial Revolution", "HARD",
    "Statement of inquiry: Economic change affects groups in society differently. Between 1811 and 1816, groups of textile workers in Nottinghamshire and other parts of northern England broke machines in mills and workshops. The government sent soldiers and later made machine-breaking punishable by death. Eli is investigating the reasons for the unrest.",
    [RQ("Formulate a clear and focused research question for Eli's investigation.",
        "Why did textile workers in the English Midlands and North break machines between 1811 and 1816?"),
     JUST("Justify the relevance of your research question to the statement of inquiry.",
          ["Links to economic change affecting groups differently, since skilled workers lost out while owners gained",
           "Explains that machines let employers cut wages or use unskilled workers",
           "Explains that protest and government response show conflict between workers and the state",
           "Explains that the question helps understand later labour movements"],
          "Mechanisation helped owners but threatened skilled workers' jobs and wages"),
     SRCID("Identify two sources Eli could use to find out what workers and officials said at the time.", 2,
           ["One valid source, e.g. letters from workers or threatening notices; government records or reports",
            "A second valid source, e.g. newspaper reports; court records of trials; parliamentary debates"],
           "e.g. court records and newspaper reports"),
     HOW("Explain how one of these sources would help Eli answer his research question.", 4,
         ["Identifies the source and its content",
          "Links to reasons for unrest, e.g. what the workers or officials said about wages or machines",
          "Develops with detail, e.g. court records list who was accused and what harm was done",
          "Explains its usefulness, e.g. gives evidence from the time, close to the events"],
         "Contemporary records show motives and official reactions")])

RES("World War I", "MEDIUM",
    "Statement of inquiry: Imperial wars involve people from far beyond the battlefield. More than one million soldiers from British-ruled India served overseas during the First World War, in France, the Middle East and East Africa. Kavya is investigating their experiences.",
    [RQ("Formulate a clear and focused research question for Kavya's investigation.",
        "What roles did Indian soldiers play in the British war effort on the Western Front between 1914 and 1915?"),
     JUST("Justify the relevance of your research question to the statement of inquiry.",
          ["Links to a war involving people from far away",
           "Explains that Indian soldiers reached France early in the war and fought in major battles",
           "Explains that their contribution was long under-recognised in popular memory",
           "Explains the effect on views of empire and later nationalist demands"],
          "Indian troops were vital to Britain's war effort but often overlooked"),
     SRCID("Identify one primary source Kavya could use.", 1,
           ["A valid primary source, e.g. letters written by Indian soldiers; army records; photographs; hospital records; newspapers"],
           "e.g. letters written by Indian soldiers"),
     CHAL("Outline one challenge in using letters written by soldiers.",
          "Letters were read by army censors, so soldiers may have left out their true feelings or the details of hardship")])

RES("World War II", "EASY",
    "Statement of inquiry: Governments may limit citizens' rights during wartime. In February 1942, the US government ordered about 120 000 people of Japanese ancestry, most of them US citizens, to leave the west coast and live in camps. Sofia is researching why this decision was made.",
    [RQ("Formulate a clear and focused research question for Sofia's research.",
        "Why did the US government place Japanese Americans in camps in 1942?"),
     JUST("Justify the relevance of your research question to the statement of inquiry.",
          ["Links to a government limiting rights in wartime",
           "Explains that the people affected were citizens, so rights were taken from them",
           "Explains that fear after the attack on Pearl Harbor played a role, as did prejudice",
           "Explains that the question raises issues about balancing security and freedom today"],
          "Shows the tension between national security and civil rights")])

RES("Cold War", "HARD",
    "Statement of inquiry: Media coverage can influence public opinion about war. From 1965, American combat troops fought in Vietnam, and television crews filmed the war and showed it to audiences at home. Amir is investigating how the coverage changed American opinion about the war.",
    [RQ("Formulate a clear and focused research question for Amir's investigation.",
        "To what extent did television coverage of the Vietnam War change American public opinion between 1965 and 1968?"),
     JUST("Justify the relevance of your research question to the statement of inquiry.",
          ["Links to media influencing opinion about war",
           "Explains that television brought images of combat into homes in a new way",
           "Explains that events such as the 1968 Tet Offensive appeared to contradict official optimism",
           "Explains that the question is relevant to debates about the role of the media in war today"],
          "Television coverage may have changed views by showing the reality of war"),
     SRCID("Identify one source Amir could use to find out about public opinion at the time.", 1,
           ["A valid source, e.g. opinion polls from the 1960s; newspaper editorials; letters to newspapers; protest posters; interviews with people from the period"],
           "e.g. opinion poll results from 1965-1968"),
     HOW("Explain how this source would help Amir answer his research question.", 3,
         ["Identifies what the source shows",
          "Links to the question, e.g. changes in support for the war over time",
          "Develops, e.g. comparing the timing of changes with major broadcasts to judge the effect of coverage"],
         "Polls track opinion over time and can be compared with key events")])

RES("Civil rights movements", "MEDIUM",
    "Statement of inquiry: Groups denied political rights use different tactics to win them. In Britain in the early 1900s, some women campaigned for the vote using peaceful petitions and meetings, while others, known as suffragettes, used protests that sometimes broke the law. Zara is comparing the two approaches.",
    [RQ("Formulate a clear and focused research question for Zara's comparison.",
        "How effective were militant tactics compared with peaceful methods in winning votes for women in Britain before 1914?"),
     JUST("Justify the relevance of your research question to the statement of inquiry.",
          ["Links to groups using different tactics for political rights",
           "Explains that the two approaches reached different audiences and had different results",
           "Explains that comparing them helps judge which methods build support or lose it",
           "Explains that the question is relevant to later campaigns for rights"],
          "Compares tactics to understand which helped win the vote"),
     CHAL("Outline one challenge Zara might face when judging which tactic was more effective.",
          "Both approaches happened at the same time, so it is hard to separate their effects; the war in 1914 also changed attitudes")])

RES("Colonialism and independence", "HARD",
    "Statement of inquiry: Independence struggles can be shaped by the presence of settlers from the ruling country. Between 1954 and 1962 Algerians fought a war against French rule. About one million people of European origin lived in Algeria, which France treated as part of France itself. Rayan is researching why the war was so violent.",
    [RQ("Formulate a clear and focused research question for Rayan's research.",
        "How did the large settler population in Algeria influence the course of the war of independence from 1954 to 1962?"),
     JUST("Justify the relevance of your research question to the statement of inquiry.",
          ["Links to settlers shaping an independence struggle",
           "Explains that settlers had strong economic and political interests and opposed change",
           "Explains that France treated Algeria as part of France, so giving it up was difficult",
           "Explains that the question helps compare Algeria with colonies with few settlers"],
          "Settlers made compromise harder and increased the violence"),
     SRCID("Identify two sources Rayan could use, one from each side of the conflict.", 2,
           ["A valid source from the Algerian nationalist side, e.g. statements of the FLN; nationalist newspapers; testimonies of Algerian participants",
            "A valid source from the French or settler side, e.g. French government statements; settler newspapers; military reports"],
           "e.g. FLN statements and French government reports"),
     HOW("Explain how comparing these two sources would help Rayan answer his research question.", 4,
         ["Identifies what each source shows",
          "Links each to the research question, e.g. different views of whether Algeria was part of France",
          "Develops, e.g. shows the arguments each side used to justify its actions",
          "Explains the benefit of comparing, e.g. gives a balanced view and reveals bias"],
         "Two perspectives allow comparison and highlight bias")])

RES("Renaissance and exploration", "EASY",
    "Statement of inquiry: Exploration led to the exchange of goods, ideas and diseases between continents. After 1492, crops such as potatoes and maize were taken from the Americas to Europe, while horses, wheat and smallpox were taken to the Americas. Luca is investigating this exchange.",
    [RQ("Formulate a clear and focused research question for Luca's investigation.",
        "How did the movement of crops and diseases between the Americas and Europe after 1492 affect people on both continents?"),
     JUST("Justify the relevance of your research question to the statement of inquiry.",
          ["Links to exchange of goods and diseases between continents",
           "Explains that new crops changed diets and population in Europe",
           "Explains that diseases such as smallpox caused huge population loss in the Americas",
           "Explains that the exchange changed the world and still shapes diets and health today"],
          "Exchange had positive and harmful effects on both sides"),
     SRCID("Identify one source Luca could use to learn about the spread of crops.", 1,
           ["A valid source, e.g. a historian's book on the Columbian Exchange; a trade record; an explorer's journal; a botanist's report from the period"],
           "e.g. a history book on the Columbian Exchange"),
     CHAL("Outline one challenge in finding evidence about the effects of disease.",
          "Few written records exist from Indigenous peoples of the Americas at the time, and accounts by Europeans may be inaccurate or biased")])

RES("Ancient civilisations", "EASY",
    "Statement of inquiry: Empires use infrastructure to maintain control. After invading Britain in AD 43, Roman soldiers built straight, paved roads linking forts and towns. Marcus is investigating why the Romans built roads in Britain.",
    [RQ("Formulate a clear and focused research question for Marcus's investigation.",
        "How did the road network help Rome to control Britain after AD 43?"),
     JUST("Justify the relevance of your research question to the statement of inquiry.",
          ["Links to infrastructure and imperial control",
           "Explains that roads allowed rapid movement of troops to suppress rebellions",
           "Explains that roads also supported trade and communication across the province",
           "Explains that the question helps understand how large empires were governed"],
          "Roads let the army move quickly and linked the province"),
     CHAL("Outline one challenge in investigating Roman roads.",
          "Roman writers focused on military affairs and few records describe the roads' construction, so historians rely on archaeology which is incomplete")])

RES("Ancient civilisations", "EASY",
    "Statement of inquiry: Trade routes spread goods and beliefs between civilisations. During the Han dynasty (206 BCE-220 CE), caravans carried silk from China across Central Asia towards the Roman world. Buddhism also travelled along these routes into China. Mei is researching the effects of this trade.",
    [RQ("Formulate a clear and focused research question for Mei's research.",
        "How did the Silk Road affect China's economy and religious life during the Han dynasty?"),
     JUST("Justify the relevance of your research question to the statement of inquiry.",
          ["Links to trade spreading goods and beliefs",
           "Explains that silk trade brought wealth and contact with distant peoples",
           "Explains that Buddhism spread into China along trade routes",
           "Explains that the question shows how trade connects societies"],
          "Trade brought goods and beliefs, which changed economy and religion"),
     SRCID("Identify one source Mei could use to find out about Silk Road trade.", 1,
           ["A valid source, e.g. Chinese court records of the Han period; archaeological finds of silk or coins along the route; a historian's book; a map of trade routes"],
           "e.g. archaeological finds of silk in Central Asia"),
     HOW("Explain how this source would help Mei answer her research question.", 3,
         ["Identifies what the source shows",
          "Links to the question, e.g. proves that goods travelled long distances",
          "Develops, e.g. the location of finds shows the route and the scale of the trade"],
         "Finds show where goods travelled")])

# ---------------- H-SOURCES (20) ----------------
def ORI(src, line, ans):
    return P("State", f"State the origin of {src}.", 1, [line], "D", ans)


def PUR(src, line, ans):
    return P("State", f"State the purpose of {src}.", 1, [line], "D", ans)


def VAL(src, inv, lines, ans):
    return P("Explain", f"Explain one value of {src} for an investigation into {inv}.", len(lines), lines, "D", ans)


def LIM(src, lines, ans):
    return P("Explain", f"Explain one limitation of {src} for this investigation.", len(lines), lines, "D", ans)


def vl(*pts):
    return list(pts)


def srcblock(title, body, check=True):
    n = len(body.split())
    if check:
        assert 85 <= n <= 145, (title, n)
    print("  src words", n, title[:40])
    return title + "\n" + body.strip()


_LEADS = ["Your class is studying {inv}", "A museum curator is preparing a display about {inv}", "A student is writing an essay on {inv}", "A group of historians is gathering evidence about {inv}", "You are researching {inv}", "A history teacher asks pupils to use evidence to investigate {inv}", "A school archive project is looking at {inv}"]


def stem(inv, *blocks):
    return _LEADS[len(BANK) % len(_LEADS)].format(inv=inv.rstrip(".")) + ". Read the source" + ("s" if len(blocks) > 1 else "") + " below and answer the questions that follow.\n\n" + "\n\n".join(blocks)


A1 = srcblock("Source A: extract from the diary of a mill worker in Manchester, 1842 (adapted)",
 "Monday. Up at five and at the mill gate before the bell. The room is hot and thick with cotton dust, and I cough most nights now. We work until half past seven in the evening with only an hour for dinner, which I eat standing by my frame. The overlooker fined Tom sixpence today for being late, which is a good part of what he earns in a day. Mother says I should be glad of the work, for there are many without any. On Sunday I will sleep until the church bells ring, and then walk with Jane along the canal, if the rain keeps off. I wish there were more hours of light in a week that belonged to me.")
SRC("Industrial Revolution", "EASY", stem("the working conditions of cotton mill workers in the 1840s.", A1), [
    ORI("Source A", "A diary written by a mill worker in Manchester in 1842 (accept: a personal or primary source by a factory worker)", "Diary of a Manchester mill worker, 1842"),
    PUR("Source A", "To record the writer's private daily experiences and feelings (accept: personal record, not written for publication)", "Private record of daily life"),
    VAL("Source A", "the working conditions of cotton mill workers in the 1840s",
        vl("Identifies a valid value, e.g. it is a first-hand account from someone who worked in a mill",
           "Supports with detail from the source, e.g. starts at five and finishes at half past seven, with only an hour for dinner",
           "Explains how this helps the investigation, e.g. gives concrete evidence of long hours, dust and fines that official figures may not show"),
        "First-hand detail of hours, dust and fines"),
    LIM("Source A",
        vl("Identifies a valid limitation, e.g. it reflects one worker's experience in one mill",
           "Supports with detail, e.g. the writer is a single person and complains about fines and hours",
           "Explains why this matters, e.g. conditions varied between mills, so the source cannot show how typical they were"),
        "Only one worker's view; may not be typical")])

A2 = srcblock("Source A: extract from a letter written by a British soldier to his sister, 28 December 1914 (adapted)",
 "You will hardly believe what happened on Christmas morning. After a night of frost and singing from both lines, some of the Germans climbed out of their trench waving their arms and shouting greetings. At first we thought it was a trick. Then a few of our men went out and we met in the middle, where we shook hands and swapped cigarettes and buttons. We helped to bury the dead who had lain between the lines for days. By afternoon some men were kicking a ball about. Our officers were not pleased and we were ordered back by dusk. I do not think it will happen again, but I shall never forget it.")
SRC("World War I", "EASY", stem("the attitudes of ordinary soldiers towards the enemy in the first months of the First World War.", A2), [
    ORI("Source A", "A letter written by a British soldier to his sister on 28 December 1914", "Soldier's letter to his sister, 28 Dec 1914"),
    PUR("Source A", "To tell his sister about an unusual event he had experienced (accept: to inform or share news with his family)", "To tell his sister about the Christmas truce"),
    VAL("Source A", "the attitudes of ordinary soldiers towards the enemy",
        vl("Identifies a valid value, e.g. it was written by a participant only days after the event",
           "Supports with detail, e.g. men shook hands, swapped cigarettes and buried the dead together"),
        "Close to the event; shows friendly contact"),
    LIM("Source A",
        vl("Identifies a valid limitation, e.g. it describes one place and one soldier's view",
           "Explains why this matters, e.g. the truce did not occur all along the line and many soldiers continued fighting, so attitudes cannot be generalised"),
        "Only one soldier, one sector")])

A3 = srcblock("Source A: text of a recruitment poster issued in a British town, 1915 (adapted)",
 "YOUR TOWN NEEDS YOU. The men of this district have already joined the Pals' Battalion and are training together, so that friends and workmates may serve side by side. Clerks, miners, shop assistants and farm workers are all welcome. Good pay will be provided for your family while you are away. Enlist at the Town Hall today, and be proud to say you stood with your neighbours when your country called. Do not wait to be asked twice. The battalion leaves for training camp at the end of the month, and every day of delay means a place filled by another man. GOD SAVE THE KING.")
SRC("World War I", "EASY", stem("the methods used in Britain in 1914-1915 to persuade men to volunteer for the army.", A3), [
    ORI("Source A", "A recruitment poster issued in a British town in 1915", "Recruitment poster, British town, 1915"),
    PUR("Source A", "To persuade men in the town to enlist in the army (accept: to encourage volunteers for the Pals' Battalion)", "To persuade men to enlist"),
    VAL("Source A", "the methods used to persuade men to volunteer",
        vl("Identifies a valid value, e.g. it shows appeals to loyalty and community",
           "Supports with detail, e.g. friends and workmates serve together; pay for families"),
        "Shows local, community-based appeals"),
    LIM("Source A",
        vl("Identifies a valid limitation, e.g. it does not show how many men were actually persuaded",
           "Explains why, e.g. it shows only what recruiters intended, not the effect, and comes from one town"),
        "Does not show effectiveness")])

A4 = srcblock("Source A: extract from a list of grievances drawn up by the inhabitants of a village in central France, March 1789 (adapted)",
 "The inhabitants of this parish humbly ask the King to hear their complaints. They pay the tithe to the Church, the taille to the Crown, dues to their lord and a heavy tax on salt, and after these payments little is left to feed their children. The lord's pigeons and rabbits eat the crops, yet the peasants may not defend their fields. Bad harvests have made bread dearer than they can afford. They ask that taxes be shared by all, including the noble and the clergy, that the dues be reduced, and that deputies from their own order be allowed to speak for them in the Estates-General.")
SRC("French Revolution", "MEDIUM", stem("the causes of discontent among French peasants before the Revolution of 1789.", A4), [
    ORI("Source A", "A list of grievances (cahier) drawn up by the inhabitants of a French village in March 1789", "Village grievance list, March 1789"),
    PUR("Source A", "To present the villagers' complaints and requests to the King and to the deputies going to the Estates-General", "To petition the King"),
    VAL("Source A", "the causes of discontent among French peasants",
        vl("Identifies a valid value, e.g. it records complaints directly from peasants, just before the Revolution",
           "Supports with detail, e.g. tithe, taille, feudal dues, salt tax, damage from game and the high price of bread",
           "Explains how this helps, e.g. shows that taxation and unfairness between estates were widely felt grievances"),
        "Direct list of peasant complaints"),
    LIM("Source A",
        vl("Identifies a valid limitation, e.g. such lists were often drafted with help from local lawyers or copied from model texts",
           "Explains why this matters, e.g. the wording may reflect the helpers' ideas, not the true views of the peasants"),
        "May not reflect peasants' own words")])

A5 = srcblock("Source A: extract from a British newspaper report, 4 June 1940 (adapted)",
 "The evacuation from Dunkirk is complete. Since 26 May, destroyers, ferries, fishing boats and pleasure steamers have crossed the Channel again and again under bombing to bring home the army. More than 300 000 men have been landed safely on British beaches. Many came ashore tired and hungry, yet cheerful, and were greeted with tea and sandwiches at every station. Our soldiers have not been beaten; they have been withdrawn to fight another day. The skill of the Navy and the courage of the small boat crews will be remembered as long as there is an England.")
SRC("World War II", "MEDIUM", stem("how the British public was informed about the Dunkirk evacuation in 1940.", A5), [
    ORI("Source A", "A British newspaper report published on 4 June 1940", "British newspaper, 4 June 1940"),
    PUR("Source A", "To inform the public of the evacuation and to keep up morale (accept: reassure readers)", "To inform and reassure"),
    VAL("Source A", "how the British public was informed about the Dunkirk evacuation",
        vl("Identifies a valid value, e.g. it shows how the press presented the event at the time",
           "Supports with detail, e.g. 'withdrawn to fight another day', praise for the small boat crews",
           "Explains how it helps, e.g. shows how the evacuation was presented as a success that fed a positive public mood"),
        "Shows tone and message of wartime press"),
    LIM("Source A",
        vl("Identifies a valid limitation, e.g. wartime reports were censored and aimed to raise morale",
           "Supports with detail, e.g. it says soldiers were 'not beaten' and omits losses of equipment and men left behind",
           "Explains why this matters, e.g. it presents a defeat as a success, so is not a reliable account of what actually happened"),
        "Censored; focus on morale; omits losses")])

A6 = srcblock("Source A: description of a cartoon published in a US newspaper, 1958 (adapted)",
 "The cartoon shows a large globe balanced on a narrow ledge. On either side stand two giant figures: one labelled 'USA' and one labelled 'USSR'. Each is piling up missiles beside the globe, and each pile is taller than the last. The figures glare at each other and neither looks at the globe, which tilts dangerously towards the edge. In the background, tiny crowds of people look up at the scene, some of them covering their ears. Below the drawing is the caption: 'Whoever stacks the higher pile, the world still has to live next to it.'")
SRC("Cold War", "MEDIUM", stem("public attitudes in the late 1950s towards the nuclear arms race.", A6), [
    ORI("Source A", "A cartoon published in a US newspaper in 1958", "US newspaper cartoon, 1958"),
    PUR("Source A", "To criticise the arms race and warn that it endangers the world (accept: to persuade readers that both superpowers are risking global safety)", "To criticise the arms race"),
    VAL("Source A", "public attitudes towards the nuclear arms race",
        vl("Identifies a valid value, e.g. it shows that some people in the USA were worried about the arms race",
           "Supports with detail, e.g. the globe tilting dangerously and the caption about living next to the missiles"),
        "Shows concern about the arms race"),
    LIM("Source A",
        vl("Identifies a valid limitation, e.g. it is the opinion of one cartoonist and one newspaper",
           "Explains why this matters, e.g. it exaggerates and does not show those who supported nuclear weapons as a deterrent, so it cannot show overall public opinion"),
        "One-sided, exaggerated opinion")])

A7 = srcblock("Source A: extract from a speech by a local civil rights organiser to a church meeting in Birmingham, Alabama, May 1963 (adapted)",
 "Friends, for too long we have been told to wait. We have waited while our children were turned away from the lunch counters and the stores downtown. We have waited for fair jobs and decent schools. Tomorrow our young people will march peacefully to the city centre. They will carry no weapons. They will sing, and they will not strike back, whatever is done to them. The whole nation is watching Birmingham. If we stay together and stay disciplined, they cannot ignore us. We march not out of hatred, but because we believe in justice for every citizen.")
SRC("Civil rights movements", "HARD", stem("the aims and methods of the Birmingham civil rights campaign in 1963.", A7), [
    ORI("Source A", "A speech by a local civil rights organiser to a church meeting in Birmingham, Alabama, in May 1963", "Organiser's speech, Birmingham, May 1963"),
    PUR("Source A", "To encourage and prepare supporters to take part in a peaceful march (accept: to unite and motivate the community)", "To motivate supporters to march peacefully"),
    VAL("Source A", "the aims and methods of the Birmingham campaign",
        vl("Identifies a valid value, e.g. it comes from a local organiser, so shows the campaign's methods from the inside",
           "Supports with detail, e.g. non-violence, no weapons, discipline, and grievances over jobs, schools and stores",
           "Explains how it helps, e.g. shows that organisers deliberately used non-violence to win national attention"),
        "Shows planned non-violence and aims"),
    LIM("Source A",
        vl("Identifies a valid limitation, e.g. it is a persuasive speech aimed at supporters",
           "Supports with detail, e.g. emotional language such as 'justice for every citizen' and 'the whole nation is watching'",
           "Explains why this matters, e.g. it does not show what happened on the day or the views of opponents, so gives only one side"),
        "Persuasive, one-sided, shows intentions not outcomes")])

A8 = srcblock("Source A: extract from the annual report of a British district officer in colonial Kenya, 1928 (adapted)",
 "The collection of hut tax in this district has been satisfactory. The people have in general paid without difficulty, and the amount received exceeds last year's by some eight per cent. Many young men have been persuaded to seek paid employment on European farms and the railway in order to meet the tax, which has had a good effect in teaching habits of regular work. Some complaints have been received from elders regarding the absence of labour at planting time, but these are not considered serious. The district may be regarded as peaceful and progressing steadily.")
SRC("Colonialism and independence", "HARD", stem("how colonial taxation affected African communities in Kenya.", A8), [
    ORI("Source A", "An annual report by a British district officer in colonial Kenya in 1928", "British officer's report, Kenya, 1928"),
    PUR("Source A", "To report to senior officials on how the district was being run (accept: to show that taxation and administration were succeeding)", "To report on tax collection to superiors"),
    VAL("Source A", "how colonial taxation affected African communities",
        vl("Identifies a valid value, e.g. it is an official record by someone who collected the tax",
           "Supports with detail, e.g. young men were pushed to seek paid work on farms and the railway to pay the tax",
           "Explains how this helps, e.g. shows that tax was used to create a labour supply for colonial enterprises"),
        "Official evidence tax forced people into paid labour"),
    LIM("Source A",
        vl("Identifies a valid limitation, e.g. it is written from the colonial officer's point of view",
           "Supports with detail, e.g. complaints from elders are described as 'not serious'; the district is called 'peaceful'",
           "Explains why this matters, e.g. the officer wanted to appear successful, so the effects on Africans may be understated, and no African voices are included"),
        "Colonial viewpoint; downplays African complaints")])

A9 = srcblock("Source A: extract from a school text written by an Egyptian scribe for his pupils, about 1500 BCE (adapted)",
 "Set your heart on becoming a scribe. The scribe is not troubled by heavy labour, nor does he sweat in the sun. See the farmer, who is at his work from dawn to dusk, and who must beg the tax collector to wait when the flood has failed. See the soldier, who marches far on thirsty roads. But the scribe keeps the records of the granary and sits in the shade of the office. He is respected by officials and need not fear want. Write well, my son, and your name will be known to the king's house.")
SRC("Ancient civilisations", "EASY", stem("the status of different occupations in ancient Egyptian society.", A9), [
    ORI("Source A", "A school text written by an Egyptian scribe for his pupils, about 1500 BCE", "Scribe's school text, c. 1500 BCE"),
    PUR("Source A", "To persuade pupils to work hard and become scribes (accept: to encourage young people to enter the profession)", "To encourage pupils to become scribes"),
    VAL("Source A", "the status of different occupations in ancient Egypt",
        vl("Identifies a valid value, e.g. it shows how a literate official viewed other jobs",
           "Supports with detail, e.g. contrasts the scribe's shade and respect with the farmer's labour and the soldier's marches"),
        "Shows scribes' high status and views of other jobs"),
    LIM("Source A",
        vl("Identifies a valid limitation, e.g. the author is a scribe, so is biased in favour of his own profession",
           "Explains why, e.g. he probably exaggerates the hardships of other jobs, so the text cannot show how farmers and soldiers saw their own work"),
        "Biased author exaggerates")])

A10 = srcblock("Source A: extract from an interview recorded in 1998 with a woman who was twelve years old in 1947 (adapted)",
 "We lived in a village near Lahore. In August my father heard that our district would fall inside Pakistan and that families like ours would not be safe. For days people came through the lane carrying bundles on their heads. My mother cried and packed what she could. We left at night on a bullock cart and joined a long line of families walking towards the east. I remember being thirsty and afraid. When we reached the camp, my father kept saying we would go home soon. We never did. I still dream about our courtyard.")
SRC("Partition of India", "HARD", stem("the experiences of ordinary people during the Partition of India in 1947.", A10), [
    ORI("Source A", "An interview recorded in 1998 with a woman who had been twelve years old in 1947", "Oral history interview, 1998"),
    PUR("Source A", "To record and preserve a personal memory of Partition (accept: oral history project)", "To preserve memories of Partition"),
    VAL("Source A", "the experiences of ordinary people during Partition",
        vl("Identifies a valid value, e.g. it gives a first-hand account of an ordinary family's journey",
           "Supports with detail, e.g. leaving at night on a bullock cart, fear and thirst, living in a camp",
           "Explains how it helps, e.g. captures human and emotional details that official records of the new border do not include"),
        "Human detail from a survivor"),
    LIM("Source A",
        vl("Identifies a valid limitation, e.g. it was recorded over fifty years after the events",
           "Supports with detail, e.g. she was a child at the time and relies on memory",
           "Explains why this matters, e.g. memory can fade or be shaped by later events, and one story cannot show the experiences of all communities"),
        "Late memory; one person")])

A11 = srcblock("Source A: extract from a report by a government inspector on housing in a northern industrial town, 1845 (adapted)",
 "In the streets near the mills I found families of six and seven living in a single damp cellar. Many courts have no drains, and household waste lies in open channels until rain washes it into the river, from which the inhabitants draw their drinking water. One privy served some forty people. The death rate among children under five is more than double that of the better streets. I recommend that the Corporation appoint an officer of health, that sewers be laid, and that no cellar be let as a dwelling.")
SRC("Industrial Revolution", "MEDIUM", stem("living conditions in industrial towns in the 1840s.", A11), [
    ORI("Source A", "A report by a government inspector on housing in a northern industrial town, 1845", "Government inspector's report, 1845"),
    PUR("Source A", "To inform the town authorities of the conditions and to recommend reforms (accept: to persuade the Corporation to improve public health)", "To recommend sanitary reform"),
    VAL("Source A", "living conditions in industrial towns",
        vl("Identifies a valid value, e.g. it is an official report based on the inspector's own visit",
           "Supports with detail, e.g. families in cellars, no drains, one privy for forty people, child death rates",
           "Explains how it helps, e.g. gives specific evidence of the link between overcrowding, sanitation and disease"),
        "Detailed official evidence"),
    LIM("Source A",
        vl("Identifies a valid limitation, e.g. the inspector aimed to persuade authorities to act, so may select the worst examples",
           "Supports with detail, e.g. it concentrates on streets 'near the mills' and compares with 'better streets'",
           "Explains why this matters, e.g. it covers one town and may not show conditions everywhere"),
        "Selective; one town; written to persuade")])

A12 = srcblock("Source A: letter from a ten-year-old evacuee to her parents, September 1939 (adapted)",
 "Dear Mum and Dad, I got here on Saturday after a long time on the train. We all had labels on our coats and our gas masks in boxes. Mrs Hart picked me and my friend Joan from the village hall. Now we are in different houses, which I do not like. My room has a big bed and a window that looks onto a field with cows. The food is good but I miss your cooking. Please send my blue jumper and write soon. Mrs Hart says I can post this tomorrow. Do not worry about me. Love from Margaret. P.S. I am trying to be brave.")
SRC("World War II", "EASY", stem("the experiences of children evacuated from British cities in 1939.", A12), [
    ORI("Source A", "A letter written by a ten-year-old evacuee to her parents in September 1939", "Child evacuee's letter, Sept 1939"),
    PUR("Source A", "To tell her parents she had arrived safely and to ask for things from home (accept: to keep in touch with her family)", "To contact her parents"),
    VAL("Source A", "the experiences of evacuated children",
        vl("Identifies a valid value, e.g. it gives a child's own view, written just after evacuation",
           "Supports with detail, e.g. labels and gas masks, separation from her friend, missing her family"),
        "Child's first-hand feelings"),
    LIM("Source A",
        vl("Identifies a valid limitation, e.g. it may have been read or influenced by the host before posting",
           "Explains why this matters, e.g. the child may have left out unhappiness; it is also one child's early experience so cannot show later or other evacuees' experiences"),
        "One child; possibly influenced by host")])

A13 = srcblock("Source A: advertisement for a radio set in a British newspaper, 1926 (adapted)",
 "BRING THE WORLD INTO YOUR HOME. Why sit in silence when the finest music, news and talks can be yours at the turn of a knob? The Everyday Wireless Set is easy to use, needs no special skill, and can be heard by the whole family. Hear the weather forecast, the latest news and concerts from the capital while you sit by your own fire. Households across the country have already joined the wireless age. Pay only a small deposit and the rest in easy weekly sums. Visit your local dealer today.")
SRC("Social change and technology", "MEDIUM", stem("how radio was promoted to the British public in the 1920s.", A13), [
    ORI("Source A", "An advertisement for a radio set published in a British newspaper in 1926", "Newspaper advertisement, 1926"),
    PUR("Source A", "To persuade readers to buy a radio set (accept: to sell the product)", "To sell radio sets"),
    VAL("Source A", "how radio was promoted to the public",
        vl("Identifies a valid value, e.g. it shows the features that sellers believed would attract buyers",
           "Supports with detail, e.g. ease of use, family listening, news and music at home, payment by instalments"),
        "Shows selling points of radio"),
    LIM("Source A",
        vl("Identifies a valid limitation, e.g. it is promotional and exaggerates",
           "Explains why this matters, e.g. it does not show how many people actually bought sets or what they listened to, only what the company wanted readers to think"),
        "Promotional bias")])

A14 = srcblock("Source A: extract from a letter written by a Venetian merchant to his brother in another city, about 1495 (adapted)",
 "Brother, there is a new trade in this city that has surprised us all. In the workshops near the Rialto the printers now make a hundred copies of a book in the time a scribe would copy one. A volume of Virgil costs only a fraction of what a handwritten copy would, and scholars, priests and even shopkeepers are buying them. I have put some of our money into a printer's business, and I advise you to do the same. I think the days of the copyist's pen are ending, and learning will soon be found in every house.")
SRC("Renaissance and exploration", "HARD", stem("the impact of printing on European society in the late fifteenth century.", A14), [
    ORI("Source A", "A letter written by a Venetian merchant to his brother, about 1495", "Merchant's letter, Venice, c. 1495"),
    PUR("Source A", "To inform his brother of the new printing trade and to persuade him to invest (accept: to give business advice)", "To advise his brother to invest in printing"),
    VAL("Source A", "the impact of printing on European society",
        vl("Identifies a valid value, e.g. it is a contemporary account from a person living in a printing city",
           "Supports with detail, e.g. copies produced faster, much cheaper books, buyers from several social groups",
           "Explains how it helps, e.g. shows that printing widened access to learning and had economic as well as cultural effects"),
        "Contemporary evidence of cheaper books and wider readership"),
    LIM("Source A",
        vl("Identifies a valid limitation, e.g. the writer is a merchant with a financial interest",
           "Supports with detail, e.g. he has invested money and urges his brother to do likewise; claims learning will be 'in every house'",
           "Explains why this matters, e.g. he may exaggerate the speed and scale of change, and his letter covers only one city"),
        "Writer biased by profit; exaggeration")])

A15 = srcblock("Source A: extract from a ship's journal kept by a member of a Portuguese fleet, 1498 (adapted)",
 "After many weeks at sea we passed the great cape and sailed north along a coast of green land. At Malindi the local ruler received us kindly and gave us a pilot who knew the winds across the ocean. With his help we crossed in twenty-three days and came in sight of high mountains and the city of Calicut. The merchants there are rich in spices and jewels, and we were told that ships come from as far as Arabia. Our captain presented the king's letters, though the gifts we brought seemed poor to the people of the city.")
SRC("Renaissance and exploration", "MEDIUM", stem("how the Portuguese found a sea route to India in 1498.", A15), [
    ORI("Source A", "A ship's journal kept by a member of a Portuguese fleet in 1498", "Portuguese ship's journal, 1498"),
    PUR("Source A", "To keep a record of the voyage (accept: to report on the expedition for the Portuguese Crown)", "To record the voyage"),
    VAL("Source A", "how the Portuguese found a sea route to India",
        vl("Identifies a valid value, e.g. it is a first-hand account by a member of the expedition",
           "Supports with detail, e.g. passing the cape, the pilot at Malindi who knew the ocean winds, twenty-three days to cross",
           "Explains how it helps, e.g. shows that local knowledge and existing trade networks helped the Portuguese"),
        "First-hand account of route and local help"),
    LIM("Source A",
        vl("Identifies a valid limitation, e.g. it reflects only a Portuguese viewpoint",
           "Supports with detail, e.g. the writer describes Indian merchants and gifts from his own perspective",
           "Explains why this matters, e.g. it does not show how Indian and African peoples viewed the visitors"),
        "Single European perspective")])

A16a = srcblock("Source A: extract from a report in a British newspaper, 12 March 1930 (adapted)",
 "A small party of followers set out this morning from an ashram near Ahmedabad on foot, led by the leader of the Congress movement, who intends to reach the coast and make salt in defiance of the Government's monopoly. The authorities regard the march as a harmless gesture which is unlikely to attract more than a few villagers. The Government has made it clear that the law will be enforced, and no special measures are thought necessary at this stage. A great many officials remain confident that nothing of importance will result.")
A16b = srcblock("Source B: extract from an Indian nationalist newspaper, 6 April 1930 (adapted)",
 "The great march has ended at the sea. For twenty-four days the marchers walked through villages where thousands came out to greet them, and the party swelled steadily along the way. This morning at Dandi the leader bent down and lifted a handful of salt from the shore, breaking the law that forbids Indians from making their own salt. A tax on a thing as common as salt falls hardest on the poorest. The Government may arrest the leaders, but it cannot arrest a whole people. Let every village now follow the example of Dandi.")
SRC("Colonialism and independence", "HARD", stem("the impact of the Salt March of 1930 on British rule in India.", A16a, A16b), [
    ORI("Source A", "A report in a British newspaper dated 12 March 1930", "British newspaper report, 12 March 1930"),
    PUR("Source B", "To celebrate the march and to encourage readers to continue the protest (accept: to support the nationalist cause)", "To encourage more civil disobedience"),
    VAL("Source B", "the impact of the Salt March",
        vl("Identifies a valid value, e.g. it was written at the end of the march by a supporter of the movement",
           "Supports with detail, e.g. thousands greeted the marchers; the party grew; the salt law was broken at Dandi",
           "Explains how it helps, e.g. shows the growing popular support for the movement, which was an important effect of the march"),
        "Shows growing support and symbolic act"),
    LIM("Source A",
        vl("Identifies a valid limitation, e.g. it was written on the first day, before the march had developed",
           "Supports with detail, e.g. it expects only 'a few villagers' and 'nothing of importance'",
           "Explains why this matters, e.g. it predicts rather than records the march's impact, and reflects a British press view that underestimated the movement"),
        "Written at the start; underestimates impact")])

A17a = srcblock("Source A: text from a poster issued by a women's suffrage society, Britain, 1910 (adapted)",
 "WOMEN PAY TAXES; WOMEN SHOULD HAVE A VOICE. A woman who owns a shop, runs a school or works in a mill pays her share to the nation, yet she may not vote for those who spend it. Prisoners cannot vote, and neither can the mother of a family. Is that justice? Join us in a peaceful procession through London on Saturday. Bring your friends and your banners. Wear the colours of our society so that the Government may see how many of us there are. Support the Bill in Parliament.")
A17b = srcblock("Source B: description of a postcard published by an anti-suffrage group, Britain, about 1910 (adapted)",
 "The postcard shows a woman in a hat standing at a polling booth while behind her a kitchen is in disorder: a child cries on the floor, a kettle boils over and a cat sits on the table eating the family's dinner. The caption reads: 'If mother is at the ballot box, who minds the home?' Small print at the bottom of the card gives the name of the society that issued it and invites readers to join its local branch and help defeat the Bill.", check=False)
SRC("Civil rights movements", "HARD", stem("attitudes towards votes for women in Britain around 1910.", A17a, A17b), [
    ORI("Source B", "A postcard published by an anti-suffrage group in Britain, about 1910", "Anti-suffrage postcard, c. 1910"),
    PUR("Source A", "To persuade people that women should have the vote and to attract supporters to a procession (accept: to promote the suffrage campaign)", "To win support for votes for women"),
    VAL("Source B", "attitudes towards votes for women",
        vl("Identifies a valid value, e.g. it shows arguments used by those who opposed women's suffrage",
           "Supports with detail, e.g. the idea that women belong in the home and that voting would cause family neglect"),
        "Shows opponents' arguments"),
    LIM("Source A",
        vl("Identifies a valid limitation, e.g. it is campaign propaganda that presents only one side",
           "Explains why this matters, e.g. it does not show the views of those who opposed suffrage or were undecided, so cannot show attitudes in society as a whole"),
        "Propaganda; only one side")])

A18 = srcblock("Source A: extract from a letter written by a Roman provincial governor to the emperor, about AD 110 (adapted)",
 "Sir, the people of this city have spent a large sum of money on an aqueduct, but the work has been abandoned half-finished and part of it has fallen down. A fresh start would cost still more. I have inspected the site and believe that an engineer from Rome should be sent to judge whether the plan is sound. The city badly needs a reliable water supply: the people suffer in summer and the health of the inhabitants is a matter of concern. I await your instructions.")
SRC("Ancient civilisations", "MEDIUM", stem("how the Roman Empire governed its provinces.", A18), [
    ORI("Source A", "A letter written by a Roman provincial governor to the emperor, about AD 110", "Governor's letter to emperor, c. AD 110"),
    PUR("Source A", "To report a problem with the aqueduct and to ask the emperor for help (accept: to request an engineer)", "To request help from the emperor"),
    VAL("Source A", "how Rome governed its provinces",
        vl("Identifies a valid value, e.g. it shows how a governor communicated with the emperor",
           "Supports with detail, e.g. he asks for an engineer from Rome and waits for instructions",
           "Explains how it helps, e.g. shows that important decisions and expertise were controlled from the centre"),
        "Shows central control and communication"),
    LIM("Source A",
        vl("Identifies a valid limitation, e.g. it deals with only one problem in one province",
           "Supports with detail, e.g. it concerns only a single aqueduct",
           "Explains why this matters, e.g. the governor may have been careful in his tone to the emperor, so it cannot show how governors usually acted across the empire"),
        "One case; deferential tone")])

A19 = srcblock("Source A: description of a photograph taken by a press photographer in Berlin, 15 August 1961 (adapted)",
 "The photograph shows a young East German border guard, rifle slung across his back, caught in mid-leap over a low coil of barbed wire. Behind him, other guards and a police van are visible, and a few onlookers stand on the western side of the street. Only two days earlier the border had been sealed and workers had begun to build a barrier. A caption added by the news agency reads: 'East German guard crosses to the West.' The photograph was printed in newspapers across Western Europe and North America the following day.")
SRC("Cold War", "EASY", stem("reactions in East Berlin and the West to the sealing of the border in August 1961.", A19), [
    ORI("Source A", "A photograph taken by a press photographer in Berlin on 15 August 1961", "Press photograph, Berlin, 15 Aug 1961"),
    PUR("Source A", "To record and report a news event to newspaper readers (accept: to show an escape from East Berlin)", "To report a news event"),
    VAL("Source A", "reactions to the sealing of the border",
        vl("Identifies a valid value, e.g. it is visual evidence taken at the time of the event",
           "Supports with detail, e.g. a guard leaps the barbed wire, suggesting that even those enforcing the border wished to leave"),
        "Visual evidence of an escape"),
    LIM("Source A",
        vl("Identifies a valid limitation, e.g. it shows a single moment of one person",
           "Explains why this matters, e.g. it does not explain his motives or how most East Berliners felt, and was chosen by editors who wanted to show it to a Western audience"),
        "One moment; selective")])

A20 = srcblock("Source A: table of population figures from British censuses (figures rounded, adapted)",
 "City | 1801 | 1851\nManchester | 75 000 | 303 000\nLeeds | 53 000 | 172 000\nBirmingham | 74 000 | 233 000\nNote: from 1801 the government carried out a census every ten years to count the number of people living in each place, in order to help plan taxes and public services.", check=False)
SRC("Industrial Revolution", "EASY", stem("the growth of British cities during the Industrial Revolution.", A20), [
    ORI("Source A", "A table of rounded population figures from British government censuses of 1801 and 1851", "Census table 1801 and 1851"),
    PUR("Source A", "To count the population to help the government plan taxes and services (accept: to record population change)", "To count the population for planning"),
    VAL("Source A", "the growth of British cities",
        vl("Identifies a valid value, e.g. it gives official, comparable numbers for three cities over fifty years",
           "Supports with calculation or detail, e.g. Manchester's population rose about fourfold, from 75 000 to 303 000"),
        "Shows scale of growth, e.g. Manchester x4"),
    LIM("Source A",
        vl("Identifies a valid limitation, e.g. it does not explain why the cities grew",
           "Explains why this matters, e.g. it cannot show whether growth came from migration or births, or what living conditions were like, so other sources are needed"),
        "Gives numbers but not causes or conditions")])

write("pp-history-a.json")
