import tkinter as tk
from tkinter import messagebox

# Sample questions and answers
questions = [
    {"question": "What is the RAM?", "answer": "Random Access Memory"},
    {"question": "What is CPU?", "answer": "Central Processing Unit"},
    {"question": "What is HDD?", "answer": "Hard Disk Drive"},
    {"question": "What is GPU?", "answer": "Graphics Processing Unit"},
    {"question": "What is SSD?", "answer": "Solid State Drive"},
    {"question": "What is PSU?", "answer": "Power Supply Unit"},
    {"question": "What is OS?", "answer": "Operating System"},
    {"question": "What is USB?", "answer": "Universal Serial Bus"},

]

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz App")
        self.root.configure(bg="white")  # White background
        self.root.geometry("900x600")

        self.current_question = 0
        self.score = 0

        # Question label
        self.question_label = tk.Label(root, text="", font=("Arial", 16), bg="white", wraplength=450)
        self.question_label.pack(pady=20)

        # Entry for answer
        self.answer_entry = tk.Entry(root, font=("Arial", 14))
        self.answer_entry.pack(pady=10)

        # Submit button
        self.submit_button = tk.Button(root, text="Submit", font=("Arial", 14), command=self.check_answer)
        self.submit_button.pack(pady=10)

        # Load first question
        self.load_question()

    def load_question(self):
        """Load the current question into the label."""
        if self.current_question < len(questions):
            self.question_label.config(text=questions[self.current_question]["question"])
            self.answer_entry.delete(0, tk.END)
        else:
            self.show_result()

    def check_answer(self):
        """Check the user's answer and move to the next question."""
        user_answer = self.answer_entry.get().strip()
        if not user_answer:
            messagebox.showwarning("Input Error", "Please enter an answer.")
            return

        correct_answer = questions[self.current_question]["answer"]
        if user_answer.lower() == correct_answer.lower():
            self.score += 1

        self.current_question += 1
        self.load_question()

    def show_result(self):
        """Display the final score."""
        messagebox.showinfo("Quiz Finished", f"Your score: {self.score}/{len(questions)}")
        self.root.destroy()  # Close the app

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()
