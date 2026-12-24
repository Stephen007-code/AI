"""Creates four text files to test the F1 word limits (200 to 5,000 words)."""
for n in (199, 200, 5000, 5001):
    with open("words_%d.txt" % n, "w", encoding="utf-8") as f:
        f.write(" ".join(["stack"] * n))
    print("Created words_%d.txt" % n)
