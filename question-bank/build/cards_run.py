import json, cards_math, cards_sci
D = cards_math.DECKS
json.dump(D, open("../flashcards.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
from collections import Counter
c = Counter()
for d in D: c[d["subject"]] += len(d["cards"])
print(len(D), "decks", dict(c), sum(c.values()), "cards")
