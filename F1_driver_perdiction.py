import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import tkinter as tk
from tkinter import messagebox
data = pd.read_csv("f1_personality_dataset.csv")
X = data.drop("driver", axis=1)
y = data["driver"]
model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X, y)
questions = [
    ("How do you react under pressure?",
     ["I panic", "I get nervous", "I stay normal", "I stay calm", "I become even better"]),

    ("How aggressive are you while competing?",
     ["very calm", "mostly calm", "balanced", "aggressive", "extremely aggressive"]),

    ("How much risk do you take?",
     ["never", "rarely", "sometimes", "often", "always"]),

    ("How patient are you?",
     ["not patient at all", "slightly impatient", "average", "patient", "extremely patient"]),

    ("Are you a leader type?",
     ["no, I follow others", "rarely", "sometimes", "yes mostly", "yes always"]),

    ("How good are you at teamwork?",
     ["I hate teamwork", "I struggle", "average", "good", "excellent"]),

    ("How confident are you?",
     ["low confidence", "sometimes unsure", "neutral", "confident", "extremely confident"]),

    ("How emotional are you during stressful situations?",
     ["very emotional", "emotional", "balanced", "mostly controlled", "fully controlled"]),

    ("How focused are you on goals?",
     [" easily distracted", "distracted sometimes", "average", "focused", "laser focused"])
]
answers = []
current_q = 0
root = tk.Tk()
root.title("F1 Personality Quiz")
root.geometry("600x400")
root.configure(bg="white")
title_label = tk.Label(root, text="🏎️ Which F1 Driver Are You?", font=("Arial", 18, "bold"), bg="white")
title_label.pack(pady=15)
question_label = tk.Label(root, text="", font=("Arial", 14), wraplength=550, bg="white")
question_label.pack(pady=20)
selected_option = tk.IntVar()
options_frame = tk.Frame(root, bg="white")
options_frame.pack(pady=10)
radio_buttons = []
def load_question():
    global current_q
    question_label.config(text=questions[current_q][0])
    for rb in radio_buttons:
        rb.destroy()
    radio_buttons.clear()
    selected_option.set(0)
    options = questions[current_q][1]
    for i, option_text in enumerate(options, start=1):
        rb = tk.Radiobutton(options_frame, text=option_text, variable=selected_option,
                            value=i, font=("Arial", 12), bg="white", anchor="w")
        rb.pack(fill="x", padx=50, pady=3)
        radio_buttons.append(rb)
def next_question():
    global current_q

    if selected_option.get() == 0:
        messagebox.showwarning("Warning", "Please select an option (1-5).")
        return

    answers.append(selected_option.get())

    current_q += 1

    if current_q < len(questions):
        load_question()
    else:
        show_result()
def show_result():
    feature_names = ["pressure", "aggression", "risk", "patience", "leadership",
                     "teamwork", "confidence", "emotional_control", "focus"]

    user_data = pd.DataFrame([answers], columns=feature_names)

    prediction = model.predict(user_data)[0]

    messagebox.showinfo("Result", f"🔥 Your F1 Driver Personality Match is: {prediction}")

    root.destroy()
next_button = tk.Button(root, text="Next ➡️", font=("Arial", 13, "bold"),
                        command=next_question, bg="black", fg="white")
next_button.pack(pady=30)
load_question()
root.mainloop()
