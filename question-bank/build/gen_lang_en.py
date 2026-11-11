"""Language and Literature: English. All passages are ORIGINAL. Question shapes follow the MYP Language and Literature
criteria (A Analysing, B Organizing, C Producing text, D Using language) and the task types seen in MYP on-screen exams
(unseen-text analysis, non-literary writing, literary writing). Answers are tied to annotated features of each passage."""
from common import add, short

S = "Language and Literature: English"

# (title, text type, audience, purpose, tone, passage, annotations[(quote, device, effect)], structure note)
P = [
 ("The Storm", "narrative extract", "general readers", "to build tension and put the reader inside the scene", "ominous and urgent",
  "The sky had turned the colour of a bruise. Wind clawed at the shutters, and somewhere below the cliff the sea was howling like a wounded animal. Maya counted the seconds between the flash and the thunder: three, two, one. She gripped the lantern and told herself, again and again, that the old house had stood for a hundred years.",
  [("The sky had turned the colour of a bruise", "metaphor", "links the sky with injury and pain, signalling danger and a threatening mood"),
   ("the sea was howling like a wounded animal", "simile and personification", "gives the sea a voice and suffering, making it feel alive and dangerous"),
   ("three, two, one", "countdown (listing and short rhythm)", "mimics her counting, speeds the pace and creates suspense as the storm approaches"),
   ("again and again", "repetition", "shows she is anxious and trying to reassure herself")],
  "it moves from the sky, to the sea, to Maya's reaction, narrowing from the setting to a single person to build intimacy and tension"),
 ("Phones at School", "persuasive speech", "students and teachers at an assembly", "to persuade the audience that phones should stay in lockers", "confident and urgent",
  "Friends, teachers, fellow students: how many of you checked your phone in the last ten minutes? Be honest. Every buzz steals a little of your focus. We are not machines, so why do we let a machine run our lessons? Imagine a classroom where every eye is lifted, every voice is heard. That classroom is one decision away.",
  [("how many of you checked your phone in the last ten minutes?", "rhetorical question", "involves the audience directly and makes them admit the problem themselves"),
   ("Every buzz steals a little of your focus", "personification / metaphor of theft", "presents phones as thieves, making distraction seem harmful and unfair"),
   ("every eye is lifted, every voice is heard", "parallelism (anaphora of 'every')", "creates a rhythmic, memorable vision of a better classroom"),
   ("Imagine a classroom", "direct address and imperative", "invites the audience to picture a positive future and motivates them to act")],
  "it opens with a question to hook the audience, states the problem, then ends with an optimistic call to action"),
 ("River Floods Town", "newspaper report", "local community readers", "to inform readers about a recent flood and its effects", "serious and factual with some emotion",
  "Hundreds of residents of Millbrook were evacuated on Tuesday night after the River Dane burst its banks. \"We lost everything in minutes,\" said shopkeeper Anil Rao. Emergency crews rescued 43 people from rooftops. The council has promised £2 million in repairs, though many remain sceptical.",
  [("Hundreds of residents", "vague quantifier giving scale", "conveys the size of the disaster without exact numbers, gaining immediate attention"),
   ("\"We lost everything in minutes,\"", "direct quotation from an eyewitness", "adds authenticity and an emotional human voice to the facts"),
   ("43 people", "statistic", "gives precise evidence which makes the report credible"),
   ("though many remain sceptical", "concessive clause", "adds doubt about the council's promise and introduces balance")],
  "it uses the inverted pyramid: the most important facts first (who, what, where, when), then a quotation, then details and a closing reaction"),
 ("Hydrate", "advertisement", "teenagers and young adults", "to persuade readers to buy a reusable water bottle", "energetic and persuasive",
  "Meet Flow. Cold for 24 hours. Plastic-free. Zero excuses. Every bottle you carry keeps one more bottle out of the ocean, so drink well and do good. Join 100,000 people already making the switch. Your planet called: it says thanks.",
  [("Cold for 24 hours. Plastic-free. Zero excuses.", "triplet of short fragments", "creates punchy rhythm that makes the benefits quick to remember"),
   ("drink well and do good", "alliteration / balanced phrase", "makes the slogan catchy and links personal benefit with ethical action"),
   ("Join 100,000 people", "bandwagon appeal with statistic", "suggests many others have chosen the product, encouraging the reader to follow"),
   ("Your planet called: it says thanks.", "personification and humour", "gives the planet a voice, creating a friendly and memorable ending")],
  "it moves from product name, to features, to emotional benefit, to social proof, ending with a witty line to be remembered"),
 ("My First Day", "blog post", "other students", "to share a personal experience entertainingly", "informal, humorous and honest",
  "So yesterday I walked into my new school and immediately forgot how to walk. Seriously. My legs just stopped listening. Everyone looked at me like I was an exhibit in a museum. But then a girl named Zara grinned, scooted over, and said, \"Sit here. We don't bite. Much.\"",
  [("immediately forgot how to walk", "hyperbole", "exaggerates her nerves for humour and to make the reader sympathise"),
   ("Seriously.", "one-word sentence / direct address", "mimics a conversation and emphasises how real her embarrassment was"),
   ("like I was an exhibit in a museum", "simile", "shows she felt stared at and out of place"),
   ("We don't bite. Much.", "humour through short sentence and understatement", "shows Zara's warmth and lightens the mood")],
  "it begins with an embarrassing moment, builds the problem, then ends with a kind gesture that resolves the tension"),
 ("Letter of Complaint", "formal letter", "the manager of a restaurant", "to complain and request a response", "polite but firm and formal",
  "Dear Sir or Madam, I am writing to express my dissatisfaction with the service I received at your restaurant on 12 May. We waited ninety minutes for our meal, and when it arrived it was cold. I trust you will address this matter promptly and look forward to your reply.",
  [("I am writing to express my dissatisfaction", "formal register / set phrase", "establishes a serious, polite tone appropriate to a complaint letter"),
   ("ninety minutes", "precise detail", "gives specific evidence that supports the complaint"),
   ("when it arrived it was cold", "sentence structure placing the problem at the end", "ends on the complaint, which stresses the disappointment"),
   ("I trust you will address this matter promptly", "polite imperative / assertive modal language", "demands action while remaining courteous")],
  "it follows a formal letter structure: salutation, purpose, evidence of the problem, request for action and a courteous close"),
 ("Winter Morning", "poem", "general readers", "to capture the stillness and beauty of a winter morning", "quiet and reflective",
  "Frost stitches the window panes\nwith silver thread.\nThe street holds its breath.\nNo footsteps, no engines, only\nthe slow white hush\nof the world not yet awake.",
  [("Frost stitches the window panes with silver thread", "metaphor / personification", "presents frost as a delicate sewer, creating a gentle and beautiful image"),
   ("The street holds its breath", "personification", "suggests waiting and silence, adding suspense and calm"),
   ("No footsteps, no engines", "anaphora / repetition of 'no'", "stresses the absence of sound and builds the mood of stillness"),
   ("the slow white hush", "sibilance and sensory language", "the soft 's' and 'h' sounds imitate quietness")],
  "its short lines and enjambment slow the pace and mirror the stillness being described"),
 ("Plastic Tide", "campaign speech", "citizens of a coastal town", "to persuade the audience to support a beach clean-up", "passionate and moral",
  "Look at our beaches. Where children once built castles, they now step over bottles. Every wave delivers a message: we are drowning in our own waste. Today I am not asking for your sympathy. I am asking for your Saturday. Join us, and give the sea back its blue.",
  [("Where children once built castles, they now step over bottles", "contrast", "contrasts the innocent past with the polluted present to create regret and urgency"),
   ("we are drowning in our own waste", "metaphor", "shows pollution as a threat that can overwhelm the community"),
   ("I am not asking for your sympathy. I am asking for your Saturday.", "antithesis", "sets up a clear, practical request which feels reasonable and easy to act on"),
   ("give the sea back its blue", "imperative with personification and colour imagery", "ends with a positive command and a vivid image of restored beauty")],
  "it begins with a vivid problem, expands to a shared responsibility, and finishes with a direct request"),
 ("The Night Train to Jaipur", "travel writing", "armchair travellers", "to evoke the atmosphere of an overnight train journey", "vivid and nostalgic",
  "The train shuddered awake at dusk and slid into the orange dark. Chai sellers drifted down the aisle like ghosts, their kettles steaming, their voices a low song: chai, garam chai. Outside, villages flickered past, small and golden, and I pressed my face to the glass, afraid to blink.",
  [("slid into the orange dark", "colour imagery and sensory description", "creates a warm yet mysterious setting"),
   ("drifted down the aisle like ghosts", "simile", "makes the sellers seem silent and dreamlike, adding atmosphere"),
   ("chai, garam chai", "repetition / onomatopoeic rhythm", "recreates the actual call and brings in the sounds of the journey"),
   ("afraid to blink", "hyperbole", "shows the writer's wonder and desire not to miss anything")],
  "it moves from the train's departure to sounds inside, then to scenes outside, ending on the writer's personal reaction"),
 ("Is Homework Worth It?", "opinion column", "parents and teachers", "to argue that homework should be reduced", "reasoned but provocative",
  "We ask ten-year-olds to work a longer week than most adults. Research suggests that, after an hour, extra homework barely improves results, yet exhaustion certainly increases. Surely a child who plays, reads and sleeps is learning something too? It is time for schools to value quality over quantity.",
  [("longer week than most adults", "comparison / exaggeration", "makes the workload sound unreasonable and shocking"),
   ("Research suggests", "appeal to evidence (logos)", "adds credibility to the argument"),
   ("Surely a child who plays, reads and sleeps is learning something too?", "rhetorical question with listing", "invites agreement and challenges the assumption that only homework counts as learning"),
   ("quality over quantity", "balanced phrase / antithesis", "gives a memorable, clear slogan for the argument")],
  "it opens with a striking comparison, uses evidence, then questions the reader and closes with a clear recommendation"),
 ("Diary of an Evacuee", "diary entry", "the writer herself (private audience)", "to record personal feelings during a difficult time", "anxious and honest",
  "Tuesday. Mum packed my small brown suitcase tonight. It felt too light to hold a whole life. I did not cry, not even when Dad hugged me twice. The station was grey with steam and strangers, and I kept thinking: what if no one remembers my name?",
  [("too light to hold a whole life", "metaphor / contrast of weight", "shows the emotional heaviness of leaving home with so few belongings"),
   ("I did not cry, not even when Dad hugged me twice", "understatement and restraint", "suggests she is trying to be brave while feeling deep sadness"),
   ("grey with steam and strangers", "colour imagery and zeugma-like list", "creates a cold, impersonal setting that reflects her loneliness"),
   ("what if no one remembers my name?", "rhetorical question", "reveals fear of being forgotten and lost")],
  "it moves from packing, to goodbye, to arrival, ending on a worry which leaves the reader uneasy"),
 ("Hello from Lisbon", "informal email", "a close friend", "to share news and keep in touch", "friendly and excited",
  "Hey Sam! Guess where I am?! Lisbon! The trams are tiny and yellow and they rattle up hills I would never climb. I ate a custard tart for breakfast (don't judge). Wish you were here. Write back soon, okay? Love, Ria xx",
  [("Guess where I am?! Lisbon!", "exclamation and rhetorical question", "conveys excitement and invites the reader into the news"),
   ("tiny and yellow", "adjectives / sensory detail", "gives a clear, charming picture of the trams"),
   ("(don't judge)", "parenthesis / humour", "creates a chatty tone as if speaking to a friend"),
   ("Love, Ria xx", "informal sign-off", "shows closeness and affection between writer and reader")],
  "it is loosely ordered like speech: greeting, exciting news, an anecdote, a request for reply and an affectionate close"),
]

REWRITES = [
    ("the formal register", "Hey, just wanted to say the party last night was awesome and you did a great job.", "Dear Mr Khan, I wished to thank you for the excellent party last night, which you organised very well."),
    ("a more concise form", "In spite of the fact that it was raining heavily, we made the decision to continue with the match.", "Despite the heavy rain, we decided to continue the match."),
    ("the active voice", "The window was broken by the boys.", "The boys broke the window."),
    ("a more formal register", "Can you sort this out ASAP? It's really annoying.", "Could you please resolve this matter as soon as possible? It is causing considerable inconvenience."),
    ("a more vivid sentence using one simile", "The old man walked slowly.", "The old man walked as slowly as a snail crossing a wet pavement."),
    ("a persuasive tone using a rhetorical question", "Recycling is good for the planet.", "Isn't it time we all recycled to protect the only planet we have?"),
]

WRITING = [
    ("narrative", ["a storm approaches", "a door that should not be opened", "the last day of summer", "an unexpected visitor", "a journey that goes wrong"], "Write a short story or descriptive piece (about 300 words) about {x}."),
    ("speech", ["school uniforms", "reducing plastic waste", "later school start times", "learning a second language", "the importance of sleep"], "Write a speech (about 300 words) for your school assembly on {x}."),
    ("article", ["young people and social media", "volunteering", "a healthy lunch menu", "a local community garden", "the value of reading"], "Write a magazine article (about 300 words) on {x}, for teenage readers."),
    ("letter", ["a faulty product you bought", "a request for a school trip", "a proposal for a recycling scheme", "support for a local library", "thanking a mentor"], "Write a formal letter (about 250 words) about {x}."),
    ("review", ["a film", "a book", "a restaurant", "a mobile game", "a school event"], "Write a review (about 250 words) of {x}, suitable for a school magazine."),
]

DESC = ("Marks: Organizing (structure, paragraphing, layout and text-type conventions) 4; Producing text (ideas, creativity, development and awareness of audience and purpose) 4; Using language (accuracy, range of vocabulary, tone and register) 4.")


def build():
    for t, tt, aud, pur, tone, text, ann, struct in P:
        body = f"Read the {tt} below, then answer the questions.\n\n\"{t}\"\n{text}\n"
        for q, dev, eff in ann:
            add(S, "Analysing texts", f"Techniques: {tt}", "MEDIUM", 3,
                body + f"\nExplain the effect of the phrase \"{q}\" on the reader. [3]",
                [f"BP1 (1): identifies the technique ({dev})", f"BP2 (1): explains the effect: {eff}", "BP3 (1): links the effect to the writer's purpose: " + pur],
                f"{dev}: {eff}", qtype="SHORT", title=f"{t}: effect of “{short(q,40)}”", command=["Explain"], tags=["crit:A3"])
        add(S, "Analysing texts", f"Purpose and audience: {tt}", "EASY", 4,
            body + "\n(a) State the purpose of the text. [2]\n(b) Identify the intended audience and explain one choice that suits them. [2]",
            [f"(a) BP1 (1): purpose: {pur}", "BP2 (1): supported by a reference to the text", f"(b) BP1 (1): audience: {aud}", "BP2 (1): a suitable language or content choice explained"],
            f"(a) {pur} (b) {aud}", title=f"{t}: purpose and audience", command=["State", "Identify", "Explain"], tags=["crit:A4"])
        add(S, "Analysing texts", f"Tone: {tt}", "MEDIUM", 3,
            body + "\nDescribe the tone of the text and support your answer with two short quotations. [3]",
            [f"BP1 (1): identifies the tone: {tone}", "BP2 (1): first relevant quotation", "BP3 (1): second quotation with comment"],
            tone, qtype="SHORT", title=f"{t}: tone", command=["Describe"], tags=["crit:A3"])
        add(S, "Organizing ideas", f"Structure: {tt}", "HARD", 4,
            body + "\nExplain how the writer has structured the text to achieve their purpose. [4]",
            ["BP1 (1): identifies the opening move", "BP2 (1): identifies how the text develops", "BP3 (1): identifies the ending and its effect", f"BP4 (1): links structure to purpose. Indicative content: {struct}"],
            struct, title=f"{t}: structure", command=["Explain"], tags=["crit:B4"])
    for i, (form, orig, model) in enumerate(REWRITES):
        add(S, "Using language", "Register and style", "EASY" if i < 2 else "MEDIUM", 2,
            f"Rewrite the sentence in {form}.\n\"{orig}\" [2]",
            ["BP1 (1): meaning is preserved", f"BP2 (1): correct form and accurate language. Model answer: {model}"], model, qtype="SHORT", title=f"Rewrite in {form}", command=["Rewrite"], tags=["crit:D2"])
    for kind, topics, tmpl in WRITING:
        for x in topics:
            add(S, "Producing text", f"Writing: {kind}", "HARD", 12,
                tmpl.format(x=x) + " [12]",
                ["BP1 (4): Organizing. Appropriate text-type conventions, clear paragraphs and logical progression", "BP2 (4): Producing text. Ideas are developed with relevant detail; shows awareness of audience and purpose; some originality", "BP3 (4): Using language. Accurate grammar and spelling, varied vocabulary and sentence structures, consistent register",
                 DESC],
                "Open response, marked with the criteria bands.", title=f"Write a {kind}: {x}", command=["Write"], tags=["crit:B4,C4,D4"], explanation="Plan first: purpose, audience, three main ideas, then draft and check your accuracy.")
