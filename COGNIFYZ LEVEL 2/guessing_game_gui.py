import tkinter as tk
from tkinter import messagebox
import random

class GuessingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🎯 Guessing Game | Cognifyz Technologies")
        self.root.geometry("450x400")
        self.root.resizable(False, False)
        self.root.configure(bg="#1c1c1c")

        # Generate random number
        self.secret_number = random.randint(1, 100)
        self.attempts = 0

        # Title Label
        self.title_label = tk.Label(
            root, text="🎮 Guess The Number (1 - 100)",
            font=("Helvetica", 16, "bold"), fg="#00ff99", bg="#1c1c1c"
        )
        self.title_label.pack(pady=20)

        # Info Label
        self.info_label = tk.Label(
            root, text="Enter your guess below:",
            font=("Helvetica", 12), fg="white", bg="#1c1c1c"
        )
        self.info_label.pack(pady=10)

        # Entry Field
        self.entry = tk.Entry(root, font=("Helvetica", 14), width=10, justify='center')
        self.entry.pack(pady=10)
        self.entry.focus()

        # Guess Button
        self.guess_button = tk.Button(
            root, text="Guess", command=self.check_guess,
            font=("Helvetica", 12, "bold"), bg="#00ff99", fg="black", width=10
        )
        self.guess_button.pack(pady=10)

        # Feedback Label
        self.feedback_label = tk.Label(
            root, text="", font=("Helvetica", 13, "italic"),
            fg="#ffcc00", bg="#1c1c1c"
        )
        self.feedback_label.pack(pady=15)

        # Restart Button
        self.restart_button = tk.Button(
            root, text="Restart", command=self.restart_game,
            font=("Helvetica", 11, "bold"), bg="#ff3333", fg="white", width=10
        )
        self.restart_button.pack(pady=10)

        # Footer
        self.footer = tk.Label(
            root, text="Developed for Cognifyz Technologies Internship",
            font=("Helvetica", 9), fg="gray", bg="#1c1c1c"
        )
        self.footer.pack(side="bottom", pady=15)

    def check_guess(self):
        """Check user input and give feedback."""
        guess = self.entry.get()

        if not guess.isdigit():
            self.feedback_label.config(text="⚠️ Please enter a valid number!")
            return

        guess = int(guess)
        self.attempts += 1

        if guess < 1 or guess > 100:
            self.feedback_label.config(text="❌ Guess must be between 1 and 100.")
        elif guess < self.secret_number:
            self.feedback_label.config(text=f"⬆️ Too low! Try higher.")
        elif guess > self.secret_number:
            self.feedback_label.config(text=f"⬇️ Too high! Try lower.")
        else:
            messagebox.showinfo(
                "🎉 Congratulations!",
                f"You guessed it right in {self.attempts} attempts!\nThe number was {self.secret_number}."
            )
            self.restart_game()

        self.entry.delete(0, tk.END)

    def restart_game(self):
        """Restart the game with a new random number."""
        self.secret_number = random.randint(1, 100)
        self.attempts = 0
        self.feedback_label.config(text="")
        self.entry.delete(0, tk.END)
        self.entry.focus()

# Run the Game
if __name__ == "__main__":
    root = tk.Tk()
    game = GuessingGame(root)
    root.mainloop()
