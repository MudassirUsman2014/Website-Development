import random
import tkinter as tk

CHOICES = ("Rock", "Paper", "Scissor")

WIN_RULES = {
    ("Rock", "Scissor"),
    ("Paper", "Rock"),
    ("Scissor", "Paper"),
}

player_score = 0
computer_score = 0
round_history = []


def determine_winner(player_choice: str, computer_choice: str) -> str:
    """Return 'player', 'computer', or 'tie' using conditional statements."""
    if player_choice == computer_choice:
        return "tie"
    if (player_choice, computer_choice) in WIN_RULES:
        return "player"
    return "computer"


def recompute_scores(history: list[str]) -> tuple[int, int]:
    """Recompute scores with a loop over round history."""
    p_score = 0
    c_score = 0
    for outcome in history:
        if outcome == "player":
            p_score += 1
        elif outcome == "computer":
            c_score += 1
    return p_score, c_score


def play_round(player_choice: str) -> None:
    global player_score, computer_score

    computer_choice = random.choice(CHOICES)
    outcome = determine_winner(player_choice, computer_choice)

    round_history.append(outcome)
    player_score, computer_score = recompute_scores(round_history)

    player_choice_var.set(f"You: {player_choice}")
    computer_choice_var.set(f"Program: {computer_choice}")

    if outcome == "tie":
        result_var.set("Result: It's a Tie!")
        result_label.config(fg="#cbd5e1")
    elif outcome == "player":
        result_var.set("Result: You Win!")
        result_label.config(fg="#4ade80")
    else:
        result_var.set("Result: Program Wins!")
        result_label.config(fg="#f87171")

    score_var.set(f"Score — You: {player_score}  |  Program: {computer_score}")


def reset_game() -> None:
    """Reset scores, history, and GUI labels."""
    global player_score, computer_score
    player_score = 0
    computer_score = 0
    round_history.clear()

    player_choice_var.set("You: -")
    computer_choice_var.set("Program: -")
    result_var.set("Result: Choose an option to play")
    result_label.config(fg="#f8fafc")
    score_var.set("Score — You: 0  |  Program: 0")


# --- Tkinter GUI Setup ---
root = tk.Tk()
root.title("Rock Paper Scissor GUI")
root.geometry("460x320")
root.resizable(False, False)
root.configure(bg="#0f172a")

title_label = tk.Label(
    root,
    text="Rock Paper Scissor",
    font=("Segoe UI", 20, "bold"),
    bg="#0f172a",
    fg="#f8fafc",
)
title_label.pack(pady=(18, 6))

score_var = tk.StringVar(value="Score — You: 0  |  Program: 0")
score_label = tk.Label(
    root,
    textvariable=score_var,
    font=("Segoe UI", 11, "bold"),
    bg="#0f172a",
    fg="#e11d48",
)
score_label.pack(pady=(0, 14))

# Choice buttons
buttons_frame = tk.Frame(root, bg="#0f172a")
buttons_frame.pack(pady=6)

for move in CHOICES:
    btn = tk.Button(
        buttons_frame,
        text=move,
        font=("Segoe UI", 11, "bold"),
        width=10,
        bg="#1e293b",
        fg="#f8fafc",
        activebackground="#e11d48",
        activeforeground="#ffffff",
        relief="flat",
        padx=6,
        pady=8,
        cursor="hand2",
        command=lambda choice=move: play_round(choice),
    )
    btn.pack(side="left", padx=8)

# Side-by-side choices display
choices_frame = tk.Frame(root, bg="#1e293b", padx=16, pady=12)
choices_frame.pack(fill="x", padx=36, pady=(20, 10))

player_choice_var = tk.StringVar(value="You: -")
computer_choice_var = tk.StringVar(value="Program: -")

tk.Label(
    choices_frame,
    textvariable=player_choice_var,
    font=("Segoe UI", 12, "bold"),
    bg="#1e293b",
    fg="#38bdf8",
).pack(side="left", expand=True)

tk.Label(
    choices_frame,
    text="vs",
    font=("Segoe UI", 11),
    bg="#1e293b",
    fg="#94a3b8",
).pack(side="left", padx=8)

tk.Label(
    choices_frame,
    textvariable=computer_choice_var,
    font=("Segoe UI", 12, "bold"),
    bg="#1e293b",
    fg="#facc15",
).pack(side="left", expand=True)

# Winner display
result_var = tk.StringVar(value="Result: Choose an option to play")
result_label = tk.Label(
    root,
    textvariable=result_var,
    font=("Segoe UI", 13, "bold"),
    bg="#0f172a",
    fg="#f8fafc",
)
result_label.pack(pady=(6, 12))

# Reset button
reset_btn = tk.Button(
    root,
    text="Reset Game",
    font=("Segoe UI", 10, "bold"),
    bg="#334155",
    fg="#f8fafc",
    activebackground="#475569",
    activeforeground="#ffffff",
    relief="flat",
    padx=16,
    pady=6,
    cursor="hand2",
    command=reset_game,
)
reset_btn.pack()

root.mainloop()