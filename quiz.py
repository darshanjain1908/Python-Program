print("===== COMPUTER SCIENCE QUIZ =====")

questions = {
    "Which language is used for web development?": "html",
    "What does CPU stand for?": "central processing unit",
    "Which language is known as a scripting language?": "python",
    "What is the brain of the computer?": "cpu",
    "Which data type stores True or False?": "boolean"
}

score = 0

for question, answer in questions.items():
    print("\n" + question)
    user_answer = input("Your answer: ").lower()

    if user_answer == answer:
        print("Correct Answer!")
        score += 1
    else:
        print("Wrong Answer!")
        print("Correct Answer:", answer)

print("\n===== QUIZ RESULT =====")
print("Your Score:", score, "/", len(questions))

if score == len(questions):
    print("Excellent! Perfect Score!")
elif score >= 3:
    print("Good Job!")
else:
    print("Keep Practicing!")