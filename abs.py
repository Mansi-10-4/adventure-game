import random
import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import messagebox, ttk

class Player:
    def __init__(self):
        self.score = 0  # Player's score
        self.scores_history = []  # History of scores for visualization

    def update_score(self, points):
        self.score += points
        self.scores_history.append(self.score)

class AdventureGame:
    def __init__(self, root):
        self.steps = [
            {"description": "You find yourself in a mystical forest. A cliff looms to the left.",
             "options": [("Follow the path right", 2), 
                         ("Investigate the glowing cave straight ahead", 1), 
                         ("Walk off the cliff", 0)]},
            {"description": "A magical lake blocks your path. A whirlpool swirls dangerously.",
             "options": [("Use a levitation spell to float across", 2), 
                         ("Wait for a magical ferry", 1), 
                         ("Swim into the whirlpool", 0)]},
            {"description": "A wild bear confronts you, its eyes glowing red.",
             "options": [("Cast a calming spell", 2), 
                         ("Offer it your enchanted food", 1), 
                         ("Try to wrestle the bear", 0)]},
            {"description": "You discover a hidden grove with a mystical tree bearing golden fruit.",
             "options": [("Eat a fruit to gain wisdom", 2), 
                         ("Plant a seed from the fruit", 1), 
                         ("Cut down the tree for wood", 0)]},
            {"description": "A group of friendly sprites invites you to dance in a moonlit glade.",
             "options": [("Join their dance", 2), 
                         ("Politely decline and continue on", 1), 
                         ("Chase them away", 0)]},
            {"description": "A bridge guarded by a riddle-speaking troll blocks your path.",
             "options": [("Solve the troll's riddle", 2), 
                         ("Wait for the troll to leave", 1), 
                         ("Try to fight the troll", 0)]},
            {"description": "You come across a wizard dueling with a shadowy figure.",
             "options": [("Help the wizard", 2), 
                         ("Observe from a distance", 1), 
                         ("Join the shadowy figure", 0)]},
            {"description": "A mystical phoenix offers you a ride to your destination.",
             "options": [("Accept the ride", 2), 
                         ("Politely decline and walk", 1), 
                         ("Try to capture the phoenix", 0)]},
            {"description": "You find an ancient book with pages that seem to write themselves.",
             "options": [("Read the book", 2), 
                         ("Ignore the book", 1), 
                         ("Destroy the book", 0)]},
            {"description": "The final gate is inscribed with ancient runes.",
             "options": [("Decipher the runes to open the gate", 2), 
                         ("Find a hidden key in the bushes", 1), 
                         ("Try to smash through the gate", 0)]}
        ]
        self.current_step = 0  # Track the current step in the game
        self.game_over = False  # Checkpoint to see if the game is over
        self.player = Player()  # Create a player instance
        self.root = root
        self.create_widgets()

    def shuffle_options(self, step):
        random.shuffle(step["options"])

    def create_widgets(self):
        self.title_label = tk.Label(self.root, text="Adventure Game", font=("Helvetica", 18, "bold"))
        self.title_label.pack(pady=10)

        self.instructions_label = tk.Label(self.root, text="Make choices to progress through the adventure. Your score will determine your fate!", wraplength=400, font=("Helvetica", 12))
        self.instructions_label.pack(pady=10)

        self.description_label = tk.Label(self.root, text="", wraplength=400, font=("Helvetica", 14))
        self.description_label.pack(pady=20)

        self.option_buttons = []
        for i in range(3):
            button = tk.Button(self.root, text="", command=lambda i=i: self.choose_option(i), font=("Helvetica", 12), width=30)
            button.pack(pady=10)
            self.option_buttons.append(button)

        self.progress = ttk.Progressbar(self.root, orient="horizontal", length=400, mode="determinate")
        self.progress.pack(pady=20)
        self.progress["maximum"] = len(self.steps)

        self.update_step()

    def update_step(self):
        if self.current_step < len(self.steps):
            step = self.steps[self.current_step]
            self.shuffle_options(step)
            self.description_label.config(text=step["description"])
            for i, (option, _) in enumerate(step["options"]):
                self.option_buttons[i].config(text=option)
            self.progress["value"] = self.current_step
        else:
            self.end_game()

    def choose_option(self, choice):
        step = self.steps[self.current_step]
        _, points = step["options"][choice]
        self.player.update_score(points)

        if points > 0:
            self.current_step += 1
            if self.current_step == len(self.steps):
                self.game_over = True
                self.end_game()
            else:
                self.update_step()
        else:
            messagebox.showinfo("Game Over", "Oops! You died. Let's try that again.")
            self.root.quit()

    def end_game(self):
        if self.player.score >= 15:
            messagebox.showinfo("Congratulations", "Your wisdom and bravery have led to the happiest of endings.")
        elif self.player.score < 5:
            messagebox.showinfo("Game Over", "Your journey was difficult, and you rose from the dead many times!")
        else:
            messagebox.showinfo("Game Over", "You've completed your journey. Though not every decision was perfect, you've done well.")
        self.plot_scores()
        self.restart_button = tk.Button(self.root, text="Restart Game", command=self.restart_game, font=("Helvetica", 12), width=30)
        self.restart_button.pack(pady=20)

    def plot_scores(self):
        plt.plot(self.player.scores_history, marker='o')
        plt.title("Player Score Progression")
        plt.xlabel("Steps")
        plt.ylabel("Score")
        plt.xticks(range(len(self.player.scores_history)))
        plt.grid()
        plt.show()

    def restart_game(self):
        self.current_step = 0
        self.player = Player()
        self.restart_button.pack_forget()
        self.update_step()

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Adventure Game")
    root.geometry("500x600")
    game = AdventureGame(root)
    root.mainloop()