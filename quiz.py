# c_ans = 0
# w_ans = 0

# q = input("what is capital of india? ").lower()
# print(q, "after lower")

# if q == "delhi":
#     c_ans += 1
#     print("correct answer")
# else:
#     w_ans += 1
#     print("wrong answer")

# q = input("what is capital of andra pradesh? ").lower()
# print(q, "after lower")

# if q == "amaravati":
#     c_ans += 1
#     print("correct answer")
# else:
#     w_ans += 1
#     print("wrong answer")

# print("total correct answers are", c_ans)
# print("total wrong answers are", w_ans)





import tkinter as tk
from tkinter import messagebox

c_ans = 0
w_ans = 0
question_no = 1

def check_answer():
    global c_ans, w_ans, question_no

    answer = entry.get().lower().strip()

    if question_no == 1:
        correct_answer = "delhi"
    elif question_no == 2:
        correct_answer = "amaravati"

    if answer == "":
        messagebox.showwarning("Warning", "Please enter your answer")
        return

    if answer == correct_answer:
        c_ans += 1
        result_label.config(text="Correct Answer!", fg="green")
    else:
        w_ans += 1
        result_label.config(text="Wrong Answer!", fg="red")

    entry.delete(0, tk.END)

    if question_no == 1:
        question_no = 2
        question_label.config(
            text="Q2. What is the capital of Andhra Pradesh?"
        )
    else:
        question_label.config(text="Quiz Completed!")
        entry.config(state="disabled")
        submit_button.config(state="disabled")

        result_label.config(
            text=f"Correct Answers: {c_ans}\nWrong Answers: {w_ans}",
            fg="blue"
        )


root = tk.Tk()
root.title("Python Quiz Application")
root.geometry("450x350")
root.config(bg="lightblue")

title_label = tk.Label(
    root,
    text="General Knowledge Quiz",
    font=("Arial", 18, "bold"),
    bg="lightblue"
)
title_label.pack(pady=20)

question_label = tk.Label(
    root,
    text="Q1. What is the capital of India?",
    font=("Arial", 13),
    bg="lightblue"
)
question_label.pack(pady=15)

entry = tk.Entry(root, font=("Arial", 14), width=25)
entry.pack(pady=10)

submit_button = tk.Button(
    root,
    text="Submit Answer",
    font=("Arial", 12, "bold"),
    command=check_answer
)
submit_button.pack(pady=15)

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 13, "bold"),
    bg="lightblue"
)
result_label.pack(pady=15)

root.mainloop()












