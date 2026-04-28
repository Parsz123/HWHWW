import tkinter as tk
import random

root = tk.Tk()
root.title("Length Converter App")
root.geometry("400x400")

choices = ["Rock", "Paper", "Scissors"]

result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=20)

computer_label = tk.Label(root, text="", font=("Arial", 12))
computer_label.pack(pady=10)

def play(user_choice):
    computer_choice = random.choice(choices)
    computer_label.config(text="Computer chose: " + computer_choice)

    if user_choice == computer_choice:
        result = "It's a tie!"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You win!"
    else:
        result = "Computer wins!"

    result_label.config(text=result)

btn_rock = tk.Button(root, text="Rock", width=15, command=lambda: play("Rock"))
btn_paper = tk.Button(root, text="Paper", width=15, command=lambda: play("Paper"))
btn_scissors = tk.Button(root, text="Scissors", width=15, command=lambda: play("Scissors"))

btn_rock.pack(pady=5)
btn_paper.pack(pady=5)
btn_scissors.pack(pady=5)

root.mainloop()