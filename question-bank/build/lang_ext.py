"""Exam-style long answers for Language and Literature (English / Bengali), following the May 2025 on-screen paper and markscheme:
SAQ set 10 marks (3+3+2+2), compare and contrast 20 (A10+B10), literary text 20 (C10+D10), non-literary text 30 (B10+C10+D10, with a global context)."""
import itertools
import common
from common import add, short
from lang_ext_data import *

E = dict(
 lang="en",
 A=("BP1 (10): Criterion A (Analysing). Bands: 0 none; 1–2 limited analysis, rarely justifies ideas, uses little terminology, few similarities or differences, minimal connections; "
    "3–5 adequate analysis, some examples and explanations, some terminology, some similarities and differences; "
    "6–8 effective analysis, sufficient examples and explanations, accurate terminology, similarities and differences with substantial connections across both texts; "
    "9–10 perceptive analysis, detailed justification with a range of examples, accurate terminology, extensive and subtle connections, conclusions within and beyond the texts."),
 B=("BP2 (10): Criterion B (Organizing). Bands: 0 none; 1–2 minimal organizational structure, e.g. each text written about separately, ideas unconnected; "
    "3–5 adequate structure that attempts to compare and contrast, some coherence and logic; "
    "6–8 effective structure that compares and contrasts, ideas build on each other; 9–10 sophisticated structure sustained throughout, ideas building in a sophisticated way."),
 B_NL=("BP1 (10): Criterion B (Organizing). Bands: 0 none; 1–2 minimal use of structure that may not serve the form, basic order; "
       "3–5 adequate structure that follows the given form, a degree of logic; 6–8 secure structure where structural devices (e.g. returning to an early detail) add to the effect, ideas build on each other; "
       "9–10 sophisticated structure where sentence and paragraph choices enhance cohesion, ideas sustained and building."),
 C_LIT=("BP1 (10): Criterion C (Producing text). Bands: 0 neither the prompt/image nor its theme used; 1–2 limited insight and imagination, minimal stylistic choices, few details, a basic link to the prompt; "
        "3–5 some insight and imagination, some stylistic choices, some relevant details, addresses the prompt; "
        "6–8 considerable insight, thoughtful stylistic choices, sufficient details, an engaging response that elaborates on the prompt; "
        "9–10 high degree of insight and imagination, perceptive stylistic choices, extensive precise details, a highly engaging response inspired by the prompt."),
 C_NL=("BP2 (10): Criterion C (Producing text). Bands: 0 neither the prompt nor the global context addressed; 1–2 limited insight, minimal stylistic choices, little or no reference to the global context; "
       "3–5 some insight, some stylistic choices, some understanding of the global context; 6–8 considerable insight, thoughtful stylistic choices, an engaging response showing understanding of the global context; "
       "9–10 high degree of insight, perceptive stylistic choices, precise details, excellent understanding of the global context."),
 D=("Criterion D (Using language). Bands: 0 none; 1–2 limited vocabulary, inappropriate register, errors often hinder communication; 3–5 adequate range, register sometimes serves the purpose, errors sometimes hinder; "
    "6–8 varied vocabulary and sentence structures, register serves the purpose, errors do not hinder communication; 9–10 effective range, consistently purposeful register, minor errors only."),
 notes_cmp="MARKING NOTES: both texts must be written about; one text only caps Criterion A and B at 2 each; no comparison AND contrast caps Criterion A at 5; bullet points cap Criterion B at 2. Award by best fit; spelling errors do not affect marks. Advisory length only.",
 notes_lit="MARKING NOTES: a response that uses neither the prompt nor its theme scores 0 for Criterion C. Award by best fit; advisory length only; spelling errors do not affect marks.",
 notes_non="MARKING NOTES: bullet points cap Criterion B at 2; a response linked to neither the prompt nor the global context scores 0 for Criterion C. Award by best fit; advisory length only; spelling errors do not affect marks.",
 intro_cmp='Read Text 1 and Text 2, then answer the question.\n\nText 1: "{t1}" ({tt1})\n{x1}\n\nText 2: "{t2}" ({tt2})\n{x2}\n',
 q_cmp="Compare and contrast how the writers of the two texts {a}. [20]\n(Recommended: about 30 minutes, 400–500 words.)",
 q_lit="{p} [20]\nYou may consider using any of the following: purpose, characterization, setting, mood, and/or point of view.\n(Recommended: about 30 minutes, 350–450 words.)",
 q_non="Global context: {g}.\n{p} [30]\nYour response should show a clear understanding of the global context.\n(Recommended: about 45 minutes, 450–600 words.)",
 cmp_ind="Indicative content. Similarities: Text 1 uses {d1} (“{q1}”) and Text 2 uses {d2} (“{q2}”); both are written to influence the reader's response. Differences: Text 1 is a {tt1} that aims to {p1} (tone: {n1}), whereas Text 2 is a {tt2} that aims to {p2} (tone: {n2}). Structure: Text 1 — {s1}; Text 2 — {s2}. Reward all valid, text-supported comparisons.",
 lit_ind="Indicative content: reward any original response that addresses the prompt with a clear narrative voice, setting and mood, chosen details and imagery, and purposeful devices (e.g. sensory description, symbolism, pacing, dialogue). Reward all valid responses.",
 non_ind="Indicative content: a response in the correct text type and register for its audience, with a clear opinion or message, reasoned points with examples, a link to the global context “{g}”, a strong opening and an effective close. Reward all valid responses.",
 saq=lambda **k: None,
 sa="Read the {tt} below, then answer all parts.\n\n\"{t}\"\n{text}\n",
 sa_a="(a) Analyse the effect of one technique used in the {tt}. [3]", sa_b="(b) Explain one purpose of the {tt}. [3]",
 sa_c="(c) Comment on the significance of the line “{q}”. [2]", sa_d="(d) Interpret the meaning of “{q}”. [2]",
 ms_a=["(a) BP1 (1): identifies a technique ({dev})", "BP2 (1): comments on its effect with an example or explanation: {eff}", "BP3 (1): analyses the effect, developing ideas with examples and explanations (Level 3)"],
 ms_b=["(b) BP1 (1): identifies a purpose: {pur}", "BP2 (1): develops it with a reference to the text", "BP3 (1): explains it fully with examples and explanations (Level 3)"],
 ms_c=["(c) BP1 (1): states a significance of the line: {eff}", "BP2 (1): develops with an example or explanation (Level 2)"],
 ms_d=["(d) BP1 (1): states a meaning: {eff}", "BP2 (1): develops with an example or explanation from the text or from knowledge of the world (Level 2)"],
 f_saq="Short-answer set", f_cmp="Compare and contrast (Criterion A and B)", f_lit="Literary text (Criterion C and D)", f_non="Non-literary text (Criterion B, C and D)",
 t_ana="Analysing texts", t_cmp="Compare and contrast", t_lit="Literary text writing", t_non="Non-literary text writing",
 cmd_cmp=["Compare and contrast"], cmd_w=["Write"],
 s_expl="Plan before you write. Compare AND contrast, write about both texts together (not one after the other), and use terminology with short quotations.",
 l_expl="Plan: purpose, character/voice, setting, mood. Use devices deliberately, and check register and accuracy.",
 n_expl="Plan: text type conventions, audience, 3 main points, a link to the global context, and a strong opening and ending.",
 ans_cmp="Open response, marked with Criterion A and B bands.", ans_w="Open response, marked with the band descriptors.",
)

B = dict(E)
B.update(
 lang="bn",
 A=("BP1 (10): মানদণ্ড A (বিশ্লেষণ)। স্তর: 0 কিছু নেই; 1–2 সীমিত বিশ্লেষণ, উদাহরণ বা ব্যাখ্যা কম, পরিভাষা প্রায় নেই, সাদৃশ্য ও বৈসাদৃশ্য কম; "
    "3–5 পর্যাপ্ত বিশ্লেষণ, কিছু উদাহরণ ও ব্যাখ্যা, কিছু পরিভাষা, কিছু সাদৃশ্য ও বৈসাদৃশ্য; "
    "6–8 কার্যকর বিশ্লেষণ, যথেষ্ট উদাহরণ ও ব্যাখ্যা, শুদ্ধ পরিভাষা, দুটি লেখার মধ্যে উল্লেখযোগ্য সংযোগ; "
    "9–10 গভীর বিশ্লেষণ, নানা উদাহরণসহ বিস্তারিত যুক্তি, সূক্ষ্ম ও ব্যাপক সংযোগ, লেখা দুটির ভেতরে ও বাইরে সিদ্ধান্ত।"),
 B=("BP2 (10): মানদণ্ড B (সংগঠন)। স্তর: 0 কিছু নেই; 1–2 ন্যূনতম কাঠামো, যেমন দুটি লেখা আলাদাভাবে আলোচনা, ভাবগুলো অসংযুক্ত; "
    "3–5 পর্যাপ্ত কাঠামো যা তুলনা ও বৈসাদৃশ্য দেখাতে চেষ্টা করে, কিছু যুক্তিক্রম; "
    "6–8 কার্যকর কাঠামো যা তুলনা ও বৈসাদৃশ্য করে, ভাব একটি আরেকটির ওপর গড়ে ওঠে; 9–10 পরিশীলিত, শেষ পর্যন্ত সুসংগত কাঠামো।"),
 B_NL=("BP1 (10): মানদণ্ড B (সংগঠন)। স্তর: 0 কিছু নেই; 1–2 ন্যূনতম কাঠামো যা রূপের সঙ্গে নাও মিলতে পারে; "
       "3–5 পর্যাপ্ত কাঠামো, নির্ধারিত রূপ অনুসরণ, কিছু যুক্তিক্রম; 6–8 নিরাপদ কাঠামো, গঠনগত কৌশল (যেমন শুরুর কোনো বিষয়ে ফিরে আসা) প্রভাব বাড়ায়; "
       "9–10 পরিশীলিত কাঠামো, বাক্য ও অনুচ্ছেদের নির্বাচন সংসক্তি বাড়ায়, ভাব ধারাবাহিকভাবে গড়ে ওঠে।"),
 C_LIT=("BP1 (10): মানদণ্ড C (পাঠ রচনা)। স্তর: 0 নির্দেশ বা তার বিষয় ব্যবহৃত হয়নি; 1–2 সীমিত অন্তর্দৃষ্টি ও কল্পনা, ন্যূনতম শৈলীগত পছন্দ, নির্দেশের সঙ্গে সামান্য যোগ; "
        "3–5 কিছু অন্তর্দৃষ্টি ও কল্পনা, কিছু শৈলীগত পছন্দ, নির্দেশ মোকাবিলা করে; "
        "6–8 যথেষ্ট অন্তর্দৃষ্টি, বিবেচিত শৈলীগত পছন্দ, আকর্ষণীয় ও নির্দেশকে প্রসারিত করা রচনা; "
        "9–10 উচ্চমানের অন্তর্দৃষ্টি ও কল্পনা, সূক্ষ্ম শৈলীগত পছন্দ, নির্ভুল বিবরণ, নির্দেশ থেকে অনুপ্রাণিত অত্যন্ত আকর্ষণীয় রচনা।"),
 C_NL=("BP2 (10): মানদণ্ড C (পাঠ রচনা)। স্তর: 0 নির্দেশ বা বৈশ্বিক প্রেক্ষাপট কোনোটির সঙ্গেই যোগ নেই; 1–2 সীমিত অন্তর্দৃষ্টি, বৈশ্বিক প্রেক্ষাপটের উল্লেখ নেই বা সামান্য; "
       "3–5 কিছু অন্তর্দৃষ্টি, প্রেক্ষাপটের কিছু বোঝাপড়া; 6–8 যথেষ্ট অন্তর্দৃষ্টি, আকর্ষণীয় রচনা, প্রেক্ষাপটের স্পষ্ট বোঝাপড়া; "
       "9–10 উচ্চমানের অন্তর্দৃষ্টি, নির্ভুল বিবরণ, প্রেক্ষাপটের চমৎকার বোঝাপড়া।"),
 D=("মানদণ্ড D (ভাষা ব্যবহার)। স্তর: 0 কিছু নেই; 1–2 সীমিত শব্দভান্ডার, অনুপযুক্ত ভাষারীতি, ভুল প্রায়ই বোঝাপড়ায় বাধা; 3–5 পর্যাপ্ত শব্দভান্ডার, ভাষারীতি মাঝে মাঝে উপযুক্ত, ভুল মাঝে মাঝে বাধা; "
    "6–8 বৈচিত্র্যময় শব্দ ও বাক্যগঠন, উপযুক্ত ভাষারীতি, ভুল যোগাযোগে বাধা দেয় না; 9–10 কার্যকর পরিসর, ধারাবাহিক উদ্দেশ্যপূর্ণ ভাষারীতি, সামান্য ভুল মাত্র।"),
 notes_cmp="মূল্যায়ন-নির্দেশ: দুটি লেখা নিয়েই লিখতে হবে; একটি লেখা নিয়ে লিখলে A ও B-এ সর্বোচ্চ ২; তুলনা ও বৈসাদৃশ্য দুটোই না থাকলে A-এ সর্বোচ্চ ৫; বুলেট ব্যবহার করলে B-এ সর্বোচ্চ ২। সর্বোত্তম মিল অনুযায়ী নম্বর দাও; বানান ভুলে নম্বর কাটা হবে না।",
 notes_lit="মূল্যায়ন-নির্দেশ: নির্দেশ বা তার বিষয় ব্যবহার না করলে C-তে ০। সর্বোত্তম মিল অনুযায়ী নম্বর দাও; দৈর্ঘ্য কেবল পরামর্শমূলক; বানান ভুলে নম্বর কাটা হবে না।",
 notes_non="মূল্যায়ন-নির্দেশ: বুলেট ব্যবহার করলে B-এ সর্বোচ্চ ২; নির্দেশ ও বৈশ্বিক প্রেক্ষাপট কোনোটির সঙ্গেই যোগ না থাকলে C-তে ০। সর্বোত্তম মিল অনুযায়ী নম্বর দাও; দৈর্ঘ্য কেবল পরামর্শমূলক; বানান ভুলে নম্বর কাটা হবে না।",
 intro_cmp='নিচের লেখা ১ ও লেখা ২ পড়ো, তারপর প্রশ্নটির উত্তর দাও।\n\nলেখা ১: "{t1}" ({tt1})\n{x1}\n\nলেখা ২: "{t2}" ({tt2})\n{x2}\n',
 q_cmp="দুটি লেখার লেখকেরা কীভাবে {a}, তা তুলনা ও বৈসাদৃশ্যসহ আলোচনা করো। [20]\n(প্রস্তাবিত: প্রায় ৩০ মিনিট, ৪০০–৫০০ শব্দ।)",
 q_lit="{p} [20]\nতুমি উদ্দেশ্য, চরিত্রায়ন, পটভূমি, পরিবেশ এবং/অথবা দৃষ্টিকোণ বিবেচনা করতে পারো।\n(প্রস্তাবিত: প্রায় ৩০ মিনিট, ৩৫০–৪৫০ শব্দ।)",
 q_non="বৈশ্বিক প্রেক্ষাপট: {g}।\n{p} [30]\nতোমার লেখায় বৈশ্বিক প্রেক্ষাপটের স্পষ্ট বোঝাপড়া থাকতে হবে।\n(প্রস্তাবিত: প্রায় ৪৫ মিনিট, ৪৫০–৬০০ শব্দ।)",
 cmp_ind="ইঙ্গিতমূলক বিষয়: সাদৃশ্য: লেখা ১-এ {d1} (“{q1}”) এবং লেখা ২-এ {d2} (“{q2}”) ব্যবহৃত, দুটোই পাঠকের প্রতিক্রিয়া প্রভাবিত করে। বৈসাদৃশ্য: লেখা ১ একটি {tt1} যার উদ্দেশ্য {p1} (সুর: {n1}); লেখা ২ একটি {tt2} যার উদ্দেশ্য {p2} (সুর: {n2})। গঠন: লেখা ১ — {s1}; লেখা ২ — {s2}। লেখা-নির্ভর সব বৈধ তুলনা গ্রহণযোগ্য।",
 lit_ind="ইঙ্গিতমূলক বিষয়: নির্দেশ মেনে স্পষ্ট বর্ণনাকারী কণ্ঠ, পটভূমি ও পরিবেশ, বাছাই করা বিবরণ ও চিত্রকল্প এবং উদ্দেশ্যপূর্ণ কৌশল (ইন্দ্রিয়বেদ্য বর্ণনা, প্রতীক, গতি, সংলাপ) থাকলে নম্বর দাও। সব বৈধ মৌলিক রচনা গ্রহণযোগ্য।",
 non_ind="ইঙ্গিতমূলক বিষয়: দর্শকের উপযুক্ত লেখার ধরন ও ভাষারীতি, স্পষ্ট মত বা বার্তা, উদাহরণসহ যুক্তি, বৈশ্বিক প্রেক্ষাপট “{g}”-এর সঙ্গে যোগ, আকর্ষণীয় সূচনা ও কার্যকর সমাপ্তি। সব বৈধ রচনা গ্রহণযোগ্য।",
 sa="নিচের {tt}টি পড়ো, তারপর সব অংশের উত্তর দাও।\n\n\"{t}\"\n{text}\n",
 sa_a="(a) {tt}টিতে ব্যবহৃত একটি কৌশলের প্রভাব বিশ্লেষণ করো। [3]", sa_b="(b) {tt}টির একটি উদ্দেশ্য ব্যাখ্যা করো। [3]",
 sa_c="(c) “{q}” লাইনটির তাৎপর্য আলোচনা করো। [2]", sa_d="(d) “{q}”-এর অর্থ ব্যাখ্যা (interpret) করো। [2]",
 ms_a=["(a) BP1 (1): একটি কৌশল শনাক্ত করেছে ({dev})", "BP2 (1): উদাহরণ বা ব্যাখ্যাসহ প্রভাব আলোচনা করেছে: {eff}", "BP3 (1): উদাহরণ ও ব্যাখ্যাসহ প্রভাব বিশ্লেষণ করেছে (স্তর ৩)"],
 ms_b=["(b) BP1 (1): একটি উদ্দেশ্য শনাক্ত করেছে: {pur}", "BP2 (1): লেখা থেকে উল্লেখসহ বিকশিত করেছে", "BP3 (1): উদাহরণ ও ব্যাখ্যাসহ পূর্ণভাবে ব্যাখ্যা করেছে (স্তর ৩)"],
 ms_c=["(c) BP1 (1): লাইনটির একটি তাৎপর্য উল্লেখ করেছে: {eff}", "BP2 (1): উদাহরণ বা ব্যাখ্যাসহ বিকশিত করেছে (স্তর ২)"],
 ms_d=["(d) BP1 (1): একটি অর্থ উল্লেখ করেছে: {eff}", "BP2 (1): লেখা বা বিশ্বজ্ঞান থেকে উদাহরণ বা ব্যাখ্যাসহ বিকশিত করেছে (স্তর ২)"],
 f_saq="সংক্ষিপ্ত উত্তর (SAQ) সেট", f_cmp="তুলনা ও বৈসাদৃশ্য (মানদণ্ড A ও B)", f_lit="সাহিত্যিক রচনা (মানদণ্ড C ও D)", f_non="অসাহিত্যিক রচনা (মানদণ্ড B, C ও D)",
 t_ana="পাঠ বিশ্লেষণ", t_cmp="তুলনা ও বৈসাদৃশ্য", t_lit="সাহিত্যিক পাঠ রচনা", t_non="অসাহিত্যিক পাঠ রচনা",
 cmd_cmp=["তুলনা ও বৈসাদৃশ্য"], cmd_w=["লেখো"],
 s_expl="লেখার আগে পরিকল্পনা করো। তুলনা এবং বৈসাদৃশ্য দুটোই করো, দুটি লেখা একসঙ্গে আলোচনা করো এবং সংক্ষিপ্ত উদ্ধৃতি ও পরিভাষা ব্যবহার করো।",
 l_expl="পরিকল্পনা করো: উদ্দেশ্য, চরিত্র/কণ্ঠ, পটভূমি, পরিবেশ। কৌশল সচেতনভাবে ব্যবহার করো এবং ভাষারীতি ও শুদ্ধতা যাচাই করো।",
 n_expl="পরিকল্পনা করো: লেখার ধরনের বৈশিষ্ট্য, পাঠক, তিনটি মূল বিষয়, বৈশ্বিক প্রেক্ষাপটের যোগ এবং আকর্ষণীয় শুরু ও শেষ।",
 ans_cmp="মুক্ত উত্তর; মানদণ্ড A ও B-এর স্তর অনুযায়ী মূল্যায়ন।", ans_w="মুক্ত উত্তর; স্তরবিবরণ অনুযায়ী মূল্যায়ন।",
)


def _fmt(b, key, d):
    c = common.BANK[-1]
    c["format"] = key
    return c


def build_ext(S, passages, L, lit, non, angles, gc, ctexts=None):
    # 1. SAQ sets: two per passage, 10 marks (3 + 3 + 2 + 2), same pattern as Questions 1a-1d of the paper
    for d in passages:
        t, tt = d["t"], d["tt"]
        body = L["sa"].format(tt=tt, t=t, text=d["text"])
        for k, (ia, ib, ic) in enumerate([(0, 3, 2), (4, 1, 5)]):
            dev_a, eff_a = d["pts"][ia][1], d["pts"][ia][2]
            qa = d["pts"][ia][0].rstrip(".!?,;:।")
            qc = d["pts"][ib][0].rstrip(".!?,;:।")
            qd = d["pts"][ic][0].rstrip(".!?,;:।")
            ec, ed = d["pts"][ib][2], d["pts"][ic][2]
            text = "\n".join([body, L["sa_a"].format(tt=tt), L["sa_b"].format(tt=tt), L["sa_c"].format(q=qc), L["sa_d"].format(q=qd)])
            ms = (L["ms_a"][0].format(dev=dev_a), L["ms_a"][1].format(eff=eff_a), L["ms_a"][2],
                  L["ms_b"][0].format(pur=d["pur"]), L["ms_b"][1], L["ms_b"][2],
                  L["ms_c"][0].format(eff=ec), L["ms_c"][1], L["ms_d"][0].format(eff=ed), L["ms_d"][1])
            add(S, L["t_ana"], f"{L['f_saq']}: {tt}", "MEDIUM", 10, text, ms,
                f"(a) {dev_a}: {eff_a} (b) {d['pur']} (c) {ec} (d) {ed}", title=f"{t}: {L['f_saq']} {k + 1}", command=(["Analyse", "Explain", "Comment", "Interpret"] if L["lang"] == "en" else ["বিশ্লেষণ করো", "ব্যাখ্যা করো", "আলোচনা করো"]),
                tags=["crit:A10"], explanation=None)
            common.BANK[-1]["format"] = "SAQ"
    # 2. compare and contrast: 30 distinct text pairs, 20 marks (A10 + B10)
    cp = ctexts or passages
    pairs = [p for p in itertools.combinations(range(len(cp)), 2) if cp[p[0]]["tt"] != cp[p[1]]["tt"]]
    chosen = [pairs[(k * len(pairs)) // 30] for k in range(30)] if len(pairs) >= 30 else pairs[:30]
    for n, (i, j) in enumerate(chosen):
        a, b = cp[i], cp[j]
        pa, pb = a["pts"][n % len(a["pts"])], b["pts"][(n + 2) % len(b["pts"])]
        angle = angles[n % len(angles)]
        body = L["intro_cmp"].format(t1=a["t"], tt1=a["tt"], x1=a["text"], t2=b["t"], tt2=b["tt"], x2=b["text"])
        ind = L["cmp_ind"].format(d1=pa[1], q1=pa[0], d2=pb[1], q2=pb[0], tt1=a["tt"], p1=a["pur"], n1=a["tone"], tt2=b["tt"], p2=b["pur"], n2=b["tone"], s1=a["struct"], s2=b["struct"])
        add(S, L["t_cmp"], L["f_cmp"], "HARD", 20, body + "\n" + L["q_cmp"].format(a=angle),
            [L["A"] + " " + ind, L["B"], L["notes_cmp"]], ind, title=f"Compare: “{short(a['t'], 22)}” and “{short(b['t'], 22)}”", command=L["cmd_cmp"],
            tags=["crit:A10,B10"], explanation=L["s_expl"])
        common.BANK[-1]["format"] = "COMPARE"
    # 3. literary writing: 20 marks (C10 + D10)
    for n, p in enumerate(lit):
        add(S, L["t_lit"], L["f_lit"], "HARD", 20, L["q_lit"].format(p=p),
            [L["C_LIT"].replace("BP1", "BP1"), "BP2 (10): " + L["D"], L["notes_lit"], L["lit_ind"]], L["lit_ind"], title=f"{L['f_lit'].split(' (')[0]}: {short(p, 55)}", command=L["cmd_w"],
            tags=["crit:C10,D10"], explanation=L["l_expl"])
        common.BANK[-1]["format"] = "LITERARY"
    # 4. non-literary writing with a global context: 30 marks (B10 + C10 + D10)
    for n, (p, g) in enumerate(non):
        add(S, L["t_non"], L["f_non"], "HARD", 30, L["q_non"].format(g=gc[g], p=p),
            [L["B_NL"], L["C_NL"], "BP3 (10): " + L["D"], L["notes_non"], L["non_ind"].format(g=gc[g])], L["non_ind"].format(g=gc[g]), title=f"{L['f_non'].split(' (')[0]}: {short(p, 55)}", command=L["cmd_w"],
            tags=["crit:B10,C10,D10"], explanation=L["n_expl"])
        common.BANK[-1]["format"] = "NONLITERARY"


def tag_formats(L):
    """Audit result: only the paper's SAQ pattern (comment on significance 2, explain/analyse 3) stays SAQ; everything else is skills practice."""
    for q in common.BANK:
        if "format" in q:
            continue
        ct = " ".join(q.get("commandTerms", []))
        analysing = q["topic"] in ("Analysing texts", "পাঠ বিশ্লেষণ")
        if analysing and q["maxMarks"] in (2, 3) and any(w in ct for w in ("Comment", "Explain", "আলোচনা", "ব্যাখ্যা")) and not any(
                w in q["subtopic"] for w in (L["f_audience"], L["f_ctx"], L["f_voc"], L["f_tone"], L["f_purpose"], L["f_inf"])):
            q["format"] = "SAQ"
        else:
            q["format"] = "SKILLS"
