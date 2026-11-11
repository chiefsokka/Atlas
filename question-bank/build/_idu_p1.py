"""Interdisciplinary Learning past-paper-style generator: I-EXPLORE, I-SYNTHESISE, I-CREATE (20 each)."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pp_common import PP, part, write, _ms_lines

SUBJ = "Interdisciplinary Learning"
TECH, HEALTH, ENV, CULT, FOOD, CITY = ("Technology and society", "Health and wellbeing", "Environment and sustainability",
                                       "Culture and communication", "Food and agriculture", "Cities and infrastructure")


def pack(title, refs):
    out = [f"{title}. Read all the references, then answer every part. Use only these references and your own subject knowledge."]
    for i, (kind, src, txt) in enumerate(refs, 1):
        out.append(f"Reference {i} ({kind}; {src}): {txt}")
    return "\n\n".join(out)


def P(cmd, text, ms, crit):
    ch = _ms_lines(ms)
    return part(cmd, text, sum(n for n, _ in ch), ms, crit, "; ".join(b for _, b in ch))


A_TEXT = "Identify the MYP subject that each reference relates to most closely, and give one feature of the reference that shows this."


def E(topic, diff, title, refs, amap, bt, bms, ct, cms, gc=None, extra=None, atext=A_TEXT):
    parts = [P("Identify", atext, amap, "A"),
             P("Explain", bt, bms, "A"),
             P("Explain", ct, cms, "B")]
    if extra:
        parts.append(extra)
    PP(SUBJ, "I-EXPLORE", topic, diff, pack(title, refs), parts, sub="Explore the references", global_context=gc)


def S(topic, diff, title, refs, cmp_text, cmp_ms, int_text, int_ms, rec_text, rec_ms, gc=None, extra=None):
    parts = [P("Compare", cmp_text, cmp_ms, "B"),
             P(["Suggest"], int_text, int_ms, "B"),
             P("Justify", rec_text, rec_ms, "C")]
    if extra:
        parts.append(extra)
    PP(SUBJ, "I-SYNTHESISE", topic, diff, pack(title, refs), parts, sub="Synthesise the references", global_context=gc)


def C(topic, diff, title, refs, task, task_ms, refl_text, refl_ms, gc=None, pre=None):
    parts = []
    if pre:
        parts.append(pre)
    parts.append(P(["Write"], task, task_ms, "C"))
    parts.append(P("Evaluate" if False else "Discuss", refl_text, refl_ms, "D"))
    PP(SUBJ, "I-CREATE", topic, diff, pack(title, refs), parts, sub="Create a product", global_context=gc)


# ============================== I-EXPLORE ==============================
E(TECH, "EASY", "Theme: wearable fitness trackers",
  [("Article extract", "a technology news site", "Wrist trackers shine a green light onto the skin. Blood absorbs more of this light than the tissue around it, so each heartbeat slightly changes the amount of light reflected back. A tiny processor counts these changes and shows a heart rate in beats per minute. Makers admit the sensor works less well during very fast arm movement."),
   ("Data table", "a survey of 200 students aged 14-15", "Group | Students | Average daily steps\nWears a tracker | 100 | 9 400\nDoes not wear a tracker | 100 | 7 600"),
   ("Poster text", "a youth club", "STEP UP! Join our 30-day challenge. Log your steps, win badges and share your score with friends. Every step counts, so move more and smile more!"),
   ("Video description", "a consumer-rights channel", "A teenager reads a privacy notice on her tracker app. It says her sleep, location and heart-rate data may be shared with partner companies. The narrator asks who really owns the information that a device collects about you.")],
  ["Reference 1: Sciences (accept physics or biology), because it explains how light and blood are used to measure heart rate",
   "Reference 2: Mathematics, because it presents data and averages that can be compared",
   "Reference 3: Language and literature (accept Arts or PHE), because it uses a slogan and imperative verbs to persuade",
   "Reference 4: Individuals and societies (accept Design or Language and literature), because it raises questions of data privacy and ownership"],
  "Explain how mathematics helps us to understand whether fitness trackers make people more active.",
  ["Mathematics lets us compare the two averages: 9 400 steps against 7 600 steps (1)",
   "The difference is 1 800 steps per day, about 24% more for tracker wearers (accept 23.7%) (1)",
   "Mathematical thinking also shows a limit: the data shows an association, not that trackers cause the difference (accept: active people may be more likely to buy trackers; averages hide spread) (1)"],
  "Explain one insight that you gain about wearable devices by combining science (Reference 1) with individuals and societies (Reference 4).",
  ["Science explains that the sensor measures heart rate using reflected light and is less reliable during fast movement (1)",
   "Individuals and societies shows that the data collected may be shared with other companies (1)",
   "Insight: because the data is imperfect and also personal, users need to know both how accurate it is and who can see it before relying on it or sharing it (1)"])

E(FOOD, "EASY", "Theme: vertical farming in a port city",
  [("Article extract", "a business magazine", "In a warehouse near the docks, lettuce grows in stacked trays under coloured LED lamps. Nutrient-rich water flows past the roots, so no soil is used. The farm says its plants need 90% less water than field crops and are ready in 21 days, but its electricity bill is its largest cost."),
   ("Data table", "a company report", "Measure | Field farm | Vertical farm\nLettuce grown per m² of floor each year (kg) | 4 | 60\nLand needed for 1 000 kg of lettuce (m²) | 250 | 17"),
   ("Poster text", "a city council campaign", "FRESH. LOCAL. FUTURE. Food grown 2 km from your table. Cutting food miles, one leaf at a time!"),
   ("Video description", "a local news report", "A farmer in a village 80 km away says cheap warehouse lettuce is making it hard to sell his crops. Workers at the farm explain that the warehouse jobs are skilled and well paid, but there are far fewer of them than field jobs.")],
  ["Reference 1: Sciences (accept Design), because it describes plant growth in water with LED light",
   "Reference 2: Mathematics, because it compares quantities and areas numerically",
   "Reference 3: Language and literature (accept Arts), because it uses a short persuasive slogan and repetition",
   "Reference 4: Individuals and societies, because it deals with jobs and the effect on rural communities"],
  "Explain how mathematics helps us to understand the benefits of vertical farming.",
  ["Mathematics lets us compare yields: 60 kg against 4 kg per m², which is 15 times as much (1)",
   "Land needed falls from 250 m² to 17 m², a saving of about 93% (1)",
   "Mathematics also shows what the table leaves out: energy use and costs would have to be calculated to judge the whole benefit (1)"],
  "Explain one insight that you gain about vertical farming by combining science (Reference 1) with individuals and societies (Reference 4).",
  ["Science: growing without soil under LEDs saves water and allows rapid year-round growth (1)",
   "Individuals and societies: the change may cost rural jobs and affect village incomes (1)",
   "Science also notes high electricity use, so the environmental benefit depends on where the power comes from (1)",
   "Insight: a technology that solves a resource problem (water, land) can create a social and economic problem, so sustainability must consider people as well as the environment (1)"])

E(ENV, "EASY", "Theme: plastic in the ocean",
  [("Article extract", "a science magazine", "Sunlight and waves break plastic bottles into pieces smaller than 5 mm, called microplastics. Small fish and shellfish can swallow them by mistake. Scientists have found microplastics in the stomachs of fish sold at markets, although the health effects on people are still being studied."),
   ("Data table", "a beach clean-up charity", "Item found | Number collected on one 100 m beach\nPlastic bottles | 412\nFood wrappers | 286\nFishing net pieces | 74\nOther | 128"),
   ("Poster text", "a school eco-club", "THE SEA IS NOT A BIN. Every minute a lorry-load of plastic enters our oceans. Refuse single-use plastic. Reuse. Recycle. Be the change you want to see on the beach."),
   ("Video description", "a documentary clip", "A fisherman in a coastal village describes how his nets now catch more plastic than fish. He says the village once sold its catch at the town market, but customers now worry that the fish is unsafe.")],
  ["Reference 1: Sciences (accept Biology or Chemistry), because it explains how plastic breaks down and enters food chains",
   "Reference 2: Mathematics, because it presents counted data that can be totalled and compared",
   "Reference 3: Language and literature (accept Arts), because it uses a slogan, a striking comparison and commands",
   "Reference 4: Individuals and societies, because it describes the effect on livelihoods and a community"],
  "Explain how mathematics helps us to understand the plastic problem shown in Reference 2.",
  ["Total items = 412 + 286 + 74 + 128 = 900 (1)",
   "Bottles are 412 out of 900, about 46%, so nearly half of the waste is bottles (1)",
   "This shows where action would have most effect (bottles and wrappers make up 698 of 900, about 78%) (1)"],
  "Explain one insight that you gain about ocean plastics by combining science (Reference 1) with individuals and societies (Reference 4).",
  ["Science: plastic breaks into microplastics that enter fish (1)",
   "Individuals and societies: fishers lose income and customers lose trust in the catch (1)",
   "Insight: an environmental problem becomes an economic and social one through the food chain, even though the health effect is not yet proven (1)"])

E(TECH, "EASY", "Theme: e-sports in schools",
  [("Article extract", "a sports website", "Professional e-sports players can make more than 400 clicks or key presses per minute. Coaches say reaction time, hand-eye coordination and team communication decide matches. Some teams now employ trainers to teach wrist exercises because repetitive movements can cause pain."),
   ("Data table", "a school club survey", "Hours of e-sports practice per week | Number of members\n0-5 | 18\n6-10 | 22\n11-15 | 7\n16 or more | 3"),
   ("Poster text", "a school e-sports club", "LEVEL UP WITH US! Team games, real friends. No experience needed. Every Thursday in Room 12. Bring a friend and your best strategy!"),
   ("Video description", "a parents' association", "Two parents argue about whether e-sports should count as a sport. One says it teaches teamwork. The other says that sitting for long hours harms health and that tournaments are mainly about prize money and advertising.")],
  ["Reference 1: Sciences (accept Physical and health education), because it discusses reaction time and body movement",
   "Reference 2: Mathematics, because it gives grouped frequency data",
   "Reference 3: Language and literature (accept Arts or Design), because it uses informal, persuasive language and layout aimed at a audience",
   "Reference 4: Individuals and societies (accept PHE), because it debates social values, health and money"],
  "Explain how mathematics helps us to understand how much time members spend on e-sports.",
  ["Total members = 18 + 22 + 7 + 3 = 50 (1)",
   "22 out of 50 (44%) practise 6-10 hours, the most common group (1)",
   "Only 10 of 50 (20%) practise 11 hours or more, so heavy practice is not typical (1)"],
  "Explain one insight that you gain about e-sports by combining science (Reference 1) with individuals and societies (Reference 4).",
  ["Science: e-sports needs fast reactions and coordination but repetitive movement can cause injury (1)",
   "Individuals and societies: people disagree about whether e-sports is a sport and about health and money (1)",
   "Insight: the physical demands of the activity support the case that it is skilled, but the injury and sitting risks mean it needs health guidance in the same way as other sports (1)"])

E(HEALTH, "EASY", "Theme: should school start later?",
  [("Article extract", "a health journal for teachers", "During adolescence the body clock shifts so that teenagers feel sleepy later at night and wake later in the morning. A teenager who must wake at 6:00 a.m. may get only six hours of sleep, while most teenagers need 8 to 10 hours. Tired students find it harder to concentrate and remember information."),
   ("Data table", "a school trial of a 09:00 start", "Measure | Before (08:00 start) | After (09:00 start)\nAverage hours slept on school nights | 6.8 | 7.6\nStudents late to first lesson (%) | 14 | 6\nAverage test mark (%) | 62 | 65"),
   ("Poster text", "a student council", "Wake up to a better school day! Support a later start. Better sleep means better grades. Sign the petition outside the library."),
   ("Video description", "a local bus company", "A bus manager explains that the same buses carry students in the morning and workers later. A 09:00 school start would mean buying more buses or cancelling routes, and the company says fares would rise.")],
  ["Reference 1: Sciences (accept Biology or PHE), because it explains the body clock and sleep needs",
   "Reference 2: Mathematics, because it compares percentages and averages before and after",
   "Reference 3: Language and literature (accept Arts), because it uses persuasive slogans and a call to action",
   "Reference 4: Individuals and societies (accept Design), because it considers costs, services and the community"],
  "Explain how mathematics helps us to evaluate the trial of a 09:00 start.",
  ["Sleep increased by 0.8 hours per night (7.6 - 6.8) (1)",
   "Lateness fell from 14% to 6%, a fall of 8 percentage points (1)",
   "Marks rose by only 3 percentage points, so mathematics shows a smaller change that may not be proved by one trial (1)"],
  "Explain one insight that you gain about school start times by combining science (Reference 1) with individuals and societies (Reference 4).",
  ["Science explains why teenagers benefit from later waking (1)",
   "Individuals and societies shows later start times have costs for transport and fares (1)",
   "Insight: a benefit to individual health must be weighed against a cost to the wider community, so a solution needs to meet both needs (1)"])

E(CITY, "EASY", "Theme: protected bike lanes",
  [("Article extract", "a transport newsletter", "A protected bike lane is separated from cars by a kerb or a row of planters. Engineers explain that a rider hit by a car at 50 km/h is much more likely to be seriously hurt than at 30 km/h, because the energy of the collision rises sharply with speed. Separating bikes from fast traffic removes the most dangerous contact."),
   ("Data table", "a city report on Green Street", "Measure | Year before lane | Year after lane\nCycle trips per day | 600 | 1 500\nCyclist injuries per year | 18 | 7\nShop sales on the street (index) | 100 | 108"),
   ("Poster text", "a cycling group", "TWO WHEELS, ONE CITY. Safe lanes for every rider, from age 8 to 80. Breathe easy, ride free."),
   ("Video description", "a local TV report", "A shop owner says customers who drive cannot park outside any more, since the lane replaced six parking places. A cyclist says she now rides to the shop every day because she feels safe.")],
  ["Reference 1: Sciences (accept Physics), because it explains how speed affects collision energy",
   "Reference 2: Mathematics, because it gives data that can be compared as changes and percentages",
   "Reference 3: Language and literature (accept Arts), because it uses slogans and rhythm to persuade",
   "Reference 4: Individuals and societies, because it shows different people in a community with competing interests"],
  "Explain how mathematics helps us to understand the effect of the bike lane.",
  ["Cycle trips rose from 600 to 1 500, an increase of 150% (1)",
   "Injuries fell from 18 to 7, a drop of 11, about 61% (1)",
   "Injuries per trip also fell, which is a fairer comparison because trips increased (1)"],
  "Explain one insight that you gain about bike lanes by combining science (Reference 1) with individuals and societies (Reference 4).",
  ["Science: separation from fast traffic reduces the most serious injury risk (1)",
   "Individuals and societies: the lane gives safety to riders but removes parking from shops and drivers (1)",
   "Insight: the sales index rose to 108, which suggests the economic fear may be smaller than expected, so planners must test opinion against evidence (accept a reasoned insight linking safety and community needs) (1)"])

E(CULT, "EASY", "Theme: reviving a minority language",
  [("Article extract", "a language-learning magazine", "The language Kaltun has only 3 000 speakers and most are over 60. Linguists say a language can survive if children hear it at home and in school. A new nursery in the valley teaches songs, numbers and stories entirely in Kaltun, and the children's parents are learning alongside them."),
   ("Data table", "a regional education office", "Age group | Number of Kaltun speakers\nUnder 20 | 150\n20-39 | 450\n40-59 | 900\n60 and over | 1 500"),
   ("Poster text", "a cultural centre", "OUR WORDS, OUR WORLD. Learn Kaltun every Saturday. Free for all ages. When a language sleeps, a whole way of seeing the world goes quiet."),
   ("Video description", "a community radio station", "An elder tells a traditional story about the river in Kaltun. A young listener explains that the story contains words for kinds of water and weather that do not exist in the national language.")],
  ["Reference 1: Language and literature (accept Individuals and societies), because it is about how a language is learned and passed on",
   "Reference 2: Mathematics, because it presents grouped data that can be turned into fractions or percentages",
   "Reference 3: Language and literature (accept Arts or Individuals and societies), because it uses figurative language such as 'a language sleeps'",
   "Reference 4: Arts (accept Individuals and societies or Language and literature), because it is about oral storytelling and cultural heritage"],
  "Explain how mathematics helps us to understand the future of the Kaltun language.",
  ["Total speakers = 150 + 450 + 900 + 1 500 = 3 000 (1)",
   "Half of speakers (1 500 of 3 000) are 60 or over, while only 5% (150) are under 20 (1)",
   "This suggests the number of speakers will fall quickly unless the young age group grows (1)"],
  "Explain one insight that you gain about language survival by combining language (Reference 1) with the arts (Reference 4).",
  ["Language: children must hear and use a language regularly to keep it alive (1)",
   "Arts: stories and songs carry vocabulary and cultural knowledge (1)",
   "Insight: using stories and songs in teaching combines learning with cultural identity, which makes children more likely to use the language (1)"])

E(ENV, "MEDIUM", "Theme: coral bleaching on a reef",
  [("Article extract", "a marine biology blog", "Corals live in partnership with tiny algae that give them food and colour. When sea water stays about 1°C above the usual summer maximum for several weeks, the algae leave and the coral turns white. Bleached coral is not yet dead, but if the water does not cool it starves."),
   ("Data table", "a research station", "Year | Days with water above bleaching threshold | Reef area bleached (%)\n2016 | 4 | 5\n2018 | 21 | 34\n2020 | 39 | 61\n2022 | 52 | 78"),
   ("Interview extract", "a dive-tour operator", "'Half of our customers come to see the colours. This season some groups cancelled after seeing photographs of white coral. We employ 40 local guides. If the reef dies, the whole coast will lose the income that reaches our cafes, boat drivers and homestays.'"),
   ("Poster text", "a conservation charity", "A reef is a city under the sea. Lose the corals and you lose the fish, the shoreline and the jobs. Act now: cut carbon, protect the reef.")],
  ["Reference 1: Sciences (accept Biology), because it explains the partnership between coral and algae and the effect of temperature",
   "Reference 2: Mathematics, because it gives numerical data over time that can show trends",
   "Reference 3: Individuals and societies, because it concerns tourism, jobs and local economy",
   "Reference 4: Language and literature (accept Arts), because it uses metaphor ('a city under the sea') and a call to action"],
  "Explain how mathematics helps us to understand how bleaching is changing over time.",
  ["Plotting or comparing the data shows that bleached area rises with days above the threshold (1)",
   "Days rise from 4 to 52, 13 times as many, while bleached area rises from 5% to 78% (1)",
   "The rise is not proportional: it is fastest between 2016 and 2018 (29 percentage points in two years) and slower afterwards, so a simple straight-line prediction would be unreliable (1)",
   "Only four years of data are given, so any prediction has limited reliability (accept: correlation does not prove causation) (1)"],
  "Explain one insight that you gain about coral bleaching by combining science (Reference 1) with individuals and societies (Reference 3).",
  ["Science: bleaching is caused by small sustained rises in temperature and the coral can starve (1)",
   "Individuals and societies: the reef supports tourism jobs and local businesses (1)",
   "Insight: a rise of only about 1°C, which seems small, can cause economic damage across a coastal community, so local economic planning is linked to global temperature (1)"],
  extra=P("Suggest", "Suggest one reason why Reference 4 may present the reef's value differently from Reference 1.",
          ["Reference 4 aims to persuade the public to act, so it emphasises emotional and economic value, while Reference 1 aims to inform with scientific explanation (accept purpose or audience difference) (1)"], "B"))

E(FOOD, "MEDIUM", "Theme: insects as a source of protein",
  [("Article extract", "a food science magazine", "Crickets are about 65% protein by dry mass and contain iron and vitamin B12. They need far less feed than cattle because they are cold-blooded and do not use energy to keep warm. Farmers can keep thousands in a few stacked boxes, producing little waste."),
   ("Data table", "an agricultural institute", "Food | Feed needed for 1 kg of body weight gain (kg) | Land needed for 100 g of protein (m²)\nBeef cattle | 8 | 16\nChicken | 2.5 | 4\nCrickets | 1.7 | 1"),
   ("Poster text", "a start-up company", "Meet your next favourite snack: CricCrunch! Packed with protein, kind to the planet. Don't knock it until you've tried it!"),
   ("Video description", "a travel programme", "In a market in Thailand, a vendor sells fried grasshoppers and silkworms. Customers say they have eaten insects since childhood and enjoy the taste. A tourist hesitates, saying she was brought up to think insects are disgusting.")],
  ["Reference 1: Sciences (accept Biology or Chemistry), because it discusses protein content and animal energy use",
   "Reference 2: Mathematics (accept Sciences), because it compares quantities using numerical data",
   "Reference 3: Language and literature (accept Design or Arts), because it uses marketing language, humour and a catchy product name",
   "Reference 4: Individuals and societies, because it shows how food habits vary between cultures"],
  "Explain how mathematics helps us to understand the environmental case for eating crickets.",
  ["Compares feed: 8 kg for beef against 1.7 kg for crickets, about 4.7 times as much (1)",
   "Land per 100 g of protein is 16 m² for beef against 1 m² for crickets, 16 times as much (1)",
   "Comparison by ratios makes the scale of difference clear (accept percentage reduction, e.g. 94% less land) (1)",
   "A limit: the table does not show energy costs of heating cricket farms, so it may overstate the benefit (accept: it does not show taste, cost or nutrition) (1)"],
  "Explain one insight that you gain about insect eating by combining language and marketing (Reference 3) with individuals and societies (Reference 4).",
  ["Reference 4 shows that whether insects are acceptable as food depends on culture and upbringing (1)",
   "Reference 3 tries to change attitudes with friendly, playful language and a snack form (1)",
   "Insight: to make an environmentally good food acceptable in a culture where insects are not eaten, communication should change attitudes (by presentation, e.g. as a snack) as well as provide evidence of benefits (1)"])

E(HEALTH, "MEDIUM", "Theme: taxing sugary drinks",
  [("Article extract", "a health science site", "A 330 ml can of cola contains about 35 g of sugar. The World Health Organization advises that free sugars should provide less than 10% of daily energy. For a teenager needing 2 200 kcal a day, that is about 55 g of sugar. Sugar provides 4 kcal per gram."),
   ("Data table", "a government report", "Year | Tax per litre | Sales of sugary drinks (million litres)\n2017 | none | 480\n2018 | 0.25 | 432\n2019 | 0.25 | 415\n2020 | 0.25 | 408"),
   ("Poster text", "a campaign group", "Sweet today, sick tomorrow. Make the sugar tax count. 9 teaspoons in every can. Is it worth it?"),
   ("Interview extract", "a corner shop owner", "'Our shop sells mainly to families on low incomes, and fizzy drinks are among the few things our customers can afford for a treat. After the tax, some shoppers go to the next town to buy them cheaper. I think the tax is unfair to poorer households.'")],
  ["Reference 1: Sciences (accept Chemistry, Biology or PHE), because it deals with sugar content and energy",
   "Reference 2: Mathematics, because it presents sales over time that can be compared",
   "Reference 3: Language and literature (accept Arts), because it uses rhyme, a rhetorical question and a striking comparison",
   "Reference 4: Individuals and societies, because it raises fairness and the economic effect on poorer people"],
  "Explain how mathematics and science together help us to judge a can of cola against the daily sugar guidance.",
  ["One can contains 35 g of sugar, which is 35 ÷ 55 ≈ 64% of the daily limit (1)",
   "Energy from the sugar = 35 × 4 = 140 kcal (1)",
   "140 ÷ 2 200 ≈ 6.4% of daily energy from a single can (1)",
   "So a teenager who drinks two cans a day will exceed the guidance (70 g > 55 g) (1)"],
  "Explain one insight that you gain about the sugar tax by combining data (Reference 2) with individuals and societies (Reference 4).",
  ["Reference 2 shows sales fell from 480 to 408 million litres, a fall of 15%, so the tax appears to reduce purchases (1)",
   "Reference 4 shows that some people respond by travelling to buy cheaper drinks, so the data may not show a real fall in consumption (1)",
   "Insight: a fall in local sales is not the same as a fall in sugar intake, so policy needs data on consumption as well as sales, and must consider fairness (1)"],
  atext=A_TEXT)

E(CITY, "MEDIUM", "Theme: smart streetlights",
  [("Article extract", "an engineering magazine", "Smart streetlights use LED lamps with motion sensors. They stay at 20% brightness until a person or vehicle approaches, then rise to full brightness for 30 seconds. LED lamps convert more electrical energy into light and less into heat than older sodium lamps. Some models also carry cameras and air-quality sensors."),
   ("Data table", "a city lighting department", "Type of lamp | Power per lamp (watts) | Lamps in district | Hours on per night\nOld sodium | 150 | 2 000 | 11\nSmart LED (average over night) | 45 | 2 000 | 11"),
   ("Poster text", "a neighbourhood committee", "Light where you need it, dark where you don't. Brighter nights, lower bills, safer streets. Smart streetlights are coming to Elm District!"),
   ("Interview extract", "a resident", "'I like that the street is brighter when I walk home late. But I read that the new lamps have cameras. Who watches the footage? I don't remember anyone asking us if we wanted to be filmed.'")],
  ["Reference 1: Sciences (accept Design), because it explains how LED lamps and sensors use energy",
   "Reference 2: Mathematics, because it gives quantities that can be used to calculate energy",
   "Reference 3: Language and literature (accept Design), because it uses contrast and persuasive claims in a public notice",
   "Reference 4: Individuals and societies, because it raises privacy, trust and consultation"],
  "Explain how mathematics helps us to evaluate the energy saving from the smart streetlights.",
  ["Old energy per night = 150 W × 2 000 × 11 h = 3 300 000 Wh = 3 300 kWh (1)",
   "Smart LED energy per night = 45 × 2 000 × 11 = 990 000 Wh = 990 kWh (1)",
   "Saving = 2 310 kWh per night, which is 70% (1)",
   "Multiplying by number of nights allows a yearly cost saving to be calculated (accept equivalent) (1)"],
  "Explain one insight that you gain about smart streetlights by combining science (Reference 1) with individuals and societies (Reference 4).",
  ["Science: sensors and LED lamps save energy and could carry other sensors (1)",
   "Individuals and societies: sensors with cameras gather personal information, raising privacy and consent issues (1)",
   "Insight: the same technology that gives environmental and safety benefits can reduce privacy, so communities need to be consulted and told clearly what data is collected (1)"])

E(CULT, "MEDIUM", "Theme: what do emojis mean?",
  [("Article extract", "a language blog", "Linguists say that emojis work like gestures in speech: they show tone, not grammar. A text reading 'Fine.' can seem cold, while 'Fine 🙂' seems friendly. But the same picture can be read differently by different groups. For instance, 👍 means approval in many countries but is considered rude in a few."),
   ("Data table", "a survey of 120 teenagers", "Message ending | Read as friendly | Read as sarcastic | Not sure\n'Great job' | 30 | 78 | 12\n'Great job 😊' | 96 | 12 | 12\n'Great job 🙃' | 6 | 100 | 14"),
   ("Poster text", "a school library", "Words are powerful. Pictures are too. Before you send, check: does it say what you mean? Think twice, tap once."),
   ("Video description", "a company training film", "A manager sends a 👍 reply to an employee who has written a long message about a problem. The employee feels ignored. A narrator says that in workplaces, short replies and emojis can be misunderstood because there is no tone of voice or face.")],
  ["Reference 1: Language and literature, because it analyses how symbols convey tone and meaning",
   "Reference 2: Mathematics, because it presents survey frequencies that can be compared",
   "Reference 3: Language and literature (accept Arts or Design), because it uses short imperatives and rhythm to persuade readers to think",
   "Reference 4: Individuals and societies (accept Language and literature), because it is about communication and relationships at work"],
  "Explain how mathematics helps us to understand how emojis change the way a message is read.",
  ["Each row totals 120, so counts can be converted into percentages (1)",
   "Without emoji, 78 out of 120 (65%) read 'Great job' as sarcastic, but with 😊 only 12 (10%) do (1)",
   "With 🙃, 100 out of 120 (about 83%) read it as sarcastic, so the emoji strongly changes tone (1)",
   "A limit: the sample is 120 teenagers so it may not represent other age groups or cultures (1)"],
  "Explain one insight that you gain about digital communication by combining language (Reference 1) with individuals and societies (Reference 4).",
  ["Language: emojis act like gestures to give tone but can be read differently by different groups (1)",
   "Individuals and societies: misunderstandings at work can damage relationships and feelings (1)",
   "Insight: because tone is missing in text, people from different backgrounds need to be more explicit and check understanding, particularly in formal or sensitive situations (1)"])

E(TECH, "MEDIUM", "Theme: AI homework helpers",
  [("Article extract", "an education technology magazine", "An AI homework helper is a program that has learned patterns from huge amounts of text. When asked a question it predicts likely words, rather than looking up verified facts, so it can produce fluent answers that are wrong. Developers advise checking its answers against reliable sources."),
   ("Data table", "a study of 90 maths answers", "Type of question | Answers checked | Answers fully correct\nArithmetic | 30 | 27\nAlgebra | 30 | 21\nWord problems | 30 | 15"),
   ("Poster text", "a school library", "Use AI as a spade, not a shovel-ready answer! Ask it to explain, then show your own thinking. Cite what you use. Honest work builds real skill."),
   ("Video description", "a student panel discussion", "One student says AI helped her understand a poem when her teacher was not available. Another admits he copied an essay and was caught because it contained a book that does not exist. A teacher says assessments will now include more speaking and in-class writing.")],
  ["Reference 1: Sciences (accept Design or Mathematics), because it explains how an AI program works using patterns and prediction",
   "Reference 2: Mathematics, because it records frequencies of correct answers",
   "Reference 3: Language and literature (accept Design), because it uses a metaphor and imperatives to give advice",
   "Reference 4: Individuals and societies (accept Language and literature), because it concerns academic honesty and the effects of technology on school"],
  "Explain how mathematics helps us to judge how reliable an AI helper is.",
  ["Arithmetic 27/30 = 90%, algebra 21/30 = 70%, word problems 15/30 = 50% (1)",
   "Overall 63 out of 90 = 70% (1)",
   "Reliability falls as the question becomes more complex, so percentages by category show more than the overall figure (1)"],
  "Explain one insight that you gain about AI homework helpers by combining science (Reference 1) with individuals and societies (Reference 4).",
  ["Science: AI predicts likely words, so it can produce confident errors such as a non-existent book (1)",
   "Individuals and societies: copying output is dishonest and may be detected, and schools change their assessment as a result (1)",
   "Insight: because the tool cannot guarantee truth, responsible use means checking, understanding and acknowledging, which also protects a student's integrity (1)"])

E(CITY, "MEDIUM", "Theme: green roofs and hot city centres",
  [("Article extract", "an environmental science website", "Dark roofs and roads absorb sunlight and re-emit it as heat, so city centres can be several degrees warmer than the countryside, an effect called the urban heat island. A green roof is covered with soil and plants. Plants cool the air because water evaporates from their leaves, which takes in energy."),
   ("Data table", "a university measurement project", "Roof surface | Peak temperature on a sunny afternoon (°C)\nBlack bitumen | 62\nLight-coloured paint | 38\nGreen roof | 31"),
   ("Poster text", "an architects' association", "Grow up, not out! Turn your roof into a garden. Cooler buildings, cleaner air, happier birds."),
   ("Video description", "a housing association meeting", "Residents in a block of flats discuss paying for a green roof. An engineer says the roof needs a stronger structure and regular care. Some residents worry about rising service charges, while others say lower cooling bills and a shared garden would be worth it.")],
  ["Reference 1: Sciences (accept Geography/Individuals and societies), because it explains heat absorption and evaporation",
   "Reference 2: Mathematics (accept Sciences), because it gives measurements that can be compared",
   "Reference 3: Language and literature (accept Design or Arts), because it uses a pun and a list of benefits to persuade",
   "Reference 4: Individuals and societies (accept Design), because it shows residents weighing costs and benefits"],
  "Explain how mathematics helps us to compare the roof surfaces.",
  ["Black bitumen is 31°C hotter than the green roof (62 - 31) (1)",
   "Light paint is 7°C hotter than the green roof (38 - 31), so a green roof is still cooler, but the paint is much better than bitumen (1)",
   "The maths shows light paint achieves most of the cooling (24 of the 31°C difference, about 77%) at presumably lower cost (accept a reasoned comparison) (1)"],
  "Explain one insight that you gain about urban cooling by combining science (Reference 1) with individuals and societies (Reference 4).",
  ["Science: plants cool through evaporation and surfaces differ in how much heat they absorb (1)",
   "Individuals and societies: residents must pay and maintain the roof, and they disagree about costs (1)",
   "Insight: the best scientific solution may not be the one a community chooses, so cheaper options like light-coloured paint or shared funding may be needed to get action (1)"])

E(HEALTH, "HARD", "Theme: earbuds and hearing loss",
  [("Article extract", "an audiology journal", "Sound intensity is measured in decibels (dB), a scale in which every 3 dB increase doubles the sound energy reaching the ear. Hair cells in the inner ear are damaged by loud noise and do not grow back. Safe listening time halves with every 3 dB increase, from about 8 hours a day at 85 dB."),
   ("Data table", "a survey of 400 students", "Typical earbud volume | Share of students (%) | Average listening time per day (hours)\nLow (below 70 dB) | 30 | 1.0\nMedium (70-85 dB) | 45 | 2.5\nHigh (above 85 dB) | 25 | 3.0"),
   ("Poster text", "a hospital hearing clinic", "Turn it down before you turn it off. 60-60 rule: no more than 60% volume for 60 minutes. Your ears can't be replaced."),
   ("Video description", "a documentary about a young musician", "A 19-year-old drummer says she wears earplugs at concerts only since she developed a constant ringing in her ears. She says she didn't think someone her age could have hearing damage and that she wishes she had been told about it at school.")],
  ["Reference 1: Sciences (accept Biology or Physics), because it explains decibels and damage to hair cells",
   "Reference 2: Mathematics, because it gives percentages and averages from a survey",
   "Reference 3: Language and literature (accept Design), because it uses a catchy rule, rhyme and warning to influence behaviour",
   "Reference 4: Individuals and societies (accept Arts or PHE), because it presents a personal experience and the need for education"],
  "Explain how mathematics helps us to understand the risk shown by the earbud data and the decibel scale.",
  ["25% of 400 students (100 students) listen above 85 dB (1)",
   "Safe time at 85 dB is 8 hours, halving per 3 dB: at 91 dB it is 8 ÷ 4 = 2 hours (1)",
   "Students above 85 dB listen on average for 3 hours, so many exceed the safe time (1)",
   "A 3 dB rise doubles energy, so a small change in dB has a large effect: the scale is not linear (accept equivalent) (1)"],
  "Explain one insight that you gain about hearing damage by combining science (Reference 1) with individuals and societies (Reference 4).",
  ["Science: hair-cell damage is permanent and happens gradually with loud noise (1)",
   "Individuals and societies: the musician was unaware that young people could be affected and wished she had known (1)",
   "Insight: because damage is irreversible and invisible until too late, prevention through education is more effective than later treatment, which makes the message in Reference 3 important (1)"],
  extra=P("Suggest", "Suggest one limitation of using Reference 2 to decide how many students are at risk of hearing damage.",
          ["Volume and time are self-reported and may be inaccurate (accept: student volumes are estimated without a meter) (1)",
           "Risk depends on volume and time together; the table gives averages that hide individuals (accept: sample of 400 may not represent all students) (1)"], "B"))

E(TECH, "HARD", "Theme: delivery by drone",
  [("Article extract", "a logistics trade journal", "A delivery drone carries up to 2 kg for about 15 km on one battery charge. In windy or rainy weather the flight range falls and the drone may not fly at all. Regulators require drones to stay below 120 m and away from airports, and they need a trained remote pilot to respond to emergencies."),
   ("Data table", "a pilot scheme report", "Measure | Van delivery | Drone delivery\nAverage delivery time (minutes) | 42 | 14\nCost per delivery (dollars) | 4.50 | 6.20\nDeliveries cancelled due to weather (%) | 2 | 19\nCarbon dioxide per delivery (g) | 450 | 35"),
   ("Poster text", "a drone company", "Anything. Anywhere. In minutes. Fly past traffic and receive your medicine, meal or parcel before the kettle boils. Welcome to tomorrow's delivery!"),
   ("Interview extract", "a resident of a flight path", "'The first time one went over my garden, my dog barked for ten minutes. They fly past about every 3 minutes at peak time and the whine is like a giant mosquito. I'm not against technology, but I wasn't asked, and I worry about what the camera can see in my garden.'")],
  ["Reference 1: Sciences (accept Design or Physics), because it explains limits of battery, weather and regulation",
   "Reference 2: Mathematics, because it compares measured quantities and percentages",
   "Reference 3: Language and literature (accept Design), because it uses promotional language and a promise of speed",
   "Reference 4: Individuals and societies, because it expresses a resident's concerns about noise, privacy and consultation"],
  "Explain how mathematics helps us to evaluate whether drone delivery is better than van delivery.",
  ["Time falls from 42 to 14 minutes, one-third of the time (a 67% reduction) (1)",
   "Cost rises from 4.50 to 6.20 dollars, an increase of 1.70 dollars or about 38% (1)",
   "Carbon dioxide falls from 450 g to 35 g, about 92% less (1)",
   "Mathematics shows that 'better' depends on the measure: drones win on time and carbon dioxide but lose on cost and reliability (19% cancellations) (1)"],
  "Explain one insight that you gain about drone delivery by combining science (Reference 1) with individuals and societies (Reference 4).",
  ["Science: drone range and weather limits mean the service is not available all the time (1)",
   "Science also explains noise and flight rules (accept battery or rotor noise) while the resident describes noise and privacy effects (1)",
   "Individuals and societies: residents are affected without being asked (1)",
   "Insight: technical performance alone does not make a service acceptable; those who bear the noise and privacy costs may not be those who benefit, so regulations and consultation are part of the engineering solution (1)"],
  extra=P("Comment", "Comment on one way in which Reference 3 gives a one-sided view compared with Reference 2.",
          ["Reference 3 claims 'anything, anywhere' but Reference 2 shows weather cancellations of 19% and higher cost (accept equivalent) (1)",
           "Reference 3 is advertising so it omits disadvantages to persuade customers (1)"], "B"))

E(FOOD, "HARD", "Theme: a community seed bank",
  [("Article extract", "a botany magazine", "A seed bank stores seeds at around -18°C and low moisture so that they stay alive for decades. Seeds of many crops lose their ability to sprout over time, so banks must grow samples every few years and collect new seeds. Genetic variety stored in old varieties may contain genes for resistance to drought or disease."),
   ("Data table", "a regional agriculture department", "Crop variety | Year grown | Yield (tonnes per hectare) | Fraction of crop lost in drought year\nModern hybrid rice | 2023 | 6.2 | 0.55\nOld local variety A | 2023 | 3.8 | 0.15\nOld local variety B | 2023 | 4.1 | 0.30"),
   ("Poster text", "a village seed exchange", "Seeds are stories. Our grandparents saved them. Will we? Bring a seed, take a seed, keep the harvest of the future alive."),
   ("Interview extract", "a farmer in a dry district", "'The hybrid seeds give me more rice in a good year, but I must buy new seed every season and the price keeps going up. Last year the rains failed and my neighbour's old variety survived while my hybrid fields were nearly lost. Now I plant some of each.'")],
  ["Reference 1: Sciences (accept Biology), because it explains how seeds are stored and why genetic variety matters",
   "Reference 2: Mathematics, because it gives numerical data (decimals and fractions) to compare yield and loss",
   "Reference 3: Language and literature (accept Arts or Individuals and societies), because it uses a metaphor and emotive heritage language",
   "Reference 4: Individuals and societies, because it describes farm economics and risk"],
  "Explain how mathematics helps us to understand why the farmer plants some of each type of rice.",
  ["Good year: hybrid 6.2 against variety A 3.8 tonnes per hectare, so hybrid gives 2.4 tonnes more (1)",
   "Drought year yield: hybrid 6.2 × (1 - 0.55) = 2.79; variety A 3.8 × 0.85 = 3.23; variety B 4.1 × 0.70 = 2.87 (1)",
   "In a drought the old varieties produce more than the hybrid, so the hybrid has higher yield in good years but is more risky (1)",
   "Mixing varieties spreads the risk: the farmer sacrifices some yield for safety (1)"],
  "Explain one insight that you gain about crop diversity by combining science (Reference 1) with individuals and societies (Reference 4).",
  ["Science: old varieties hold genetic variety, including drought resistance, which is lost if seeds are not preserved (1)",
   "Individuals and societies: farmers' decisions are based on cost, risk and income, as the farmer buys hybrid seed every season (1)",
   "Insight: preserving diversity is a scientific safeguard but also an economic one for farmers, so seed banks need to serve farmers' needs as well as storing seeds (1)"])

E(ENV, "HARD", "Theme: light pollution and the night sky",
  [("Article extract", "an astronomy society bulletin", "Light pollution is excess artificial light that brightens the night sky. In a dark rural area an observer can see about 4 000 stars, but under a bright city sky only about 50. Many insects are drawn to lamps, circle them until exhausted and become easy prey, and bright light at night disturbs the sleep hormone melatonin in people."),
   ("Data table", "a city survey of lamp types", "Lamp type | Share of city lamps (%) | Light directed upward (%)\nUnshielded globe | 40 | 50\nPartly shielded | 35 | 20\nFully shielded | 25 | 0"),
   ("Poster text", "a dark-sky campaign", "Switch off, look up. The stars belong to everyone. Shield your lights, save your sky."),
   ("Video description", "a shop owners' interview", "A jeweller says brightly lit windows keep customers feeling safe and bring people into the street after dark. A police officer in the same programme says there is little evidence that very bright lighting reduces crime but that well-aimed lighting helps people see hazards.")],
  ["Reference 1: Sciences (accept Biology), because it explains effects of light on insects and hormones",
   "Reference 2: Mathematics, because it gives percentages that can be combined",
   "Reference 3: Language and literature (accept Arts or Design), because it uses short imperatives and the idea of shared ownership",
   "Reference 4: Individuals and societies, because it considers business interests, safety and community perception"],
  "Explain how mathematics helps us to find out how much of the city's lamp light is wasted upwards.",
  ["Unshielded: 40% × 50% = 20% of the city's lamp output (1)",
   "Partly shielded: 35% × 20% = 7% (1)",
   "Fully shielded: 0%, so total directed upward is 27% (assuming equal output per lamp) (1)",
   "Replacing the unshielded lamps with fully shielded ones would remove 20 of those 27 percentage points, about 74% of the waste (1)"],
  "Explain one insight that you gain about outdoor lighting by combining science (Reference 1) with individuals and societies (Reference 4).",
  ["Science: artificial light at night harms insects and sleep (1)",
   "Individuals and societies: businesses want light for safety and attraction, but evidence on crime is limited (1)",
   "Insight: the best answer may be better lighting rather than less lighting, such as well-aimed shielded lamps that meet safety needs while reducing harm (1)"],
  extra=P("Suggest", "Suggest one reason why the shop owner's view in Reference 4 may not be the full picture.",
          ["The jeweller has a business interest in bright windows and gives an opinion, not evidence (accept the police officer's view contradicts it) (1)"], "B"))

E(CULT, "HARD", "Theme: subtitles and streaming",
  [("Article extract", "a media studies journal", "Translators who write subtitles have a limited number of characters per line, about 42, and viewers need a minimum time to read them. A line of speech lasting two seconds can therefore carry only about 30 characters. Translators must condense the speech and decide which jokes, idioms and cultural references to keep or replace."),
   ("Data table", "a streaming platform's viewer data", "Language of the series | Viewers who use subtitles (%) | Viewers who use dubbing (%) | Viewers who finished the series (%)\nKorean | 82 | 18 | 71\nSpanish | 74 | 26 | 69\nGerman | 61 | 39 | 58"),
   ("Poster text", "a film festival", "Hear the world. See the story. No language is foreign when the subtitles are right. Come to the Festival of World Cinema!"),
   ("Interview extract", "a deaf viewer", "'Subtitles are not an extra for me, they are the film. But automatic subtitles often miss the sound information I need, like the music changing or a door slamming. When captions describe sounds, I understand the scene as well as anyone.'")],
  ["Reference 1: Language and literature, because it analyses translation choices and constraints",
   "Reference 2: Mathematics (accept Individuals and societies), because it compares percentages from viewer data",
   "Reference 3: Arts (accept Language and literature), because it promotes cinema using persuasive, poetic language",
   "Reference 4: Individuals and societies (accept Language and literature or Design), because it concerns accessibility and inclusion"],
  "Explain how language (Reference 1) helps us to understand why subtitles often differ from the words spoken.",
  ["Limited space and reading time force translators to condense speech (1)",
   "Example: 30 characters for a two-second line means detail is cut (accept calculation from the reference) (1)",
   "Cultural references and idioms cannot always be translated directly so the translator chooses an equivalent or omits it (1)"],
  "Explain one insight that you gain about subtitles by combining mathematics (Reference 2) with individuals and societies (Reference 4).",
  ["Reference 2: the majority use subtitles in each case, from 61% to 82% (1)",
   "Reference 4: some viewers depend on subtitles for access, so accurate sound description matters to them (1)",
   "Insight: subtitles are chosen by most viewers as a preference but are essential for some, so quality in subtitles, not just quantity, affects inclusion (accept link between high subtitle use and completion rates being a possible association) (1)"],
  extra=P("Suggest", "Suggest one limitation of the data in Reference 2 when deciding whether subtitles help viewers to finish a series.",
          ["It shows three series only, so a general conclusion is not justified (accept equivalent) (1)",
           "Completion rates are correlated with language of series, not with subtitle use; other factors such as series quality may explain them (1)"], "B"))

E(ENV, "HARD", "Theme: desalination on a dry coast",
  [("Article extract", "a water engineering journal", "Reverse osmosis desalination forces sea water through a membrane at high pressure so that water molecules pass but salt does not. About 40-50% of the water entering the plant becomes fresh water, and the rest leaves as brine, which is about twice as salty as sea water. Pumping at high pressure needs about 3.5 kWh of electricity per cubic metre of fresh water."),
   ("Data table", "a water authority", "Source | Cost per cubic metre (dollars) | Electricity per cubic metre (kWh) | Reliable in drought?\nReservoir water | 0.40 | 0.5 | No\nRecycled waste water | 0.85 | 1.0 | Yes\nDesalinated sea water | 1.60 | 3.5 | Yes"),
   ("Poster text", "a government campaign", "Every drop counts. We're making new water from the sea. A secure future for our families, farms and factories."),
   ("Interview extract", "a fisher near the proposed plant", "'They say the brine will be diluted by the current. Maybe. But the bay is shallow and the water here hardly moves. I have fished here for thirty years and the crabs live on the sea floor where the heavy salty water will sink. Nobody has asked us what we think.'")],
  ["Reference 1: Sciences (accept Chemistry or Physics), because it explains the membrane, pressure and salt separation",
   "Reference 2: Mathematics, because it gives costs and energy per unit that can be compared",
   "Reference 3: Language and literature (accept Individuals and societies), because it uses reassuring emotive language for a public audience",
   "Reference 4: Individuals and societies (accept Sciences or Geography), because it raises local environmental and community concerns"],
  "Explain how mathematics helps us to compare the water sources for a town that uses 20 000 cubic metres per day.",
  ["Desalination costs 20 000 × 1.60 = 32 000 dollars per day (1)",
   "Reservoir water would cost 20 000 × 0.40 = 8 000 dollars per day, and recycled water 17 000 dollars (1)",
   "Electricity for desalination = 20 000 × 3.5 = 70 000 kWh per day, compared with 20 000 for recycled water (1)",
   "Only recycled and desalinated water are reliable in drought, and recycling is cheaper by 15 000 dollars per day, so maths shows desalination is the most expensive reliable source (1)"],
  "Explain one insight that you gain about desalination by combining science (Reference 1) with individuals and societies (Reference 4).",
  ["Science: brine is denser and saltier than sea water, so in still water it sinks to the sea floor (accept Reference 1 states brine is twice as salty) (1)",
   "Individuals and societies: the fisher's livelihood depends on creatures living on the sea floor and he has not been consulted (1)",
   "Insight: a solution to a human water shortage may harm marine life and livelihoods locally, so the plant design and the location (e.g. deep, moving water or diffusers) matter as much as the technology (1)"])
