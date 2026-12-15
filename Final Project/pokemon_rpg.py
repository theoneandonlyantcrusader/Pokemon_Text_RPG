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
        self.current_hp = hp
        self.attack = attack
        self.defense = defense
        self.sp_attack = sp_attack
        self.sp_defense = sp_defense
        self.speed = speed

    def __str__(self):
        return ( # Used AI for formatting help
            f"#:              {self.national_id:<10} | Species:         {self.name}\n"
            f"Type 1:         {self.type1:<10} | Type 2:          {self.type2}\n"
            f"Health:         {self.hp:<10} | Speed:           {self.speed}\n"
            f"Attack:         {self.attack:<10} | Defense:         {self.defense}\n"
            f"Special Attack: {self.sp_attack:<10} | Special Defense: {self.sp_defense}\n"
        )

    def perform_attack(self, opponent):
        if not opponent.fainted():
            opponent.hp -= self.attack

    def fainted(self):
        return self.hp <= 0

# ==========================================
# 3. PLAYER
# ==========================================

class Player:

    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.id_number = random.randint(0, 999999) # Randomly generates a trainer id number for trainer card
        self.current_pokemon = None
        self.party = []  # Stores objects
        self.money = 0
        self.backpack = {}

    def party_names(self):
        return [p.name for p in self.party]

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
            party_names = self.party_names()
            print(party_names)

            if len(party_names) == 1:
                print("Unable to switch Pokemon at this time\n")
                break
            else:
                choice = input("Which Pokemon would you like to switch over?: ").strip().capitalize()
                if choice not in party_names:
                    print("Type the name exactly!")
                else:
                    self.current_pokemon = next(
                        p for p in self.party if p.name == choice
                    )
                    print(f"Main pokemon has been switched to {choice}\n")
                    break

    def get_stats(self):
        while True:
            party_names = self.party_names()
            print(party_names)

            if len(party_names) == 1:
                selected = next((p for p in self.party if p.name == party_names[0]), None)
                print(selected, "\n")
                break
            else:
                choice = input("Which Pokemon's stats would you like to see?: ").strip().capitalize()
                if choice not in party_names:
                    print("Try again!")
                else:
                    selected = next((p for p in self.party if p.name == choice), None)
                    print(selected, "\n")
                    break

    def has_usable_pokemon(self):
        return any(not p.fainted() for p in self.party)

    def add_item(self, item, amount):
        self.backpack[item] = self.backpack.get(item, 0) + amount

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
                print(f"Game set to generation {self.generation}\n")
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
        print("--------------")
        print("-POKEMON--RPG-")
        print("--------------\n")

        print(f"Welcome to the {self.region()} region!\n")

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
        print("--------------")
        print("--Main--Menu--")
        print("--------------\n")

        while True:
            print("1: Explore")
            print("2: Pokemon Center")
            print("3: View Party")
            print("4: View Trainer Card")
            print("5: QUIT\n")

            try: # Apparently there's something called exception propogation which keeps sending my other menu inputs
                 # back to here because it catches errors from any function called within this try statement
                choice = int(input("Choose an action: ").strip())
                print()
            except ValueError:
                print("Try again!")
                continue

            if choice not in [1, 2, 3, 4, 5]:
                print("Try again!")
            else:
                if choice == 1:
                    self.random_encounter()
                elif choice == 2:
                    self.pokemon_center()
                elif choice == 3:
                    self.view_party()
                elif choice == 4:
                    self.view_trainer_card()
                elif choice == 5:
                    self.running = False
                    break

            #except ValueError: Moving this up so it doesn't catch errors from submenus
                #print("Try again!")

    def explore(self):
        while True:
            pass

    def random_encounter(self):
        pass

    def pokemon_center(self):
        print("--------------")
        print("Pokemon-center")
        print("--------------\n")

        while True:
            print(f"Nurse Joy: Hello, {self.player.name}. How can I help you?\n")

            print("1: Heal Pokemon")
            print("2: Pokeball Store")
            print("3: Back\n")

            try:
                choice = int(input().strip())
                print()
            except ValueError:
                print("Try again!")
                continue

            if choice not in [1, 2, 3]:
                print("Try again!")
            else:
                if choice == 1:
                    self.heal_pokemon()
                elif choice == 2:
                    self.pokeball_store()
                elif choice == 3:
                    break

    def heal_pokemon(self):
        for pokemon in self.player.party:
            pokemon.current_hp = pokemon.hp
        print("Nurse Joy: All healed!")
        print("Nurse Joy: We hope to see you again!\n")

    def pokeball_store(self):
        print("--------------")
        print("--Poke--Mart--")
        print("--------------\n")

        stock = {
            "Pokeball": 200,
            "Great Ball": 600,
            "Ultra Ball": 1200,
            "Master Ball": 100000,
            "Potion": 200,
            "Super Potion": 700,
            "Max Potion": 2500
        }

        while True:
            print("Clerk: How may I help you?\n")

            for item, price in stock.items():
                print(f"{item}: ${price}")
            print()

            choice = input("Clerk: What would you like to purchase? (type 0 to leave): ").title().strip()
            print()

            if choice == "0":
                print("Clerk: Thank you! Please come again!")
                break

            if choice not in stock:
                print("Clerk: I'm sorry but we don't sell that. Is there anything else you're looking for?: ")
            else:
                if self.player.money < stock[choice]:
                    print("You don't have enough money\n")
                else:
                    while True:
                        try:
                            amount = int(input(f"Clerk: How many are you purchasing?: ").strip())
                            print()
                        except ValueError:
                            print("Try again!")
                            continue

                        confirm = input(f"Confirm purchase of {amount} {choice}? (y/n): ").lower().strip()
                        print()
                        if confirm == "n":
                            break
                        elif confirm == "y":
                            self.player.money -= stock[choice]
                            self.player.add_item(choice, amount)
                            print(f"{amount} {choice} successfully added to your backpack\n")
                            print(self.player.backpack)
                            print()

    def view_party(self):
        party_names = self.player.party_names()
        print(party_names)

        while True:
            print("1: Stats")
            print("2: Switch Pokemon")
            print("3: Back\n")

            try:
                choice = int(input("Choose an action: ").strip())
                print()
            except ValueError:
                print("Try again!")
                continue

            if choice not in [1, 2, 3]:
                print("Try again!")
            else:
                if choice == 1:
                    self.player.get_stats()
                elif choice == 2:
                    self.player.switch_pokemon()
                elif choice == 3:
                    break

    def region(self): # Each generation has a specific region in the Pokémon shows/games
        regions = {
            "I": "Kanto",
            "II": "Johto",
            "III": "Hoenn",
            "IV": "Sinnoh",
            "V": "Unova",
            "VI": "Kalos",
            "VII": "Alola",
            "VIII": "Galar",
            "IX": "Paldea"
        }
        return regions.get(self.generation)

    def view_trainer_card(self):
        names = self.player.party_names()
        names = names + ["---"] * (6 - len(names))

        print (
            f"+-------------------------+-------------------------+\n" # Used AI for formatting help
            f"| {'Trainer Card':<23} | ID No. {self.player.id_number:<16} |\n"
            f"+-------------------------+-------------------------+\n"
            f"| {self.player.name:<23} | {names[0]:<11} {names[1]:<11} |\n"
            f"| Age: {self.player.age:<18} | {names[2]:<11} {names[3]:<11} |\n"
            f"| Region: {self.region():<15} | {names[4]:<11} {names[5]:<11} |\n"
            f"+-------------------------+-------------------------+\n"
        )

# ==========================================
# 6. EXECUTION
# ==========================================

game = Game()
game.run()