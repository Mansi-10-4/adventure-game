class Player:
    def __init__(self, name):
        self.name = name
        self.inventory = {}  # Mutable data structure (dictionary)

    def add_item(self, item):
        if item in self.inventory:
            self.inventory[item] += 1
        else:
            self.inventory[item] = 1

    def show_inventory(self):
        return self.inventory

    def __str__(self):
        return f"Player: {self.name}, Inventory: {self.inventory}"