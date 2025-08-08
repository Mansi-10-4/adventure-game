import os
import json
import numpy as np
import matplotlib.pyplot as plt
from player import Player
from rooms import Room

def save_game(player):
    with open('save_game.json', 'w') as f:
        json.dump(player.__dict__, f)

def load_game():
    if os.path.exists('save_game.json'):
        with open('save_game.json', 'r') as f:
            data = json.load(f)
            player = Player(data['name'])
            player.inventory = data['inventory']
            return player
    return None

def visualize_inventory(inventory):
    items = list(inventory.keys())
    quantities = list(inventory.values())

    # Create a bar chart
    plt.bar(items, quantities)
    plt.xlabel('Items')
    plt.ylabel('Quantities')
    plt.title('Inventory Visualization')
    plt.show()

def main():
    print("Welcome to the Adventure Game!")
    player_name = input("Enter your name: ")
    player = load_game() if input("Do you want to load your previous game? (y/n): ").lower() == 'y' else Player(player_name)

    room1 = Room("Hall", "A large hall with a chandelier.")
    room2 = Room("Kitchen", "A kitchen with a strange smell.")
    room1.add_item("Key")
    room2.add_item("Potion")

    current_room = room1
    while True:
        print(f"\nYou are in the {current_room.name}.")
        print(current_room.description)
        print("Items in the room:", current_room.items)
        print("Your inventory:", player.show_inventory())

        action = input("What do you want to do? (take, move, save, visualize, quit): ").lower()
        if action == "take":
            if current_room.items:
                item = current_room.items[0]  # Take the first item for simplicity
                player.add_item(item)
                current_room.remove_item(item)
                print(f"You took the {item}.")
            else:
                print("There are no items to take.")
        elif action == "move":
            current_room = room2 if current_room == room1 else room1
        elif action == "save":
            save_game(player)
            print("Game saved.")
        elif action == "visualize":
            visualize_inventory(player.show_inventory())
        elif action == "quit":
            print("Thanks for playing!")
            break
        else:
            print("Invalid action. Please try again.")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"An error occurred: {e}")