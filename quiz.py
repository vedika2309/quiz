class Quiz:
    def __init__(self):
        self.score = 0
        self.questions = [
            ("What is the capital of India?", "Delhi"),
            ("5 + 7 = ?", "12"),
            ("Which planet is called the Red Planet?", "Mars"),
            ("How many sides does a triangle have?", "3"),
            ("What is the largest ocean on Earth?", "Pacific")
        ]

    def start_quiz(self):
        print("🎉 Welcome to the Quiz! 🎉\n")

        for question, answer in self.questions:
            user = input(question + " ")

            if user.lower() == answer.lower():
                print("✅ Correct!\n")
                self.score += 1
            else:
                print("❌ Wrong! The correct answer is", answer, "\n")

        self.show_result()

    def show_result(self):
        print("Quiz Finished!")
        print("Your Score:", self.score, "/", len(self.questions))

        if self.score == len(self.questions):
            print("🏆 Excellent!")
        elif self.score >= 3:
            print("😊 Good Job!")
        else:
            print("📚 Keep Practicing!")


quiz = Quiz()
quiz.start_quiz()