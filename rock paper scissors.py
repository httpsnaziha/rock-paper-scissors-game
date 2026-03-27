import tkinter as tk
import random

window = tk.Tk()
window.geometry("500x400")
window.title("Rock Paper Scissors")
window.configure(bg="beige")
label = tk.Label(window, text="⋆｡‧˚ʚ🍓ɞ˚‧｡⋆ Let's Play! ⋆｡‧˚ʚ🍓ɞ˚‧｡⋆",font=("Arial", 20),bg="beige")
label.pack()

result_label = tk.Label(window, text="", font=("Arial", 14))
result_label.pack(pady=20)

def play(user):
    choices=["rock","paper","scissors"]
    computer=random.choice(choices)
    if user==computer:
        result="It's a tie!✿(◕‿◕)✿"
    elif (user=="rock" and computer=="scissors") or (user=="paper" and computer=="rock") or (user=="scissors" and computer=="paper"):
        result="You win! ദ്ദി( • ᴗ < )♡"
    else:
        result="You lose! ദ്ദി(╥ ᴗ ╥) "

    result_label.config(text=f"you chose: {user}\n computer chose: {computer}\n {result}",bg="beige")

rock_btn=tk.Button(window,text="Rock",font=("Arial", 16),command=lambda:play("rock"),bg="#adb886",fg="#670626")
rock_btn.pack(pady=10)

paper_btn=tk.Button(window,text="Paper",font=("Arial", 16),command=lambda:play("paper"),bg="#adb886",fg="#670626")
paper_btn.pack(pady=10)

scissors_btn=tk.Button(window,text="Scissors",font=("Arial", 16),command=lambda:play("scissors"),bg="#adb886",fg="#670626")
scissors_btn.pack(pady=10)

window.mainloop()


