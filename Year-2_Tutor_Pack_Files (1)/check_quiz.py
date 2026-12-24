"""Checks the shape of a StudyMate quiz. It cannot judge whether answers are true.
Use:  python check_quiz.py sample_quiz.json 5
"""
import json
import sys


def check(text, wanted):
    try:
        data = json.loads(text)
    except ValueError:
        return ["Not valid JSON"]
    if not isinstance(data, dict) or not isinstance(data.get("questions"), list):
        return ["Missing 'questions' list"]
    qs = data["questions"]
    if not qs:
        return [] if data.get("message") else ["No questions and no message"]
    problems = []
    if len(qs) != wanted:
        problems.append("Expected %d questions, found %d" % (wanted, len(qs)))
    for n, q in enumerate(qs, 1):
        if not isinstance(q, dict):
            problems.append("Q%d: not an object" % n)
            continue
        if not str(q.get("question", "")).strip():
            problems.append("Q%d: empty question" % n)
        opts = q.get("options")
        if not isinstance(opts, list) or len(opts) != 4:
            problems.append("Q%d: needs exactly 4 options" % n)
        elif len({str(o).strip().lower() for o in opts}) != 4:
            problems.append("Q%d: options repeat" % n)
        a = q.get("answer_index")
        if type(a) is not int or not 0 <= a <= 3:
            problems.append("Q%d: answer_index must be 0, 1, 2 or 3" % n)
        if not str(q.get("explanation", "")).strip():
            problems.append("Q%d: missing explanation" % n)
    return problems


if __name__ == "__main__":
    if len(sys.argv) != 3 or not sys.argv[2].isdigit():
        sys.exit("Use: python check_quiz.py <file.json> <number of questions>")
    with open(sys.argv[1], encoding="utf-8") as f:
        found = check(f.read(), int(sys.argv[2]))
    print("PASS: quiz shape is correct" if not found else "FAIL:\n- " + "\n- ".join(found))
