"""Integrated Humanities (Individuals and Societies) source-based questions.
Pattern from MYP e-assessment: short stimulus, command-term questions with marks (State/Outline/Describe/Explain/Compare/Evaluate/To what extent).
Criteria: A Knowing and understanding, B Investigating, C Communicating, D Thinking critically."""
from common import add, short

S = "Integrated Humanities"


def build(sources):
    for d in sources:
        t, strand, text = d["t"], d["strand"], d["text"]
        for q, a in d["facts"]:
            assert a in text, (t, a)
        body = f'Study Source: “{t}”.\n\n{text}\n'
        unit = f"{strand}: {t}"
        for i, (q, a) in enumerate(d["facts"], 1):
            add(S, strand, "Using the source", "EASY", 1, body + f"\n{q} [1]", [f"BP1 (1): {a}"], a, qtype="SHORT",
                title=f"{t}: {short(q, 55)}", command=["State"], tags=["crit:A1"])
        for lab, why in d["causes"]:
            add(S, strand, "Causes", "EASY", 2, body + f"\nOutline one reason why {d['ev']}. [2]",
                [f"BP1 (1): identifies a valid reason: {lab}", f"BP2 (1): develops it: {why}"], f"{lab}: {why}", qtype="SHORT",
                title=f"{t}: Outline a cause", command=["Outline"], tags=["crit:A2"])
            add(S, strand, "Causes", "MEDIUM", 3, body + f"\nExplain how {lab[0].lower() + lab[1:]} contributed to why {d['ev']}. [3]",
                [f"BP1 (1): identifies the factor: {lab}", f"BP2 (1): explains the link: {why}", "BP3 (1): links clearly back to the outcome, using the source or own knowledge"],
                f"{lab}: {why}", qtype="SHORT", title=f"{t}: Explain {short(lab, 40)}", command=["Explain"], tags=["crit:A3"])
        for lab, how in d["effects"]:
            add(S, strand, "Consequences", "MEDIUM", 3, body + f"\nDescribe one consequence of the events in the source: {lab[0].lower() + lab[1:]}. [3]",
                [f"BP1 (1): identifies the consequence: {lab}", f"BP2 (1): gives a relevant detail: {how}", "BP3 (1): a further development or a specific example"],
                f"{lab}: {how}", qtype="SHORT", title=f"{t}: Describe {short(lab, 40)}", command=["Describe"], tags=["crit:A3"])
        for term, df in d["terms"]:
            add(S, strand, "Key terms", "EASY", 1, f"{body}\nDefine the term “{term}” as it is used in the source. [1]", [f"BP1 (1): {df}"], df, qtype="SHORT",
                title=f"{t}: Define “{term}”", command=["Define"], tags=["crit:A1"])
        (w1, s1, r1), (w2, s2, r2) = d["view"]
        add(S, strand, "Perspectives", "MEDIUM", 4, body + f"\nCompare the views of {w1} and {w2} about {d['ev_short']}. [4]",
            [f"BP1 (1): {w1}'s view: {s1}", f"BP2 (1): {w2}'s view: {s2}", "BP3 (1): a valid similarity or difference stated", f"BP4 (1): supported by reasons ({r1}; {r2})"],
            f"{w1}: {s1}. {w2}: {s2}.", title=f"{t}: Compare two views", command=["Compare"], tags=["crit:A3,D1"])
        add(S, strand, "Perspectives", "MEDIUM", 2, body + f"\nIdentify one perspective that influences how {d['view'][0][0]} sees the issue, and explain why. [2]",
            [f"BP1 (1): perspective: {s1}", f"BP2 (1): reason: {r1}"], f"{s1}: {r1}", qtype="SHORT", title=f"{t}: Identify a perspective", command=["Identify", "Explain"], tags=["crit:D2"])
        add(S, strand, "Using sources", "MEDIUM", 3, body + f"\nExplain one limitation of this source for a historian or geographer studying {d['ev_short']}. [3]",
            ["BP1 (1): identifies a limitation: " + d["lim"], "BP2 (1): explains why it limits understanding", "BP3 (1): supports with detail from the source or its origin/purpose"],
            d["lim"], qtype="SHORT", title=f"{t}: Limitation of source", command=["Explain"], tags=["crit:B1,D2"])
        add(S, strand, "Using sources", "MEDIUM", 3, body + f"\nExplain one way in which this source is valuable for studying {d['ev_short']}. [3]",
            ["BP1 (1): identifies a value: " + d["val"], "BP2 (1): explains why it helps understanding", "BP3 (1): supports with detail from the source"],
            d["val"], qtype="SHORT", title=f"{t}: Value of source", command=["Explain"], tags=["crit:B1,D2"])
        claim, fors, againsts, concl = d["judge"]
        add(S, strand, "Evaluation", "HARD", 8, body + f"\nTo what extent do you agree that {claim}? Use the source and your own knowledge. [8]",
            [f"BP1 (2): arguments supporting the claim: {fors}", f"BP2 (2): arguments against or limiting the claim: {againsts}",
             "BP3 (2): uses accurate evidence and the source to develop the points",
             f"BP4 (2): a balanced, justified judgement. Indicative conclusion: {concl}"],
            concl, title=f"{t}: To what extent — {short(claim, 45)}", command=["To what extent"], tags=["crit:A2,C2,D4"],
            explanation="Plan: claim → evidence for → evidence against → judgement. Use command term 'To what extent': weigh both sides before concluding.")
        add(S, strand, "Evaluation", "HARD", 4, body + f"\nEvaluate the importance of {d['causes'][0][0][0].lower() + d['causes'][0][0][1:]} in explaining why {d['ev']}. [4]",
            [f"BP1 (1): explains the factor: {d['causes'][0][1]}", "BP2 (1): considers at least one other factor", "BP3 (1): compares the relative importance with a reason", "BP4 (1): a clear overall judgement"],
            d["causes"][0][1], title=f"{t}: Evaluate importance of a factor", command=["Evaluate"], tags=["crit:D4"])
