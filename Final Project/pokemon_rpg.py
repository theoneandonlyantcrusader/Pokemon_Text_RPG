# Author   : Anthony Corcoran
# Email    : anthonycorco@umass.edu
# Spire ID : 35889844

#import pygame
import csv
#import random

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

def load_data(generation):
    with open("pokemon_utf8.csv", "r", newline = '', encoding='utf-8') as file:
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

    with open("pokemon_moves.csv", "r", newline = '', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        pass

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

    def choose_starter(self, pokemon):
        print("Choose your starter: ")
        print("1: Chespin - Grass")
        print("2: Fennekin - Fire")
        print("3: Froakie - Water?")

        while True:
            try:
                choice = int(input("Enter Choice: "))

                starters = {
                    1: "Chespin",
                    2: "Fennekin",
                    3: "Froakie"
                }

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

    def initialize_game(self): # Initialize everything before game starts
        pass

    def run(self): # Start the game
        pass

    # Main menu

    # Random encounter

    # Start a battle instance

    # Catch Pokémon

    # Heal

    # View party

    # Main game loop
    pass

# ==========================================
# 6. EXECUTION
# ==========================================

#game = Game()
#game.run()