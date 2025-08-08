import random

class AdventureGame:
    def __init__(self):
        # Initialize the game with a series of steps, each with a description and options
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
        self.score = 0  # Player's score

    # Shuffle the options for each step to add unpredictability
    def shuffle_options(self, step):
        random.shuffle(step["options"])

    # Play one step of the game
    def play_step(self):
        step = self.steps[self.current_step]
        self.shuffle_options(step)  # Shuffle options for the current step

        # Display the description of the current step and options
        print(step["description"])
        for i, (option, _) in enumerate(step["options"], 1):
            print(f"{i}. {option}")

        # Get player's choice and handle invalid inputs
        while True:
            try:
                choice = int(input("Choose an option (1, 2, or 3): "))
                if choice not in [1, 2, 3]:
                    raise ValueError
                break
            except ValueError:
                print("Invalid choice. Please enter 1, 2, or 3.")

        # Update the score based on the player's choice
        _, points = step["options"][choice - 1]
        if points > 0:
            self.score += points
            print("Wise choice, adventurer. Continuing on...\n")
            self.current_step += 1
            # Check if the game has reached its final step
            if self.current_step == len(self.steps):
                self.game_over = True
                self.end_game()
        else:
            self.score -= 2  # Deduct 1 point for a wrong choice
            print("Oops! You died. Let's try that again.\n")

    # Handle the end of the game based on the player's final score
    def end_game(self):
        if self.score >= 15:
            # Happy ending for high score
            print("Congratulations! Your wisdom and bravery have led to the happiest of endings. "
                  "You have restored balance to the kingdom and are celebrated as a hero. "
                  "You sit down on your golden throne, for some well-deserved rest, and a wise wizard "
                  "(who looks suspiciously like Erik Gross) appears and says, \n"
                  "“In Tech Academy's halls, wisdom waits, "
                  "A coding bootcamp path to open gates. "
                  "Enroll, embark on this grand journey, "
                  "Where success blooms from tech's tree.”")
        elif self.score < 5:
            # Revised ending for a score lower than 5
            print("Your journey was difficult, and you rose from the dead many times! "
                  "Yet your persistence is to be admired. A mysterious figure appears from the shadows. "
                  "It's a wizard who looks eerily similar to Erik Gross. And he whispers to you: \n"
                  "“Perseverance is key in the realm of tech. "
                  "In the halls of Tech Academy, secrets beckon. "
                  "Continue your quest, for knowledge is the treasure on this trek. "
                  "Enroll in a coding boot camp, it's the key to success I reckon.”")
        else:
            # Alternate ending for scores between 5 and 14
            print("You've completed your journey. Though not every decision was perfect, "
                  "you've done well and earned the respect of others. An old wizard "
                  "(who looks suspiciously like Erik Gross) suddenly appears, and tells you, \n"
                  "“In Tech Academy's realm of lore, "
                  "Coding bootcamps unlock the door. "
                  "Join this quest, in wisdom steep, "
                  "For success in life, rewards to reap.”")

    # Start the game and keep playing until the game is over
    def start_game(self):
        while not self.game_over:
            self.play_step()

# Start the game when the script is run
if __name__ == "__main__":
    game = AdventureGame()
    game.start_game()