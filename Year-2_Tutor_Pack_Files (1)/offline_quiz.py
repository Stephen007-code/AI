"""Offline stand-in for StudyMate: takes the sample quiz, scores it, reviews mistakes.
Use:  python offline_quiz.py        (keep sample_quiz.json in the same folder)
"""
import json
import os

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample_quiz.json")
with open(path, encoding="utf-8") as f:
    questions = json.load(f)["questions"]

print("StudyMate (offline sample). AI-generated style questions; verify with your textbook.")
wrong = []
for n, q in enumerate(questions, 1):
    print("\n%d. %s" % (n, q["question"]))
    for letter, option in zip("ABCD", q["options"]):
        print("   %s) %s" % (letter, option))
    choice = ""
    while choice not in list("ABCD"):
        choice = input("Your answer (A-D): ").strip().upper()
    if "ABCD".index(choice) != q["answer_index"]:
        wrong.append((n, q))

print("\nScore: %d of %d" % (len(questions) - len(wrong), len(questions)))
for n, q in wrong:
    print("\nReview %d. %s" % (n, q["question"]))
    print("Correct: %s" % q["options"][q["answer_index"]])
    print("Why: %s" % q["explanation"])
