# Author   : Anthony Corcoran
# Email    : anthonycorco@umass.edu
# Spire ID : 35889844

import csv
from pathlib import Path
import random

# ==========================================
# 1. PREDEFINED GAME DATA
# ==========================================

# Pokémon species dictionary
POKEDEX = {}

# Type effectiveness
TYPE_CHART = {}

# Move dictionary
MOVE_DATA = {}

# Pokemon moves_set
MOVE_SET = {}

STARTERS = {
    "I": [1, 4, 7],
    "II": [152, 155, 158],
    "III": [252, 255, 258],
    "IV": [387, 390, 393],
    "V": [495, 498, 501],
    "VI": [650, 653, 656],
    "VII": [722, 725, 728],
    "VIII": [810, 813, 816],
    "IX": [906, 909, 912]
}

DATA = Path(__file__).resolve().parent / "Data"

def load_pokemon(generation):
    try:
        with open(DATA / "pokemon_utf8.csv", "r", newline = '', encoding='utf-8') as file:
            reader = csv.DictReader(file)

            for row in reader:
                if row['gen'] == generation:
                    dex_number = int(row['national_number'])

                    POKEDEX[dex_number] = {
                        'name': row['english_name'],
                        'gen': row['gen'],
                        'type1': row['primary_type'],
                        'type2': row['secondary_type'],
                        'hp': int(row['hp']),
                        'attack': int(row['attack']),
                        'defense': int(row['defense']),
                        'sp_attack': int(row['sp_attack']),
                        'sp_defense': int(row['sp_defense']),
                        'speed': int(row['speed'])
                    }

                    TYPE_CHART[dex_number] = {}

                    for column in reader.fieldnames:
                        if column.startswith("against_"):
                            TYPE_CHART[dex_number][column] = float(row[column])
    except FileNotFoundError:
        print("File Not Found")

def load_movesets(generation):
    try:
        with open(DATA / "pokemon_moves.csv", "r", newline = '', encoding='utf-8') as file:
            reader = csv.DictReader(file)
    except FileNotFoundError:
        print("File Not Found")

def load_move_data(generation):
    try:
        with open(DATA / "moves.csv", "r", newline = '', encoding='utf-8') as file:
            reader = csv.DictReader(file)
    except FileNotFoundError:
        print("File Not Found")

# ==========================================
# 2. POKEMON
# ==========================================

class Pokemon:

    def __init__(self, pokemon, hp, current_hp, damage, speed, moves):
        self.pokemon = pokemon
        self.hp = hp
        self.current_hp = current_hp
        self.damage = damage
        self.speed = speed
        self.moves = moves

    def attack(self, opponent):
        if not opponent.fainted():
            opponent.hp -= self.damage

    def fainted(self):
        if self.hp <= 0:
            return True
        else:
            return False

# ==========================================
# 3. PLAYER
# ==========================================

class Player:

    def __init__(self, name):
        self.name = name
        self.party = []
        self.current_pokemon = None

    def choose_starter(self, generation):
        gen = STARTERS[generation]
        starters = {
            1: f"{gen[0]}",
            2: f"{gen[1]}",
            3: f"{gen[2]}"
        }

        print("Choose your starter: ")
        print(f"1: {gen[0]} - Grass")
        print(f"2: {gen[1]} - Fire")
        print(f"3: {gen[2]} - Water?")

        while True:
            try:
                choice = int(input("Enter Choice: "))

                if choice not in starters:
                    print("Invalid Choice: Try Again")
                else:
                    break

            except ValueError:
                print("Invalid Input")

        chosen_species = starters[choice]
        pokemon = POKEDEX[chosen_species]

        starter = Pokemon(chosen_species, **pokemon)
        self.add_pokemon(starter)

    def add_pokemon(self, pokemon):
        self.party.append(pokemon)

        if self.current_pokemon is None:
            self.current_pokemon = pokemon

    def switch_pokemon(self, pokemon):
        print(self.party)

    def has_usable_pokemon(self):
        pass

# ==========================================
# 4. BATTLE
# ==========================================

class Battle:
    def __init__(self):

        # Player Pokémon

        # Opponent Pokémon
        pass
    # Battle loop

    # Who attacks first and turns

    # Calculate damage

    # Check type effectiveness

    # Choose player move

    # Choose enemy move

    # Try catch

    # Determine winner
    pass

# ==========================================
# 5. GAME
# ==========================================

class Game:

    def __init__(self):
        self.generation = None
        self.player = None
        self.running = True

    def choose_generation(self):
        rn = {"I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"}

        while True:
            self.generation = input("Choose a generation from I to IX: ").strip().upper()
            if self.generation not in rn:
                print("Invalid option")
            else:
                print(f"Game set to generation {self.generation}")
                break
        return self.generation

    def initialize_game(self): # Initialize everything before game starts
        load_pokemon(self.generation)
        load_movesets(self.generation)
        load_move_data(self.generation)
        
        name = input("Enter your name: ")
        self.player = Player(name)
        
        self.choose_starter(self.generation)

    def run(self): # Start the game and game loop
        self.choose_generation()
        self.initialize_game()
        
        while self.running:
            self.main_menu()
    
    def main_menu(self):
        print("1: Explore")
        print("2: Heal Pokemon")
        print("3: View Party")
        
        while True:
            choice = int(input("Choose an action: ")).strip()
            
            if choice not in [1, 2, 3]:
                print("Try again!")
            else:
                if choice == 1:
                    self.random_encounter()
                elif choice == 2:
                    self.heal_pokemon()
                elif choice == 3:
                    self.view_party()
                    
    def random_encounter(self):
        pass

    def heal_pokemon(self):
        pass
        
    def view_party(self):
        pass

# ==========================================
# 6. EXECUTION
# ==========================================

game = Game()
game.run()