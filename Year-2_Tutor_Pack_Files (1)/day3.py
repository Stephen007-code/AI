from collections import Counter

train = [
 ("win a free phone now", "spam"),
 ("claim your free prize today", "spam"),
 ("urgent offer click this link", "spam"),
 ("you won cash click now", "spam"),
 ("class moved to room 204", "ok"),
 ("submit your lab record today", "ok"),
 ("meeting with mentor at 3 pm", "ok"),
 ("share the notes after class", "ok"),
]

def rule_based(msg):                  # a person wrote this rule
    return "spam" if "free" in msg else "ok"

counts = {"spam": Counter(), "ok": Counter()}
for text, label in train:             # "training": count words
    counts[label].update(text.split())
vocab = set(counts["spam"]) | set(counts["ok"])

def learned(msg):
    score = {}
    for label, c in counts.items():
        total = sum(c.values()) + len(vocab)
        s = 1.0
        for w in msg.split():
            if w in vocab:
                s *= (c[w] + 1) / total
        score[label] = s
    return max(score, key=score.get)

for t in ["free lab session today after class",
          "click now to claim cash",
          "notes for room 204"]:
    print(t, "| rule:", rule_based(t), "| learned:", learned(t))
