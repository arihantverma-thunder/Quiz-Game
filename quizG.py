"""
===========================================
        Python Quiz Game Project
===========================================

Features:
- Multiple-choice quiz questions
- Score tracking system
- Input validation
- Replay option
- Clean and modular design

Author: Student Project
===========================================
"""

# -------------------------------
# Question Data
# -------------------------------
questions = [
    {
        "question": "What is the capital of India?",
        "options": ["A. Mumbai", "B. New Delhi", "C. Kolkata", "D. Chennai"],
        "answer": "B"
    },
    {
        "question": "Which language is used for web apps?",
        "options": ["A. Python", "B. Java", "C. JavaScript", "D. All of the above"],
        "answer": "D"
    },
    {
        "question": "Who is known as the father of computers?",
        "options": ["A. Alan Turing", "B. Charles Babbage", "C. Elon Musk", "D. Bill Gates"],
        "answer": "B"
    },
    {
        "question": "Which data structure uses FIFO?",
        "options": ["A. Stack", "B. Queue", "C. Tree", "D. Graph"],
        "answer": "B"
    }
]


# -------------------------------
# Function to run quiz
# -------------------------------
def run_quiz():
    score = 0

    print("\n🎯 Welcome to the Quiz Game!\n")

    for i, q in enumerate(questions, start=1):
        print(f"Q{i}. {q['question']}")
        for option in q["options"]:
            print(option)

        while True:
            answer = input("Your answer (A/B/C/D): ").upper()
            if answer in ["A", "B", "C", "D"]:
                break
            else:
                print("❌ Invalid choice! Please enter A, B, C, or D.")

        if answer == q["answer"]:
            print("✅ Correct!\n")
            score += 1
        else:
            print(f"❌ Wrong! Correct answer is {q['answer']}\n")

    print(f"🏁 Quiz Finished! Your Score: {score}/{len(questions)}")

    percentage = (score / len(questions)) * 100
    print(f"📊 Percentage: {percentage:.2f}%")

    if percentage >= 75:
        print("🎉 Excellent performance!")
    elif percentage >= 50:
        print("👍 Good job!")
    else:
        print("📘 Keep practicing!")


# -------------------------------
# Main Program Loop
# -------------------------------
def main():
    while True:
        run_quiz()

        retry = input("\nDo you want to play again? (y/n): ").lower()
        if retry != 'y':
            print("👋 Thank you for playing!")
            break


# -------------------------------
# Run Program
# -------------------------------
if __name__ == "__main__":
    main()