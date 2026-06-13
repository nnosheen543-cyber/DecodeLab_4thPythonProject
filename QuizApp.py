# =====================================
# Decode Lab Internship_Week4
# =====================================

def display_welcome():
    print("\n" + "=" * 50)
    print("      SMART QUIZ CHALLENGE")
    print("=" * 50)
    print("Answer the following questions.")
    print("Type your answer and press Enter.\n")


def calculate_grade(percentage):
    if percentage >= 80:
        return "Excellent"
    elif percentage >= 60:
        return "Good"
    elif percentage >= 40:
        return "Average,It can be better."
    else:
        return "Needs Improvement,Work Hard"


def run_quiz():
    questions = [
        {
            "question": "What is the capital of France?",
            "answer": "paris"
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "answer": "mars"
        },
        {
            "question": "Who is the founder of Microsoft?",
            "answer": "bill gates"
        },
        {
            "question": "What is the largest ocean in the world?",
            "answer": "pacific"
        },
        {
            "question": "How many continents are there on Earth?",
            "answer": "7"
        }
    ]

    score = 0

    display_welcome()

    for number, item in enumerate(questions, start=1):

        print(f"Question {number}:")
        print(item["question"])

        user_answer = input("Your Answer: ").strip().lower()

        if user_answer == item["answer"]:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! Correct Answer: {item['answer'].title()}\n")

    total_questions = len(questions)
    percentage = (score / total_questions) * 100
    grade = calculate_grade(percentage)

    print("=" * 50)
    print("               RESULT")
    print("=" * 50)
    print(f"Correct Answers : {score}")
    print(f"Wrong Answers   : {total_questions - score}")
    print(f"Percentage      : {percentage:.2f}%")
    print(f"Performance     : {grade}")
    print("=" * 50)


def main():
    while True:
        run_quiz()

        choice = input(
            "\nDo you want to play again? (yes/no): "
        ).strip().lower()

        if choice != "yes":
            print("\nThank you for using Smart Quiz Challenge!")
            print("Goodbye!")
            break


main()