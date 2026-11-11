import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write

S = "Integrated Humanities"

def plan(topic, diff, ctx, parts):
    PP(S, "H-EVALUATE-PLAN", topic, diff, ctx, parts, sub="Evaluate an investigation plan")

# ---------------------------------------------------------------- EVALUATE-PLAN
plan("Geography: Urban", "EASY",
 "Dana is investigating whether a new cycle lane on Mill Road in the town of Eastfield has reduced car use on the school run. Research question: 'To what extent has the Mill Road cycle lane reduced the number of students arriving at school by car?' Sub-questions: (1) How many students cycle to school now compared with before the lane opened? (2) How many cars drop students off at the school gate on a normal morning? (3) Are bicycles better than cars? Planned sources: Source A, the council's before-and-after traffic counts for Mill Road; Source B, a questionnaire given to 40 parents at the school gate on Monday mornings; Source C, a blog by a local cycling campaign.",
 [part("Identify", "Identify the weakest sub-question and explain why it is weak.", 3,
       ["Identifies sub-question (3) 'Are bicycles better than cars?' (1)", "It is too broad/opinion-based and cannot be answered with evidence (1)", "It does not help answer the research question about car use on the school run (1)"], "B",
       "Sub-question 3: broad, opinion-based, not linked to car use on the school run."),
  part("Evaluate", "Evaluate the choice of Source A, the council traffic counts, for this investigation.", 4,
       ["Strength: counts are numerical and allow a before/after comparison (1)", "Strength: collected by an official body using a consistent method, so likely reliable (1)", "Limitation: counts all vehicles on Mill Road, not only school-run journeys (1)", "Limitation: dates, weather or time of day may differ between the two counts (1)"], "D",
       "Useful, numerical and official, but it covers all traffic and may not be comparable."),
  part("Suggest", "Suggest one change that would improve the plan and justify it.", 3,
       ["Suitable change e.g. count cars and cycles at the school gate on several mornings (1)", "Justification: gives direct data on the school run (1)", "Several days remove the effect of one unusual day / improves reliability (1)"], "B",
       "Add timed gate counts over several days, giving direct and more reliable data."),
  part("Outline", "Outline one limitation of giving the questionnaire only at the school gate on Monday mornings.", 2,
       ["Limitation identified e.g. only parents who come to the gate are reached, missing those whose children cycle or walk alone (1)", "Explanation: sample is biased/unrepresentative, so results may not show the true pattern (1)"], "D",
       "Biased sample: only gate parents on one day.")])

plan("Geography: Environment", "EASY",
 "Leo is studying how mangrove loss has affected fishing families in the coastal village of Sungai Kecil. Research question: 'How has the clearing of mangroves changed the lives of fishing families in Sungai Kecil since 2000?' Sub-questions: (1) How much mangrove area has been cleared since 2000? (2) How have fish catches changed over the same period? (3) What is the best way to protect the world's forests? (4) How do families describe changes to their income and safety during storms? Planned sources: Source A, satellite images from a government agency; Source B, interviews with six fishers chosen by the village head; Source C, a tourism brochure for the region. Method: Leo will visit the village for one weekend.",
 [part("Identify", "Identify the weakest sub-question and explain why it is weak.", 3,
       ["Identifies sub-question (3) (1)", "It is global in scale whereas the research question is local to one village (1)", "'Best way' invites opinion and is not focused on fishing families or on mangroves (1)"], "B",
       "Sub-question 3: too broad, wrong scale."),
  part("Evaluate", "Evaluate the choice of Source B, interviews with six fishers chosen by the village head.", 3,
       ["Strength: first-hand local knowledge of changes over time (1)", "Limitation: village head chose the fishers, so they may share one view / selection bias (1)", "Limitation: six people is a small sample and memories of changes since 2000 may be inaccurate (1)"], "D",
       "First-hand but possibly biased and small."),
  part("Suggest", "Suggest one way Leo could improve the plan to show how catches have changed, and justify your suggestion.", 3,
       ["Suitable change e.g. obtain catch records from the local fisheries office (1)", "Provides measured data rather than opinion (1)", "Allows Leo to compare catches with the satellite evidence of mangrove loss (1)"], "B",
       "Use fisheries catch records: objective data to compare with mangrove loss."),
  part("Outline", "Outline one limitation of using satellite images to study mangrove loss.", 2,
       ["Limitation e.g. cloud cover or low resolution can hide small areas of clearing (1)", "Images show how much was lost but not why, or the effect on people (1) (accept images may not be available for every year)"], "D",
       "Resolution/cloud problems; shows what changed but not causes or impacts."),
  part("Justify", "Justify why Leo should also interview a coastal ecologist.", 2,
       ["Ecologist can explain the role of mangroves as fish nurseries and storm barriers (1)", "Gives expert, scientific explanation that links mangrove loss to falling catches (1)"], "B",
       "Expert explains how mangrove loss reduces fish stocks and storm protection.")])

plan("History: Cold War", "HARD",
 "A museum is planning a one-room exhibition for 13 to 15 year olds called 'The Berlin Airlift, 1948-49'. Enquiry question: 'To what extent did the Berlin Airlift strengthen unity among the Western Allies?' Sub-questions: (1) Why did the Soviet Union blockade the western sectors of Berlin in 1948? (2) How did the Western Allies organise the airlift? (3) How did people in West Berlin experience the airlift? (4) Was Stalin a bad person? Planned sources: Source A, statistics on flights and supplies flown into Berlin; Source B, the diary of a West Berlin teenager; Source C, an editorial from a Soviet newspaper in 1948. Method: the curator will test draft panels on a group of 20 students and collect their comments.",
 [part("Identify", "Identify the weakest sub-question and explain why it is weak.", 3,
       ["Identifies sub-question (4) (1)", "It asks for a moral judgement about a person, not an explanation of events (1)", "It does not help judge Western unity, which is the focus of the enquiry (1)"], "B",
       "Sub-question 4: moral judgement, off-focus."),
  part("Evaluate", "Evaluate the value and limitation of Source C, the Soviet newspaper editorial, for this exhibition.", 4,
       ["Value: shows how the Soviet government justified the blockade to its own people (1)", "Value: offers a second perspective so panels are not one-sided (1)", "Limitation: state-controlled press, so likely propaganda that does not show private views (1)", "Limitation: says little about Western unity, the focus of the enquiry (1)"], "D",
       "Valuable for Soviet viewpoint; limited as propaganda and not on unity."),
  part("Suggest", "Replace sub-question (4) with a better sub-question and justify your choice.", 3,
       ["Suitable focused sub-question e.g. 'How did Britain, France and the USA cooperate or disagree during the blockade?' (1)", "Justification: directly tests unity (1)", "Allows use of Sources A and C to compare action and attitudes (1)"], "D",
       "e.g. How did the Western Allies cooperate or disagree during the blockade? Links directly to unity."),
  part("Outline", "Outline one limitation of testing draft panels on 20 students.", 3,
       ["Limitation: 20 students is a small sample (1)", "Students from one group may not represent all visitors (1)", "Comments on how interesting panels are do not show whether visitors learn about unity / may be polite (1)"], "D",
       "Small, unrepresentative sample; opinions not learning."),
  part("Justify", "Justify the use of one further source to strengthen the exhibition.", 2,
       ["Suitable source e.g. a letter or memoir by a Western diplomat or military officer (1)", "Justification: shows how far the Allies agreed in private, directly testing the enquiry question (1)"], "B",
       "e.g. diplomat memoir: shows Allied cooperation/disagreement.")])

plan("Economics: Trade", "EASY",
 "Mei Ling's school canteen buys coffee for staff. She is asking: 'Should the canteen switch to Fairtrade-certified coffee?' Sub-questions: (1) What minimum price and extra premium do Fairtrade farmers receive? (2) How much more per kilogram would the canteen pay? (3) Do people like coffee? Planned sources: Source A, the website of a Fairtrade organisation; Source B, price lists from the canteen's supplier; Source C, a survey of 30 teachers filling in a form in the staffroom at break.",
 [part("Identify", "Identify the weakest sub-question and explain why it is weak.", 3,
       ["Identifies sub-question (3) (1)", "It is too simple/general and not about Fairtrade or the decision (1)", "Answer would not help decide whether to switch, so it is not focused on the research question (1)"], "B",
       "Sub-question 3: too general and not linked to Fairtrade."),
  part("Evaluate", "Evaluate the choice of Source A, the website of a Fairtrade organisation.", 3,
       ["Strength: gives the official criteria and premium amounts (1)", "Limitation: the organisation promotes Fairtrade so it may be biased (1)", "Limitation: it does not give independent evidence of how far farmers' lives actually improve (1)"], "D",
       "Authoritative on rules but promotional."),
  part("Suggest", "Suggest one change that would improve the plan and justify it.", 3,
       ["Suitable change e.g. add a sub-question or source on independent studies of Fairtrade's effects on farmers (1)", "Justification: balances the organisation's own claims (1)", "Helps the canteen decide using evidence about benefits as well as cost (1)"], "B",
       "Add independent studies for balance."),
  part("Outline", "Outline one limitation of surveying 30 teachers in the staffroom at break.", 2,
       ["Only teachers are asked, not other coffee buyers such as support staff or students (1)", "Small, convenient sample, so results may not represent everyone (1)"], "D",
       "Unrepresentative convenience sample."),
  part("Justify", "Justify why Mei Ling should interview the canteen manager.", 2,
       ["Manager knows the budget and what price rise is affordable (1)", "Provides practical constraints needed to answer 'should' the canteen switch (1)"], "B",
       "Manager knows the budget/practical constraints.")])

plan("Society: Migration", "MEDIUM",
 "Aisha is researching how families who migrated to the district of Rosedale in the 1970s have shaped community life. Research question: 'How have migrant families shaped community life in Rosedale since the 1970s?' Sub-questions: (1) When and why did the families arrive? (2) Which shops, places of worship and clubs did they set up? (3) Is immigration good or bad for a country's economy? Planned sources: Source A, census figures for Rosedale from 1971 and 2021; Source B, interviews with five grandparents who arrived in the 1970s; Source C, the archive of the local newspaper. Method: Aisha will record the interviews at her grandparents' community centre.",
 [part("Identify", "Identify the weakest sub-question and explain why it is weak.", 3,
       ["Identifies sub-question (3) (1)", "It is national/global in scale and Aisha's inquiry is about one district (1)", "It asks for a good/bad judgement which cannot be answered by a local oral history (1)"], "B",
       "Sub-question 3: scale too large, judgement."),
  part("Evaluate", "Evaluate the choice of Source B, interviews with five grandparents.", 3,
       ["Strength: first-hand memories of arrival and of setting up community life (1)", "Limitation: memories after 50 years may be incomplete or selective (1)", "Limitation: five people from one community give a small, similar set of views (1)"], "D",
       "First-hand but memory and sample limits."),
  part("Suggest", "Suggest one change to the plan that would improve the evidence about 'community life' and justify it.", 3,
       ["Suitable change e.g. add a younger second-generation interviewee or longer-time residents who did not migrate (1)", "Gives a different perspective on change over time (1)", "Reduces reliance on one age group/community so conclusions are balanced (1)"], "D",
       "Add a second-generation or non-migrant resident for balance."),
  part("Outline", "Outline one limitation of recording interviews only at the community centre.", 2,
       ["Interviewees may be those who are active in the community, not representative of all migrants (1)", "Setting may make people give more positive or formal answers (1)"], "D",
       "Selection and setting bias."),
  part("Justify", "Justify why Aisha should interview a local shopkeeper.", 2,
       ["Shopkeeper has seen business and customers change over decades (1)", "Offers evidence on economic and social links between communities (1)"], "B",
       "Shopkeeper observed economic/social change.")])

plan("Society: Media", "HARD",
 "Ravi is investigating how social-media feeds shape students' views of local issues. Research question: 'To what extent does a teenager's social-media feed influence their opinions about issues in our town?' Sub-questions: (1) Which platforms do students aged 13-15 use for news? (2) How often do they see posts about local issues? (3) Are social-media companies evil? (4) Can students who rely on feeds spot a false claim in a short test? Planned sources: Source A, a national survey of young people's media use (2024, fictional) with 2,000 respondents; Source B, a questionnaire completed by 60 students at his school; Source C, a content analysis of the 20 most recent posts on his own feed about the town.",
 [part("Identify", "Identify the weakest sub-question and explain why it is weak.", 3,
       ["Identifies sub-question (3) (1)", "It is a loaded, opinion-based question, not researchable with evidence (1)", "It does not address influence on opinions about local issues (1)"], "B",
       "Sub-question 3: loaded opinion question."),
  part("Evaluate", "Evaluate the choice of Source A, the national survey.", 4,
       ["Strength: large sample of 2,000 gives a broad picture (1)", "Strength: probably designed by experts and uses consistent questions (1)", "Limitation: national figures may not match Ravi's town or school (1)", "Limitation: self-reported use and a fixed publication date, so it may not capture current habits (1)"], "D",
       "Large but national, self-reported."),
  part("Suggest", "Suggest one change that would improve the plan to measure influence, and justify it.", 3,
       ["Suitable change e.g. ask students to keep a diary or collect feeds from several students for a week (1)", "Justification: shows what students actually see rather than memory (1)", "Allows comparison between feeds and opinions, addressing 'influence' (1)"], "B",
       "Feed diaries from several students; evidence of actual exposure."),
  part("Outline", "Outline one limitation of analysing the 20 most recent posts on Ravi's own feed.", 3,
       ["Feed is personalised by an algorithm so reflects only Ravi's interests (1)", "20 posts from one person is a very small sample (1)", "Choosing the 'most recent' may not represent typical posts over time (1)"], "D",
       "Personalised, small, unrepresentative."),
  part("Justify", "Justify why Ravi should interview a teacher responsible for media literacy.", 2,
       ["Teacher has experience of how students judge online information (1)", "Gives expert, informed context for interpreting survey results (1)"], "B",
       "Expert view on students' evaluation of information.")])

plan("Industrial Revolution", "EASY",
 "A local history society is planning a display called 'Children in the cotton mills, 1800-1850'. Enquiry question: 'How did factory work change the lives of children in Lancashire cotton towns?' Sub-questions: (1) What jobs did children do inside the mills? (2) What changes did the Factory Act of 1833 bring? (3) Why were machines invented? Planned sources: Source A, evidence given to a parliamentary inquiry in 1832 by former child workers; Source B, a mill owner's wage book; Source C, a modern school textbook.",
 [part("Identify", "Identify the weakest sub-question and explain why it is weak.", 3,
       ["Identifies sub-question (3) (1)", "It is too broad and not about children (1)", "Answer would not show how children's lives changed, so it does not support the enquiry question (1)"], "B",
       "Sub-question 3: too broad, not about children."),
  part("Evaluate", "Evaluate the choice of Source A, evidence given to the 1832 parliamentary inquiry.", 3,
       ["Strength: first-hand accounts from people who worked in mills (1)", "Limitation: questions were chosen by campaigners, so evidence may be selective (1)", "Limitation: witnesses may have exaggerated or been coached (accept recorded by adults, not children) (1)"], "D",
       "First-hand but selected and possibly shaped."),
  part("Suggest", "Suggest one change that would improve the display and justify it.", 3,
       ["Suitable change e.g. add factory inspectors' reports or a mill owner's point of view (1)", "Gives a different perspective (1)", "Makes display balanced and lets visitors compare claims (1)"], "D",
       "Add inspector/owner views for balance."),
  part("Outline", "Outline one limitation of relying on written sources for this display.", 2,
       ["Many working children could not read or write, so few left their own accounts (1)", "Written records were usually made by adults, owners or officials (1)"], "D",
       "Children's voices missing."),
  part("Justify", "Justify why the society should visit a museum of industry.", 2,
       ["Museum holds objects/machines and photographs from mills (1)", "Provides visual evidence of working conditions to engage visitors (1)"], "B",
       "Objects and photos show conditions.")])

plan("Geography: Tourism", "MEDIUM",
 "Tomas is investigating tourism in the seaside town of Port Selma (a fictional town). Research question: 'To what extent does tourism benefit the people who live in Port Selma?' Sub-questions: (1) What share of local jobs depends on tourism? (2) How have rents changed since more homes were turned into holiday lets? (3) Why do tourists like beaches? (4) How do residents feel about crowding in summer? Planned sources: Source A, statistics published by the town's tourism board; Source B, letters to the local newspaper over five years; Source C, an interview with a hotel owner. Method: an online questionnaire sent to residents through a town social-media group.",
 [part("Identify", "Identify the weakest sub-question and explain why it is weak.", 3,
       ["Identifies sub-question (3) (1)", "It focuses on tourists' preferences, not on residents, who are the focus of the research question (1)", "Answer would not show benefits or costs for the town (1)"], "B",
       "Sub-question 3: about tourists, not residents."),
  part("Evaluate", "Evaluate the choice of Source A, the tourism board's statistics.", 4,
       ["Strength: numerical data on jobs and visitors, easy to compare over time (1)", "Strength: collected systematically across the whole town (1)", "Limitation: the board promotes tourism so may emphasise positive figures (1)", "Limitation: counts jobs but not whether pay is low or seasonal / does not show costs to residents (1)"], "D",
       "Numerical but promotional and incomplete."),
  part("Suggest", "Suggest one change that would improve the plan and justify it.", 3,
       ["Suitable change e.g. add a sub-question on who receives the income from tourism (1)", "Justification: benefits may be uneven between owners and residents (1)", "Allows Tomas to judge 'to what extent' rather than simply list benefits (1)"], "B",
       "Add a sub-question on distribution of benefits to allow judgement."),
  part("Outline", "Outline one limitation of the online questionnaire shared in a social-media group.", 2,
       ["Only residents with internet access who use the group respond, so some groups are missed (1)", "Respondents choose themselves and may be those with strong opinions (1)"], "D",
       "Self-selected, excludes some residents."),
  part("Justify", "Justify why Tomas should interview a seasonal worker.", 2,
       ["Seasonal workers experience jobs that may be insecure and low paid (1)", "Gives a different perspective from the hotel owner for balance (1)"], "B",
       "Different perspective on job security.")])

plan("Economics: Money", "HARD",
 "Wanjiru is studying how mobile money (money held and sent through a mobile phone) has changed the saving habits of traders in a market in a mid-sized Kenyan town. Research question: 'To what extent has mobile money changed how market traders save?' Sub-questions: (1) What share of traders use mobile money for daily payments? (2) How has the amount traders save changed since they began using it? (3) Is mobile money better than the euro? (4) What fees do traders pay? Planned sources: Source A, a central bank report on financial inclusion; Source B, a press release from a mobile-network operator; Source C, interviews with 12 traders at their stalls with a translator.",
 [part("Identify", "Identify the weakest sub-question and explain why it is weak.", 3,
       ["Identifies sub-question (3) (1)", "It compares a payment method with a currency; they are different things, so the comparison is not valid (1)", "It is not about saving by traders in this market, the focus of the research question (1)"], "B",
       "Sub-question 3: invalid comparison, off focus."),
  part("Evaluate", "Evaluate the choice of Source B, the press release from the mobile-network operator.", 3,
       ["Strength: gives national data on users and transactions that the company holds (1)", "Limitation: company wants to promote its service so may select positive figures (1)", "Limitation: data covers all customers and not traders' savings in this market (1)"], "D",
       "Detailed data but promotional and not specific."),
  part("Suggest", "Suggest one change that would improve the plan to show whether mobile money caused any change, and justify it.", 3,
       ["Suitable change e.g. compare traders who use mobile money with traders who do not (1)", "Justification: comparison group shows whether saving differences are linked to mobile money (1)", "Reduces the chance that other factors, such as business growth, explain the change (1)"], "D",
       "Comparison group allows more valid conclusions."),
  part("Outline", "Outline one limitation of using interviews with a translator to collect information about traders' savings.", 3,
       ["Traders may be unwilling to share income/savings details (1)", "Meaning may be lost or changed in translation (1)", "Presence of a stranger and translator may change answers (accept small sample of 12) (1)"], "D",
       "Sensitive topic; translation; small sample."),
  part("Justify", "Justify why Wanjiru should interview a microfinance officer.", 2,
       ["Officer sees many savers/borrowers and knows how products compare with mobile money (1)", "Provides expert evidence on risks and benefits that traders may not mention (1)"], "B",
       "Expert broad perspective.")])

plan("Geography: Pollution", "MEDIUM",
 "A school eco-club studies plastic pollution in Calder Brook, a stream flowing through a town. Research question: 'What are the main sources of plastic pollution in Calder Brook and how could they be reduced?' Sub-questions: (1) What types and amounts of plastic can be collected at three sites along the stream? (2) What land uses are found near each site? (3) How does plastic harm marine life around the world? (4) Which reduction measures have worked in similar towns? Planned sources: Source A, litter counts from a 10 m stretch at each of the three sites on one Saturday; Source B, the council's annual waste report; Source C, a video made by an environmental campaign group.",
 [part("Identify", "Identify the weakest sub-question and explain why it is weak.", 3,
       ["Identifies sub-question (3) (1)", "It is global in scale while the research question is about one stream (1)", "It does not help identify sources or reduction measures for Calder Brook (1)"], "B",
       "Sub-question 3: global scale, not about sources."),
  part("Evaluate", "Evaluate the choice of Source C, the video made by a campaign group.", 3,
       ["Strength: shows memorable images and examples of solutions (1)", "Limitation: campaigners may exaggerate or select dramatic cases (1)", "Limitation: not specific to Calder Brook, so evidence may not apply (1)"], "D",
       "Engaging but biased and not local."),
  part("Suggest", "Suggest one change to Source A that would improve the reliability of the data, and justify it.", 3,
       ["Suitable change e.g. repeat counts on several days, including after rain (1)", "Justification: one day may be unusual, repeats show typical amounts (1)", "Rain can wash litter into the stream so conditions affect results (1)"], "B",
       "Repeat counts on different days and weather."),
  part("Outline", "Outline one limitation of using three sites only.", 2,
       ["Three sites may not represent the whole stream (1)", "Sources of plastic between sites could be missed (1)"], "D",
       "Small sample of locations."),
  part("Justify", "Justify why the club should interview a council waste officer.", 2,
       ["Officer knows where litter collections and bins are located and costs of measures (1)", "Gives evidence of what solutions are realistic for this town (1)"], "B",
       "Practical local expertise.")])

plan("History: Rights and Equality", "EASY",
 "A school is creating a wall exhibition on how women won the right to vote in New Zealand in 1893. Enquiry question: 'Which factors were most important in winning the vote for women in New Zealand?' Sub-questions: (1) What role did women's campaign groups play? (2) How did the 1893 petition show public support? (3) Were women in the past happier? (4) Why did some politicians oppose votes for women? Planned sources: Source A, the petition presented to parliament in 1893; Source B, a newspaper cartoon from the 1890s mocking campaigners; Source C, a documentary made in 2013.",
 [part("Identify", "Identify the weakest sub-question and explain why it is weak.", 3,
       ["Identifies sub-question (3) (1)", "Happiness cannot be measured or compared across time using the sources (1)", "It is not about how the vote was won, the enquiry question (1)"], "B",
       "Sub-question 3: unmeasurable, off focus."),
  part("Evaluate", "Evaluate the choice of Source B, the newspaper cartoon.", 3,
       ["Strength: shows attitudes of opponents at the time (1)", "Limitation: cartoons exaggerate to mock, so reflect one opinion (1)", "Limitation: does not show how decisions were made or how many supported the vote (1)"], "D",
       "Shows opposition, but exaggerated and one-sided."),
  part("Suggest", "Suggest one change that would improve the exhibition and justify it.", 3,
       ["Suitable change e.g. add a source about Māori women's role/experience (1)", "Justification: widens the range of voices (1)", "Gives a more complete answer on which factors mattered (1)"], "B",
       "Add excluded voices for a fuller answer."),
  part("Outline", "Outline one limitation of collecting comment cards from visitors to the exhibition.", 2,
       ["Visitors are self-selected, so comments may not represent the school (1)", "Comments show opinions, not whether visitors understood the factors (1)"], "D",
       "Self-selected opinions."),
  part("Justify", "Justify why the school should invite a local historian to speak.", 2,
       ["Historian can explain and check evidence from specialised knowledge (1)", "Helps students interpret the petition and cartoon accurately (1)"], "B",
       "Expert interpretation.")])

plan("Geography: Climate Change", "HARD",
 "A school on the coast is investigating the risk of flooding in the village of Hallow Point. Research question: 'How serious is the risk of coastal flooding to Hallow Point by 2050?' Sub-questions: (1) What has been the trend in local sea level since 1960 according to the tide gauge? (2) Which homes are less than 2 metres above sea level? (3) Will the climate always keep changing? (4) What adaptations have other coastal villages made? Planned sources: Source A, the local tide-gauge record from 1960 to 2023; Source B, the latest report of the Intergovernmental Panel on Climate Change (IPCC); Source C, recorded memories of residents who experienced a flood in 1990.",
 [part("Identify", "Identify the weakest sub-question and explain why it is weak.", 3,
       ["Identifies sub-question (3) (1)", "It is vague and general and has an obvious answer (1)", "It does not help measure the risk of flooding at Hallow Point (1)"], "B",
       "Sub-question 3: vague, not about local risk."),
  part("Evaluate", "Evaluate the choice of Source B, the IPCC report, for this investigation.", 4,
       ["Strength: authoritative, based on reviewed scientific research (1)", "Strength: provides projections for different future scenarios (1)", "Limitation: global/regional projections are not specific to Hallow Point (1)", "Limitation: projections depend on future emissions so are uncertain (accept too technical for students) (1)"], "D",
       "Authoritative but not local and uncertain."),
  part("Suggest", "Suggest one change that would improve the plan and justify it.", 3,
       ["Suitable change e.g. use local elevation data or a flood-risk map (1)", "Justification: shows which areas would flood (1)", "Links sea-level projections to the village rather than the world (1)"], "B",
       "Local elevation data to link projections to Hallow Point."),
  part("Outline", "Outline one limitation of using residents' memories of the 1990 flood.", 2,
       ["Memories after more than 30 years may be inaccurate (1)", "Residents describe one event, which does not show future risk or trends (1)"], "D",
       "Memory unreliable; single event."),
  part("Justify", "Justify why the school should interview a coastal engineer.", 3,
       ["Engineer knows how defences such as sea walls work (1)", "Can explain costs and limits of adaptation options (1)", "Helps judge how serious the risk is after protection measures (1)"], "B",
       "Expert on defences and adaptation.")])

plan("Economics: Agriculture", "EASY",
 "A farming cooperative asked students to study drip irrigation in the village of Basanta. Research question: 'Has drip irrigation increased tomato yields on farms in Basanta?' Sub-questions: (1) What was the yield per hectare before and after drip irrigation? (2) How much water is used per hectare now? (3) Do farmers like tomatoes? Planned sources: Source A, cooperative records of yield from 2018 to 2023; Source B, a brochure from the company that sells drip kits; Source C, interviews with eight farmers who use drip irrigation.",
 [part("Identify", "Identify the weakest sub-question and explain why it is weak.", 3,
       ["Identifies sub-question (3) (1)", "It is about personal taste, not about yield or irrigation (1)", "Answer would not help decide whether drip irrigation increased yields (1)"], "B",
       "Sub-question 3: taste, not yield."),
  part("Evaluate", "Evaluate the choice of Source B, the brochure from the drip-kit company.", 3,
       ["Strength: gives technical information about how the kit works (1)", "Limitation: sellers want to sell and may exaggerate yield increases (1)", "Limitation: results are not from farms in Basanta (1)"], "D",
       "Technical but promotional and general."),
  part("Suggest", "Suggest one change that would improve the plan and justify it.", 3,
       ["Suitable change e.g. compare with farms that do not use drip irrigation (1)", "Justification: shows what yields would have been without drip (1)", "Helps separate effect of irrigation from weather or fertiliser (1)"], "B",
       "Add non-drip farms for comparison."),
  part("Outline", "Outline one limitation of interviewing only eight farmers who use drip irrigation.", 2,
       ["They are all adopters, so may report positive results (1)", "Small sample, so may not represent all farmers (1)"], "D",
       "Biased and small."),
  part("Justify", "Justify why the students should interview a farmer who does not use drip irrigation.", 2,
       ["Can explain barriers such as cost or lack of water pressure (1)", "Gives a contrasting perspective for balance (1)"], "B",
       "Barriers and balance.")])

plan("History: Ancient Civilizations", "MEDIUM",
 "A museum is designing a display on the city of Mohenjo-daro in the Indus Valley civilisation (about 2600 to 1900 BCE). Enquiry question: 'How advanced was the urban planning of Mohenjo-daro?' Sub-questions: (1) How were streets, houses and drains arranged? (2) What does the Great Bath suggest about public life? (3) Were ancient people cleverer than people today? (4) How were bricks made and used? Planned sources: Source A, an archaeological plan of the excavated city; Source B, photographs of standard-sized baked bricks; Source C, a travel blog by a tourist who visited the site. Method: an interactive floor map for visitors.",
 [part("Identify", "Identify the weakest sub-question and explain why it is weak.", 3,
       ["Identifies sub-question (3) (1)", "It is a vague comparison that evidence cannot measure (1)", "It does not focus on planning in Mohenjo-daro (1)"], "B",
       "Sub-question 3: vague comparison, off-focus."),
  part("Evaluate", "Evaluate the choice of Source C, the tourist's travel blog.", 3,
       ["Value: shows how the ruins look to visitors today, useful for visitor appeal (1)", "Limitation: not written by an expert, so may contain errors (1)", "Limitation: opinions and impressions give little evidence about ancient planning (1)"], "D",
       "Engaging but non-expert."),
  part("Suggest", "Suggest one change that would improve the display and justify it.", 3,
       ["Suitable change e.g. add a source by an archaeologist explaining drains and street layout (1)", "Justification: expert evidence supports the claim of planning (1)", "Supports answers to the first sub-question on streets and drains (1)"], "B",
       "Add archaeological expert source."),
  part("Outline", "Outline one limitation of archaeological evidence for answering the enquiry question.", 2,
       ["Evidence is incomplete because many remains have been damaged, buried or not yet excavated (1)", "The Indus script has not been deciphered so purposes of buildings are interpreted not known (1)"], "D",
       "Incomplete evidence; no readable written sources."),
  part("Justify", "Justify why the museum should consult an archaeologist.", 2,
       ["Archaeologist can explain how evidence is interpreted (1)", "Helps ensure the claims made in the display are accurate (1)"], "B",
       "Accuracy and interpretation.")])

plan("Economics: Development", "HARD",
 "A charity has funded school buildings in the district of Terai (a fictional district) since 2015. A student, Priya, asks: 'To what extent have charity-funded school buildings improved education in Terai?' Sub-questions: (1) How has enrolment changed in villages with new schools? (2) How has girls' attendance changed? (3) How much money do charities have? (4) Are there enough trained teachers in the new schools? Planned sources: Source A, the charity's annual report; Source B, national exam results by district for 2014 to 2023; Source C, interviews with 15 parents in two villages with new schools.",
 [part("Identify", "Identify the weakest sub-question and explain why it is weak.", 3,
       ["Identifies sub-question (3) (1)", "It is about charities in general, not education in Terai (1)", "The amount of money does not show whether education improved (1)"], "B",
       "Sub-question 3: off-focus."),
  part("Evaluate", "Evaluate the choice of Source A, the charity's annual report.", 4,
       ["Strength: detailed information on buildings, costs and enrolment (1)", "Strength: covers the whole programme over several years (1)", "Limitation: charity wants to show success to attract donors, so possible bias (1)", "Limitation: counts buildings and enrolment, not the quality of learning (1)"], "D",
       "Detailed but promotional and not about quality."),
  part("Suggest", "Suggest one change that would improve the plan to judge the effect of the schools, and justify it.", 3,
       ["Suitable change e.g. compare results with villages without a new school (1)", "Justification: shows whether improvement is greater where schools were built (1)", "Reduces the risk that other changes, such as national policy, explain results (1)"], "D",
       "Comparison villages."),
  part("Outline", "Outline one limitation of interviewing parents from only two villages.", 2,
       ["Two villages may not represent the whole district (1)", "Parents may be positive because they received a benefit / sample is small (1)"], "D",
       "Unrepresentative."),
  part("Justify", "Justify why Priya should interview a head teacher at one of the new schools.", 2,
       ["Head teacher has detailed data on attendance, teaching and results (1)", "Can explain problems such as teacher shortages that parents might not know about (1)"], "B",
       "Expert inside knowledge.")])

plan("History: Medieval Europe", "EASY",
 "A history club is planning a display on how the Black Death (1347 to 1351) changed life in English villages. Enquiry question: 'How far did the Black Death change life in English villages?' Sub-questions: (1) How did the plague spread along trade routes into England? (2) How did the shortage of workers affect wages and rents? (3) Is history repeating itself with new diseases? (4) What did villagers believe caused the plague? Planned sources: Source A, records from a manor court, 1340 to 1360; Source B, a description of the plague in Florence by the writer Giovanni Boccaccio; Source C, a recent scientific study of DNA from plague victims' teeth.",
 [part("Identify", "Identify the weakest sub-question and explain why it is weak.", 3,
       ["Identifies sub-question (3) (1)", "It asks about the present and future, whereas the enquiry is about 14th-century villages (1)", "It cannot be answered from the medieval sources planned (1)"], "B",
       "Sub-question 3: wrong time, not answerable."),
  part("Evaluate", "Evaluate the choice of Source B, Boccaccio's description of the plague in Florence.", 4,
       ["Strength: an eyewitness description of the symptoms and social effects (1)", "Strength: written close to the time of the events (1)", "Limitation: describes an Italian city, not English villages (1)", "Limitation: literary writing by an educated writer, so it may be dramatic or selective (1)"], "D",
       "Eyewitness and contemporary but wrong place and literary."),
  part("Suggest", "Suggest one change that would improve the display and justify it.", 3,
       ["Suitable change e.g. add evidence on wages from English records such as the Statute of Labourers (1351) (1)", "Justification: directly links to sub-question 2 (1)", "Gives local English evidence of change (1)"], "B",
       "Add English evidence on wages."),
  part("Outline", "Outline one limitation of manor court records as evidence about ordinary villagers.", 2,
       ["Records were made by officials, not villagers (1)", "They record disputes and payments, not everyday life or beliefs (1)"], "D",
       "Official, partial records."),
  part("Justify", "Justify why the club should interview a medieval historian.", 2,
       ["Historian can interpret difficult records (1)", "Can explain debates about how far the plague changed society (1)"], "B",
       "Expert interpretation.")])

plan("Society: Work and Rights", "MEDIUM",
 "Karim is investigating food-delivery riders who work through apps in his city. Research question: 'How secure is the work of food-delivery riders in our city?' Sub-questions: (1) How many hours do riders work per week and what do they earn? (2) Do riders receive sick pay or insurance? (3) Should all delivery apps be banned? (4) How do riders' conditions compare with those of employed couriers? Planned sources: Source A, a statement on the delivery platform's website about rider benefits; Source B, interviews with ten riders waiting outside restaurants; Source C, labour ministry statistics on self-employment.",
 [part("Identify", "Identify the weakest sub-question and explain why it is weak.", 3,
       ["Identifies sub-question (3) (1)", "It already assumes a conclusion/asks for a policy opinion, not an investigation of security (1)", "It does not help measure job security (1)"], "B",
       "Sub-question 3: opinion and policy."),
  part("Evaluate", "Evaluate the choice of Source A, the platform's website statement.", 3,
       ["Strength: shows what the company officially offers (1)", "Limitation: company wants to attract riders and customers, so it may overstate benefits (1)", "Limitation: describes policy, not what riders actually receive (1)"], "D",
       "Official but promotional; policy not practice."),
  part("Suggest", "Suggest one change that would improve the plan and justify it.", 3,
       ["Suitable change e.g. interview riders from several platforms and at different times (1)", "Justification: gives wider sample (1)", "Reduces bias from waiting riders / one location (1)"], "B",
       "Wider sample of riders."),
  part("Outline", "Outline one limitation of interviewing riders outside restaurants.", 2,
       ["Riders who are waiting may be those with free time or low demand, so unrepresentative (1)", "Riders may be unwilling to criticise their platform while working (1)"], "D",
       "Sampling and honesty."),
  part("Justify", "Justify why Karim should interview a trade-union representative.", 2,
       ["Representative has data on many workers' complaints (1)", "Provides an organised view of workers' rights, but needs balancing with company views (1)"], "B",
       "Wider data, workers' rights view.")])

plan("History: Independence Movements", "HARD",
 "A school is preparing an exhibition on Ghana's independence in 1957. Enquiry question: 'Why did the Gold Coast become independent from Britain earlier than most other African colonies?' Sub-questions: (1) How did Kwame Nkrumah's Convention People's Party mobilise support through strikes and boycotts? (2) How important was the cocoa economy? (3) Was Nkrumah the greatest African leader? (4) How did Britain's post-war situation affect its policy? Planned sources: Source A, a speech by Nkrumah on 6 March 1957; Source B, a British Colonial Office report written in the 1950s; Source C, interviews with elderly Ghanaians recorded in 2007.",
 [part("Identify", "Identify the weakest sub-question and explain why it is weak.", 3,
       ["Identifies sub-question (3) (1)", "It asks for a subjective ranking of leaders (1)", "It does not explain why independence came earlier in the Gold Coast (1)"], "B",
       "Sub-question 3: subjective ranking, off focus."),
  part("Evaluate", "Evaluate the choice of Source A, Nkrumah's speech of 6 March 1957.", 4,
       ["Value: primary source showing the leader's own message and aims (1)", "Value: written at the moment of independence, reflecting the mood of the time (1)", "Limitation: a political speech designed to inspire, so selective and one-sided (1)", "Limitation: says little about the causes, e.g. British policy or the economy (1)"], "D",
       "Primary and symbolic but persuasive and partial."),
  part("Suggest", "Suggest one change that would improve the exhibition and justify it.", 3,
       ["Suitable change e.g. add evidence on British policy, such as a cabinet paper (1)", "Justification: allows comparison of Ghanaian and British perspectives (1)", "Supports analysis of sub-question 4 (1)"], "D",
       "Add British policy evidence."),
  part("Outline", "Outline one limitation of using interviews recorded in 2007.", 2,
       ["Interviewees recall events from 50 years earlier, so memory may be inaccurate (1)", "Many interviewees were children in 1957, so limited political knowledge (1)"], "D",
       "Memory and age limits."),
  part("Justify", "Justify why the school should contact a historian of West Africa.", 2,
       ["Specialist can explain the context that sources do not show (1)", "Can advise on balanced interpretation of the causes (1)"], "B",
       "Context and interpretation.")])

plan("History: Ideas", "MEDIUM",
 "A history department is planning an exhibition called 'Ideas that shook France'. Enquiry question: 'To what extent did Enlightenment ideas cause the French Revolution of 1789?' Sub-questions: (1) What did thinkers such as Rousseau and Voltaire argue about government and rights? (2) How did new ideas spread through salons, books and pamphlets? (3) Who was the greatest philosopher of all time? (4) How did food shortages and debt add to the crisis? Planned sources: Source A, the 1789 Declaration of the Rights of Man and of the Citizen; Source B, the pamphlet 'What is the Third Estate?' by Abbé Sieyès, published in 1789; Source C, a modern textbook chapter.",
 [part("Identify", "Identify the weakest sub-question and explain why it is weak.", 3,
       ["Identifies sub-question (3) (1)", "It asks for a personal ranking that cannot be settled with evidence (1)", "It does not show whether ideas caused the revolution (1)"], "B",
       "Sub-question 3: subjective, off focus."),
  part("Evaluate", "Evaluate the choice of Source B, the pamphlet by Sieyès.", 3,
       ["Strength: shows ideas that were circulating in 1789 and influenced politics (1)", "Limitation: one author's argument, which was persuasive and not neutral (1)", "Limitation: does not show how far ordinary people read it or why they joined the revolution (1)"], "D",
       "Influential but one-sided and limited reach."),
  part("Suggest", "Suggest one change that would improve the exhibition and justify it.", 3,
       ["Suitable change e.g. add evidence about the price of bread or taxes (1)", "Justification: shows non-intellectual causes (1)", "Allows the exhibition to weigh ideas against other factors, answering 'to what extent' (1)"], "D",
       "Add economic evidence to weigh causes."),
  part("Outline", "Outline one limitation of using a modern textbook chapter.", 2,
       ["It is a secondary source, so it contains the author's interpretation (1)", "Simplified for students, so it may leave out detail or disagreement among historians (1)"], "D",
       "Secondary interpretation."),
  part("Justify", "Justify why the department should include a primary source written by a peasant or townsperson.", 2,
       ["Shows the views of ordinary people rather than educated elites (1)", "Tests whether Enlightenment ideas reached them (1)"], "B",
       "Ordinary voices test reach of ideas.")])

plan("History: Language and Identity", "HARD",
 "Gwen is investigating the revival of the Welsh language. Research question: 'How has Welsh-medium education affected how young people in Gwynedd see their identity?' Sub-questions: (1) How has the number of Welsh speakers changed according to census figures? (2) How do students describe their identity? (3) Is Welsh harder to learn than English? (4) How have Welsh-medium schools grown since the 1980s? Planned sources: Source A, census data on Welsh speakers (2011 and 2021); Source B, interviews with twelve students at one Welsh-medium secondary school; Source C, a government promotional video encouraging Welsh learning.",
 [part("Identify", "Identify the weakest sub-question and explain why it is weak.", 3,
       ["Identifies sub-question (3) (1)", "It concerns difficulty of learning, not identity or education's effect (1)", "Evidence of difficulty would not help answer the research question (1)"], "B",
       "Sub-question 3: not about identity."),
  part("Evaluate", "Evaluate the choice of Source A, the census data.", 4,
       ["Strength: large, national and regularly collected, so can show trends (1)", "Strength: official, using the same question across years (1)", "Limitation: shows ability/claimed speaking, not identity (1)", "Limitation: only two data points; people may report ability differently (accept data collected only every ten years) (1)"], "D",
       "Reliable trends but not identity."),
  part("Suggest", "Suggest one change that would improve the plan and justify it.", 3,
       ["Suitable change e.g. also interview students at an English-medium school (1)", "Justification: comparison shows whether Welsh-medium education makes a difference (1)", "Reduces bias from interviewing only one school (1)"], "D",
       "Add comparison school."),
  part("Outline", "Outline one limitation of interviewing twelve students at one school.", 2,
       ["One school may not represent Gwynedd (1)", "Small sample, so views may not be typical (1)"], "D",
       "Unrepresentative."),
  part("Justify", "Justify why Gwen should interview a language policy officer.", 3,
       ["Officer knows the policies that support Welsh (1)", "Can provide data on school provision (1)", "Helps explain reasons for changes in speaker numbers (1)"], "B",
       "Policy knowledge.")])

# ---------------------------------------------------------------- EXTENDED
C_LINES = ["Argument quality: clear line of argument, logically organised paragraphs and an introduction and conclusion (3)",
           "Evidence: refers to specific figures or quotations from the sources and links them to own knowledge, using accurate geographical/historical terms (3)",
           "Judgement: reaches a balanced, supported conclusion that answers the prompt, recognising limits or conflicting views (2)"]

def ext(topic, diff, ctx, a, b_cmd, b_text, pts, b_ans, D=12, gc=None):
    acmd, atext, ams, aans = a
    D = 2 * len(pts)
    ms = [f"Content: {p} (2)" for p in pts] + C_LINES
    ms[0] = "Indicative content, 2 marks each (1 for a valid point, 1 for development using the sources or own knowledge; accept any valid alternative). " + ms[0]
    PP(S, "H-EXTENDED", topic, diff, ctx,
       [part(acmd, atext, 4, ams, "D", aans),
        part(b_cmd, b_text, D + 8, ms, "D", b_ans)],
       sub="Extended response with source pack", global_context=gc)

# X1 congestion charge
v0, v1 = 210000, 156000
vc = round((v1 - v0) / v0 * 100, 1)
ext("Geography: Urban", "MEDIUM",
 f"Source A: Valmora (a fictional city) introduced a daily congestion charge for vehicles entering its central zone. Figures for the year before and three years after: vehicles entering the zone on a weekday {v0:,} then {v1:,}; bus passenger journeys per weekday 400,000 then 472,000; average PM2.5 air pollution in the zone 24 then 19 micrograms per cubic metre; retail footfall index 100 then 96. Source B: a shopkeepers' association (fictional) says, 'Customers now shop at out-of-town malls and our takings are falling.' Source C: the city council reports that 70% of charge revenue, US$ 62 million in the third year, is spent on buses and cycle routes.",
 ("Calculate", "Using Source A, (i) calculate the percentage change in vehicles entering the zone, and (ii) describe one effect of the charge that the data suggest is negative.",
  ["Method: (156,000 - 210,000) / 210,000 × 100 (1)", f"Answer {vc}% (accept 25.7% fall / -25.7) (1)", "Identifies retail footfall fell from 100 to 96 (1)", "Describes the effect: fewer shoppers/less trade for businesses in the zone (1)"],
  f"(i) {vc}%; (ii) retail footfall index fell from 100 to 96, so shops lost customers."),
 "Evaluate", "Evaluate the extent to which a congestion charge is an effective strategy for the sustainable urban management of a city such as Valmora.",
 ["Traffic fell by about 26% (Source A), reducing congestion and emissions",
  "Air quality improved: PM2.5 fell from 24 to 19 (about 21%), which cuts respiratory illness and links to health goals",
  "Bus journeys rose 18% (400,000 to 472,000), showing a shift to public transport",
  "Revenue (US$ 62 million, 70% reinvested - Source C) funds alternatives, making change self-sustaining",
  "Social/economic cost: shops lose trade (footfall down 4 points, Source B); the charge may hit low-income drivers and workers who cannot avoid driving (equity)",
  "Evaluation: effect depends on good public transport, exemptions and complementary measures (park-and-ride, cycle lanes); one source is a pressure group, B is unsupported by figures, and footfall may be affected by other factors; overall effective for traffic and air quality but needs fair design"],
 "Mostly effective for traffic and air quality and revenue for transport, with equity and business costs needing mitigation.")

# X2 informal settlements
ratio = round(7500 / 1800, 1)
ext("Geography: Urban", "HARD",
 f"Source A: two options for the informal settlement of Kampung Baru (a fictional district of a large city; 3,000 households) were compared by a city planning team. Upgrade in place: cost per household US$ 1,800; piped water access rises from 24% to 88%; median household income after two years +12%; residents satisfied 71%. Relocate to a new estate 15 km away: cost per household US$ 7,500; piped water access 24% to 97%; median household income after two years -18% (longer travel to work); residents satisfied 49%. Source B: a property developer's statement says, 'The land in the centre is worth far more as offices and apartments.' Source C: a resident leader says, 'We built these homes ourselves. Give us water and drains, not a bus ticket to the edge of the city.'",
 ("Calculate", "Using Source A, (i) calculate how many times more expensive relocation is than upgrading per household, and (ii) state one advantage of relocation shown in the data.",
  ["Method 7,500 / 1,800 (1)", f"Answer {ratio} times (accept 4.17) (1)", "Advantage: higher piped water access (97% compared with 88%) (1)", "Accept alternative if supported by data, e.g. no overcrowding/new housing (1)"],
  f"(i) {ratio} times; (ii) piped water access reaches 97% against 88%."),
 "Discuss", "Discuss whether upgrading informal settlements in place is a better approach than relocating residents.",
 ["Upgrading is much cheaper: US$ 1,800 against US$ 7,500 per household, so the city can help more households with the same budget",
  "Upgrading keeps people near jobs and social networks: incomes rise 12% whereas relocation lowers them by 18% (Source A, C)",
  "Resident satisfaction is higher with upgrading (71% against 49%), important for community consent and long-term success",
  "Relocation can deliver higher service levels (97% water access) and safer, planned housing, including reducing risk on flood-prone or hazardous land",
  "Land value pressures (Source B): developers favour relocation, so decisions may serve commercial interests, and tenure insecurity may remain after upgrading unless land rights are secured",
  "Judgement: upgrading with secure tenure is generally more sustainable and equitable; relocation may be needed for hazardous sites, with transport and jobs provided; Source B and C are biased to one stakeholder each, and the data are from one planning team"],
 "Upgrading is usually better: cheaper, protects incomes and communities; relocation only where sites are unsafe.")

# X3 green roofs
dark_c, green_c, light_c = 90, 160, 35
sav_green = round((38 - 24) / 38 * 100)
ext("Geography: Urban", "EASY",
 "Source A: results of a pilot study (fictional) on three types of roof in the city of Oldmarsh on a hot summer afternoon, with annual figures for the building below. Dark roof: surface temperature 62°C, cooling energy 38 kWh per square metre per year, installation cost US$ 90 per square metre. Light-coloured roof: 41°C, 31 kWh, US$ 35. Green roof (planted): 33°C, 24 kWh, US$ 160. Source B: after a heatwave in 2022 (fictional figures), deaths among older people rose by 18% in districts with less than 10% tree cover, but by 6% in districts with more than 25% tree cover.",
 ("Calculate", "Using Source A, (i) calculate the percentage reduction in cooling energy when a dark roof is replaced by a green roof, and (ii) state one reason why a light-coloured roof may be the better choice for a city with a small budget.",
  ["Method (38 - 24) / 38 × 100 (1)", f"Answer {sav_green}% (accept 36.8%) (1)", "Light roof costs far less (US$ 35 compared with US$ 160) (1)", "It still cuts surface temperature (41°C) and energy (7 kWh saved per m²) (1)"],
  f"(i) {sav_green}% reduction; (ii) it is much cheaper yet gives a large part of the cooling benefit."),
 "Evaluate", "Evaluate the extent to which green infrastructure (such as green roofs and street trees) can make cities more sustainable.",
 ["Green roofs cool surfaces strongly (62°C to 33°C) and cut building energy by about 37%, reducing emissions",
  "Trees and green space reduce heat-related health risks: the death increase was 6% where tree cover exceeded 25% against 18% where it was below 10% (Source B)",
  "Wider benefits: stormwater absorption reducing flooding, habitats for biodiversity, air filtration and wellbeing",
  "Costs: green roofs cost US$ 160 per m² against US$ 35 for a light roof, but the light roof saves 7 kWh per m² for US$ 35 (20 kWh per US$ 100) while the green roof saves 14 kWh for US$ 160 (about 8.8 kWh per US$ 100), so the cheaper option can be more cost-effective per dollar",
  "Limits: needs maintenance and water (a problem in water-stressed cities), can be hard to retrofit on old buildings, and cannot solve transport or waste problems alone; correlation in Source B does not prove trees caused fewer deaths (other factors such as income)",
  "Judgement: part of a package with public transport, insulation, light roofs and planning; best targeted at the hottest, poorest districts; pilot data are from one city and one summer"],
 "Useful but not enough alone; target costs and combine with other measures.")

# X4 waste
land23 = round(0.52 * 640000)
land15 = round(0.70 * 600000)
ext("Geography: Pollution", "EASY",
 f"Source A: municipal waste in the city of Brenton (fictional). 2015: total 600,000 tonnes; landfill 70%, recycling 18%, composting 4%, incineration with energy recovery 8%. 2023: total 640,000 tonnes; landfill 52%, recycling 27%, composting 9%, incineration with energy recovery 12%. Source B: the city engineer warns that at current rates the only landfill site will be full in 2031 and a new site would cost US$ 85 million. Source C: a recycling plant report shows that 22% of material collected for recycling in 2023 was rejected because of food and other contamination.",
 ("Calculate", "Using Source A, calculate the tonnage sent to landfill in 2015 and in 2023, and state the change.",
  [f"2015: 0.70 × 600,000 = {land15:,} tonnes (1)", f"2023: 0.52 × 640,000 = {land23:,} tonnes (1)", f"Change = {land15-land23:,} tonnes (1)", "Stated as a fall/decrease (1)"],
  f"2015 {land15:,} t; 2023 {land23:,} t; a fall of {land15-land23:,} tonnes."),
 "Justify", "Justify a recommendation for how Brenton should manage its municipal waste over the next ten years.",
 ["Use the waste hierarchy: reduce and reuse first, so total waste (which rose by 40,000 tonnes) does not keep growing",
  "Cut landfill further: it still receives about 333,000 tonnes and the site fills by 2031 (Source B), so the new site at US$ 85 million is a major cost to avoid",
  "Improve recycling quality: reduce the 22% contamination (Source C) through bin labels, education, and inspection, so more material is actually recycled",
  "Expand composting of food waste, which has grown only to 9% and cuts methane from landfill",
  "Consider incineration with energy recovery for residual waste, with costs, air-quality controls and the risk of discouraging recycling",
  "Judgement: a combined strategy with priorities, costs and timetable; recognise uncertainty (e.g. contamination estimate from one report) and impacts on poorer residents"],
 "Recommend reduction plus better recycling/composting, with limited energy recovery, to avoid costly new landfill.", D=12)

# X5 remittances
emi = round((1050 - 410) / 410 * 100, 1)
ext("Society: Migration", "HARD",
 "Source A: labour migration from Ramora (a fictional country). 2005 | 2015 | 2023. Remittances (money sent home) as % of GDP: 4.1 | 8.6 | 11.9. Citizens living abroad (thousands): 410 | 770 | 1,050. Doctors per 10,000 people: 6.2 | 4.8 | 3.9. In 2023, 14% of households receiving remittances were below the poverty line, compared with 31% of other households. Source B: Ramora's finance minister: 'Our workers abroad are our greatest export. Their money builds homes and schools.' Source C: a nurse from Ramora working abroad says, 'I send home half my salary, but my own hospital back home has no one to replace me.'",
 ("Calculate", "Using Source A, (i) calculate the percentage increase in citizens living abroad from 2005 to 2023, and (ii) describe one cost of migration shown in the data.",
  ["Method (1,050 - 410) / 410 × 100 (1)", f"Answer {emi}% (accept 156%) (1)", "Cost identified: the number of doctors per 10,000 fell from 6.2 to 3.9 (1)", "Described as brain drain / loss of skilled workers reducing health services (1)"],
  f"(i) {emi}%; (ii) doctors per 10,000 fell from 6.2 to 3.9 (brain drain)."),
 "Evaluate", "Evaluate the impact of labour migration on a migrant-sending country such as Ramora.",
 ["Remittances rose from 4.1% to 11.9% of GDP, a stable source of foreign income that supports the economy",
  "Poverty reduction: only 14% of receiving households are poor compared with 31% of others (Source A), and money funds education, health and housing (Source B)",
  "Skills gain: workers may return with experience, savings and networks (return migration and investment)",
  "Brain drain: doctors fall from 6.2 to 3.9 per 10,000 (Source C supports); training costs are lost and services suffer, especially in rural areas",
  "Dependence and vulnerability: with remittances near 12% of GDP, the economy is exposed to recessions or visa changes in host countries; could reduce incentives to create jobs at home; social costs such as separated families",
  "Judgement: benefits are real at household level but long-term development depends on policies (retention, return incentives, investing remittances); B is a government view, C is one individual, correlation is not proof of causation"],
 "Large household and macroeconomic benefits but costs of brain drain and dependence; net effect depends on policy.",
 D=16)

# X6 refugees host town
share = round(6000 / 40000 * 100)
ext("Society: Migration", "MEDIUM",
 "Source A: Kelmark (a fictional town) had 40,000 residents before 6,000 refugees arrived over two years. Percentage of working-age refugees in employment after 1, 2 and 3 years in the town: 12%, 27%, 41%. Extra school pupils: 950 (existing places for 5,200). Rents in the town: index 100 before arrival, 117 after three years. Source B: the mayor says, 'Neighbourhood meals, sports clubs and language cafes have brought people together.' Source C: a survey of Kelmark firms finds that 38% of firms hired at least one refugee, while 44% said language was the main barrier.",
 ("Calculate", "Using Source A, (i) calculate the number of refugees as a percentage of the town's population before they arrived, and (ii) describe the trend in refugee employment.",
  ["Method 6,000 / 40,000 × 100 (1)", f"Answer {share}% (1)", "Trend: rising each year (12% to 27% to 41%) (1)", "Rising by about 29 percentage points over two years, but still fewer than half employed (1)"],
  f"(i) {share}%; (ii) employment rises from 12% to 41% over three years."),
 "Evaluate", "Evaluate how host communities can best support the integration of refugees.",
 ["Language learning is a key barrier (44% of firms, Source C) so courses help access to work and services",
  "Employment: rising from 12% to 41% in three years shows integration through work, with 38% of firms hiring; support such as recognition of qualifications and job placement",
  "Education: 950 extra pupils on 5,200 places is a 18% increase, so funding teachers and places prevents pressure and resentment",
  "Housing: rents up 17% (Source A) may cause competition with existing residents, so new housing is needed to reduce tension",
  "Social integration: community events (Source B) build trust and reduce prejudice, but they depend on volunteers and may be reported in a positive way by a politician",
  "Judgement: combined approach works best; host community support needs resources from national government; evidence limited to one town and three years, and employment alone does not show wellbeing or belonging"],
 "Language, jobs, schools and housing with community contact, funded nationally.")

# X7 heritage language
fall = 94 - 19
ext("History: Language and Identity", "EASY",
 "Source A: percentage of people of the Lumen community (fictional) in the country of Norvale who speak the Lumen language at home. First generation (migrants): 94%. Second generation: 58%. Third generation: 19%. Source B: a pilot bilingual primary programme (fictional) found that its pupils scored 71 compared with 70 for other pupils in reading in Norvale's national language, and 82% of programme pupils could hold a conversation in Lumen compared with 31% of others. Source C: a politician says, 'One shared language builds one nation. Public money should not support other languages.'",
 ("Calculate", "Using Source A, (i) calculate the fall, in percentage points, in the speaking of Lumen at home from the first to the third generation, and (ii) describe the pattern shown.",
  ["Method 94 - 19 (1)", f"Answer {fall} percentage points (1)", "Pattern: falls with each generation (1)", "Faster fall between first and second generation (36 points) / language is almost lost by the third generation (1)"],
  f"(i) {fall} percentage points; (ii) a fall in every generation."),
 "Evaluate", "To what extent should governments support the heritage languages of migrant communities?",
 ["Evidence of language loss: only 19% of the third generation speak Lumen at home, so without support the language and cultural link may disappear",
  "Bilingual programme works (Source B): 82% against 31% can converse in Lumen, with no loss in national-language reading (71 against 70), challenging the claim that support harms integration",
  "Identity and wellbeing: heritage languages link generations and strengthen a sense of belonging; benefits for employment in a global economy",
  "Counter-argument (Source C): shared language promotes unity and public money is limited; national-language skills are essential for work and citizenship",
  "Cost and fairness: money for heritage languages competes with other priorities; which languages to support when there are many small communities",
  "Judgement: support is justified where it does not reduce national-language learning, for example through community-run schools; evidence is a small pilot and the politician's statement is an opinion"],
 "Support is justified because evidence shows no harm to national-language skills and it protects identity, within budget limits.")

# X8 tariffs
gain = 45500 - 41000
loss = 410000 - 391000
ext("Economics: Trade", "MEDIUM",
 f"Source A: in 2019 the country of Dorland (fictional) added a 25% tariff to imported steel. Before (2018) and after (2023): jobs in steel-making {41000:,} then {45500:,}; jobs in industries that use steel (car parts, machinery, construction equipment) {410000:,} then {391000:,}; steel imports 8.4 million tonnes then 5.9 million tonnes; steel price index 100 then 124. Source B: Dorland's farm exporters report that their sales to the countries affected by the tariff fell by 9% after those countries put tariffs on Dorland's farm goods. Source C: the steelworkers' union says, 'The tariff saved our towns.'",
 ("Calculate", "Using Source A, calculate the number of jobs gained in steel-making and the number lost in steel-using industries, and state the net change.",
  [f"Gain {gain:,} jobs (1)", f"Loss {loss:,} jobs (1)", f"Net {gain-loss:,} (a net loss of {loss-gain:,} jobs) (1)", "States a net fall in jobs (accept ECF) (1)"],
  f"Gain {gain:,}; loss {loss:,}; net loss {loss-gain:,} jobs."),
 "Evaluate", "Evaluate the effects of protectionist tariffs on a country's economy.",
 ["Protects domestic producers: steel employment up 4,500 (about 11%) and imports down by about 30% (8.4 to 5.9 million tonnes)",
  "Higher prices: steel prices up 24%, raising costs for manufacturers and consumers",
  "Job losses in steel-using industries (19,000, about 4.6%) exceed the gains, so net employment falls",
  "Retaliation: other countries' tariffs cut farm exports by 9% (Source B), harming other sectors and trade relations",
  "Arguments for tariffs: protecting strategic industries, giving infant industries time, collecting revenue; but reduces competition and efficiency",
  "Judgement: gains are concentrated and visible (Source C, union view) while costs are spread widely; effect depends on size, duration and retaliation; other factors may affect jobs"],
 "Tariffs protected steel jobs but cost more jobs elsewhere, raised prices and invited retaliation.")

# X9 trade bloc
inc = round((27 - 12) / 12 * 100)
ext("Economics: Trade", "HARD",
 "Source A: Zandor (a fictional small economy of 6 million people) joined the Southern Coast Community, a regional trade bloc with free trade between five members and a common external tariff, in 2010. 2010 | 2023. Share of Zandor's exports going to other bloc members: 12% | 27%. Government revenue from import tariffs as % of total revenue: 8% | 3%. Average annual GDP growth: 2.9% (2000-2009) | 3.8% (2011-2023). Source B: a Zandor farmers' group says, 'Cheap maize from bigger neighbours has pushed many small farms out of business.' Source C: a Zandor electronics firm says, 'Joining gave us a market of 80 million customers and let us buy cheaper parts.'",
 ("Calculate", "Using Source A, (i) calculate the percentage increase in Zandor's share of exports going to bloc members, and (ii) state one cost to the government shown in the data.",
  ["Method (27 - 12) / 12 × 100 (1)", f"Answer {inc}% (1)", "Cost: tariff revenue fell from 8% to 3% of total revenue (1)", "Fewer funds for public spending / need for other taxes (1)"],
  f"(i) {inc}%; (ii) tariff revenue fell from 8% to 3% of government revenue."),
 "Discuss", "Discuss the benefits and drawbacks of joining a regional trade bloc for a small developing economy.",
 ["Larger market: bloc exports rose from 12% to 27% of exports; economies of scale for firms such as in Source C",
  "Growth and investment: growth rose from 2.9% to 3.8% (Source A), but other causes such as commodity prices also matter and the link is not proof",
  "Cheaper inputs and consumer goods through removal of tariffs; a common external tariff gives a stronger negotiating position",
  "Losses for some producers: farmers undercut by cheaper maize (Source B), with job losses and rural poverty needing adjustment support",
  "Government revenue falls (8% to 3%), forcing other taxes or spending cuts; loss of some policy independence",
  "Judgement: net gains likely for competitive sectors and consumers, but depend on compensation for losers and the gap in size with partners; sources B and C are one-sided testimony and growth is one indicator"],
 "Larger market, growth and cheaper inputs, offset by farmer losses and lost tariff income.", D=16)

# X10 FDI
ew = 262 - 180
ewp = round(ew / 180 * 100, 1)
ext("Economics: Development", "MEDIUM",
 "Source A: foreign direct investment (FDI) in car-parts manufacturing in Tamarind (a fictional country), 2015 compared with 2023. FDI inflows: US$ 120 million then US$ 640 million. Jobs in manufacturing: 180,000 then 262,000. Share of factory inputs bought from local suppliers: 9% then 31%. Share of profits sent abroad by foreign firms: 62% (2023). Average wage in foreign-owned factories is 1.6 times that in locally owned factories. Source B: a Tamarind trade unionist says, 'The foreign factories hire thousands, but they leave when wages rise.' Source C: the investment minister says, 'FDI brings technology and exports. We offer a ten-year tax holiday.'",
 ("Calculate", "Using Source A, (i) calculate the percentage increase in manufacturing jobs, and (ii) state one way in which Tamarind has benefited beyond employment.",
  ["Method (262,000 - 180,000) / 180,000 × 100 (1)", f"Answer {ewp}% (accept 46%) (1)", "Benefit: local suppliers' share of inputs rose from 9% to 31% (1)", "Linked to growth of local businesses / technology transfer (1)"],
  f"(i) {ewp}%; (ii) local suppliers' share rose from 9% to 31%."),
 "Evaluate", "Evaluate the impact of foreign investment on the economic development of a country such as Tamarind.",
 ["Job creation: 82,000 extra jobs and wages 1.6 times higher in foreign factories (Source A)",
  "Capital and technology: FDI rises more than five times; skills and technology transfer through training and local suppliers (9% to 31%)",
  "Linkages and multiplier: growth of local suppliers spreads benefits through the economy",
  "Leakage of profits: 62% of profits sent abroad, so less local reinvestment; tax holiday (Source C) reduces government revenue",
  "Dependence and footloose firms (Source B): firms can relocate if costs rise, leaving unemployment",
  "Judgement: benefits are greatest with policies that increase local linkages and keep profits taxed; data are from one sector; Source C is promotional and Source B is a union view"],
 "Mostly beneficial for jobs and linkages, but profit leakage and dependence limit the gains.")

# X11 Zollverein
rail = round(11633 / 469, 1)
ext("History: Trade and Exchange", "HARD",
 "Source A: the German Customs Union (Zollverein) began in 1834 under Prussian leadership. Over the following decades most German states joined and goods crossed between them without internal customs duties; Austria stayed outside. Germany was politically unified in 1871. Source B: approximate length of railway in the German states (kilometres): 1840: 469; 1850: 5,822; 1860: 11,633; 1870: 18,876. Source C: a fictional merchant from Saxony wrote in 1842, 'Before, my cloth paid a duty at every border. Now it travels from Leipzig to the Rhine with one set of papers.' Another fictional pamphlet by a nationalist said, 'A common market will make us one people.'",
 ("Calculate", "Using Source B, (i) calculate how many times longer the railway network was in 1860 than in 1840, and (ii) suggest one way in which railways helped the customs union.",
  ["Method 11,633 / 469 (1)", f"Answer {rail} times (accept 24.8) (1)", "Railways moved goods quickly and cheaply between states (1)", "Customs union meant goods could use them without duties, so trade grew (1)"],
  f"(i) {rail} times; (ii) railways carried goods across the customs union cheaply."),
 "Evaluate", "Evaluate the view that economic integration leads to political integration.",
 ["The Zollverein created a common market under Prussian leadership; shared interests and trade links between states (Source A, C)",
  "Economic changes: railways grew from 469 km to 18,876 km, linking regions and strengthening identity and trade",
  "Nationalists saw economic unity as a step towards a nation (Source C pamphlet), and Prussia's role in the union increased its influence before 1871",
  "Other causes: military power and diplomacy, e.g. Bismarck's wars of the 1860s-1871, nationalism and the exclusion of Austria show that politics and force mattered",
  "Counter-examples/comparison: economic integration without political union (e.g. the European Union, free trade areas), or political union without economic benefits",
  "Judgement: integration created conditions and incentives but was not sufficient alone; Source C is two individuals' views; railways are only one indicator"],
 "Economic union helped by creating shared interests, but unification needed political and military leadership too.", D=16)

# X12 Great Depression trade
ext("History: Economic Crisis", "EASY",
 "Source A: after the Wall Street Crash of October 1929, the United States passed the Smoot-Hawley Tariff Act in 1930, raising duties on many imports. Many other countries raised their own tariffs. By 1934 the value of world trade had fallen by about two-thirds compared with 1929. Source B: exports of Kaland (a fictional country that depends on selling coffee), index 1929 = 100: 1930: 72; 1931: 48; 1932: 33. Unemployment in Kaland: 1929: 4%; 1932: 27%. Source C: a fictional Kaland newspaper editorial from 1932 says, 'We did not cause this crisis, but we are paying for it. Our buyers abroad have stopped buying.'",
 ("Calculate", "Using Source B, (i) calculate the percentage fall in Kaland's exports between 1929 and 1932, and (ii) describe how this compares with the fall in world trade by 1934 (Source A).",
  ["Method 100 - 33 (1)", "Answer 67% fall (1)", "World trade fell by about two-thirds (about 66%) (1)", "So Kaland's fall was about the same / similar to the world pattern (1)"],
  "(i) 67% fall; (ii) similar to the fall of about two-thirds in world trade."),
 "Discuss", "Discuss how economic integration can spread economic crises as well as economic growth.",
 ["Integration allows growth in good times: trade, investment and specialisation (e.g. coffee exports in Kaland before 1929)",
  "Transmission of the crisis: a crash in one major economy cut demand for imports; world trade fell by about two-thirds (Source A)",
  "Dependence on one export makes small economies vulnerable: Kaland's exports fell 67% and unemployment rose from 4% to 27% (Source B)",
  "Protectionist response: tariffs such as Smoot-Hawley and retaliation deepened the fall in trade (Source A), so the crisis was worsened by policy choices",
  "Counter-point: isolation does not avoid crisis and cooperation (e.g. later agreements) helped recovery; diversification and safety nets reduce vulnerability",
  "Judgement: integration spreads shocks but also allows recovery; responses matter; sources are limited (one fictional country and one newspaper opinion), and the crisis had domestic causes in each country too"],
 "Integration transmitted a demand shock, worsened by tariffs; resilience depends on diversification and cooperation.")

# X13 Port Alder water
t19 = round(1.80 * 205, 1)
t23 = round(2.15 * 151, 2)
drop = round((t19 - t23) / t19 * 100, 1)
ext("Geography: Environment", "MEDIUM",
 "Source A: Port Alder (a fictional city) at the end of the dry season. 2019 | 2021 | 2023. Dam storage (% of capacity): 61 | 35 | 14. Population (millions): 1.80 | 1.98 | 2.15. Water use per person (litres per day): 205 | 188 | 151 (restrictions began in 2022). Source B: the water company estimates that 31% of treated water is lost to leaking pipes. Source C: a desalination plant that would supply 15% of the city's needs would cost about three times as much per cubic metre as water from dams, and use large amounts of energy.",
 ("Calculate", "Using Source A, (i) calculate the total daily water use of Port Alder in 2019 and 2023 in millions of litres, and (ii) calculate the percentage fall.",
  [f"2019: 1.80 × 205 = {t19} million litres (1)", f"2023: 2.15 × 151 = {t23} million litres (accept 324.65 / 325) (1)", f"Method (369 - 324.65) / 369 (1)", f"Answer {drop}% (accept 12%) (1)"],
  f"2019 {t19} ML; 2023 {t23} ML; fall of {drop}%."),
 "Evaluate", "Evaluate strategies for managing water stress in a growing city such as Port Alder.",
 ["Demand management: per-person use fell from 205 to 151 litres once restrictions began, so total use fell about 12% despite population growth of about 19%",
  "Leakage repair: 31% lost (Source B) is a large saving, likely cheaper than new supply",
  "Desalination (Source C): reliable and independent of rainfall, but three times the cost per cubic metre, energy intensive, brine pollution, and would cover only 15% of needs",
  "New dams or water transfer: raise supply but are costly, take time and are affected by lower rainfall and environmental/social impacts",
  "Pricing and reuse: tiered tariffs, grey-water reuse and rainwater harvesting can encourage efficiency; equity concerns for poorer households",
  "Judgement: a package prioritising leaks and demand, with desalination as a limited supplement; dam storage falling from 61% to 14% shows urgency; data limited to one city and some figures are estimates"],
 "Combine leak repair and demand management first, with supply options as supplements.")

# X14 Seren river
fallD = round((50 - 30) / 50 * 100)
ext("Geography: Environment", "HARD",
 "Source A: the Seren River (fictional) is shared by three countries: Upland (source of the river), Midland and Delta (at the sea). Share of the river's annual flow used by each country before and after Upland built a large dam in 2012: Upland 12% | 34%; Midland 38% | 36%; Delta 50% | 30%. Rice production in Delta fell by 22%. Source B: a clause from the 1998 Seren Water Treaty (fictional) states, 'Each state shall use the river in an equitable manner and shall not cause significant harm to another state.' Source C: a Delta farmers' leader says, 'The river is our life. Upland controls the tap.' An Upland minister says, 'We need hydropower to bring electricity to mountain villages.'",
 ("Calculate", "Using Source A, (i) calculate the percentage fall in Delta's share of the river flow, and (ii) state one reason why this may cause tension.",
  ["Method (50 - 30) / 50 × 100 (1)", f"Answer {fallD}% (1)", "Reason: Delta's rice production fell by 22% / livelihoods threatened (1)", "Upstream state controls flow (Upland's share rose from 12% to 34%) (1)"],
  f"(i) {fallD}%; (ii) rice production fell 22% while Upland's share nearly tripled."),
 "Discuss", "Discuss how conflict over shared water resources can be reduced.",
 ["Treaties and legal principles (Source B): equitable use and no significant harm; but vague wording and weak enforcement mean different interpretations",
  "Data sharing and joint commissions: agreed measurements of flow reduce mistrust; shared management of the river basin",
  "Benefit sharing: Upland's hydropower could supply electricity to Delta in return for guaranteed flows, linking water to other issues",
  "Efficiency and demand management: Delta could adopt water-saving irrigation and crops that need less water, reducing the harm caused by lower flows",
  "Obstacles: power imbalance (upstream control), national security and development needs (Upland minister, Source C), climate variability, population growth",
  "Judgement: cooperation is more likely with enforceable agreements and shared benefits; mediation by neutral bodies; sources C are partisan; data cover only one dam and a single outcome"],
 "Binding treaties, shared data, benefit sharing and efficiency, with neutral mediation.", D=16)

# X15 Altavista
pp20 = round(98 / 0.79, 1)
pp90 = round(120 / 0.35, 1)
chg = round((pp20 - pp90) / pp90 * 100, 1)
ext("Geography: Climate Change", "MEDIUM",
 "Source A: Altavista (a fictional city in the Andes) depends on glacier meltwater and rainfall. 1990 | 2005 | 2020. Glacier area (square kilometres): 48 | 36 | 25. Annual rainfall (millimetres): 640 | 625 | 590. Population (millions): 0.35 | 0.52 | 0.79. Municipal water supply (millions of cubic metres a year): 120 | 112 | 98. Source B: the city's water manager says, 'We cannot stop the glaciers shrinking, but we can control how fast the city grows and how we use water.' Source C: a study (fictional) finds that 42% of the city's water is used for irrigation by nearby farms.",
 ("Calculate", "Using Source A, (i) calculate the municipal water supply per person in 1990 and 2020 in cubic metres per year, and (ii) calculate the percentage change.",
  [f"1990: 120 / 0.35 = {pp90} m³ (1)", f"2020: 98 / 0.79 = {pp20} m³ (1)", "Method (124.1 - 342.9) / 342.9 (1)", f"Answer {chg}% (fall, accept -64%) (1)"],
  f"1990 {pp90} m³; 2020 {pp20} m³; a {abs(chg)}% fall."),
 "Evaluate", "To what extent is climate change the main cause of water stress in Altavista?",
 ["Climate evidence: glacier area fell from 48 to 25 km² (about 48%), and rainfall fell from 640 to 590 mm (about 8%), both reducing natural supply",
  "Supply fell by about 18% (120 to 98), but population grew 2.26 times, so supply per person fell by about 64%: population growth is a bigger factor in the data",
  "Water management: leakage, tariffs and demand (Source B), including agriculture using 42% (Source C), strongly influence stress",
  "Climate change effects will grow as glaciers shrink; glacier meltwater buffers dry seasons, so a long-term threat",
  "Interaction: climate change and growth together; the relative weight is hard to separate",
  "Judgement: climate change is an important and growing factor, but in this evidence population growth and management matter more; data are limited and three dates only; study in Source C is fictional/unverified"],
 "Climate change contributes, but population growth and water management are bigger causes in the data.")

# X16 Aral Sea / farming
ratioC = round(10000 / 1500, 1)
ext("Economics: Agriculture", "HARD",
 "Source A: until the 1960s the Aral Sea in Central Asia was one of the world's largest lakes. Much of the water of the rivers Amu Darya and Syr Darya that fed it was diverted to irrigate cotton and other crops, and the sea has since shrunk to a small fraction of its former area. Source B: approximate water needed to grow one kilogram of each crop, in litres (rounded figures for illustration): cotton lint 10,000; rice 2,500; wheat 1,500; tomatoes 200. Source C: a farm trial (fictional): drip irrigation cut water use by 35% compared with flood irrigation, cost US$ 1,200 per hectare to install, and paid for itself in four years through water and fertiliser savings.",
 ("Calculate", "Using Source B, (i) calculate how many times more water cotton lint needs than wheat per kilogram, and (ii) identify one consequence of the diversion described in Source A.",
  ["Method 10,000 / 1,500 (1)", f"Answer {ratioC} times (accept 6.7) (1)", "Consequence: the Aral Sea shrank (1)", "Developed e.g. loss of fishing/livelihoods, dust storms, salinisation (accept any valid) (1)"],
  f"(i) {ratioC} times; (ii) the Aral Sea shrank greatly."),
 "Evaluate", "Evaluate ways in which agriculture can adapt to water stress.",
 ["Crop choice: shifting from high-water crops (cotton 10,000 litres per kg) to low-water crops such as wheat or vegetables saves water but may reduce income or food security",
  "Efficient irrigation: drip irrigation saves 35% of water and pays back in four years (Source C), but needs capital and training, which small farmers may lack",
  "Policy: water pricing, quotas and subsidies for efficient technology; international cooperation on shared rivers such as those feeding the Aral Sea (Source A)",
  "Rainwater harvesting, soil moisture conservation and drought-resistant crop varieties as low-cost options",
  "Costs of failing to adapt: ecological collapse and loss of livelihoods as in the Aral Sea; salt build-up and long-term damage",
  "Judgement: combination suited to local conditions with support for smallholders; B figures are approximate and the trial in C is a single study"],
 "A combination of crop change, efficient irrigation and supportive policy, with finance for small farmers.", D=16)

# X17 news and social media
gapS = 52 - 28
ext("Society: Media", "EASY",
 "Source A: a survey of adults (fictional) in the country of Elmland. Percentage who use each source for news at least weekly, and percentage who say they trust it. Social-media feeds: use 52%, trust 28%. Television: use 61%, trust 57%. Online newspapers: use 38%, trust 55%. Messaging apps: use 29%, trust 22%. Source B: a university experiment (fictional) found that people who got most of their news from a recommended feed saw 40% fewer opposing views than people who chose their own sources. Source C: a teenager says, 'I only see what my friends share, and I find out about big events first on my phone.'",
 ("Calculate", "Using Source A, (i) calculate the gap between use and trust for social-media feeds, and (ii) identify the source for which trust is higher than use.",
  ["Method 52 - 28 (1)", f"Answer {gapS} percentage points (1)", "Online newspapers (1)", "Trust 55% compared with use 38% (1)"],
  f"(i) {gapS} percentage points; (ii) online newspapers."),
 "Evaluate", "Evaluate the impact of social media on how people receive news.",
 ["Reach and speed: 52% use social-media feeds weekly, and events are learned quickly (Source C)",
  "Low trust: only 28% trust it, showing that people are aware of problems with accuracy, with misinformation spreading faster than corrections",
  "Echo chambers: recommended feeds reduce exposure to opposing views by 40% (Source B), increasing polarisation",
  "Access and participation: more people, including young people, can share information and hold authorities accountable",
  "Decline of traditional sources: print and TV have higher trust but lower reach in the young, affecting funding for journalism",
  "Judgement: impact is both positive and negative; media literacy and platform regulation can improve; limitations: single survey, self-reported trust, one experiment, a single teenager's view"],
 "Social media widens reach and participation but lowers trust and narrows viewpoints.")

# X18 automation
paid = round(0.54 * 8000)
ext("Society: Work and Rights", "MEDIUM",
 "Source A: changes in the number of jobs in Tarland (fictional) between 2018 and 2023. Retail checkouts: -22%. Customer service: -9%. Warehousing: +14%. Care work: +12%. Software development: +31%. Source B: a warehouse worker says, 'The robots do the heavy lifting but they also set the speed, and I am timed on every task.' Source C: a government retraining programme enrolled 8,000 workers whose jobs were affected by automation. Six months later 54% were in new jobs, mostly at lower pay than before.",
 ("Describe", "(i) Describe one pattern in Source A, and (ii) calculate the number of retrained workers in new jobs.",
  ["Pattern: jobs fell in routine service sectors (checkouts -22%) while rising in others (software +31%) (1)", "Accept any valid pattern (e.g. care work growing) (1)", "Method 0.54 × 8,000 (1)", f"Answer {paid:,} workers (1)"],
  f"(i) jobs fell in checkouts and customer service but rose in software and care; (ii) {paid:,} workers."),
 "Discuss", "Discuss whether automation and artificial intelligence will benefit workers.",
 ["Job loss in routine tasks: checkouts fell 22% and customer service 9%, so some workers must change jobs",
  "New jobs created: software up 31%, warehousing up 14% and care up 12%, but these may need different skills and be located elsewhere",
  "Retraining: 54% of 8,000 found new jobs (Source C), showing that support works for some, but 46% did not and pay was often lower",
  "Working conditions: monitoring and speed targets (Source B) can cause stress, while automation can also remove dangerous tasks and raise productivity",
  "Distribution of benefits: higher productivity profits for owners; need for wages, rights and taxes; risk of inequality",
  "Judgement: benefits depend on policy (education, retraining, bargaining rights); the evidence is five years, one country, and sources B and C are limited"],
 "Mixed: new jobs and productivity, but displacement and conditions need strong support.")

# X19 Luddites
mult = round(55000 / 2400, 1)
wfall = round((23 - 8) / 23 * 100, 1)
ext("Industrial Revolution", "HARD",
 "Source A: between 1811 and 1816 groups of textile workers known as the Luddites broke machines in the English Midlands and North. In 1812 Parliament made machine-breaking punishable by death. Source B: approximate figures for illustration. Power looms in England: about 2,400 (1813); 55,000 (1829); 100,000 (1833). Weekly wage of a hand-loom weaver in shillings (rounded): about 23 (1805); about 14 (1820); about 8 (1830). Source C: automated warehouses (fictional data for 2024) have cut the workers needed per 1,000 parcels from 30 to 12, but the company's total workforce has grown 15% because online sales rose.",
 ("Calculate", "Using Source B, (i) calculate how many times more power looms there were in 1829 than in 1813, and (ii) calculate the percentage fall in a hand-loom weaver's wage from 1805 to 1830.",
  ["Method 55,000 / 2,400 (1)", f"Answer {mult} times (accept 22.9) (1)", "Method (23 - 8) / 23 × 100 (1)", f"Answer {wfall}% (accept 65%) (1)"],
  f"(i) {mult} times; (ii) {wfall}% fall."),
 "Evaluate", "Evaluate the view that technological change always benefits workers in the long run.",
 ["Short-term harm in the Industrial Revolution: hand-loom weavers' wages fell by about 65% as power looms multiplied about 23 times, explaining protests by the Luddites (Sources A, B)",
  "Harsh response: Parliament made machine-breaking a capital offence (Source A), showing workers had little political power",
  "Long-term gains: cheaper cloth, rising productivity, and new factory, engineering and transport jobs; living standards eventually rose",
  "Modern parallel (Source C): jobs per parcel fall (30 to 12) but total jobs rise 15% as demand grows, suggesting new technology can expand employment",
  "Distribution and time: gains took decades and benefited different people from those who lost; need for unions, laws and education to share benefits",
  "'Always' is too strong: some skills never recover, some regions decline, conditions can worsen; sources are approximate, and a modern company example is not a general rule",
  "Comparison of both periods: consistent pattern of disruption then adjustment",
  "Judgement: long-run benefits are likely but not automatic or immediate or equal"],
 "Often beneficial in the long run, but not always or for everyone; short-term costs were severe.", D=16)

# X20 water & irrigation city? tourism / short-term rental platforms
ext("Geography: Tourism", "EASY",
 "Source A: the island town of Marisol (fictional) after online platforms made it easy to rent homes to visitors. 2015 | 2023. Visitors per year: 180,000 | 410,000. Homes listed as short-term rentals: 150 | 1,300. Average monthly rent for a two-bedroom home for residents (US$): 420 | 780. Jobs linked to tourism: 1,100 | 2,300. Source B: a Marisol hotel worker says, 'Tourism gave me a job near home. Before, my family had to move away to find work.' Source C: a teacher says, 'Half of my colleagues now live an hour away because they cannot afford to rent here.'",
 ("Calculate", "Using Source A, (i) calculate the percentage increase in residents' average monthly rent, and (ii) state one benefit of the growth of tourism shown in the data.",
  ["Method (780 - 420) / 420 × 100 (1)", f"Answer {round((780-420)/420*100,1)}% (accept 86%) (1)", "Benefit: tourism jobs more than doubled (1,100 to 2,300) (1)", "Accept visitors rising from 180,000 to 410,000 (more income) (1)"],
  f"(i) {round((780-420)/420*100,1)}%; (ii) tourism jobs rose from 1,100 to 2,300."),
 "Evaluate", "Evaluate the impact of online short-term rental platforms on a tourist destination such as Marisol and its residents.",
 ["Economic benefits: visitors up from 180,000 to 410,000 and jobs up from 1,100 to 2,300, with income for homeowners",
  "Housing costs: rents up about 86% as homes move to the tourist market (Source A), pricing out workers such as teachers (Source C)",
  "Social and environmental pressure: loss of community, workers commuting, more waste, water use and traffic from visitors",
  "Management options: caps on rental nights, licences, tourist taxes used for affordable housing",
  "Judgement: benefits are real but unevenly shared, so sustainable management is needed; evidence from one town with testimonies from two individuals"],
 "Brings jobs and income but raises rents and pressure; needs regulation to share benefits.")

write("pp-integrated-humanities-b.json")
