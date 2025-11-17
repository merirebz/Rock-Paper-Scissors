
import tkinter as tk
import random

def play(user_choice):
    options = ["rock", "paper", "scissors"]
    computer_choice = random.choice(options)

    result_text = f"You chose: {user_choice}\nComputer chose: {computer_choice}\n\n"

    if user_choice == computer_choice:
        result_text += "It's a tie!"
    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "paper" and computer_choice == "rock") or
        (user_choice == "scissors" and computer_choice == "paper")
    ):
        result_text += "🎉 You win!"
    else:
        result_text += "😢 You lose!"

    result_label.config(text=result_text)



window = tk.Tk()
window.title("Rock – Paper – Scissors")
window.geometry("350x300")
window.config(bg="#f0f0f0")

title_label = tk.Label(window, text="Rock – Paper – Scissors", font=("Arial", 16, "bold"), bg="#f0f0f0")
title_label.pack(pady=10)


btn_frame = tk.Frame(window, bg="#f0f0f0")
btn_frame.pack(pady=10)

rock_btn = tk.Button(btn_frame, text="🪨 Rock", width=10, command=lambda: play("rock"))
rock_btn.grid(row=0, column=0, padx=5)

paper_btn = tk.Button(btn_frame, text="📄 Paper", width=10, command=lambda: play("paper"))
paper_btn.grid(row=0, column=1, padx=5)

scissors_btn = tk.Button(btn_frame, text="✂️ Scissors", width=10, command=lambda: play("scissors"))
scissors_btn.grid(row=0, column=2, padx=5)


result_label = tk.Label(window, text="", font=("Arial", 12), bg="#f0f0f0", justify="center")
result_label.pack(pady=20)

window.mainloop()
