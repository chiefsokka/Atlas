"""Shared builder for the Language and Literature question banks (English and Bengali).
Each passage is original and annotated; questions follow the MYP on-screen exam pattern seen in the 2025 papers:
command term in bold, marks in brackets, Criterion A (Analysing) text questions, B (Organizing), C (Producing text), D (Using language)."""
from common import add, short


def build_lal(S, passages, L, writing_marks=12):
    for d in passages:
        t, tt = d["t"], d["tt"]
        text = d["text"]
        for q, *_ in d["pts"]:
            assert q in text, (t, q)
        body = L["intro"].format(tt=tt, t=t, text=text)
        for q0, dev, eff in d["pts"]:
            q = q0.rstrip(".!?,;:।")
            sq = short(q, 38)
            add(S, L["t_analysing"], f"{L['f_ident']}: {tt}", "EASY", 1, body + "\n" + L["ident"].format(q=q),
                [L["ident_ms"].format(dev=dev)], dev, qtype="SHORT", title=f"{t}: {L['f_ident']} “{sq}”", command=L["cmd_ident"], tags=["crit:A1"])
            add(S, L["t_analysing"], f"{L['f_comment']}: {tt}", "MEDIUM", 2, body + "\n" + L["comment"].format(q=q),
                [L["comment_ms1"].format(dev=dev), L["comment_ms2"].format(eff=eff)], f"{dev}: {eff}", qtype="SHORT",
                title=f"{t}: {L['f_comment']} “{sq}”", command=L["cmd_comment"], tags=["crit:A2"])
            add(S, L["t_analysing"], f"{L['f_explain']}: {tt}", "MEDIUM", 3, body + "\n" + L["explain"].format(q=q),
                [L["explain_ms1"].format(dev=dev), L["explain_ms2"].format(eff=eff), L["explain_ms3"].format(pur=d["pur"])],
                f"{dev}: {eff}", qtype="SHORT", title=f"{t}: {L['f_explain']} “{sq}”", command=L["cmd_explain"], tags=["crit:A3"])
        add(S, L["t_analysing"], f"{L['f_purpose']}: {tt}", "EASY", 2, body + "\n" + L["purpose"],
            [L["purpose_ms1"].format(pur=d["pur"]), L["purpose_ms2"]], d["pur"], qtype="SHORT", title=f"{t}: {L['f_purpose']}", command=L["cmd_purpose"], tags=["crit:A2"])
        add(S, L["t_analysing"], f"{L['f_audience']}: {tt}", "EASY", 2, body + "\n" + L["audience"],
            [L["audience_ms1"].format(aud=d["aud"]), L["audience_ms2"]], d["aud"], qtype="SHORT", title=f"{t}: {L['f_audience']}", command=L["cmd_audience"], tags=["crit:A2"])
        add(S, L["t_analysing"], f"{L['f_tone']}: {tt}", "MEDIUM", 3, body + "\n" + L["tone"].format(tt=tt),
            [L["tone_ms1"].format(tone=d["tone"]), L["tone_ms2"], L["tone_ms3"]], d["tone"], qtype="SHORT", title=f"{t}: {L['f_tone']}", command=L["cmd_tone"], tags=["crit:A3"])
        add(S, L["t_organizing"], f"{L['f_structure']}: {tt}", "HARD", 4, body + "\n" + L["structure"].format(tt=tt),
            [L["struct_ms1"], L["struct_ms2"], L["struct_ms3"], L["struct_ms4"].format(struct=d["struct"])], d["struct"], title=f"{t}: {L['f_structure']}", command=L["cmd_structure"], tags=["crit:B4"])
        cq, ca = d["ctx"]
        add(S, L["t_analysing"], f"{L['f_ctx']}: {tt}", "MEDIUM", 2, body + "\n" + cq + " [2]",
            [L["ctx_ms1"].format(a=ca), L["ctx_ms2"]], ca, qtype="SHORT", title=f"{t}: {L['f_ctx']}", command=L["cmd_ctx"], tags=["crit:A2"])
        iq, ia = d["inf"]
        add(S, L["t_analysing"], f"{L['f_inf']}: {tt}", "MEDIUM", 2, body + "\n" + iq + " [2]",
            [L["inf_ms1"].format(a=ia), L["inf_ms2"]], ia, qtype="SHORT", title=f"{t}: {L['f_inf']}", command=L["cmd_inf"], tags=["crit:A2"])
        for w, meaning in d["voc"]:
            add(S, L["t_language"], L["f_voc"], "EASY", 1, body + "\n" + L["voc"].format(w=w),
                [L["voc_ms"].format(m=meaning)], meaning, qtype="SHORT", title=f"{t}: {L['f_voc']} “{w}”", command=L["cmd_voc"], tags=["crit:D1"])
        add(S, L["t_producing"], f"{L['f_write']}: {tt}", "HARD", writing_marks, d["wr"] + f" [{writing_marks}]",
            [L["w_ms1"], L["w_ms2"], L["w_ms3"], L["w_desc"]], L["w_ans"], title=f"{L['f_write']}: {short(d['wr'], 60)}", command=L["cmd_write"], tags=["crit:B4,C4,D4"],
            explanation=L["w_expl"])


L_EN = dict(
    intro='Read the {tt} below, then answer the questions.\n\n"{t}"\n{text}\n',
    t_analysing="Analysing texts", t_organizing="Organizing ideas", t_language="Using language", t_producing="Producing text",
    f_ident="Identify the technique", f_comment="Significance", f_explain="Purpose and technique", f_purpose="Purpose", f_audience="Audience",
    f_tone="Tone", f_structure="Structure", f_ctx="Understanding", f_inf="Inference", f_voc="Vocabulary in context", f_write="Writing",
    ident="Identify the technique used in “{q}”. [1]", ident_ms="BP1 (1): identifies the technique: {dev}", cmd_ident=["Identify"],
    comment="Comment on the significance of “{q}”. [2]", comment_ms1="BP1 (1): identifies what the writer is doing ({dev})", comment_ms2="BP2 (1): explains the effect: {eff}", cmd_comment=["Comment"],
    explain="Explain how “{q}” helps the writer to achieve their purpose. [3]", explain_ms1="BP1 (1): identifies the technique ({dev})", explain_ms2="BP2 (1): explains the effect: {eff}", explain_ms3="BP3 (1): links the effect to the writer's purpose: {pur}", cmd_explain=["Explain"],
    purpose="State the main purpose of the text and give one reason for your answer. [2]", purpose_ms1="BP1 (1): purpose: {pur}", purpose_ms2="BP2 (1): a reason supported by a detail from the text", cmd_purpose=["State"],
    audience="Identify the intended audience and explain one choice the writer has made to appeal to them. [2]", audience_ms1="BP1 (1): audience: {aud}", audience_ms2="BP2 (1): a suitable language or content choice, explained", cmd_audience=["Identify", "Explain"],
    tone="Describe the tone of the {tt} and support your answer with two short quotations. [3]", tone_ms1="BP1 (1): identifies the tone: {tone}", tone_ms2="BP2 (1): first relevant quotation", tone_ms3="BP3 (1): second quotation with a comment on how it shows the tone", cmd_tone=["Describe"],
    structure="Explain how the writer has structured the {tt} to achieve their purpose. [4]", struct_ms1="BP1 (1): identifies how the text opens", struct_ms2="BP2 (1): identifies how the text develops", struct_ms3="BP3 (1): identifies how the text ends and the effect", struct_ms4="BP4 (1): links the structure to the purpose. Indicative content: {struct}", cmd_structure=["Explain"],
    ctx_ms1="BP1 (1): a valid answer: {a}", ctx_ms2="BP2 (1): supported with a reference to the text", cmd_ctx=["Explain"],
    inf_ms1="BP1 (1): a valid inference: {a}", inf_ms2="BP2 (1): supported with evidence from the text", cmd_inf=["Suggest"],
    voc="Explain the meaning of “{w}” as it is used in the text. [1]", voc_ms="BP1 (1): accurate meaning: {m}", cmd_voc=["Explain"],
    w_ms1="BP1 (4): Organizing. Appropriate text-type conventions, clear paragraphs and logical progression",
    w_ms2="BP2 (4): Producing text. Ideas are developed with relevant detail; shows awareness of audience and purpose; some originality",
    w_ms3="BP3 (4): Using language. Accurate grammar and spelling, varied vocabulary and sentence structures, consistent register",
    w_desc="Marks: Organizing (structure, paragraphing, layout and text-type conventions) 4; Producing text (ideas, creativity, development and awareness of audience and purpose) 4; Using language (accuracy, range of vocabulary, tone and register) 4.",
    w_ans="Open response, marked with the criteria bands.", w_expl="Plan first: purpose, audience, three main ideas, then draft and check your accuracy.", cmd_write=["Write"],
)


L_BN = dict(
    intro='নিচের {tt}টি পড়ো, তারপর প্রশ্নগুলোর উত্তর দাও।\n\n"{t}"\n{text}\n',
    t_analysing="পাঠ বিশ্লেষণ", t_organizing="লেখার সংগঠন", t_language="ভাষা ব্যবহার", t_producing="পাঠ রচনা",
    f_ident="কৌশল শনাক্তকরণ", f_comment="তাৎপর্য", f_explain="উদ্দেশ্য ও কৌশল", f_purpose="উদ্দেশ্য", f_audience="লক্ষ্য পাঠক",
    f_tone="সুর", f_structure="গঠন", f_ctx="অনুধাবন", f_inf="অনুমান", f_voc="প্রসঙ্গে শব্দার্থ", f_write="রচনা",
    ident="“{q}”-এ ব্যবহৃত কৌশলটি শনাক্ত করো। [1]", ident_ms="BP1 (1): কৌশল শনাক্ত করেছে: {dev}", cmd_ident=["শনাক্ত করো"],
    comment="“{q}”-এর তাৎপর্য আলোচনা করো। [2]", comment_ms1="BP1 (1): লেখক কী করছেন তা শনাক্ত করেছে ({dev})", comment_ms2="BP2 (1): প্রভাব ব্যাখ্যা করেছে: {eff}", cmd_comment=["আলোচনা করো"],
    explain="“{q}” কীভাবে লেখকের উদ্দেশ্য পূরণে সাহায্য করে, ব্যাখ্যা করো। [3]", explain_ms1="BP1 (1): কৌশল শনাক্ত করেছে ({dev})", explain_ms2="BP2 (1): প্রভাব ব্যাখ্যা করেছে: {eff}", explain_ms3="BP3 (1): প্রভাবকে লেখকের উদ্দেশ্যের সঙ্গে যুক্ত করেছে: {pur}", cmd_explain=["ব্যাখ্যা করো"],
    purpose="লেখাটির মূল উদ্দেশ্য কী তা লেখো এবং একটি কারণ দাও। [2]", purpose_ms1="BP1 (1): উদ্দেশ্য: {pur}", purpose_ms2="BP2 (1): লেখা থেকে একটি তথ্য দিয়ে সমর্থিত কারণ", cmd_purpose=["লেখো"],
    audience="লেখাটির লক্ষ্য পাঠক কারা তা শনাক্ত করো এবং তাদের আকৃষ্ট করতে লেখকের একটি পছন্দ ব্যাখ্যা করো। [2]", audience_ms1="BP1 (1): লক্ষ্য পাঠক: {aud}", audience_ms2="BP2 (1): উপযুক্ত ভাষা বা বিষয়বস্তুর একটি পছন্দ, ব্যাখ্যাসহ", cmd_audience=["শনাক্ত করো", "ব্যাখ্যা করো"],
    tone="{tt}টির সুর বর্ণনা করো এবং দুটি সংক্ষিপ্ত উদ্ধৃতি দিয়ে সমর্থন করো। [3]", tone_ms1="BP1 (1): সুর শনাক্ত করেছে: {tone}", tone_ms2="BP2 (1): প্রথম প্রাসঙ্গিক উদ্ধৃতি", tone_ms3="BP3 (1): দ্বিতীয় উদ্ধৃতি এবং তা কীভাবে সুর প্রকাশ করে তার মন্তব্য", cmd_tone=["বর্ণনা করো"],
    structure="লেখক কীভাবে {tt}টি সাজিয়েছেন যাতে উদ্দেশ্য সফল হয়, ব্যাখ্যা করো। [4]", struct_ms1="BP1 (1): লেখাটি কীভাবে শুরু হয়েছে", struct_ms2="BP2 (1): লেখাটি কীভাবে এগিয়েছে", struct_ms3="BP3 (1): লেখাটি কীভাবে শেষ হয়েছে এবং তার প্রভাব", struct_ms4="BP4 (1): গঠনকে উদ্দেশ্যের সঙ্গে যুক্ত করেছে। ইঙ্গিতমূলক উত্তর: {struct}", cmd_structure=["ব্যাখ্যা করো"],
    ctx_ms1="BP1 (1): বৈধ উত্তর: {a}", ctx_ms2="BP2 (1): লেখা থেকে উদাহরণসহ সমর্থিত", cmd_ctx=["ব্যাখ্যা করো"],
    inf_ms1="BP1 (1): বৈধ অনুমান: {a}", inf_ms2="BP2 (1): লেখা থেকে প্রমাণসহ সমর্থিত", cmd_inf=["অনুমান করো"],
    voc="লেখায় “{w}” শব্দটি যে অর্থে ব্যবহৃত হয়েছে তা ব্যাখ্যা করো। [1]", voc_ms="BP1 (1): সঠিক অর্থ: {m}", cmd_voc=["ব্যাখ্যা করো"],
    w_ms1="BP1 (4): সংগঠন। লেখার ধরনের উপযুক্ত বৈশিষ্ট্য, স্পষ্ট অনুচ্ছেদ ও যুক্তিপূর্ণ ক্রম",
    w_ms2="BP2 (4): রচনা। প্রাসঙ্গিক বিবরণসহ ভাবের বিকাশ; পাঠক ও উদ্দেশ্য সম্পর্কে সচেতনতা; কিছুটা মৌলিকতা",
    w_ms3="BP3 (4): ভাষা ব্যবহার। শুদ্ধ বানান ও ব্যাকরণ, বৈচিত্র্যময় শব্দ ও বাক্যগঠন, সঙ্গতিপূর্ণ ভাষারীতি",
    w_desc="নম্বর বিভাজন: সংগঠন (গঠন, অনুচ্ছেদ, বিন্যাস ও লেখার ধরনের বৈশিষ্ট্য) 4; রচনা (ভাব, সৃজনশীলতা, বিকাশ এবং পাঠক ও উদ্দেশ্য সম্পর্কে সচেতনতা) 4; ভাষা ব্যবহার (শুদ্ধতা, শব্দভান্ডারের বৈচিত্র্য, সুর ও ভাষারীতি) 4।",
    w_ans="মুক্ত উত্তর; মানদণ্ড অনুযায়ী মূল্যায়ন করা হবে।", w_expl="আগে উদ্দেশ্য, পাঠক ও তিনটি মূল ভাব ঠিক করো, তারপর খসড়া লিখে বানান ও ব্যাকরণ যাচাই করো।", cmd_write=["লেখো"],
)
