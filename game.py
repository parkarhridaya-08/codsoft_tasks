import tkinter as tk
import random
from tkinter import simpledialog, messagebox

COLORS = {
    "cream": "#FFF7E8",
    "brown": "#5A4632",
    "yellow": "#F5E6A6",
    "green": "#DCEAD2",
    "blue": "#D8EAF5",
    "white": "#FFFEFA"
}

window = tk.Tk()
window.title("Rock Paper Scissors Shoot")
window.geometry("800x620")
window.configure(bg=COLORS["cream"])
window.resizable(True, True)

title = tk.Label(
    window,
    text="ROCK • PAPER • SCISSORS • SHOOT",
    font=("Marker Felt", 25),
    bg=COLORS["cream"],
    fg=COLORS["brown"]
)
title.pack(pady=(38, 8))

subtitle = tk.Label(
    window,
    text="Pick your move and see if you can beat the computer!",
    font=("Chalkboard", 15),
    bg=COLORS["cream"],
    fg=COLORS["brown"]
)
subtitle.pack(pady=(0, 20))

score_frame = tk.Frame(window, bg=COLORS["cream"])
score_frame.pack(fill="x", padx=48, pady=8)


def make_score_card(parent, heading, color):
    card = tk.Frame(
        parent,
        bg=color,
        bd=2,
        relief="ridge"
    )
    card.pack(side="left", expand=True, fill="both", padx=8)

    heading_label = tk.Label(
        card,
        text=heading,
        font=("Avenir Next", 13, "bold"),
        bg=color,
        fg=COLORS["brown"]
    )
    heading_label.pack(pady=(10, 2))

    score = tk.Label(
        card,
        text="0",
        font=("Avenir Next", 22, "bold"),
        bg=color,
        fg=COLORS["brown"]
    )
    score.pack(pady=(0, 10))

    return heading_label, score


user_heading_label, user_score_label = make_score_card(
    score_frame, "YOU", COLORS["green"]
)
tie_heading_label, tie_score_label = make_score_card(
    score_frame, "TIES", COLORS["yellow"]
)
computer_heading_label, computer_score_label = make_score_card(
    score_frame, "COMPUTER", COLORS["blue"]
)

result_frame = tk.Frame(
    window,
    bg=COLORS["white"],
    bd=3,
    relief="ridge"
)
result_frame.pack(fill="x", padx=48, pady=14)

round_label = tk.Label(
    result_frame,
    text="MATCH 1 • ROUND 1/3",
    font=("Avenir Next", 12, "bold"),
    bg=COLORS["white"],
    fg=COLORS["brown"]
)
round_label.pack(pady=(8, 6))

moves_label = tk.Label(
    result_frame,
    text="You: —     Computer: —",
    font=("Avenir Next", 15),
    bg=COLORS["white"],
    fg=COLORS["brown"]
)
moves_label.pack(pady=(18, 6))

result_label = tk.Label(
    result_frame,
    text="Make your move!",
    font=("Marker Felt", 21),
    bg=COLORS["white"],
    fg=COLORS["brown"]
)
result_label.pack(pady=(0, 18))

choice_frame = tk.Frame(window, bg=COLORS["cream"])
choice_frame.pack(fill="x", padx=30, pady=12)


def make_choice_button(parent, name, symbol, color, shadow_color):
    button_canvas = tk.Canvas(
        parent,
        width=190,
        height=142,
        bg=COLORS["cream"],
        highlightthickness=0
    )
    button_canvas.pack(side="left", expand=True, padx=8)

    button_canvas.create_oval(
        15, 19, 175, 132,
        fill=shadow_color,
        outline=shadow_color
    )

    face = button_canvas.create_oval(
        15, 8, 175, 121,
        fill=color,
        outline=color,
        width=2
    )

    label = button_canvas.create_text(
        95, 62,
        text=f"{symbol}\n{name}",
        fill=COLORS["brown"],
        font=("Marker Felt", 23),
        justify="center"
    )

    def press_button(event):
        button_canvas.coords(face, 15, 19, 175, 132)
        button_canvas.coords(label, 95, 73)

    def release_button(event):
        button_canvas.coords(face, 15, 8, 175, 121)
        button_canvas.coords(label, 95, 62)
        play_round(name)

    button_canvas.bind("<ButtonPress-1>", press_button)
    button_canvas.bind("<ButtonRelease-1>", release_button)


make_choice_button(
    choice_frame, "ROCK", "🪨", COLORS["blue"], "#9EBED3"
)
make_choice_button(
    choice_frame, "PAPER", "📄", COLORS["yellow"], "#D8C36E"
)
make_choice_button(
    choice_frame, "SCISSORS", "✂️", COLORS["green"], "#A8C698"
)

user_score = 0
computer_score = 0
ties = 0
round_number = 0
match_number = 1


def play_round(player_choice):
    global user_score, computer_score, ties, round_number

    if round_number >= 3:
        return

    round_number += 1

    choices = ["ROCK", "PAPER", "SCISSORS"]
    symbols = {
        "ROCK": "🪨",
        "PAPER": "📄",
        "SCISSORS": "✂️"
    }

    computer_choice = random.choice(choices)

    moves_label.config(
        text=(
            f"{nickname}: {symbols[player_choice]} {player_choice.title()}"
            f"     Computer: {symbols[computer_choice]} "
            f"{computer_choice.title()}"
        )
    )

    round_label.config(
        text=f"MATCH {match_number} • ROUND {round_number}/3"
    )

    if player_choice == computer_choice:
        ties += 1
        result_label.config(text=f"Round {round_number}: It's a tie!")

    elif (
        (player_choice == "ROCK" and computer_choice == "SCISSORS")
        or (player_choice == "SCISSORS" and computer_choice == "PAPER")
        or (player_choice == "PAPER" and computer_choice == "ROCK")
    ):
        user_score += 1
        result_label.config(text=f"Round {round_number}: {nickname} wins!")

    else:
        computer_score += 1
        result_label.config(text=f"Round {round_number}: Computer wins!")

    user_score_label.config(text=str(user_score))
    computer_score_label.config(text=str(computer_score))
    tie_score_label.config(text=str(ties))

    if round_number == 3:
        window.after(1800, finish_match)


def finish_match():
    global user_score, computer_score, ties
    global round_number, match_number

    if user_score > computer_score:
        match_result = f"{nickname} wins the match!"
    elif computer_score > user_score:
        match_result = "Computer wins the match!"
    else:
        match_result = "The match is a tie!"

    result_label.config(text=match_result)

    play_again = messagebox.askyesno(
        "Three rounds complete!",
        f"{match_result}\n\nPlay another 3-round match?"
    )

    if play_again:
        user_score = 0
        computer_score = 0
        ties = 0
        round_number = 0
        match_number += 1

        user_score_label.config(text="0")
        computer_score_label.config(text="0")
        tie_score_label.config(text="0")
        round_label.config(
            text=f"MATCH {match_number} • ROUND 1/3"
        )
        moves_label.config(
            text=f"{nickname}: —     Computer: —"
        )
        result_label.config(text="Choose your move!")
    else:
        window.destroy()


copyright = tk.Label(
    window,
    text="© Hridaya Paresh Parkar",
    font=("Avenir Next", 10),
    bg=COLORS["cream"],
    fg=COLORS["brown"]
)
copyright.pack(side="bottom", pady=12)

nickname = simpledialog.askstring(
    "Welcome!",
    "What nickname should we use?",
    parent=window
)

if not nickname or not nickname.strip():
    nickname = "PLAYER"
else:
    nickname = nickname.strip()[:12]

user_heading_label.config(text=nickname.upper())
moves_label.config(text=f"{nickname}: —     Computer: —")

window.mainloop()
