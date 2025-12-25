import tkinter as tk
import re

def check_password():
    password = entry.get()
    strength = 0
    feedback = []

    if len(password) >= 8:
        strength += 1
    else:
        feedback.append("Use at least 8 characters")

    if re.search("[a-z]", password):
        strength += 1
    else:
        feedback.append("Add lowercase letters")

    if re.search("[A-Z]", password):
        strength += 1
    else:
        feedback.append("Add uppercase letters")

    if re.search("[0-9]", password):
        strength += 1
    else:
        feedback.append("Add numbers")

    if re.search("[!@#$%^&*()_+=-]", password):
        strength += 1
    else:
        feedback.append("Add special characters")

    if strength <= 2:
        result = "Weak Password"
        color = "red"
    elif strength == 3 or strength == 4:
        result = "Medium Password"
        color = "orange"
    else:
        result = "Strong Password"
        color = "green"

    result_label.config(text=result, fg=color)
    feedback_label.config(text="\n".join(feedback))

root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x300")

tk.Label(root, text="Enter Password:", font=("Arial", 12)).pack(pady=5)

entry = tk.Entry(root, show="*", width=30)
entry.pack(pady=5)

tk.Button(root, text="Check Strength", command=check_password).pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack()

feedback_label = tk.Label(root, text="", font=("Arial", 10))
feedback_label.pack()

root.mainloop()
