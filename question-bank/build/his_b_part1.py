"""History H-EVALUATE-PLAN (x20) and H-EXTENDED (x20) past-paper-style questions -> pp-history-b.json"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write, BANK, _ms_lines

LET = "ABCD"
_A_VARIANTS = [
    (["Identify", "Explain"], "Identify which one of the four sub-questions is not relevant to the research question and explain why it is not relevant."),
    (["Select", "Explain"], "One of the sub-questions is off-topic. Select it and explain why it should be removed from the plan."),
    (["Select", "Justify"], "Select the sub-question that would not help to answer the research question. Justify your choice."),
]


def _marks(lines):
    return sum(n for n, _ in _ms_lines(lines))


def plan(topic, diff, who, soi, rq, subs, bad, why, srcs, method, shape, b=None, c=None, d=None, e=None, n=0):
    stem = (f"{who} are investigating this statement of inquiry: \"{soi}\" "
            f"Research question: \"{rq}\" "
            "Planned sub-questions: " + " ".join(f"{LET[i]}. {s}" for i, s in enumerate(subs)) + " "
            "Planned sources: " + "; ".join(f"({i+1}) {s}" for i, s in enumerate(srcs)) + ". "
            f"Method: {method}")
    parts = []
    if "a" in shape:
        cmd, txt = _A_VARIANTS[n % 3]
        parts.append(part(cmd, txt, 3, [f"Identifies sub-question {LET[bad]} (1)", why + " (2)"], "B",
                          f"Sub-question {LET[bad]}: " + why))
    if "b" in shape:
        src, letter, ms = b
        parts.append(part("Evaluate", f"Evaluate the usefulness of {src} for answering sub-question {letter}.", _marks(ms), ms, "D",
                          "; ".join(re.sub(r"\s*\(\d+\)\s*$", "", x) for x in ms[:2])))
    if "c" in shape:
        txt = ["Suggest one improvement to the plan and justify your suggestion.",
               "Suggest one change that would make the investigation more convincing. Justify your suggestion.",
               "Suggest one way in which the plan could be improved. Justify your suggestion."][n % 3]
        parts.append(part(["Suggest", "Justify"], txt, _marks(c), c, "B" if n % 2 == 0 else "D", re.sub(r"\s*\(\d+\)\s*$", "", c[0])))
    if "d" in shape:
        parts.append(part("Explain", ["Explain one limitation of the proposed method.",
                                       "Explain one limitation of the method described in the plan."][n % 2], _marks(d), d, "D",
                          re.sub(r"\s*\(\d+\)\s*$", "", d[0])))
    if "e" in shape:
        fur, ms = e
        parts.append(part("Justify", f"Justify why {fur} would be a valuable additional source for the investigation.", _marks(ms), ms, "B",
                          re.sub(r"\s*\(\d+\)\s*$", "", ms[0])))
    PP("History", "H-EVALUATE-PLAN", topic, diff, stem, parts, sub="Evaluate a research plan")


import re

# 1
plan("Industrial Revolution", "EASY", "A Year 10 student, Imani,",
     "Technological change can raise productivity while harming the wellbeing of workers.",
     "To what extent did mechanisation in British cotton mills between 1780 and 1850 harm the wellbeing of child workers?",
     ["What jobs did children do in cotton mills?", "How did the government respond to the treatment of child workers before 1850?",
      "Why did the American colonies declare independence in 1776?", "How did working hours for children change after the Factory Act of 1833?"],
     2, "It is about the causes of the American Revolution, not about child workers or mill conditions, so it cannot help answer the research question",
     ["a parliamentary inquiry report of 1832 containing testimony from mill workers", "an 1840s engraving of a spinning room", "a modern textbook on British industry"],
     "She will read each source, record every reference to injuries, hours and pay in a table, and compare the sources.", "abcd",
     b=("the 1832 parliamentary inquiry testimony", "A",
        ["Useful: first-hand testimony from people who did the work, giving specific details of tasks, hours and injuries (1)",
         "Useful: an official inquiry gathered evidence systematically at the time, close to the events (1)",
         "Limitation: witnesses may have been chosen or questioned by reformers who wanted new laws, so accounts may be exaggerated or selective (1)",
         "Overall judgement that it is very useful for A but should be checked against other sources such as mill owners' records (1)"]),
     c=["Adds a source written by a mill owner or from mill business records (1)",
        "Justification: owners' accounts give a different perspective, explaining why child labour was used (1)",
        "Comparing with the reformers' evidence allows bias to be checked, making the conclusion more reliable (1)"],
     d=["Counting references to harm in a table measures how often something is mentioned, not how serious or typical it was (1)",
        "It may ignore context such as families needing children's wages, so the conclusion on wellbeing could be one-sided (1)"], n=0)

# 2
plan("World War I", "EASY", "A history club at an international school",
     "Governments use propaganda to shape public attitudes in wartime.",
     "How effectively did British recruitment posters encourage men to volunteer between August 1914 and January 1916?",
     ["What messages and images did recruitment posters use?", "How many men volunteered each month, and did numbers rise after poster campaigns?",
      "How did the Schlieffen Plan aim to defeat France?", "Why was conscription introduced in 1916?"],
     2, "It concerns German military planning, not the posters or why men enlisted, so it does not help judge how effective the posters were",
     ["a set of 1914-15 posters held in an archive", "monthly enlistment figures compiled by the War Office", "a letter from a volunteer to his family, 1915"],
     "Members will each analyse one poster, compare the messages with the enlistment figures and then vote on a conclusion.", "abde",
     b=("the monthly enlistment figures", "B",
        ["Useful: figures show actual numbers by month, so trends and peaks can be identified and compared with the dates of campaigns (1)",
         "Useful: compiled officially at the time, so counting is likely to be accurate (1)",
         "Limitation: they show how many enlisted, not why, so rises could be caused by war news, unemployment or local pressure rather than posters (2)"]),
     d=["Individual interpretation of a poster's 'effectiveness' is subjective (1)",
        "Posters show what authorities intended, not how people actually reacted (1)",
        "A vote reflects members' opinions, not evidence, and may be influenced by modern attitudes (1)"],
     e=("a diary kept by a recruiting officer in 1914-15",
        ["First-hand, contemporary account by someone who dealt with volunteers (1)",
         "Can show what actually persuaded men to enlist, which posters and numbers alone cannot (1)"]), n=1)

# 3
plan("World War II", "EASY", "A student, Priya,",
     "Total war transforms everyday life for civilians.",
     "How far did the evacuation of children from British cities in 1939 change the lives of the children involved?",
     ["Which cities did children leave in September 1939, and where did they go?", "How did evacuees and host families describe their experiences?",
      "Why did Japan attack Pearl Harbor in December 1941?", "Why did many evacuees return home during the 'Phoney War'?"],
     2, "It is about Japan's decision in 1941 in the Pacific, not about British children's evacuation, so it will not help answer the question",
     ["oral history recordings made in 2005 with former evacuees by a museum", "a government evacuation leaflet from 1939", "the log book of a school in a reception village"],
     "She will listen to five recordings, pick out the quotations she finds most interesting and use them to write her conclusion.", "abcde",
     b=("the oral history recordings", "B",
        ["Useful: former evacuees describe personal feelings and experiences that official documents do not show (1)",
         "Useful: recorded by a museum with some interview structure, and several voices allow comparison (1)",
         "Limitation: memories recorded over 60 years later may be inaccurate or shaped by later events, and the people interviewed are survivors who may not be typical (1)"]),
     c=["Decides criteria before listening, such as age, city or country host, and positive or negative outcome, and codes every recording (1)",
        "Justification: this stops her choosing only dramatic stories (1)",
        "The conclusion will then rest on a fair spread of evidence (1)"],
     d=["Choosing the 'most interesting' quotations is selection bias, so the evidence is unrepresentative (1)",
        "Five recordings is a small sample, so she cannot generalise about all evacuated children (1)",
        "Interest does not equal relevance to 'how far lives changed' (1)"],
     e=("a letter or diary written in 1939-40 by the parent of an evacuee",
        ["Written at the time, so not affected by later memory (1)",
         "Gives the parents' perspective, adding a viewpoint missing from the children's recordings (1)",
         "Allows comparison between the two groups' feelings about separation (1)"]), n=2)

# 4
plan("Cold War", "HARD", "Two students, Kofi and Lena, preparing a podcast on",
     "Crises test how far rival powers will go to protect their interests.",
     "Why did the Berlin Blockade of 1948-49 not lead to war between the Soviet Union and the Western powers?",
     ["Why did the Soviet Union block road, rail and canal access to West Berlin in June 1948?", "How did the Western allies supply the city by air?",
      "How did the Soviet economy perform in the 1980s?", "How did both sides try to avoid a direct military confrontation?"],
     2, "It deals with the Soviet economy forty years later, so it does not help explain the outcome of the 1948-49 blockade",
     ["statistics on tonnes of supplies flown into West Berlin", "the diary of a Berliner living in the western sectors", "an internal Western government memo from 1948, declassified later"],
     "They will summarise each source in turn, then rank the sources from most to least reliable by deciding which is oldest.", "abcd",
     b=("the declassified 1948 memo", "D",
        ["Useful: it was written at the time for private use, so it is likely to show real intentions and fears about the risk of war (1)",
         "Useful: it comes from decision-makers who knew what options were being considered (1)",
         "Limitation: it shows only the Western viewpoint and says nothing about Soviet intentions (1)",
         "Limitation: one memo may not represent all Western policy, so it needs support from other sources (1)"]),
     c=["Adds evidence from the Soviet side, such as archive documents or a Soviet newspaper (1)",
        "Justification: the question asks why war was avoided, which depends on both sides' decisions (1)",
        "All current sources are from the West, so it would reduce one-sidedness (1)"],
     d=["Ranking reliability by age assumes older sources are more reliable (1)",
        "Reliability depends on origin, purpose and access to information, not only date (1)",
        "A later source could be more accurate (e.g. a historian with archive access) (1)"], n=3)

# 5
plan("Civil rights movements", "EASY", "A student journalist",
     "Sustained nonviolent protest can lead to legal change.",
     "How important was the Montgomery bus boycott of 1955-56 in ending segregation on public buses in the United States?",
     ["Why did the boycott begin in December 1955 after Rosa Parks was arrested?", "How did the community organise car pools and mass meetings to sustain the boycott?",
      "What caused the Wall Street Crash of 1929?", "What part did the court case Browder v. Gayle play in ending bus segregation?"],
     2, "It is about the causes of a 1929 economic crash, not the 1955-56 protest or bus segregation, so it does not help answer the research question",
     ["1956 reports from a local white-owned newspaper and a Black-owned newspaper", "the 1956 Supreme Court ruling that upheld the decision against bus segregation", "a recorded interview with a historian"],
     "He will read the sources, note down only the facts that show the boycott was important and write a persuasive article.", "abcde",
     b=("the 1956 reports from the local white-owned newspaper", "B",
        ["Useful: contemporary reports show how the boycott appeared to the local authorities and public, and may give dates and numbers (1)",
         "Useful: comparison with the Black-owned newspaper can reveal different viewpoints (1)",
         "Limitation: the paper's owners may have opposed the boycott, so it may play down its success or the community's organisation (1)",
         "Limitation: it is unlikely to show the internal organisation such as car pools in detail (1)"]),
     c=["Adds sources on other actions, such as sit-ins or the Freedom Rides, or on the role of the courts (1)",
        "Justification: 'how important' needs the boycott compared with other factors (1)",
        "Without comparison he cannot rank importance (1)"],
     d=["Noting only facts that support the boycott's importance is confirmation bias (1)",
        "It ignores evidence of other factors, such as the court case, so the conclusion would be one-sided (1)",
        "The article would persuade rather than weigh the evidence (1)"],
     e=("a recording from an oral history archive of someone who took part in the car pools",
        ["First-hand evidence of how the boycott was organised day to day (1)",
         "Adds a participant's perspective that newspapers and court rulings do not give (1)",
         "Can help judge how much the boycott put pressure on the bus company (1)"]), n=4)

# 6
plan("Colonialism and independence", "MEDIUM", "A Year 10 class",
     "Independence movements combine local organisation with international pressure.",
     "Which factors were most important in the Gold Coast becoming independent Ghana in 1957?",
     ["How did the 1948 Accra riots and the Convention People's Party increase pressure on Britain?", "How did Britain's postwar economic situation and global attitudes affect its willingness to give up colonies?",
      "How did the Indian Rebellion of 1857 begin?", "What methods did nationalists use, such as the strikes and boycotts of 'Positive Action' in 1950?"],
     2, "It is about events in India a century earlier, so it does not help explain Ghana's independence",
     ["the results of the 1951 elections in the Gold Coast", "a British Colonial Office report", "a London newspaper from March 1957"],
     "Class groups will each read one source and write a summary; the group summaries will then be combined into one answer.", "abde",
     b=("the British Colonial Office report", "B",
        ["Useful: written by officials who knew British policy and the pressure on the Empire, so can reveal British reasoning (1)",
         "Useful: official documents often contain detailed information on costs, politics and plans (1)",
         "Limitation: it presents the British viewpoint and may downplay local nationalist strength or the failures of colonial rule (1)"]),
     d=["Each group sees only one source, so nobody compares sources (1)",
        "Contradictions or bias between the sources may go unnoticed (1)",
        "Combining summaries does not by itself weigh which factor was most important (1)"],
     e=("the memoir of a Ghanaian trade unionist or party organiser",
        ["Gives an insider view of how local organisation worked (1)",
         "Balances the British documents with the nationalist perspective (1)"]), n=5)

# 7
plan("French Revolution", "MEDIUM", "A school history society",
     "Economic hardship can trigger political revolution.",
     "How far did food shortages and rising bread prices cause the outbreak of revolution in France in 1789?",
     ["How did the poor harvest of 1788 affect the price of bread?", "What grievances did ordinary people list in the cahiers de doleances in 1789?",
      "How did Napoleon's Russian campaign end in 1812?", "How did the government's debts lead to the calling of the Estates-General?"],
     2, "It concerns events 23 years after the revolution began, so cannot help explain its outbreak in 1789",
     ["bread price records from Paris markets, 1787-89", "a sample of cahiers de doleances from different regions", "a modern history of the revolution"],
     "The society will count how many cahiers mention bread and ignore those that mention taxes or the privileges of the nobility.", "abcd",
     b=("the cahiers de doleances", "B",
        ["Useful: lists of complaints written in 1789 by communities, directly showing what concerned people at the time (1)",
         "Useful: a wide range of regions and groups allows comparison (1)",
         "Limitation: they were often drafted by educated local figures such as lawyers, so may not fully express the views of the poorest (1)"]),
     c=["Adds data on wages as well as bread prices (1)",
        "Justification: hardship depends on prices relative to income, so price alone does not show how severe the shortage was (1)",
        "It would make the judgement about 'how far' more reliable (1)"],
     d=["Ignoring cahiers that mention taxes or the nobility removes evidence of other causes (1)",
        "The question asks 'how far', which requires weighing food against other grievances (1)",
        "The result would exaggerate the importance of bread (1)"], n=6)

# 8
plan("Renaissance and exploration", "MEDIUM", "A student in Mumbai, Ananya,",
     "New technologies spread ideas faster than authorities can control them.",
     "How did the printing press spread Renaissance and Reformation ideas in Europe between about 1450 and 1550?",
     ["How did Gutenberg's movable-type press work and why was it faster than copying by hand?", "How did Martin Luther's pamphlets reach large audiences after 1517?",
      "What caused the Wars of the Roses in England?", "How did authorities try to control printing?"],
     2, "It concerns a dynastic civil war in England and is not about printing or ideas, so it does not help answer the question",
     ["a modern table of estimated numbers of printing presses and towns with presses by 1500", "a pamphlet printed in German in the 1520s", "a letter by a book copyist from the 1470s"],
     "She will pick five printed works she has heard of and describe each one's influence.", "abce",
     b=("the table of numbers of presses", "B",
        ["Useful: shows how quickly printing spread to many towns and so how widely books could be produced (1)",
         "Useful: provides quantitative evidence suitable for judging speed (1)",
         "Limitation: it shows how many presses existed, not what was printed or whether ideas spread (1)",
         "Limitation: figures for 1500 are modern estimates because records are incomplete (1)"]),
     c=["Adds a source on literacy rates or readers, e.g. who could read printed texts (1)",
        "Justification: printed works could spread ideas only to people who could read them or hear them read aloud (1)",
        "It would help judge how far printing, not other means such as sermons, spread ideas (1)"],
     e=("a list of books banned by a city council in the 1520s",
        ["Direct evidence that authorities tried to control printing (1)",
         "Shows how the authorities reacted and whether control worked, helping answer sub-question D (1)"]), n=7)

# 9
plan("Ancient civilisations", "EASY", "A museum education team",
     "Geography shapes how civilisations organise themselves.",
     "How did the Nile shape the way ancient Egyptian society was organised?",
     ["How did the annual flood create fertile farmland?", "How did the pharaoh and officials control the storage and distribution of grain?",
      "How was the Great Wall of China built?", "Why did most Egyptians live close to the river?"],
     2, "It is about a Chinese structure and has no link with the Nile or Egyptian society",
     ["records of Nilometer measurements of flood heights", "tomb paintings showing farming and harvests", "a description of Egypt by the Greek historian Herodotus, written in the 5th century BCE"],
     "The team will read the sources and write down what each one says about the river.", "abde",
     b=("the description by Herodotus", "D",
        ["Useful: a detailed outsider's description of how people lived along the river, based on a visit (1)",
         "Useful: one of the few written accounts surviving from antiquity (1)",
         "Limitation: written over 2000 years after the pyramids and about a period he did not witness (1)",
         "Limitation: he relied on priests and guides and was a foreigner, so some details may be inaccurate or exaggerated (1)"]),
     d=["Writing down what each source says gives description, not explanation of how the river shaped society (1)",
        "Surviving sources mostly show elites (tombs and temples), so ordinary people's experience may be missing (1)",
        "It does not compare the sources to check consistency (1)"],
     e=("an interview with an archaeologist who has studied ancient settlement patterns",
        ["Expert knowledge of excavated evidence on where people lived (1)",
         "Evidence of settlement near the river would directly help answer sub-question D (1)"]), n=8)

# 10
plan("Partition of India", "MEDIUM", "Two students making a documentary on",
     "Rapid political decisions can have lasting human consequences.",
     "What were the human consequences of the partition of British India in 1947 for families in Punjab?",
     ["How was the boundary between India and Pakistan decided in 1947?", "How many people migrated across the new border and what difficulties did they face?",
      "What are the main features of Mughal architecture?", "How have families remembered and passed on their experiences of 1947?"],
     2, "It is about the style of buildings from earlier centuries and not about partition or its effects on people",
     ["oral history interviews recorded in the 2010s", "the 1947 boundary commission award and map", "British newspaper reports of August 1947"],
     "They will interview their own grandparents and two elderly neighbours.", "abde",
     b=("the British newspaper reports of August 1947", "B",
        ["Useful: written at the time, so they record events such as mass movement of people and violence as they were reported (1)",
         "Useful: may give dates, locations and estimates of numbers (1)",
         "Limitation: reporters were far from many events and could rely on official or second-hand information, and British viewpoint may minimise British responsibility (1)"]),
     d=["Interviewing only relatives and neighbours gives a small, similar sample (1)",
        "Relatives may leave out painful memories or give a version agreed in the family (1)",
        "Memories about events 70 years ago are shaped by later events and retelling (1)"],
     e=("an interview with a person whose family migrated in the opposite direction",
        ["Families moved both ways (e.g. Hindu and Sikh families to India, Muslim families to Pakistan), so the sample would be one-sided otherwise (1)",
         "Provides balance and allows comparison of experiences (1)",
         "Improves the reliability of conclusions about families in Punjab as a whole (1)"]), n=9)

# 11
plan("Social change and technology", "EASY", "A student, Chloe,",
     "New communication technologies change how citizens take part in politics.",
     "How did radio change political communication in the United States in the 1930s?",
     ["How many American households owned a radio by 1940?", "How did President Roosevelt use radio broadcasts known as fireside chats?",
      "Which countries joined the League of Nations in 1920?", "How did listeners respond to political broadcasts?"],
     2, "It is about membership of an international organisation, not radio or political communication in the United States",
     ["census data on radio ownership", "transcripts of fireside chats", "letters sent by listeners to the White House"],
     "She will read the transcripts and decide whether they were persuasive by judging how persuasive she finds them herself.", "abcd",
     b=("the letters from listeners to the White House", "D",
        ["Useful: unprompted, first-hand reactions from ordinary citizens at the time (1)",
         "Useful: many letters can show a range of views and the reasons people gave (1)",
         "Limitation: only people who chose to write are represented, often supporters, so they may not be typical (1)"]),
     c=["Adds a source on newspaper circulation or other political media of the time (1)",
        "Justification: to judge how radio 'changed' communication she needs to compare it with earlier methods (1)",
        "It would make the claim of change more convincing (1)"],
     d=["Her personal judgement is subjective and based on modern attitudes (1)",
        "It does not show how 1930s audiences actually responded (1)"], n=10)

# 12
plan("Civil rights movements", "MEDIUM", "A school debating club",
     "Different methods of protest can pursue the same goal.",
     "Which was more effective in winning votes for women in Britain: the peaceful campaigning of the suffragists or the militant tactics of the suffragettes?",
     ["What methods did the suffragists of the NUWSS use, such as petitions and marches?", "What militant actions did the suffragettes of the WSPU, founded in 1903, carry out?",
      "What was the Great Exhibition of 1851?", "How did women's work during the First World War affect attitudes to women's votes?"],
     2, "It is about a trade exhibition and has no link with votes for women or protest methods",
     ["a 1913 newspaper cartoon mocking suffragettes", "the Representation of the People Act of 1918", "membership figures of the NUWSS and the WSPU"],
     "The club will split into two teams, one for each group; each team will argue its case and the audience will vote.", "abde",
     b=("the 1913 newspaper cartoon", "B",
        ["Useful: shows how some of the press and public viewed suffragette militancy at the time (1)",
         "Useful: cartoons show contemporary attitudes (1)",
         "Limitation: its purpose is to mock, so it exaggerates and is biased against the suffragettes (1)",
         "Limitation: it does not give facts about the actions themselves or their effect on politicians (1)"]),
     d=["A debate tests persuasive skill, not the weight of evidence (1)",
        "Each team ignores factors other than its own group, such as the First World War (1)",
        "The audience vote shows opinion, which may not match historical evidence (1)"],
     e=("a record of parliamentary debates from 1917 on women's suffrage",
        ["Shows what politicians said about why they changed their position (1)",
         "Helps judge whether protest or other factors influenced the decision (1)"]), n=11)

# 13
plan("Colonialism and independence", "HARD", "A Year 11 team",
     "Imposed borders can create long-term instability.",
     "How have the borders drawn at the Berlin Conference of 1884-85 affected African states since independence?",
     ["Which European powers attended the Berlin Conference and what rules did they agree for claiming territory?", "How did colonial borders divide some ethnic groups and join others in one state?",
      "What were the main crops grown in colonial Brazil?", "How did independent African states deal with colonial borders, for example in the 1964 Organisation of African Unity resolution?"],
     2, "It is about South America's colonial economy and has no link with Africa or its borders",
     ["a map of modern Africa overlaid with the regions of ethnic groups", "the General Act of the Berlin Conference, 1885", "a speech by an African head of state from the 1960s"],
     "The team will list conflicts in African countries since 1960 and attribute each to colonial borders.", "abcd",
     b=("the General Act of the Berlin Conference", "A",
        ["Useful: the primary document records exactly which powers agreed to what rules, e.g. the principle of effective occupation (1)",
         "Useful: it is an official agreement, so accurate on the decisions made (1)",
         "Limitation: no African representatives took part, so it shows only the Europeans' view (1)",
         "Limitation: it did not itself draw most borders; these were later set by bilateral treaties (1)"]),
     c=["Adds comparison with states where colonial borders have been stable, or with causes of conflict not linked to borders (1)",
        "Justification: it tests whether borders, rather than other factors, explain the conflicts (1)",
        "Without comparison, the claim that borders caused conflicts cannot be judged (1)"],
     d=["Attributing every conflict to borders assumes the cause instead of testing it (1)",
        "Other causes such as Cold War interference, resources and leadership are ignored (1)",
        "The list would be one-sided and not reliable evidence (1)"], n=12)

# 14
plan("Industrial Revolution", "EASY", "A student, Daniel,",
     "Rapid growth can outpace a society's ability to protect its people.",
     "To what extent did rapid urban growth in industrial Britain cause the public health crisis of the 1830s and 1840s?",
     ["How did the population of industrial towns such as Manchester change between 1801 and 1851?", "What were housing and sanitation like in working-class districts?",
      "Who invented the spinning jenny?", "How did the cholera epidemics and the 1842 sanitary report lead to the Public Health Act of 1848?"],
     2, "It is about an inventor of a machine, not about towns, health or sanitation",
     ["census returns for 1801 to 1851", "the 1842 report on the sanitary condition of the labouring population", "a letter from a doctor in 1832"],
     "He will read each source and write a timeline of events.", "abde",
     b=("the 1842 sanitary report", "B",
        ["Useful: it collected evidence from medical officers in many towns about housing, water and waste (1)",
         "Useful: it was an official report that influenced law, showing how seriously the problem was taken (1)",
         "Limitation: the author campaigned for reform, partly to cut the costs of poor relief, so the picture could be selective (1)",
         "Limitation: it mostly reports the views of officials, not the residents (1)"]),
     d=["A timeline shows the order of events, not what caused what (1)",
        "It cannot judge 'to what extent' urban growth was the cause (1)"],
     e=("the minute books of a town council",
        ["Shows what local authorities decided or failed to do about water and drains (1)",
         "Evidence of how far local government could cope with growth (1)"]), n=13)

# 15
plan("World War I", "HARD", "A history club in Singapore",
     "Peace settlements can create the conditions for later conflict.",
     "To what extent did the Treaty of Versailles (1919) contribute to the outbreak of the Second World War?",
     ["What were the terms of the treaty on territory, armed forces and reparations?", "How did Germans react to the 'war guilt' clause?",
      "How did trench warfare work on the Western Front?", "How did the Great Depression and the rise of the Nazi Party add to Germany's problems after 1929?"],
     2, "It is about fighting methods in 1914-18, not the peace terms or the later outbreak of war",
     ["the text of Articles 231 and 232 of the treaty", "a German newspaper editorial of June 1919", "a 1919 book by a British economist who attended the peace talks"],
     "Each member will be given one source and will rate its usefulness from 1 to 5; the club will then average the ratings.", "abcde",
     b=("the 1919 book by the British economist", "B",
        ["Useful: written by someone present at the talks who knew the thinking behind the terms (1)",
         "Useful: it predicts economic problems from the reparations, evidence of contemporary criticism (1)",
         "Limitation: the author resigned in protest, so it is opinionated and written to persuade (1)",
         "Limitation: it gives a prediction, not what happened later, and does not cover the other causes of war in 1939 (1)"]),
     c=["Adds sources on other causes of the war, such as appeasement, the Depression or Hitler's foreign policy (1)",
        "Justification: 'to what extent' requires the treaty's role to be weighed against other causes (1)",
        "It would give a balanced judgement (1)"],
     d=["Ratings are subjective, so members will differ for personal reasons (1)",
        "Averaging hides the reasons for each rating, so it does not evaluate origin and purpose (1)"],
     e=("a diary of a German citizen written during the 1920s",
        ["Contemporary, personal evidence of how ordinary Germans lived with the treaty's effects (1)",
         "Adds a view of the long-term feeling of resentment, complementing the editorial (1)"]), n=14)

# 16
plan("World War II", "EASY", "A student, Noor, preparing an exhibition",
     "Governments and individuals make different choices when people face persecution.",
     "Why did Britain admit unaccompanied Jewish children from Nazi-controlled Europe in 1938-39 but not their parents?",
     ["What happened on Kristallnacht in November 1938 that alarmed the world?", "How did the British government and refugee organisations arrange the Kindertransport?",
      "How did the Battle of Midway change naval power in the Pacific?", "Why were adult refugees admitted in much smaller numbers?"],
     2, "It is about the war in the Pacific in 1942, not about refugees or British policy in 1938-39",
     ["a record of a House of Commons debate in November 1938", "testimonies of Kindertransport survivors recorded decades later", "a leaflet issued by a refugee committee"],
     "Noor will quote survivors in her exhibition and add short facts from the debate.", "abde",
     b=("the record of the House of Commons debate", "D",
        ["Useful: shows what politicians said and the reasons given for policy at the time (1)",
         "Useful: an official record, so words are accurately recorded (1)",
         "Limitation: speeches show public arguments, which may differ from private motives, and only some members spoke (1)"]),
     d=["Quoting survivors emphasises emotion and experience, not why the government decided as it did (1)",
        "The exhibition would describe events rather than answer the 'why' question (1)"],
     e=("an interview with a historian specialising in British refugee policy",
        ["Expert who has examined government files and could explain the reasons for the policy (1)",
         "Could explain the differences between children and adults in immigration rules (1)",
         "Provides analysis that testimonies alone cannot give (1)"]), n=15)

# 17
plan("Cold War", "HARD", "A podcast team",
     "Communication and miscommunication influence how crises escalate.",
     "How did communication between Washington and Moscow help end the Cuban Missile Crisis of October 1962?",
     ["Why did the Soviet Union place nuclear missiles in Cuba?", "What messages were exchanged between the two leaders during the thirteen days of the crisis?",
      "How did anti-war protest develop on American university campuses in the late 1960s?", "What agreement ended the crisis, including the removal of missiles from Cuba and from Turkey?"],
     2, "It is about protest during the Vietnam War several years later, not about the 1962 crisis",
     ["declassified letters between the two governments", "a memoir by a US presidential adviser published in the 1960s", "newspaper front pages from 27-29 October 1962"],
     "The team will rely on the declassified letters and the memoir to answer all four sub-questions.", "abde",
     b=("the memoir by the US presidential adviser", "D",
        ["Useful: written by someone who took part in the discussions, so has inside detail (1)",
         "Useful: it explains how and why decisions were made (1)",
         "Limitation: the adviser defends his government's actions and may leave out sensitive matters, e.g. the secret agreement about the missiles in Turkey, which stayed secret for years (1)",
         "Limitation: written after the events, so memory and hindsight may distort it (1)"]),
     d=["Both sources come from governments and one is American, so the Soviet view is missing (1)",
        "Using two sources for four sub-questions gives thin evidence for some of them (1)",
        "Letters and a memoir may not show the secret or informal contacts (1)"],
     e=("documents from Soviet archives",
        ["They would show the Soviet leadership's reasoning and responses (1)",
         "Communication involved both sides, so one-sided evidence gives an incomplete answer (1)"]), n=16)

# 18
plan("Civil rights movements", "HARD", "A Grade 10 class",
     "Young people can drive political change.",
     "How did the 1976 Soweto uprising change the struggle against apartheid?",
     ["Why did students protest against the use of Afrikaans as a language of instruction?", "How did the police respond to the march of 16 June 1976?",
      "Why did the Boer War begin in 1899?", "How did international reaction and later sanctions affect the apartheid government?"],
     2, "It is about a war from 77 years earlier and not about the Soweto uprising or its effects",
     ["press photographs from 16 June 1976", "testimony from participants collected in the 1990s by South Africa's Truth and Reconciliation Commission", "a United Nations Security Council resolution of 1976"],
     "The class will examine the photographs and write captions for each one.", "abde",
     b=("the testimony collected by the Truth and Reconciliation Commission", "A",
        ["Useful: first-hand accounts from participants explain their motives and feelings (1)",
         "Useful: collected systematically by an official body, with many witnesses (1)",
         "Limitation: given about 20 years later, so memory may be affected by later events (1)",
         "Limitation: witnesses may give accounts that reflect the commission's aim of national reconciliation or their own interests (1)"]),
     d=["Photographs capture a moment and do not explain causes or later effects (1)",
        "Photographers choose what to record, so the set may be selective (1)",
        "Captions describe the image and do not show how the struggle changed (1)"],
     e=("a government document from 1974 ordering the use of Afrikaans in schools",
        ["It is the cause of the protest, directly relevant to sub-question A (1)",
         "Shows the authorities' reasoning, so allows comparison with students' complaints (1)",
         "Official, dated evidence is more reliable on what was ordered than later memory (1)"]), n=17)

# 19
plan("Renaissance and exploration", "MEDIUM", "A history class",
     "Encounters between societies transfer goods, ideas and diseases.",
     "What were the most important consequences of the Columbian Exchange for people in the Americas and Europe after 1492?",
     ["Which crops and animals crossed the Atlantic, such as potatoes, maize, horses and sugar?", "How did diseases such as smallpox affect Indigenous populations?",
      "What building innovations did Brunelleschi introduce in Florence?", "How did the Exchange change diets and population in Europe and Africa?"],
     2, "It is about Renaissance architecture in Italy, not about the transfer of goods, people or diseases across the Atlantic",
     ["a table of estimates of Indigenous population before and after contact", "a 16th-century Spanish colonial official's report", "archaeological evidence of crop remains"],
     "Students will choose the consequence they find most interesting and research it in depth.", "abcde",
     b=("the table of population estimates", "B",
        ["Useful: shows the scale of decline in numbers, supporting the importance of disease (1)",
         "Useful: quantitative evidence allows comparison between regions and times (1)",
         "Limitation: modern estimates with great uncertainty because records before contact are lacking, and the table does not show causes (1)"]),
     c=["Decides criteria for 'important', such as number of people affected, how long the effect lasted or how widely it spread, before choosing (1)",
        "Justification: the question asks for the most important, so a clear measure is needed to compare consequences (1)",
        "It makes the judgement systematic, not a matter of personal taste (1)"],
     d=["Researching only one consequence prevents comparison with others (1)",
        "So the 'most important' claim cannot be supported (1)"],
     e=("an interview with an agricultural historian",
        ["Expert knowledge of how crops spread and their effect on food supply (1)",
         "Evidence for sub-question D on diets and population (1)"]), n=18)

# 20
plan("French Revolution", "HARD", "A student writing a school paper",
     "Ideas of liberty can be claimed by people who were excluded from them.",
     "How did the ideas of the French Revolution influence the Haitian Revolution of 1791-1804?",
     ["How did the 1789 Declaration of the Rights of Man and of the Citizen spark debate in Saint-Domingue?", "What was society in Saint-Domingue like, with enslaved Africans, free people of colour and white planters?",
      "What did the Congress of Vienna decide about Poland in 1815?", "How did leaders such as Toussaint Louverture lead the revolt and resist French forces?"],
     2, "It is about Poland in 1815 and has no link with Saint-Domingue, Haiti or the French Revolution's ideas",
     ["a 1791 letter from a planter in Saint-Domingue", "a proclamation issued by a French commissioner in 1793 freeing enslaved people", "a history of the revolution by a modern Haitian historian"],
     "The student will read each source and write a one-paragraph summary.", "abce",
     b=("the planter's letter of 1791", "B",
        ["Useful: a contemporary account from inside the colony, giving the planters' view of the unrest and the arguments about rights (1)",
         "Useful: shows the fear that revolutionary ideas created among slave owners (1)",
         "Limitation: planters opposed freedom, so the letter is biased and may exaggerate threats or belittle the enslaved (1)",
         "Limitation: it gives no direct view of the enslaved people's motives (1)"]),
     c=["Adds accounts that show the viewpoint of the formerly enslaved, e.g. leaders' proclamations or later testimonies (1)",
        "Justification: all the sources so far come from planters, officials or historians (1)",
        "It would show whether revolutionary ideas or their own aims drove the revolt (1)"],
     e=("the Haitian Declaration of Independence of 1804",
        ["It shows how the leaders used the language of liberty and rights in their own words (1)",
         "A primary source from the end of the revolution, directly relevant to influence of ideas (1)",
         "Allows comparison with the 1789 Declaration (1)"]), n=19)
