
# ---------------------------------------------------------------- H-EXTENDED
def _cl(s):
    return re.sub(r"\s*\(\d+\)\s*$", "", s)


def ext(topic, diff, intro, sources, a_text, a_ms, args, prompt, cmd, shape="X", b_text=None, b_ms=None, judge="", ans=""):
    """shape X: (a)4 + (b)20 = 24 ; Y: (a)4 + (b)4 + (c)16 = 24 ; Z: (a)4 + (b)4 + (c)20 = 28"""
    stem = intro + "\n\n" + "\n\n".join(f"Source {L} ({d}): {t}" for L, d, t in sources)
    for L, d, t in sources:
        w = len(t.split())
        if not 75 <= w <= 125:
            print("WORDS", topic, L, w)
    big = 16 if shape == "Y" else 20
    per = 3 if big == 16 else 4
    ms = [f"Argument {i+1} supported by source and own knowledge: {a} ({per})" for i, a in enumerate(args)]
    ms.append("Quality of argument (communicating): clear structure with an introduction, developed paragraphs and a conclusion; accept any valid argument supported by evidence, including different judgements (" + ("2" if big == 16 else "3") + ")")
    ms.append("Quality of argument (communicating): accurate historical terms, dates and names used precisely (2)")
    ms.append("Quality of argument (thinking critically): reaches a clear judgement that weighs the arguments against each other" + (": " + judge if judge else "") + " (3)")
    parts = [part(["Summarise"], a_text, 4, a_ms, "D", "; ".join(_cl(x) for x in a_ms[:2]))]
    if shape in ("Y", "Z"):
        parts.append(part(["Explain"], b_text, 4, b_ms, "D", _cl(b_ms[0])))
    parts.append(part(cmd, prompt, big, ms, "D", ans or ("Judgement supported by: " + "; ".join(a.split(" (")[0][:60] for a in args))))
    PP("History", "H-EXTENDED", topic, diff, stem, parts, sub="Source pack and extended response")


# 21 Roman roads
ext("Ancient civilisations", "MEDIUM",
    "A class is studying how the Roman Empire was governed in the first and second centuries CE, when it stretched from Britain to Syria. Study the sources and answer the questions.",
    [("A", "a modern archaeologist writing in a museum guide, 2015",
      "Roman engineers laid down paved roads that eventually ran for tens of thousands of kilometres. They were built by soldiers, drained with ditches and marked with milestones. Relay stations let official messengers change horses, so urgent news could travel roughly eighty kilometres in a day, far faster than a person on foot. The same roads allowed legions to reach a trouble spot in weeks instead of months. For a ruler in Rome, distance had always been the great enemy of control. The road network shrank that distance."),
     ("B", "a letter from a provincial governor to the emperor, early second century CE (invented for this question)",
      "I have held the courts in six towns this season and the local councillors collected the taxes on time. In each town the leading families asked whether their sons could serve Rome, for they now wear the toga and build baths and theatres as we do. I rarely need the soldiers. When disputes arise, men prefer to come before my court, where the law is the same as in Rome, rather than settle matters by force."),
     ("C", "a modern historian in a textbook, 2008",
      "The empire kept roughly thirty legions, stationed mostly on the frontiers, with auxiliary soldiers recruited from the provinces. Behind the frontier, however, there were very few Roman officials. Local elites ran their own towns, in return for status, protection and the chance of citizenship. Without their cooperation, the roads and the army alone could not have held so large an area.")],
    "Summarise the different views of how Rome kept control of its empire shown in Source A and Source B.",
    ["Source A: roads and fast communication allowed quick messages and troop movement (1)", "Source A: distance was overcome, so rulers could control the provinces from Rome (1)",
     "Source B: control came through cooperation of local elites who adopted Roman ways (1)", "Source B: common law and courts meant that force was rarely needed (1)"],
    ["Roads: Source A on speed of messages and troop movements; own knowledge e.g. the Via Appia, the state post (cursus publicus), legions moving quickly to put down revolts such as Boudicca's in Britain (61 CE)",
     "Army: Source C on legions stationed on the frontiers; own knowledge e.g. Hadrian's Wall, auxiliaries, the army building the roads itself, so the army and roads worked together",
     "Law, citizenship and local elites: Sources B and C show cooperation, Romanisation and few officials; own knowledge e.g. towns' councils, citizenship granted to veterans and later to all free people in 212 CE, the same law and coinage"],
    "Evaluate to what extent the Roman road network was the main reason that the empire could be governed effectively in the first and second centuries CE. Use the sources and your own knowledge.",
    ["Evaluate"], judge="e.g. roads were essential but depended on the army and on willing local elites")

# 22 Indus decline
ext("Ancient civilisations", "HARD",
    "Between about 2600 and 1900 BCE cities such as Mohenjo-daro and Harappa flourished in the Indus Valley, with planned streets, drains and standard weights. After about 1900 BCE many of the cities were gradually abandoned. Study the sources and answer the questions.",
    [("A", "a modern climate scientist reporting on sediment studies, 2012",
      "Samples taken from lake beds and river deposits suggest that the summer monsoon rains weakened over several centuries from about 2200 BCE. Farmers who relied on seasonal floods would have found harvests less reliable. Some river channels in the region also shifted or dried, leaving former river-side settlements far from water. People may have moved eastwards towards the Ganges plains, where rainfall was more dependable."),
     ("B", "a modern archaeologist's article about excavated skeletons, 2016",
      "In the older view, warlike invaders destroyed the cities. Yet the skeletons found at the sites do not show a pattern of massacre, and no burnt layers, weapons or fortified battle sites match such an attack. Instead the evidence suggests slow change: bigger houses, fewer public works, and the end of the sealed stamps once used in trade. The writing of the Indus people has never been deciphered, so many questions remain open."),
     ("C", "a modern economic historian, 2010",
      "Beads, copper and shell goods from the Indus cities reached Mesopotamia by sea and land. After about 1900 BCE, Mesopotamian demand fell and some trade routes changed. Craft workers who depended on this long-distance trade lost their markets, and city life, which relied on exchange of food and goods, became harder to maintain.")],
    "Summarise the different explanations for the decline of the Indus cities given in Source A and Source B.",
    ["Source A: weakening monsoon and shifting rivers made farming less reliable (1)", "Source A: people moved away from the cities to areas with more water (1)",
     "Source B: no evidence of invasion or massacre, so the old invasion theory is doubted (1)", "Source B: decline was slow, with changes in building and trade shown by the end of stamp seals (1)"],
    ["Environmental change: Source A on the weakening monsoon and drying rivers; own knowledge e.g. flood-based farming, shifting of the Ghaggar-Hakra system, migration east",
     "Trade decline: Source C on loss of Mesopotamian markets and routes; own knowledge e.g. Dilmun/Meluhha trade, specialised craft workers, reduced urban support",
     "Invasion or violence: Source B rejects the old theory; own knowledge e.g. the 20th-century 'Aryan invasion' idea, lack of evidence of warfare, argument that the theory is now widely doubted or seen as speculative"],
    "Evaluate to what extent changes in the environment explain the decline of the Indus cities. Use the sources and your own knowledge.",
    ["Evaluate"], judge="e.g. environment probably central but linked to trade and migration; evidence is incomplete as the script is undeciphered")

# 23 Portuguese motives
ext("Renaissance and exploration", "MEDIUM",
    "In the fifteenth century Portuguese ships sailed ever further along the coast of West Africa, rounding Cape Bojador in 1434 and reaching the Cape of Good Hope in 1488. Historians discuss why the Portuguese crown backed these voyages. Study the sources and answer the questions.",
    [("A", "a chronicle written at the Portuguese royal court, 1450s",
      "The prince wished to know what lay beyond the Cape that men had feared to pass. He also wished to find whether there were any Christian kings in those lands who might join in the war against the enemies of the faith, and to bring the people he met to the Christian religion. He believed too that the voyages would bring profit to the kingdom through trade in goods that no one had brought home before."),
     ("B", "a modern economic historian, 2005",
      "Portugal was a small and relatively poor country. From the 1440s its merchants bought gold, ivory and pepper-like spices on the African coast and sold captives as slaves. In 1482 the Crown built a fortified trading post at Elmina, near the gold-producing region. The gold returned to Lisbon helped to finance further voyages, and the Crown claimed a monopoly of the trade."),
     ("C", "a papal document issued to the king of Portugal, 1455",
      "We grant to the king and his successors the right to sail, trade and conquer along the African coast. We praise the king's long labour in extending the Christian faith, and we forbid other rulers from sailing to those lands without the king's licence.")],
    "Summarise the different reasons for Portuguese exploration given in Source A and Source B.",
    ["Source A: curiosity and a wish to discover what lay beyond the Cape (1)", "Source A: religious aims: finding Christian allies and spreading the faith (1)",
     "Source B: economic reasons: gold, ivory and spices, and income for a poor country (1)", "Source B: gold revenue paid for more voyages, and the Crown held a trade monopoly (1)"],
    ["Religion: Sources A and C on spreading Christianity; own knowledge e.g. crusading tradition, the search for the legendary Christian king Prester John, papal approval for Portuguese claims",
     "Wealth and trade: Source B on gold and slaves, Elmina; own knowledge e.g. sugar plantations on Madeira, the later search for a sea route to the spice trade in India (Vasco da Gama, 1498), bypassing Muslim and Italian middlemen",
     "Other factors: curiosity, rivalry and technology; own knowledge e.g. the caravel, the compass and astrolabe, competition with Castile and royal prestige, Dias 1488"],
    "Evaluate to what extent the desire for wealth, rather than religion, motivated the Portuguese voyages along the African coast in the fifteenth century. Use the sources and your own knowledge.",
    ["Evaluate"], judge="e.g. motives were mixed; wealth sustained the voyages, while religion offered justification and papal backing")

# 24 Aztec
ext("Renaissance and exploration", "MEDIUM",
    "In 1519 a small Spanish force landed on the coast of Mexico. By August 1521 the Aztec capital Tenochtitlan had fallen and the Aztec Empire had ended. Study the sources and answer the questions.",
    [("A", "a memoir by a Spanish soldier who took part, written in the 1560s",
      "We had steel swords, crossbows and muskets, and some horses, which the Mexica had never seen. When we came to the lake city, we built boats with sails and fought on the water as well as on the causeways. Many thousands of Indian allies fought beside us, for they hated the lords of Mexico who took tribute from them. Without them we could never have won."),
     ("B", "an account compiled from survivors' memories by Nahua writers, about 1550s",
      "Then a sickness began, a great plague. It spread over the people, covering their faces and bodies with sores. They could not walk or stand. Many died of hunger, because no one could tend the fields or grind the corn. The ruler of the city was among the dead. The people were weak when the Spaniards returned to the attack."),
     ("C", "a modern historian, 2012",
      "Smallpox arrived with the Spanish in 1520. Epidemic disease, to which no one in the Americas had immunity, killed a large part of the population of the Valley of Mexico. At the same time the Spaniards allied with peoples such as the Tlaxcalans, who provided most of the fighters. Spanish weapons mattered, but only in combination with allies and disease.")],
    "Summarise the different explanations for the Spanish victory shown in Source A and Source B.",
    ["Source A: superior weapons, horses and boats gave the Spanish an advantage (1)", "Source A: Indigenous allies who resented Aztec tribute fought with the Spanish (1)",
     "Source B: a plague (smallpox) killed many people, including the ruler (1)", "Source B: illness left the city's defenders weak and caused famine (1)"],
    ["Weapons and technology: Source A on steel, firearms, horses and brigantines on the lake; own knowledge e.g. the siege of Tenochtitlan 1521, limited numbers of Spanish troops",
     "Indigenous allies and Aztec weaknesses: Sources A and C on Tlaxcalan allies; own knowledge e.g. tribute resentment, subject peoples rising against Aztec rule, divisions over Moctezuma's response",
     "Disease: Sources B and C on smallpox in 1520; own knowledge e.g. the death of Cuitlahuac, no immunity, population collapse in later decades"],
    "Evaluate to what extent Spanish weapons, rather than other factors, explain the fall of Tenochtitlan in 1521. Use the sources and your own knowledge.",
    ["Evaluate"], shape="Y",
    b_text="Explain one limitation of Source A for an historian studying why the Aztec Empire fell.",
    b_ms=["The soldier wrote about forty years later, so memory may be faulty or exaggerated (2)", "He was a Spanish participant who wanted to emphasise Spanish achievement and reward, and so may have given little credit to Indigenous allies in places or exaggerated Spanish bravery (2)"],
    judge="e.g. weapons helped but allies and disease were arguably more decisive")

# 25 Luddites
ext("Industrial Revolution", "HARD",
    "In 1811-12 groups of skilled workers in Nottinghamshire, Yorkshire and Lancashire broke the new machines used in textile making. Britain was at war with France, food prices were high and wages for many workers had fallen. Imagine you are advising the government in 1812. Study the sources and answer the questions.",
    [("A", "an anonymous letter sent to a stocking factory owner, 1812 (invented for this question)",
      "Sir, we have heard that you mean to use the wide frames to make cheap goods that need no skilled men. We have wives and children to feed, and our wages are cut every month. If you put these machines to work, we will break them. We do not wish to harm anyone but we shall not go hungry in silence. Signed by order of General Ludd."),
     ("B", "a letter from a mill owner to the Home Office, 1812 (invented for this question)",
      "My property has been attacked by night by men with blackened faces and hammers. The local constables are too few and the magistrates dare not act. Unless troops are sent and the offenders hanged, no owner will risk building a mill in this county, and the trade that gives work to thousands will move elsewhere."),
     ("C", "a report by a local magistrate to the Home Office, 1812 (invented for this question)",
      "I find that the attackers are mostly respectable men, many of them in work, who say that the masters have lowered their wages and cheated them by using cheap, poorly made goods. The price of bread is very high. If the masters would meet the men and agree minimum wages, I believe the disturbances would die down.")],
    "Summarise the different views about the machine-breaking shown in Source A and Source B.",
    ["Source A: workers were driven by falling wages and fear that machines would take skilled jobs and leave families hungry (1)", "Source A: they say they will break machines but do not intend to harm people (1)",
     "Source B: the owner sees the machine-breaking as a criminal threat to property and trade (1)", "Source B: he wants troops and severe punishment, and fears that owners would leave the area (1)"],
    ["Harsh punishment and troops (supporting B): Source B on threats to property and trade; own knowledge e.g. 12,000 soldiers sent into the Midlands and north, the Frame Breaking Act of 1812 which made machine-breaking punishable by death, public trials in 1813 at York",
     "Negotiation and reform of wages and conditions (Source C): Sources A and C say wages and prices were the cause; own knowledge e.g. effects of the Napoleonic Wars and the Orders in Council on trade, hunger, no vote for workers, combinations (unions) were illegal under the Combination Acts of 1799-1800",
     "Counter-argument or risks of the chosen course: e.g. repression could provoke more unrest and hostility (the hangings), or negotiation might encourage more demands and was unlikely in a government supporting property owners and laissez-faire; protection of the machines and the owners' rights"],
    "Justify which course of action the government should take in 1812: (A) send troops and punish machine-breakers severely, (B) force employers to negotiate wages, or (C) take no action and let the market decide. Use the sources and your own knowledge.",
    ["Justify"], judge="any reasoned choice accepted, with the rejected options considered")

# 26 Railways
ext("Industrial Revolution", "EASY",
    "The first public railway to use steam locomotives for passengers and goods opened between Liverpool and Manchester in 1830. By 1860 Britain had a railway network linking nearly all of its large towns. Study the sources and answer the questions.",
    [("A", "a newspaper report from a Yorkshire market town, 1846 (invented for this question)",
      "Since the railway came, fresh fish from the coast reaches our shops the same morning. Milk from the farms is brought in daily, where before it was made into cheese. Coal for our factories costs less. Visitors come from Leeds for the market, and our grocers can order stock from London by Tuesday and see it on Thursday. The coaching inns, however, are nearly empty."),
     ("B", "a table of railway mileage in Britain, compiled by a modern historian",
      "Year | Miles of railway open (approximate): 1830 | 100 ; 1840 | 1,500 ; 1850 | 6,000 ; 1860 | 10,000. In the 1840s tens of thousands of men, called navvies, dug cuttings and built embankments and tunnels by hand, and thousands of iron, coal and engineering workers supplied the construction."),
     ("C", "a letter from a country clergyman to his sister, 1844 (invented for this question)",
      "They are cutting a line across the end of my parish. The noise, the dirt and the rough men living in huts have frightened the village. Two labourers have been killed in an accident already. Yet the wages are better than any farm pays, and several of my parishioners have left the fields to work on it.")],
    "Summarise the different effects of the railways described in Source A and Source C.",
    ["Source A: faster delivery of fresh food and cheaper coal improved supply for towns (1)", "Source A: trade grew, but coaching inns lost business (1)",
     "Source C: construction brought noise, disruption and danger to a village (1)", "Source C: railway work paid more than farming and drew people away from agriculture (1)"],
    ["Transport of goods, food and people: Source A; own knowledge e.g. cheaper coal and raw materials, national newspapers and mail, cheap workmen's and excursion fares, seaside trips, standard railway time in the 1840s",
     "Jobs and industry: Sources B and C; own knowledge e.g. growth of iron, coal and engineering, navvies, railway towns such as Crewe and Swindon, investment in railway shares (railway mania 1845-47)",
     "Negative effects and losses: Sources A and C; own knowledge e.g. decline of canals and coaching, deaths of navvies, destruction of homes and farmland for lines, pollution and noise"],
    "Discuss the impact of the railways on Britain between 1830 and 1860. Use the sources and your own knowledge.",
    ["Discuss"], judge="e.g. mostly positive economic and social impact with costs for some groups")

# 27 Varennes
ext("French Revolution", "MEDIUM",
    "In 1789 the French king, Louis XVI, accepted limits on his power and in 1791 agreed to a constitution that kept him as head of a constitutional monarchy. In June 1791 the royal family tried to escape from Paris but was stopped at Varennes and brought back. In August 1792 a crowd attacked the royal palace, and in September the monarchy was abolished. Study the sources and answer the questions.",
    [("A", "a Paris newspaper supporting the Revolution, June 1791 (invented for this question)",
      "The king has fled in secret, leaving behind a paper that condemns everything the nation has done. He has deceived us. How can a man who runs away at night be trusted to guard the laws? Citizens, look to your arms. The nation must defend itself against the king who is now seen to side with its enemies."),
     ("B", "a letter from a lawyer in a provincial town to his brother, July 1791 (invented for this question)",
      "People here are shocked, yet no one I know wants a republic. The king has been brought back and the Assembly says he was kidnapped. We have a constitution at last. If he now keeps his oath, I believe calm will return, and the harvest and the markets will matter more to us than anything said in Paris."),
     ("C", "a modern historian, 2015",
      "The flight to Varennes damaged trust, but the monarchy might have survived if the new government had been successful. War with Austria and Prussia, declared in April 1792, brought defeats and fear of treason. Soon after, a threatening declaration by the enemy commander, which promised to destroy Paris if the king was harmed, convinced many that the king was in league with the enemy.")],
    "Summarise the different attitudes towards the king shown in Source A and Source B.",
    ["Source A: the king is seen as a deceiver who cannot be trusted after his flight (1)", "Source A: the nation must defend itself against the king and his allies (1)",
     "Source B: people were shocked but did not want a republic and hoped the constitution would work (1)", "Source B: ordinary concerns about the harvest and markets outweigh politics (1)"],
    ["Varennes: Source A on broken trust; own knowledge e.g. the flight on 20-21 June 1791, the king's declaration rejecting the Revolution, the Champ de Mars shooting of July 1791 which split the republicans from the moderates",
     "War and the threat of foreign invasion: Source C; own knowledge e.g. war declared April 1792, defeats, the Brunswick Manifesto of July 1792, the storming of the Tuileries on 10 August 1792",
     "Other factors or continued support for monarchy: Source B suggests many still supported the constitutional monarchy; own knowledge e.g. economic hardship, food shortages and inflation of the assignats, the pressure of the Paris sans-culottes and radical clubs, the king's use of his veto"],
    "Evaluate to what extent the flight to Varennes was the main reason that the French monarchy lost support between 1791 and 1792. Use the sources and your own knowledge.",
    ["Evaluate"], judge="e.g. Varennes was a turning point but war was the more immediate trigger of abolition")

# 28 Terror
ext("French Revolution", "HARD",
    "In 1793-94 France was at war with much of Europe, a rebellion had broken out in the Vendee and food prices were high. The Convention gave a Committee of Public Safety wide powers. Arrests and executions of suspected enemies of the Revolution rose sharply. The period is known as the Terror. Study the sources and answer the questions.",
    [("A", "a speech to the National Convention by a member of the government committee, 1794 (invented for this question)",
      "In time of peace the strength of a popular government is virtue; in time of revolution it is virtue together with terror. Terror is nothing but swift, strict justice. Our enemies abroad and at home want to destroy the Republic. We must therefore crush the enemies of liberty by all means, or we shall perish. Those who show mercy to traitors become the enemy of the people."),
     ("B", "a letter from a prisoner held in a Paris jail, spring 1794 (invented for this question)",
      "My neighbour was arrested because a former servant said he had spoken against the Republic. He had not. We are woken by the carts each morning; those taken are tried in a few minutes. I have done nothing but I am afraid, and no one dares to speak for me because that would make him suspect too."),
     ("C", "a modern historian's summary, 2010",
      "Historians estimate that about 17,000 people were executed after trial in France between 1793 and 1794, and a far larger number, perhaps 300,000, were arrested as suspects. Thousands more died in prison or in the fighting in the west. The armies were reorganised, and by summer 1794 the French had defeated their enemies in the field. After that victory, the Terror grew worse before it ended with the fall of the committee's leaders in July.")],
    "Summarise the different views of the Terror shown in Source A and Source B.",
    ["Source A: the Terror is presented as justice and as necessary to defend the Republic from enemies (1)", "Source A: mercy to traitors is a betrayal of the people (1)",
     "Source B: innocent people were arrested on weak accusations (1)", "Source B: fear and speedy trials; people were too afraid to defend the accused (1)"],
    ["The Terror was a necessary response to danger: Source A and Source C on war and the Vendee; own knowledge e.g. Law of Suspects (September 1793), the Revolutionary Tribunal, the levee en masse, the victory at Fleurus in June 1794, the Federalist revolts, the Vendee rising",
     "The Terror achieved its aims: Source C on military victory; own knowledge e.g. price controls (the Maximum), discipline and unity in the army, the defeat of internal rebellion, the Committee's centralised control",
     "The Terror went beyond what was necessary: Sources B and C; own knowledge e.g. the Law of 22 Prairial (June 1794) allowed trials without witnesses after victories had been won, the executions of former revolutionary leaders such as Danton and Hebert in 1794, and the fall of Robespierre on 9 Thermidor (July 1794)"],
    "Evaluate to what extent the Terror was necessary to defend the French Revolution. Use the sources and your own knowledge.",
    ["Evaluate"], shape="Z",
    b_text="Explain the value and one limitation of Source C for an historian investigating the Terror.",
    b_ms=["Value: a modern historian with access to records of arrests and executions, so the figures are more reliable than rumour (1)", "Value: puts the Terror in the context of the war, with the military outcome (1)",
          "Limitation: figures are estimates, as many deaths in prison and in the west were not recorded as executions (1)", "Limitation: it is a short summary and does not show the views and experience of people at the time (1)"],
    judge="e.g. necessary at its height in 1793 but extended beyond need after mid-1794")

# 29 Somme
ext("World War I", "MEDIUM",
    "The Battle of the Somme began on 1 July 1916 when British and French forces attacked German trenches in northern France. The battle lasted until November. Historians still debate whether it was a failure. Study the sources and answer the questions.",
    [("A", "a letter from a British infantry officer to his mother, evening of 1 July 1916 (invented for this question)",
      "I came through, but my company is gone. We were told that the shelling would have cut the German wire and killed the defenders. It had not. When we climbed out and walked forward, the machine guns met us. Hundreds fell within minutes in no man's land. The survivors are dazed. I have never seen such a day, and I do not know what we gained."),
     ("B", "a report by a senior British staff officer, December 1916 (invented for this question)",
      "The Somme offensive has achieved its main objectives. Pressure on the French at Verdun has been relieved. The enemy has lost many men and has been forced to bring in reserves that he could ill afford. Ground has been won and new weapons, such as the tank, have been tested. These results justify the casualties we have suffered."),
     ("C", "a modern historian's data note, 2014",
      "On the first day British forces suffered about 57,000 casualties, of whom about 19,000 died, the worst day in the army's history. By November the Allied front had moved forward by around ten kilometres. Casualties for the whole battle were roughly 420,000 British Empire, 200,000 French, and probably more than 400,000 German.")],
    "Summarise the different views of the Somme offensive shown in Source A and Source B.",
    ["Source A: plans failed and the attack caused terrible losses in a short time (1)", "Source A: the officer is unsure whether anything was gained (1)",
     "Source B: the offensive achieved its objectives, relieving Verdun and wearing down the enemy (1)", "Source B: it argues that the new weapons and gains justify the casualties (1)"],
    ["Failure: Sources A and C on first-day casualties and the small gain of ground; own knowledge e.g. bombardment failed to cut wire, little progress after months, Haig's strategy of attrition criticised, the 'Pals' battalions devastated and local communities hit by loss",
     "Success or partial success: Source B on relief of Verdun and German losses; own knowledge e.g. German casualties, German withdrawal to the Hindenburg Line in 1917, learning of new tactics such as the creeping barrage and the first use of tanks at Flers-Courcelette (September 1916)",
     "Judgement depends on the measure: Source C shows similar numbers lost on both sides, so attrition did not clearly favour the Allies; own knowledge e.g. Britain's army gained experience, Germany was weakened for 1917 but Allied losses were also heavy, official reports were written to justify the campaign"],
    "Evaluate to what extent the Battle of the Somme was a failure for Britain and its allies. Use the sources and your own knowledge.",
    ["Evaluate"], shape="Y",
    b_text="Explain one limitation of Source B for an historian studying the success of the Somme.",
    b_ms=["It was written by a senior staff officer who was part of the planning, so he may defend decisions and play down failure (2)", "It gives no figures for Allied casualties and no evidence of what ordinary soldiers experienced (2)"],
    judge="e.g. tactical failure on 1 July but partial strategic gains; depends on the measure used")

# 30 Women WWI
ext("World War I", "EASY",
    "Between 1914 and 1918 millions of British men joined the armed forces. Many women took up jobs previously done by men, in factories, on farms and on public transport. Study the sources and answer the questions.",
    [("A", "a report by a factory inspector on a munitions works, 1917 (invented for this question)",
      "In this factory women now make up almost all the workers. They fill shells, inspect fuses and run lathes, tasks which before the war were thought beyond them. The work is long and some develop yellow skin from the chemicals, though few complain. Their wages are higher than in domestic service but lower than men's wages for the same work. Their output is as high as the men's was."),
     ("B", "a letter by a former factory worker to a newspaper, 1919 (invented for this question)",
      "When the soldiers came home we were told to leave our posts. I ran a machine for three years and did it well. Now the only jobs offered to me are as a servant or a cleaner. Women gave their strength during the war and now we are thanked and sent back to the kitchen. But I do not regret what I learned, and I am no longer afraid of any man's work."),
     ("C", "a statement summarising an Act of Parliament, 1918",
      "All men over twenty-one, and women over thirty who are householders, wives of householders or hold a university degree, may now vote in elections. About 8.4 million women gained the vote. Women were not given the vote on the same terms as men.")],
    "Summarise the different changes to women's lives shown in Source A and Source B.",
    ["Source A: women did skilled and dangerous jobs in factories and produced as much as men (1)", "Source A: women earned more than in domestic service but still less than men (1)",
     "Source B: women lost their jobs when men returned and were pushed back to domestic work (1)", "Source B: women gained confidence and skills from the experience (1)"],
    ["Employment and skills: Source A; own knowledge e.g. women munitions workers ('munitionettes'), Women's Land Army, transport, nursing; numbers in paid work rose by over a million",
     "Political rights: Source C on the 1918 vote; own knowledge e.g. the suffrage campaign had been suspended in 1914, the Act gave the vote to about 8.4 million women over 30 with qualifications, equal voting age in 1928; some historians credit war work and others the earlier campaigns",
     "Limits to change: Source B; own knowledge e.g. the Restoration of Pre-War Practices Act 1919, pay inequality, return to domestic service, change was greater in attitudes and expectations than in lasting employment"],
    "Discuss the impact of the First World War on the lives of women in Britain. Use the sources and your own knowledge.",
    ["Discuss"], judge="e.g. significant short-term change and some long-term gains but limited permanent change in employment")

# 31 Atomic bomb
ext("World War II", "HARD",
    "In July 1945 Germany had surrendered but Japan had not. Japanese cities had already suffered heavy conventional bombing and the Japanese navy had been mostly destroyed. The United States had successfully tested an atomic bomb. Imagine you are advising the American president on what to do next. Study the sources and answer the questions.",
    [("A", "a petition signed by scientists who worked on the bomb project, July 1945 (invented for this question)",
      "We believe that the bomb should not be used against Japan without a prior chance to surrender on terms made public. A first use on a city without warning would end the possibility of controlling this weapon in future, and would damage the moral standing of the nation in the eyes of the world. We urge a demonstration, so that Japan can see its power."),
     ("B", "a US military planning memorandum, June 1945 (invented for this question)",
      "An invasion of the Japanese home islands will meet fierce resistance. Japan still has several thousand aircraft prepared for suicide attacks and millions of men under arms. On Okinawa, American losses were very heavy. Estimates for invasion casualties range up to hundreds of thousands, and Japanese deaths and civilian suffering would be greater still. Any means that makes invasion unnecessary should be seriously considered."),
     ("C", "an account by a teacher who survived the bombing of a Japanese city, written in 1946 (invented for this question)",
      "There was a flash, and then a wind that blew down every building around me. When I climbed out, the city was gone. Everywhere there were people with burned skin, begging for water. Those who seemed unharmed began to fall ill within weeks. We had no idea what kind of weapon this was.")],
    "Summarise the different views about using the atomic bomb shown in Source A and Source B.",
    ["Source A: the scientists argue for a warning or demonstration rather than use on a city (1)", "Source A: use without warning would harm future control of such weapons and the nation's moral standing (1)",
     "Source B: planners fear the very high casualties of an invasion (1)", "Source B: any means that avoids an invasion should be considered (1)"],
    ["Using the bomb: Source B on invasion casualties; own knowledge e.g. Okinawa, Operation Downfall, Soviet entry into the war on 8 August 1945, the argument that the bombings of Hiroshima (6 August) and Nagasaki (9 August) ended the war quickly and saved lives",
     "Demonstration or warning: Source A; own knowledge e.g. the Franck Report and scientists' petitions, the Trinity test on 16 July 1945, the risk that a demonstration might fail, and only two bombs were available",
     "Alternatives such as blockade, conventional bombing or negotiating terms: Sources A and B; own knowledge e.g. the Potsdam Declaration (26 July 1945) demanding unconditional surrender, debate over the Emperor's position, the human consequences described in Source C including radiation sickness"],
    "Justify which course of action you would advise in July 1945: (A) use the atomic bomb on a Japanese city without warning, (B) demonstrate the bomb to Japanese leaders, or (C) continue conventional bombing and blockade and prepare for invasion. Use the sources and your own knowledge.",
    ["Justify"], judge="any reasoned choice accepted, with rejected options considered and moral and military arguments weighed")

# 32 Stalingrad
ext("World War II", "MEDIUM",
    "In summer 1942 German and Axis armies advanced deep into southern Russia towards the Volga and the oil fields of the Caucasus. In November the Soviet army encircled the German Sixth Army in the city of Stalingrad, and in February 1943 the survivors surrendered. Study the sources and answer the questions.",
    [("A", "a Soviet newspaper report, February 1943 (invented for this question)",
      "The enemy's proud army has laid down its arms on the Volga. Marshals and generals walk into captivity with their troops. The people of the Soviet Union, who have borne so much, will now drive the invader from our land. The road to victory has opened at Stalingrad."),
     ("B", "a letter from a German soldier in the encircled city to his wife, January 1943 (invented for this question)",
      "We have no more bread, and the horses were eaten weeks ago. It is bitterly cold and the wounded lie untreated. We were told that help would come, but the aircraft that bring supplies are too few. I do not think I will see the spring. Do not believe what the newspapers tell you at home."),
     ("C", "a modern historian, 2011",
      "About 90,000 Axis soldiers marched into captivity from Stalingrad, and the Sixth Army was destroyed. Germany lost the ability to attack along the whole Eastern Front. However, it was still strong enough in July 1943 to launch a major offensive at Kursk, whose failure, together with Soviet industrial output and supplies from the Allies, shifted the balance further.")],
    "Summarise the different views of the importance of Stalingrad shown in Source A and Source C.",
    ["Source A: Stalingrad is presented as the start of Soviet victory and the beginning of the expulsion of the invader (1)", "Source A: a triumphant tone that boosts morale (1)",
     "Source C: Stalingrad destroyed the Sixth Army and ended Germany's ability to attack along the whole front (1)", "Source C: Germany was still strong enough to attack at Kursk, so other events also mattered (1)"],
    ["Stalingrad: Sources A, B and C; own knowledge e.g. Operation Uranus (November 1942), encirclement, loss of a whole army, the morale shock in Germany (Goebbels' total war speech, 1943), the first big surrender of a German field marshal",
     "Kursk and later battles: Source C; own knowledge e.g. Kursk in July 1943 was the last major German offensive, Soviet tank strength, then the Soviet advance to Berlin",
     "Other factors: Source C on industrial output and Allied help; own knowledge e.g. Soviet industry moved east of the Urals, Lend-Lease supplies, the German failure at Moscow in December 1941, the vastness of the front and the winter"],
    "Evaluate to what extent the Battle of Stalingrad was the turning point of the war on the Eastern Front. Use the sources and your own knowledge.",
    ["Evaluate"], judge="e.g. Stalingrad ended German hopes of victory in the east but Kursk and industrial strength confirmed the shift")

# 33 Marshall Plan
ext("Cold War", "EASY",
    "In 1947 much of Western Europe was still suffering from the damage of the Second World War, with shortages of food and fuel, and with strong communist parties in countries such as France and Italy. In 1948 the United States began a programme of economic aid to European countries. Study the sources and answer the questions.",
    [("A", "a US government information leaflet, 1948",
      "America offers help to every European country that wishes to rebuild. Hunger and poverty give a chance to those who preach revolution. Dollars will pay for tractors, coal and machinery. In return the countries receiving help will plan their recovery together and trade freely with one another. A prosperous Europe is good for American farmers and factories as well."),
     ("B", "an editorial in a Soviet newspaper, 1947 (invented for this question)",
      "Under cover of aid, the American bankers seek to make Europe dependent on dollars. They want to buy governments and divide our continent into rival blocs. The Soviet Union will not take part in this scheme, and honest governments in Eastern Europe should have nothing to do with it."),
     ("C", "a summary of economic statistics, compiled by a modern historian",
      "Between 1948 and 1952 the United States gave about 13 billion dollars in aid to sixteen European countries. Over the same period industrial production in these countries rose by about a third, trade grew, and communist parties lost ground in elections in countries such as Italy. In 1949 the Soviet Union set up its own economic organisation, Comecon, for its eastern European allies.")],
    "Summarise the different views about American aid shown in Source A and Source B.",
    ["Source A: aid will help recovery and reduce the appeal of revolution and communism (1)", "Source A: the aid benefits American trade as well as Europeans (1)",
     "Source B: the aid is a way for the United States to make Europe dependent and to control governments (1)", "Source B: it will divide Europe and Eastern European governments should refuse it (1)"],
    ["Economic recovery in Western Europe: Source C; own knowledge e.g. Marshall Plan announced June 1947, Economic Co-operation Act in 1948, Organisation for European Economic Co-operation, rebuilding of industry, fall in shortages",
     "Division of Europe and the Cold War: Source B and Source C on Comecon; own knowledge e.g. Czechoslovakia and Poland were pressured to refuse in 1947, the Molotov Plan, the Berlin Blockade (1948-49), formation of NATO in 1949",
     "Political effects and limits: Source C on communists losing support; own knowledge e.g. aid encouraged US-led alliances, American influence on trade, but other factors such as recovery already starting, Britain's and France's own policies, and criticisms that the plan deepened the division"],
    "Discuss the impact of the Marshall Plan on Western Europe and on relations between the superpowers. Use the sources and your own knowledge.",
    ["Discuss"], judge="e.g. strong economic and political benefits in the West but it deepened Cold War division")

# 34 Eastern Europe control
ext("Cold War", "HARD",
    "After 1945 the Soviet Union dominated the countries of Eastern Europe, whose governments were led by communist parties. Revolts broke out in Hungary in 1956 and a reform movement began in Czechoslovakia in 1968. Study the sources and answer the questions.",
    [("A", "a report by a foreign news correspondent in Budapest, 4 November 1956 (invented for this question)",
      "At dawn Soviet tanks entered the capital from several directions. Fighting continues around the barracks and in working-class districts. The government that promised free elections and the end of one-party rule has been removed. Radio stations repeat appeals for help to the West, which has not come. The streets are littered with burned vehicles."),
     ("B", "a joint statement by several Warsaw Pact governments, August 1968 (invented for this question)",
      "Developments in Czechoslovakia threaten the achievements of socialism there and the security of the whole socialist community. At the request of leading members of the party and government of the country, allied forces have entered to give fraternal help. They will leave as soon as the threat has passed. The socialist countries will not allow any member to be taken out of the community."),
     ("C", "a modern historian, 2013",
      "Moscow's control rested on more than tanks. In each country the communist party held the main posts, controlled the police and the media, and relied on the secret police to remove opponents. The Soviet Union also tied the economies of its allies to its own through Comecon, and kept the Red Army stationed in several countries. Force was used rarely but its threat was always present, and it worked best when it did not have to be used.")],
    "Summarise the different ways Soviet influence is shown in Source A and Source B.",
    ["Source A: direct military force was used to crush the Hungarian government (1)", "Source A: the West gave no help (1)",
     "Source B: intervention is justified as protecting socialism and the security of the bloc (1)", "Source B: claims to act on request of local leaders and to withdraw afterwards (1)"],
    ["Military force: Sources A and B; own knowledge e.g. Hungary 1956 (about 2,500 Hungarians killed and some 200,000 fled), Czechoslovakia 1968 with several hundred thousand Warsaw Pact troops, the Brezhnev Doctrine, East Germany 1953",
     "Political control: Source C; own knowledge e.g. one-party rule, Soviet-approved leaders, secret police (e.g. the Stasi), purges and show trials (e.g. Rajk in Hungary, 1949), censorship",
     "Economic ties and ideology: Source C on Comecon; own knowledge e.g. 1949 creation of Comecon, Soviet access to raw materials and markets, the Warsaw Pact (1955), the role of ideology, plus counter-argument that revolts showed that control without force was weak"],
    "Evaluate to what extent the Soviet Union controlled Eastern Europe through force rather than other methods between 1945 and 1968. Use the sources and your own knowledge.",
    ["Evaluate"], shape="Z",
    b_text="Explain one limitation of Source B for an historian studying Soviet control of Eastern Europe.",
    b_ms=["It is an official statement issued by the governments that carried out the intervention, written to justify it, so it is biased (2)", "The claim that the intervention was invited cannot be checked and ignores the Czechoslovak government's and people's opposition to the invasion (2)"],
    judge="e.g. force was decisive when control was challenged but daily control depended on party, police and economic ties")

# 35 March on Washington
ext("Civil rights movements", "MEDIUM",
    "On 28 August 1963, more than 200,000 people gathered peacefully in Washington D.C. to demand jobs and freedom for Black Americans. Months earlier police in Birmingham, Alabama, had used dogs and fire hoses on young protesters. A major Civil Rights Act was passed in 1964. Study the sources and answer the questions.",
    [("A", "a national newspaper report, 29 August 1963 (invented for this question)",
      "Hundreds of thousands of Americans, Black and white, stood quietly in the sunshine yesterday before the memorial to Abraham Lincoln. Police reported no arrests of any significance. Speakers called on Congress to pass the President's civil rights bill, to protect voting rights and to end job discrimination. Many marchers had travelled overnight by bus from the South."),
     ("B", "a statement by a state official in the southern United States, September 1963 (invented for this question)",
      "Northern outsiders and Washington politicians have no right to dictate how our communities live. The recent march changes nothing, and our traditions will continue. Federal laws forced on the people of this state will only create bitterness and unrest, and we will resist them by every lawful means."),
     ("C", "a modern historian, 2009",
      "Within a year, the Civil Rights Act of 1964 banned discrimination in public places and employment, and in 1965 the Voting Rights Act removed barriers to Black voting. The march made the demands visible to millions on television. But the bills depended on other events too: the Birmingham campaign had turned public opinion, the president's assassination in November 1963 increased pressure to pass his bill, and his successor used his experience in Congress to win votes.")],
    "Summarise the different views of the March on Washington shown in Source A and Source B.",
    ["Source A: a peaceful, interracial gathering supporting the civil rights bill and voting rights (1)", "Source A: the march drew people from across the nation, including the South (1)",
     "Source B: the march is dismissed and outside interference is rejected (1)", "Source B: federal laws will be resisted and will cause unrest (1)"],
    ["Public opinion and visibility: Source A and Source C on television coverage; own knowledge e.g. 'I Have a Dream' speech, peaceful discipline, white and Black support, put pressure on Congress",
     "Legislation: Source C on the 1964 and 1965 Acts; own knowledge e.g. a filibuster was overcome in June 1964, the role of President Johnson, the link to the Selma marches in 1965",
     "Other factors and limits: Sources B and C; own knowledge e.g. Birmingham campaign (spring 1963), Kennedy's assassination, the bombing of the 16th Street Baptist Church in September 1963, continued resistance in the South, economic inequality remained, the later rise of Black Power"],
    "Discuss the impact of the March on Washington on the civil rights movement. Use the sources and your own knowledge.",
    ["Discuss"], judge="e.g. an important boost but one of several factors")

# 36 1967 referendum
ext("Civil rights movements", "EASY",
    "On 27 May 1967 Australians voted in a national referendum on two changes to the constitution that affected Aboriginal and Torres Strait Islander peoples. The change was approved by a very high margin. Study the sources and answer the questions.",
    [("A", "a newspaper report, May 1967 (invented for this question)",
      "Australians have voted overwhelmingly to change two parts of their constitution. In every state the 'Yes' vote was above eighty per cent, and nationally it was over ninety per cent. The changes will allow the Commonwealth government to make laws for Aboriginal people and will mean that they are counted in the census. Campaigners for equal rights said the result showed that the country wanted change."),
     ("B", "a modern legal historian, 2017",
      "The 1967 referendum is often remembered as the moment Aboriginal people gained citizenship and the vote. In fact most already had citizenship and the federal vote had been extended in 1962. The referendum removed a wording that excluded Aboriginal people from the census and gave the Commonwealth power to pass laws for them. It did not itself give land rights, equal pay or better health services; but it created a basis for national policy and became a powerful symbol."),
     ("C", "a leaflet written by an Aboriginal community organisation, 1972 (invented for this question)",
      "Five years after the referendum our people still live in poor housing, with poor schooling and with little say over our land. The vote told us that Australians cared, but laws have changed slowly. We have set up a tent outside Parliament House to demand land rights and a voice of our own.")],
    "Summarise the different views of the importance of the referendum shown in Source A and Source B.",
    ["Source A: the result shows overwhelming support from the public for changes (1)", "Source A: it allowed the federal government to make laws for Aboriginal people and counted them in the census (1)",
     "Source B: the referendum is often misunderstood; it did not give citizenship or the vote (1)", "Source B: its effect was limited, but it gave power for national policy and had symbolic value (1)"],
    ["Symbolic and political impact: Source A; own knowledge e.g. the campaign run by Aboriginal and non-Aboriginal activists, the referendum's record yes vote of over 90 per cent, the sense of national commitment",
     "Legal impact: Source B on the Commonwealth's new power; own knowledge e.g. creation of the Office of Aboriginal Affairs (1967), Aboriginal Land Rights Act in the Northern Territory (1976), later national policies",
     "Limits and continued campaigning: Source C; own knowledge e.g. Tent Embassy 1972, the Mabo decision on native title (1992), continuing gaps in health, education and housing"],
    "Discuss the impact of the 1967 referendum on the rights of Aboriginal and Torres Strait Islander Australians. Use the sources and your own knowledge.",
    ["Discuss"], shape="Y",
    b_text="Explain one reason why Source C is useful to an historian studying the effects of the referendum.",
    b_ms=["It was written by members of the community affected, five years later, so it shows how the referendum seemed to change little in daily lives (2)", "It shows continuing campaigning and the demand for land rights, which the referendum did not deliver (2)"],
    judge="e.g. major symbolic and legal step, but limited practical change")

# 37 Salt March and independence
ext("Colonialism and independence", "HARD",
    "In March 1930 a nationalist leader began a march of about 385 kilometres from the Sabarmati ashram to the coast at Dandi in India, to break the British law that taxed salt. Britain left India in August 1947. Study the sources and answer the questions.",
    [("A", "a report in a British newspaper, April 1930 (invented for this question)",
      "Thousands of people along the route have joined the demonstration, and villagers have lined the road to greet the walkers. On the coast salt was made from sea-water in defiance of the law. Police have arrested hundreds of the leader's followers. The government says that order will be maintained, but officials admit they are uncertain whether ordinary Indians still obey the laws."),
     ("B", "a modern historian, 2011",
      "By 1945 Britain was heavily in debt, much of its industry was exhausted and a new Labour government had other priorities. The Indian army, which had been vital to British rule, could no longer be relied on after the naval mutiny of 1946 and unrest in the ranks. Mass campaigns had already shown that governing without Indian consent would cost more than it was worth. Hindu-Muslim tension made a quick exit seem urgent."),
     ("C", "a memorandum to the British cabinet, 1946 (invented for this question)",
      "We cannot continue to rule India with the forces available. The civil service is overstretched, the police are uncertain and communal violence is rising. If we stay, we risk being drawn into repeated confrontations with both Congress and the Muslim League. A date must be fixed on which responsibility will pass to Indians.")],
    "Summarise the different explanations for the end of British rule shown in Source A and Source B.",
    ["Source A: mass civil disobedience showed that Indians no longer accepted British laws (1)", "Source A: arrests could not stop the movement, and officials doubted their authority (1)",
     "Source B: Britain was financially and militarily exhausted after the war (1)", "Source B: the army could no longer be trusted, and communal tensions made quick withdrawal seem necessary (1)"],
    ["Non-violent campaigns: Source A; own knowledge e.g. the Salt March (March-April 1930) and the arrest of about 60,000 people, the Quit India movement (1942), growth of the Indian National Congress with mass membership",
     "War and Britain's weakness: Sources B and C; own knowledge e.g. the Second World War strain, Labour government elected in 1945, the 1946 Royal Indian Navy mutiny, Britain's financial position and post-war priorities",
     "Communal conflict and the Muslim League: Sources B and C; own knowledge e.g. Direct Action Day in August 1946, demand for Pakistan, the decision in February 1947 to leave by June 1948, and then brought forward to August 1947"],
    "Evaluate to what extent non-violent campaigns forced Britain to leave India in 1947. Use the sources and your own knowledge.",
    ["Evaluate"], shape="Y",
    b_text="Explain one limitation of Source A for an historian studying why Britain left India.",
    b_ms=["It was written in 1930, seventeen years before independence, so it cannot show what led to the decision of the 1940s (2)", "A report from a British newspaper may rely on official sources and may exaggerate or underplay the size of the movement and its effect on British rule (2)"],
    judge="e.g. campaigns weakened British authority over decades but war, finances and communal violence decided the timing")

# 38 Congo
ext("Colonialism and independence", "HARD",
    "At the Berlin Conference of 1884-85 the European powers recognised the Congo Free State as the personal possession of King Leopold II of Belgium. The territory was rich in ivory and, later, rubber. In 1908 the Belgian state took over its administration. Study the sources and answer the questions.",
    [("A", "a report by a missionary working in the Congo, about 1903 (invented for this question)",
      "In the villages near the river, each man must bring a fixed weight of rubber every fortnight. When the quota is not met, soldiers burn huts and take the women hostage. I have seen children with hands cut off, as proof that the soldiers were using their cartridges. Whole villages have fled into the forest, where many die of hunger or sleeping sickness."),
     ("B", "a memorandum by an official of the Free State administration, 1890s (invented for this question)",
      "Rubber prices are rising. Each district commissioner is expected to increase the collection. The people have no use for money, so their taxes must be paid in labour. Soldiers will be stationed in villages to make sure the work is done. Profit from rubber will pay for the railways, roads and steamers that bring civilisation to the country."),
     ("C", "a modern historian, 2006",
      "The population of the Congo fell sharply between about 1880 and 1920. Estimates of the loss run from several million to as many as ten million, but the real figure is unknown, because there was no census. Violence, forced labour, famine and epidemic disease all contributed, and it is difficult to say how much belongs to each. International campaigners publicised the abuses, and in 1908 Belgium took over the colony.")],
    "Summarise the different views about the system of rubber collection shown in Source A and Source B.",
    ["Source A: the system was violent, with hostages, burned villages and mutilation (1)", "Source A: people fled and many died of hunger and disease (1)",
     "Source B: the administration saw rubber as a source of profit and expected local officials to increase collection (1)", "Source B: it claimed that the profit would pay for infrastructure and 'civilisation' (1)"],
    ["Violence and forced labour: Source A and Source B; own knowledge e.g. the Force Publique, quotas, hostage-taking, mutilation, destruction of villages",
     "Population decline: Source C and own knowledge; the scale is uncertain (estimates range up to ten million), disease and famine played a part, as well as violence and displacement; no census so figures are estimates",
     "Economic exploitation, reform and legacy: Source C on international campaigning; own knowledge e.g. the Congo Reform Association, the Belgian takeover in 1908, ongoing exploitation under Belgian rule, profits for Leopold and Belgium, railways built at huge human cost, the legacy for independence in 1960"],
    "Discuss the impact of the rule of the Congo Free State on the Congolese people. Use the sources and your own knowledge.",
    ["Discuss"], judge="e.g. devastating effects on population and society with long-term economic and political legacies")

# 39 Partition timing
ext("Partition of India", "HARD",
    "In February 1947 the British government announced that it would leave India by June 1948. In June 1947, with violence rising in Punjab and Bengal, it was decided to bring the date forward to 15 August 1947 and to divide India into two states, India and Pakistan. Imagine you are advising Britain in March 1947. Study the sources and answer the questions.",
    [("A", "a report by a British provincial governor in northern India, March 1947 (invented for this question)",
      "The recent riots in the Punjab have spread from town to town. Police and troops are stretched thin, and many local officers have taken sides. Villages have been burned and refugees are already moving. I doubt that we shall be able to keep order for fifteen more months. The longer we remain responsible without the means to protect people, the more we shall be blamed."),
     ("B", "an editorial in an Indian newspaper, April 1947 (invented for this question)",
      "The British say they are leaving in order. But what order is there in a country where neighbours fear one another? A long waiting period only encourages every community to arm itself and to strengthen its claim before the final settlement. The leaders must agree quickly and on a clear plan, with protection for minorities in both parts of the divided Punjab."),
     ("C", "a briefing to British ministers about the state of the economy and the armed forces, early 1947 (invented for this question)",
      "Britain is short of money, coal and men. The army cannot be kept in India without losing its ability to meet other duties. Demobilised soldiers are needed at home, and the cost of keeping a large force abroad is more than we can afford. Prolonging our stay will not alter the underlying difficulties but will add to our costs.")],
    "Summarise the different concerns about the timing of British withdrawal shown in Source A and Source B.",
    ["Source A: violence is spreading and the British lack the means to keep order (1)", "Source A: the longer British responsibility continues, the more they will be blamed (1)",
     "Source B: a long wait encourages communities to arm and to strengthen their claims (1)", "Source B: leaders should agree quickly on a plan with protection for minorities (1)"],
    ["Keep to June 1948: sources and own knowledge e.g. more time for careful negotiation, boundary-drawing, the creation of administrative and army structures; arguments against: Source A and B on continuing violence",
     "Bring forward the date to August 1947: Sources A, B and C; own knowledge e.g. financial and military exhaustion, violence in Punjab and Calcutta (Direct Action Day, August 1946), Mountbatten's plan in June 1947, risk of civil war; counter: very little time for a boundary commission (five weeks), police and army divided, mass migration and 1-2 million deaths estimated",
     "Delay until violence declines or alternative solutions: Source A and own knowledge e.g. Cabinet Mission Plan of 1946 for a federal structure, the demand for Pakistan from the Muslim League, whether any further delay could have reduced communal tension, Britain's inability to hold the country"],
    "Justify which course of action Britain should take in March 1947: (A) keep to the date of June 1948, (B) bring the date forward, or (C) delay the withdrawal until the violence has declined. Use the sources and your own knowledge.",
    ["Justify"], shape="Z",
    b_text="Explain one limitation of Source C for an historian studying the decision on the date of independence.",
    b_ms=["It focuses on Britain's financial and military position and ignores the views and experience of Indians (2)", "It is a government briefing that argues for leaving, so it may emphasise costs to Britain more than the risks of violence for Indian communities (2)"],
    judge="any reasoned choice accepted, with other options considered and consequences weighed")

# 40 Motor car
ext("Social change and technology", "EASY",
    "In 1908 an American company began to make the Model T car. By using an assembly line from 1913 it was able to cut the price from about 850 dollars to under 300 dollars by the mid-1920s. Study the sources and answer the questions.",
    [("A", "a table compiled by a modern historian",
      "Year | Passenger cars registered in the USA (approximate): 1910 | 0.5 million ; 1920 | 8 million ; 1930 | 23 million. Over the same period, motor-related industries such as steel, rubber, glass and oil grew rapidly and hundreds of thousands of workers found jobs in car factories, garages and roadside services. Cities built new roads and parking."),
     ("B", "a magazine article about rural life, 1926 (invented for this question)",
      "Before the car, a farm family might see the town twice a month. Now they drive in on a Saturday afternoon to shop, visit the movies and call on friends. Children can go to a larger school. A doctor can reach a sick child in minutes instead of hours. The long evenings of isolation are over, though the car payments are not."),
     ("C", "a letter to a local newspaper from a shopkeeper in a small town, 1927 (invented for this question)",
      "The motor car has brought noise and danger to our streets. Many children are hurt, and young people drive off in the evening out of sight of their parents. Customers now travel to the big city stores, and some of us in the main street have lost trade. Buying cars on credit has put many families into debt.")],
    "Summarise the different effects of the car shown in Source B and Source C.",
    ["Source B: ended rural isolation, allowing shopping, leisure, schooling and medical care (1)", "Source B: made life easier though families had to pay for the car (1)",
     "Source C: danger and noise on the streets, and loss of parental control over young people (1)", "Source C: trade was lost to bigger stores and families fell into debt buying on credit (1)"],
    ["Economic effects: Source A on jobs in related industries; own knowledge e.g. growth of Ford, General Motors, oil, road-building, suburbs, motels and petrol stations; mass production and the assembly line made cars affordable",
     "Social effects: Source B on rural life; own knowledge e.g. more freedom for young people and for women, trips and holidays, the growth of suburbs, a new leisure culture, credit buying",
     "Negative effects: Source C; own knowledge e.g. road deaths, traffic, pollution, decline of small-town shops, debt and the later hardship during the Great Depression"],
    "Discuss the impact of the mass-produced motor car on American life in the 1920s. Use the sources and your own knowledge.",
    ["Discuss"], judge="e.g. transformative effect on economy and daily life with costs for some groups")

write("pp-history-b.json")
