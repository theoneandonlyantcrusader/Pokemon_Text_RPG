# Author   : Anthony Corcoran
# Email    : anthonycorco@umass.edu
# Spire ID : 35889844

import pygame
import csv
import random

# ==========================================
# 1. PREDEFINED GAME DATA
# ==========================================

# Pokémon species dictionary
POKEDEX = {}
STAT_COLUMNS = {
    "name": "english_name",
    "generation": "gen",
    "type1": "primary_type",
    "type2": "secondary_type",
    "hp": "hp",
    "attack": "attack",
    "defense": "defense",
    "sp_attack": "sp_attack",
    "sp_defense": "sp_defense",
    "speed": "speed"
}

INTEGER_COLUMNS = {
    "hp", "attack", "defense",
    "sp_attack", "sp_defense", "speed"
}

# Type effectiveness
TYPE_CHART = {}

# Move dictionary
MOVE_DATA = {}

with open("pokemon_utf8.csv", "r", newline = '', encoding='utf-8') as file:
    reader = csv.DictReader(file)

    for row in reader:
        dex_number = int(row['national_number'])

        pokemon_data = {}
        for key, column in STAT_COLUMNS.items():
            value = row[column]

            if key in INTEGER_COLUMNS:
                value = int(value)

            elif key == "type2" and value == "":
                value = None

            pokemon_data[key] = value

        POKEDEX[dex_number] = pokemon_data

    print(POKEDEX[25])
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

        # Player Pokemon

        # Opponent Pokemon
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

        # Initialize player

        # Initialize game
        pass
    # Start game

    # Main menu

    # Random encounter

    # Start a battle instance

    # Catch Pokemon

    # Heal

    # View party

    # Main game loop
    pass

# ==========================================
# 6. EXECUTION
# ==========================================

#game = Game()
#game.run()