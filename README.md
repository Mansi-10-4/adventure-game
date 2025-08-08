# Adventure Game

A text-based adventure game built in Python where players explore rooms, collect items, and manage their inventory. The game features save/load functionality and inventory visualization.

## 🎮 Game Features

- **Room Exploration**: Navigate between different rooms with unique descriptions
- **Item Collection**: Pick up and manage items in your inventory
- **Save/Load System**: Save your progress and resume later
- **Inventory Visualization**: View your collected items with a bar chart
- **Interactive Commands**: Use simple text commands to interact with the game world

## 🚀 Getting Started

### Prerequisites
- Python 3.6 or higher
- Required packages: `numpy`, `matplotlib`

### Installation
1. Clone or download this repository
2. Install required packages:
```bash
pip install numpy matplotlib
```
3. Run the game:
```bash
python game.py
```

## 🎯 How to Play

### Starting the Game
1. Enter your player name
2. Choose whether to load a previous game or start fresh

### Available Commands
- **take**: Pick up an item from the current room
- **move**: Move to the next room (alternates between Hall and Kitchen)
- **save**: Save your current game state
- **visualize**: Display a bar chart of your inventory
- **quit**: Exit the game

### Example Gameplay
```
Welcome to the Adventure Game!
Enter your name: Alice
Do you want to load your previous game? (y/n): n

You are in the Hall.
A large hall with a chandelier.
Items in the room: ['Key']
Your inventory: {}

What do you want to do? (take, move, save, visualize, quit): take
You took the Key.

You are in the Hall.
A large hall with a chandelier.
Items in the room: []
Your inventory: {'Key': 1}

What do you want to do? (take, move, save, visualize, quit): move

You are in the Kitchen.
A kitchen with a strange smell.
Items in the room: ['Potion']
Your inventory: {'Key': 1}
```

## 📁 Project Structure

```
adventure_game/
├── game.py          # Main game loop and engine
├── player.py        # Player class with inventory management
├── rooms.py         # Room class and room definitions
├── abs.py           # Abstract base classes (if implemented)
├── img.py           # ASCII art and visual elements (if implemented)
├── save_game.json   # Auto-generated save file
└── README.md        # This file
```

## 🏗️ Architecture

### Core Classes

#### Player Class (`player.py`)
- **Attributes**: `name`, `inventory` (dictionary)
- **Methods**:
  - `add_item(item)`: Add an item to inventory
  - `show_inventory()`: Return current inventory

#### Room Class (`rooms.py`)
- **Attributes**: `name`, `description`, `items` (list)
- **Methods**:
  - `add_item(item)`: Add item to room
  - `remove_item(item)`: Remove item from room

#### Game Functions (`game.py`)
- **save_game(player)**: Save player state to JSON
- **load_game()**: Load player state from JSON
- **visualize_inventory(inventory)**: Create bar chart of items
- **main()**: Main game loop

## 🛠️ Development

### Adding New Rooms
Create new room instances in `game.py`:
```python
room3 = Room("Library", "A quiet library filled with ancient books")
room3.add_item("Book")
room3.add_item("Scroll")
```

### Adding New Items
Items are simple strings that can be added to rooms or inventory:
```python
# In game.py, add to room
room.add_item("Magic Sword")

# Player picks up item
player.add_item("Magic Sword")
```

### Extending Game Features
- Add more rooms with complex connections
- Implement item effects and interactions
- Add NPCs and dialogue
- Create combat system
- Add puzzle mechanics

## 🐛 Troubleshooting

**"Module not found" error**
- Ensure all files are in the same directory
- Install required packages: `pip install numpy matplotlib`

**"Save file not found"**
- The save file `save_game.json` is created automatically when you save
- First save will create the file

**Visualization not working**
- Ensure matplotlib is properly installed
- Check that inventory has items before visualizing

## 🤝 Contributing
Feel free to fork this project and add new features like:
- More rooms and items
- Combat system
- Story progression
- Sound effects
- Better graphics

## 📄 License
This project is open source and available under the MIT License.

## 🎨 Future Enhancements
- [ ] Add more rooms with detailed descriptions
- [ ] Implement item combinations
- [ ] Add NPC interactions
- [ ] Create a map system
- [ ] Add sound effects
- [ ] Implement difficulty levels
- [ ] Add achievements system
