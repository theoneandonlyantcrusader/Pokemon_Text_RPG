# Author   : Anthony Corcoran
# Email    : anthonycorco@umass.edu
# Spire ID : 35889844

import tracemalloc # memory tracking
import csv # data
from pathlib import Path # data
import random # move chances

# ==========================================
# 1. PREDEFINED GAME DATA
# ==========================================

# Pokémon species dictionary
POKEDEX = {}

# Type effectiveness
TYPE_CHART = {}

# Pokemon moves_set
MOVE_SET = {}

# Move dictionary
MOVE_DATA = {}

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

                    for column in reader.fieldnames: # originally hard coded, switched to this for less code
                        if column.startswith("against_"):
                            TYPE_CHART[dex_number][column] = float(row[column])
    except FileNotFoundError:
        print("File Not Found")

def load_movesets():
    try:
        with open(DATA / "pokemon_moves.csv", "r", newline = '', encoding='utf-8') as file:
            reader = csv.DictReader(file)

            for row in reader:
                dex_number = int(row['national_number'])
                move_id = int(row['move_id'])
                method = row['method']
                level = row['level']
                # less memory usage, heavy filtering
                if dex_number in POKEDEX and method == 'Level up':  # MOVE_SET = {
                    if dex_number not in MOVE_SET:                  #   dex_number: {
                        MOVE_SET[dex_number] = {}                   #       move_id: level
                                                                    #   }
                    MOVE_SET[dex_number][move_id] = int(level)      # }

    except FileNotFoundError:
        print("File Not Found")

def load_move_data():
    required_moves = set() # filter what moves are necessary and avoid accidentally using national_number as move_id

    for moves in MOVE_SET.values():
        for move_id in moves:
            required_moves.add(move_id)

    try:
        with open(DATA / "moves.csv", "r", newline = '', encoding='utf-8') as file:
            reader = csv.DictReader(file)

            for row in reader:
                move_id = int(row['move_id'])

                if move_id in required_moves:

                    MOVE_DATA[move_id] = {
                        'move_name': row['name'],
                        'damage_class': row['damage_class'],
                        'power': row['power'],
                        'accuracy': row['accuracy'],
                        'priority': row['priority'],
                        'target': row['target'],
                        'effect_chance': row['effect_chance'],
                        'ailment': row['ailment'],
                        'ailment_chance': row['ailment_chance'],
                        'healing': row['healing'],
                        'stat_chance': row['stat_chance'],
                        'min_turns': row['min_turns'],
                        'max_turns': row['max_turns']
                    }

    except FileNotFoundError:
        print("File Not Found")

# ==========================================
# 2. POKEMON
# ==========================================

class Pokemon:

    def __init__(self, national_id, name, type1, type2, hp, attack, defense, sp_attack, sp_defense, speed):
        self.national_id = national_id
        self.name = name
        self.type1 = type1
        self.type2 = type2
        self.hp = hp
        self.attack = attack
        self.defense = defense
        self.sp_attack = sp_attack
        self.sp_defense = sp_defense
        self.speed = speed

    def __str__(self):
        return (f"#: {self.national_id} | Species: {self.name}\n"
                f"Type 1: {self.type1} | Type 2: {self.type2}\n"
                f"Health: {self.hp} | Speed: {self.speed}\n"
                f"Attack: {self.attack} | Defense: {self.defense}\n"
                f"Special Attack: {self.sp_attack} | Special Defense: {self.sp_defense}\n")

    def attack(self, opponent):
        if not opponent.fainted():
            opponent.hp -= self.attack

    def fainted(self):
        if self.hp <= 0:
            return True
        else:
            return False

# ==========================================
# 3. PLAYER
# ==========================================

class Player:

    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.id_number = None
        self.party = [] # Stores objects
        self.current_pokemon = None

    def choose_starter(self, generation):
        gen = STARTERS[generation]

        starters = {
            1: f"{POKEDEX[gen[0]]['name']}",
            2: f"{POKEDEX[gen[1]]['name']}",
            3: f"{POKEDEX[gen[2]]['name']}"
        }

        print("Choose your starter: ")
        print(f"1: {starters[1]} - Grass")
        print(f"2: {starters[2]} - Fire")
        print(f"3: {starters[3]} - Water")
        print()

        while True:
            try:
                choice = int(input("Enter Choice: "))

                if choice not in starters:
                    print("Invalid Choice: Try Again")
                else:
                    print(f"You chose {starters[choice]}")
                    break

            except ValueError:
                print("Please type a valid number")

        dex = STARTERS[generation][choice - 1] # Retrieving national_number from STARTERS
        pokemon = POKEDEX[dex]

        starter = Pokemon(dex, **pokemon)
        self.add_pokemon(starter)

    def add_pokemon(self, pokemon):
        self.party.append(pokemon)
        print(f"{pokemon.name} has been added to your party \n")

        if self.current_pokemon is None:
            self.current_pokemon = pokemon

    def switch_pokemon(self):
        while True:
            party_names = [p.name for p in self.party]
            print(party_names, "\n") # Finding names in the objects

            choice = input("Which Pokemon would you like to switch over?: ").capitalize()
            if choice not in party_names:
                print("Type the name exactly!")
            else:
                self.current_pokemon = choice
                break

    def get_stats(self):
        while True:
            party_names = [p.name for p in self.party]
            print(party_names, "\n") # Finding names in the objects

            choice = input("Which Pokemon's stats would you like to see?: ").capitalize()
            if choice not in party_names:
                print("Try again!")
            else:
                selected = next((p for p in self.party if p.name == choice), None)
                print(selected)
                break

    def has_usable_pokemon(self):
        for p in self.party:
            if all(p.fainted()):
                return False
        return None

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
        rn = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
        print(rn)

        while True:
            self.generation = input("Choose a generation from I to IX: ").strip().upper()
            if self.generation not in rn:
                print("Invalid option")
            else:
                print(f"Game set to generation {self.generation}")
                break
        return self.generation

    def initialize_game(self): # Initialize everything before game starts
        # tracemalloc.start()
        load_pokemon(self.generation)
        load_movesets()
        load_move_data()

        current, peak = tracemalloc.get_traced_memory()

        # print(f"Current memory: {current / 1024 ** 2:.2f} MB")
        # print(f"Peak memory: {peak / 1024 ** 2:.2f} MB")

        # tracemalloc.stop()
        name = input("Enter your name: ")
        age = int(input("Enter your age: "))

        if age < 10: # Random addition: in the world of Pokémon, you have to be 10 or older to be a trainer
            print(f"You're not old enough to be a trainer. Come back in {10 - age} year(s)")
            self.running = False
        else:
            self.player = Player(name, age)
            self.player.choose_starter(self.generation)

    def run(self): # Start the game and game loop
        self.choose_generation()
        self.initialize_game()
        
        while self.running:
            self.main_menu()
    
    def main_menu(self):
        while True:
            print("1: Explore")
            print("2: Pokemon Center")
            print("3: View Party")
            print("4: View Trainer Card")
            print("5: QUIT")
            print()

            try:
                choice = int(input("Choose an action: ").strip())
                print()

                if choice not in [1, 2, 3, 4]:
                    print("Try again!")
                else:
                    if choice == 1:
                        self.random_encounter()
                    elif choice == 2:
                        self.pokemon_center_menu()
                    elif choice == 3:
                        self.view_party()
                    elif choice == 4:
                        self.view_trainer_card()
                    elif choice == 5:
                        self.running = False
                        break

            except ValueError:
                print("Try again!")
                    
    def random_encounter(self):
        pass

    def pokemon_center_menu(self):
        pass

    def view_trainer_card(self):
        pass

    def view_party(self):
        while True:
            party_names = [p.name for p in self.player.party]
            print(party_names, "\n")

            print("1: Stats")
            print("2: Switch Pokemon")
            print("3: Back")
            print()

            try:
                choice = int(input("Choose an action: ").strip())
                print()

                if choice not in [1, 2, 3]:
                    print("Try again!")
                else:
                    if choice == 1:
                        self.player.get_stats()
                    elif choice == 2:
                        self.player.switch_pokemon()
                    elif choice == 3:
                        break

            except ValueError:
                print("Try again!")

# ==========================================
# 6. EXECUTION
# ==========================================

game = Game()
game.run()