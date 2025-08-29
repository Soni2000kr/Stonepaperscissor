import tkinter as tk
import random

# Main Game Class
class StonePaperScissors:
    def __init__(self, root):
        self.root = root
        self.root.title("Stone Paper Scissors")
        self.root.geometry("600x600")   # Increased window size
        self.root.config(bg="#EAF6F6")  # Light pastel background

        # Scores
        self.player_score = 0
        self.computer_score = 0

        # Heading
        self.title_label = tk.Label(
            root,
            text="Stone Paper Scissors",
            font=("Arial", 26, "bold"),
            bg="#EAF6F6",
            fg="#2C3E50"
        )
        self.title_label.pack(pady=20)

        # Result Display
        self.result_label = tk.Label(
            root,
            text="Make Your Move!",
            font=("Arial", 18),
            bg="#EAF6F6",
            fg="#34495E"
        )
        self.result_label.pack(pady=15)

        # Player & Computer choice
        self.choice_label = tk.Label(
            root,
            text="",
            font=("Arial", 16),
            bg="#EAF6F6",
            fg="#E74C3C"
        )
        self.choice_label.pack(pady=15)

        # Score Display
        self.score_label = tk.Label(
            root,
            text=f"Player: {self.player_score}  |  Computer: {self.computer_score}",
            font=("Arial", 18, "bold"),
            bg="#EAF6F6",
            fg="#16A085"
        )
        self.score_label.pack(pady=20)

        # Buttons Frame
        button_frame = tk.Frame(root, bg="#EAF6F6")
        button_frame.pack(pady=20)

        self.stone_btn = tk.Button(
            button_frame,
            text="🪨 Stone",
            font=("Arial", 14, "bold"),
            bg="#3498DB",
            fg="white",
            width=12,
            height=2,
            command=lambda: self.play("stone")
        )
        self.stone_btn.grid(row=0, column=0, padx=15, pady=15)

        self.paper_btn = tk.Button(
            button_frame,
            text="📄 Paper",
            font=("Arial", 14, "bold"),
            bg="#9B59B6",
            fg="white",
            width=12,
            height=2,
            command=lambda: self.play("paper")
        )
        self.paper_btn.grid(row=0, column=1, padx=15, pady=15)

        self.scissors_btn = tk.Button(
            button_frame,
            text="✂️ Scissors",
            font=("Arial", 14, "bold"),
            bg="#E67E22",
            fg="white",
            width=12,
            height=2,
            command=lambda: self.play("scissors")
        )
        self.scissors_btn.grid(row=0, column=2, padx=15, pady=15)

        # Reset Button
        self.reset_btn = tk.Button(
            root,
            text="🔄 Reset Game",
            font=("Arial", 14, "bold"),
            bg="#E74C3C",
            fg="white",
            width=18,
            height=2,
            command=self.reset_game
        )
        self.reset_btn.pack(pady=25)

    # Game logic
    def play(self, player_choice):
        options = ["stone", "paper", "scissors"]
        computer_choice = random.choice(options)

        self.choice_label.config(
            text=f"Player chose {player_choice.capitalize()} | Computer chose {computer_choice.capitalize()}"
        )

        # Determine Winner
        if player_choice == computer_choice:
            result_text = "It's a Tie! 🤝"
        elif (
            (player_choice == "stone" and computer_choice == "scissors") or
            (player_choice == "paper" and computer_choice == "stone") or
            (player_choice == "scissors" and computer_choice == "paper")
        ):
            self.player_score += 1
            result_text = "You Win! 🎉"
        else:
            self.computer_score += 1
            result_text = "Computer Wins! 🤖"

        # Update result and scores
        self.result_label.config(text=result_text)
        self.score_label.config(
            text=f"Player: {self.player_score}  |  Computer: {self.computer_score}"
        )

    # Reset function
    def reset_game(self):
        self.player_score = 0
        self.computer_score = 0
        self.result_label.config(text="Make Your Move!")
        self.choice_label.config(text="")
        self.score_label.config(
            text=f"Player: {self.player_score}  |  Computer: {self.computer_score}"
        )


# Run the Game
if __name__ == "__main__":
    root = tk.Tk()
    game = StonePaperScissors(root)
    root.mainloop()
