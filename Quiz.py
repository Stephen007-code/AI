
import random

# Question database
questions = {
    "Python": [
        {
            "question": "What is the output of print(2 ** 3)?",
            "answer": "8"
        },
        {
            "question": "Which keyword is used to define a function?",
            "answer": "def"
        },
        {
            "question": "What is the output of print(len('Hello'))?",
            "answer": "5"
        }
    ],

    "C": [
        {
            "question": "Which function is the entry point of a C program?",
            "answer": "main"
        },
        {
            "question": "Which symbol terminates a C statement?",
            "answer": ";"
        },
        {
            "question": "What is the format specifier for an integer?",
            "answer": "%d"
        }
    ],

    "C++": [
        {
            "question": "Which keyword is used to create a class?",
            "answer": "class"
        },
        {
            "question": "Which operator is used for scope resolution?",
            "answer": "::"
        },
        {
            "question": "Which header file is used for cout?",
            "answer": "iostream"
        }
    ],

    "Java": [
        {
            "question": "Which keyword is used to inherit a class?",
            "answer": "extends"
        },
        {
            "question": "Which method is the entry point of Java?",
            "answer": "main"
        },
        {
            "question": "Which keyword creates an object?",
            "answer": "new"
        }
    ]
}

# Select programming language
print("===== CODING QUIZ SYSTEM =====")
print("1. Python")
print("2. C")
print("3. C++")
print("4. Java")

languages = {
    "1": "Python",
    "2": "C",
    "3": "C++",
    "4": "Java"
}

choice = input("\nChoose your language: ")

if choice not in languages:
    print("Invalid choice!")
else:
    language = languages[choice]

    # Randomly select questions
    selected_questions = random.sample(
        questions[language],
        len(questions[language])
    )

    score = 0

    print(f"\nStarting {language} Quiz!")
    print("----------------------------")

    for number, q in enumerate(selected_questions, start=1):

        print(f"\nQuestion {number}: {q['question']}")

        user_answer = input("Your answer: ").strip()

        if user_answer.lower() == q["answer"].lower():
            print("Correct answer!")
            score += 1
        else:
            print("Wrong answer!")
            print("Correct answer:", q["answer"])

    # Final result
    total = len(selected_questions)

    print("\n===== QUIZ RESULT =====")
    print("Language:", language)
    print("Total Questions:", total)
    print("Correct Answers:", score)
    print("Wrong Answers:", total - score)
    print("Percentage:", (score / total) * 100, "%")
