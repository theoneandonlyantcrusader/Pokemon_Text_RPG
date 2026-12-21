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

def load_pokemon(generation): # Loading Pokémon from "pokemon_utf8.csv" but only loads those from the chosen generation to save space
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

def load_movesets(): # Loads moveset information from "pokemon_moves.csv"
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

def load_move_data(): # Loads data from "moves.csv" for each move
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
                        'type': row['type'],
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

class Pokemon: # Has everything about a Pokémon

    def __init__(self, national_id, name, type1, type2, hp, attack, defense, sp_attack, sp_defense, speed):
        self.level = 5
        self.exp = 0

        self.national_id = national_id
        self.name = name
        self.type1 = type1
        self.type2 = type2

        self.moves = {}
        self.move_set()

        self.base_hp = hp
        self.hp = self.calculate_hp()
        self.current_hp = self.hp

        self.base_attack = attack
        self.attack = self.calculate_stat(self.base_attack)

        self.base_defense = defense
        self.defense = self.calculate_stat(self.base_defense)

        self.base_sp_attack = sp_attack
        self.sp_attack = self.calculate_stat(self.base_sp_attack)

        self.base_sp_defense = sp_defense
        self.sp_defense = self.calculate_stat(self.base_sp_defense)

        self.base_speed = speed
        self.speed = self.calculate_stat(self.base_speed)

    def __str__(self):
        return ( # Used AI for formatting help
            f"#:              {self.national_id:<10} | Species:         {self.name}\n"
            f"Type 1:         {self.type1:<10} | Type 2:          {self.type2}\n"
            f"Health:         {self.hp:<10} | Speed:           {self.speed}\n"
            f"Attack:         {self.attack:<10} | Defense:         {self.defense}\n"
            f"Special Attack: {self.sp_attack:<10} | Special Defense: {self.sp_defense}\n"
        )

    def move_set(self):
        self.moves = {}

        for move_id, level in MOVE_SET[self.national_id].items():
            if level <= self.level:
                self.moves[move_id] = MOVE_DATA[move_id]

    def calculate_hp(self): # Increasing stats based on level and base stat
        return (2 * self.base_hp * self.level) // 100 + self.level + 10

    def calculate_stat(self, base): # All other stats besides HP
        return (2 * base * self.level) // 100 + 5

    def recalculate_stats(self, old_hp):
        self.hp = self.calculate_hp()
        if self.current_hp > 0:
            self.current_hp += self.hp - old_hp

        self.attack = self.calculate_stat(self.base_attack)
        self.defense = self.calculate_stat(self.base_defense)
        self.sp_attack = self.calculate_stat(self.base_sp_attack)
        self.sp_defense = self.calculate_stat(self.base_sp_defense)
        self.speed = self.calculate_stat(self.base_speed)

    def exp_threshold(self): # EXP required to level up
        return (self.level + 1) ** 3

    def exp_remaining(self): # EXP remaining until next level
        return self.exp_threshold() - self.exp

    def gain_exp(self, amount): # When defeating an opponent, an amount of exp is given
        self.exp += amount

        while self.level < 100 and self.exp >= self.exp_threshold():
            self.level_up()

    def level_up(self):
        old_hp = self.hp
        self.level += 1

        self.recalculate_stats(old_hp) # Recalculates so current hp stays proportional to max hp

    def take_damage(self, damage):
        self.current_hp = max(0, self.current_hp - damage) # max so hp doesn't go below 0

    def heal(self, amount):
        self.current_hp = min(self.hp, self.current_hp + amount) # min so you can't heal above max health

    def fainted(self):
        return self.current_hp <= 0

# ==========================================
# 3. PLAYER
# ==========================================

class Player: # Everything about a player including items and Pokémon on hand

    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.id_number = random.randint(0, 999999) # Randomly generates a trainer id number for trainer card
        self.current_pokemon = None
        self.party = []  # Stores objects
        self.money = 0
        self.backpack = {
            'Pokeball': 3
        }

    def party_names(self):
        return [p.name for p in self.party]

    def choose_starter(self, generation): # Runs before the game fully begins to have at least one on hand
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

    def view_moveset(self): # See moveset and each move's information
        while True:
            party_names = self.party_names()
            print(party_names)

            if len(party_names) == 1:
                f"|   Move   |   Type   |   Class   |   Power   |   Acc   |"
                f"---------------------------------------------------------------"
                for move in self.party[0].moves.values():
                    print(
                        f"| {move['move_name']:<18} "
                        f"| {move['type']:<10} "
                        f"| {move['damage_class']:<10} "
                        f"| {move['power']:>5} "
                        f"| {move['accuracy']:>5} |\n"
                    )
                break
            else:
                choice = input("Which Pokemon's moveset would you like to view?: ")
                if choice not in party_names:
                    print("Type the name exactly!")
                else:
                    for pokemon in self.party:
                        if choice == pokemon.name:
                            f"|   Move   |   Type   |   Class   |   Power   |   Acc   |"
                            f"---------------------------------------------------------------"
                            for move in pokemon.moves.values():
                                print(
                                    f"| {move['move_name']:<18} "
                                    f"| {move['type']:<10} "
                                    f"| {move['damage_class']:<10} "
                                    f"| {move['power']:>5} "
                                    f"| {move['accuracy']:>5} |\n"
                                )

    def switch_pokemon(self):
        while True:
            party_names = self.party_names()
            print(party_names)

            if len(party_names) == 1: # Can't switch if you have only one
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

    def get_stats(self): # Gets stats of a Pokémon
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

    def has_usable_pokemon(self): # Checks if there are more Pokémon left to fight
        return any(not p.fainted() for p in self.party)

    def add_item(self, item, amount):
        self.backpack[item] = self.backpack.get(item, 0) + amount

# ==========================================
# 4. BATTLE
# ==========================================

class Battle:
    def __init__(self, player, opponent_party, trainer_battle=False):
        self.player = player
        self.opponent_party = opponent_party

        self.player_pokemon = self.player.current_pokemon
        #self.opponent_pokemon = self.opponent_party[0]

        self.trainer_battle = trainer_battle
        self.running = True
        self.turn = 0

    def run(self):
        while self.running:
            self.display_battle()
            self.battle_menu()

    def display_battle(self):
        pass

    def battle_menu(self):
        while True:
            print(
                f"\nWhat will {self.player_pokemon.name} do?: \n" # Used AI for formatting help
                "+-----------------+-----------------+\n"
                "| 1. FIGHT        | 2. BAG          |\n"
                "| 3. POKÉMON      | 4. RUN          |\n"
                "+-----------------+-----------------+"
            )
            try:
                choice = int(input("Select an action: ").strip())
            except ValueError:
                print("Please type a valid number")
                continue

            if choice not in [1, 2, 3, 4]:
                print("Try again!")
            elif choice == 1:
                self.choose_move()
            elif choice == 2:
                self.open_bag()
            elif choice == 3:
                self.view_pokemon()
            elif choice == 4:
                self.run_away()

    def choose_move(self): # If 1
        f"\nWhat will {self.player_pokemon.name} do?: \n"  # Used AI for formatting help
        f"|   Move   |   Type   |   Class   |   Power   |   Acc   |"
        f"---------------------------------------------------------------"
        for move in self.player.moves.values():
            print(
                f"| {move['move_name']:<18} "
                f"| {move['type']:<10} "
                f"| {move['damage_class']:<10} "
                f"| {move['power']:>5} "
                f"| {move['accuracy']:>5} |\n"
            )

    def open_bag(self): # If 2
        bag = self.player.backpack
        for item, amount in bag.items():
            print(f"{item}: {amount}")

        while True:
            choice = input("Which item would you like to use? (type 0 to go back): ").title().strip()

            if choice == "0":
                break

            if choice not in bag:
                print("Try again!")
            else: # I need to separate poke balls and potions
                pass

    def view_pokemon(self): # If 3
        party = self.player.party_names()
        print(party)

    def run_away(self): # If 4
        pass

    def turn_order(self):
        pass

    def execute_move(self):
        pass

    def calculate_damage(self):
        pass

    def accuracy_check(self):
        pass

    def check_fainted(self):
        pass

    def switch_pokemon(self):
        pass

    def catch_pokemon(self):
        pass

    def apply_status(self):
        pass

    def status_check(self):
        pass

    def battle_rewards(self):
        pass

# ==========================================
# 5. GAME
# ==========================================

class Game: # Game loop and running functions and menus

    def __init__(self):
        self.generation = None
        self.player = None
        self.running = True

    def choose_generation(self): # Runs first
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
        # tracemalloc.start() # Check memory usage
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

        while True:
            name = input("Enter your name: ")

            try:
                age = int(input("Enter your age (Trainers must be 10 or older): "))
            except ValueError:
                print("Please type a valid number")
                continue

            if age < 10: # Random addition: in the world of Pokémon, you have to be 10 or older to be a trainer
                print(f"You're not old enough to be a trainer. Come back in {10 - age} year(s)")
                self.running = False
                break
            else:
                self.player = Player(name, age)
                self.player.choose_starter(self.generation)
                break

    def run(self): # Start the game and game loop
        self.choose_generation() # First thing to run
        self.initialize_game()
        
        while self.running:
            self.main_menu()
    
    def main_menu(self): # You see this menu the most throughout the game
        print("--------------")
        print("--Main--Menu--")
        print("--------------\n")

        while True:
            print("1: Explore")
            print("2: Pokemon Center")
            print("3: View Party")
            print("4: View Bag")
            print("5: View Trainer Card")
            print("6: View PokeDex (all pokemon)")
            print("0: QUIT\n")

            try: # Apparently there's something called exception propogation which keeps sending my other menu inputs
                 # back to here because it catches errors from any function called within this try statement
                choice = int(input("Choose an action: ").strip())
                print()
            except ValueError:
                print("Please type a valid number")
                continue

            if choice not in [1, 2, 3, 4, 5, 6, 0]:
                print("Try again!")
            else:
                if choice == 1:
                    self.explore()
                elif choice == 2:
                    self.pokemon_center()
                elif choice == 3:
                    self.view_party()
                elif choice == 4:
                    self.view_bag()
                elif choice == 5:
                    self.view_trainer_card()
                elif choice == 6:
                    for dex in POKEDEX:
                        print(POKEDEX[dex])
                elif choice == 0:
                    self.running = False
                    break

            #except ValueError: Moving this up so it doesn't catch errors from submenus
                #print("Try again!")

    def explore(self):
        while True:
            print("1: Battle a wild Pokemon")
            print("2: Battle a random trainer")
            print("3: Battle a gym leader")
            print("0: Back\n")

            try:
                choice = int(input("What will you do?"))
            except ValueError:
                print("Please type a valid number")
                continue

            if choice not in [1, 2, 3, 0]:
                print("Try again!")
            elif choice == 1:
                self.random_encounter()
            elif choice == 2:
                self.trainer_encounter()
            elif choice == 3:
                self.gym_encounter()
            elif choice == 0:
                break

    def random_encounter(self):
        battle = Battle(self.player, self.player)
        battle.battle_menu()

    def trainer_encounter(self):
        pass

    def gym_encounter(self):
        pass

    def pokemon_center(self): # Center's main menu
        print("--------------")
        print("Pokemon-center")
        print("--------------\n")

        while True:
            print(f"Nurse Joy: Hello, {self.player.name}. How can I help you?\n")

            print("1: Heal Pokemon")
            print("2: Pokeball Store")
            print("0: Back\n")

            try:
                choice = int(input().strip())
                print()
            except ValueError:
                print("Please type a valid number")
                continue

            if choice not in [1, 2, 0]:
                print("Try again!")
            else:
                if choice == 1:
                    self.heal_pokemon()
                elif choice == 2:
                    self.pokeball_store()
                elif choice == 0:
                    break

    def heal_pokemon(self): # Heals all Pokémon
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
                            print("Please type a valid number")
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

    def view_party(self): # See your Pokémon on hand
        party_names = self.player.party_names()
        print(party_names)

        while True:
            print("1: Stats")
            print("2: Switch Pokemon")
            print("3: View Movesets")
            print("0: Back\n")

            try:
                choice = int(input("Choose an action: ").strip())
                print()
            except ValueError:
                print("Please type a valid number")
                continue

            if choice not in [1, 2, 3, 0]:
                print("Try again!")
            else:
                if choice == 1:
                    self.player.get_stats()
                elif choice == 2:
                    self.player.switch_pokemon()
                elif choice == 3:
                    self.player.view_moveset()
                elif choice == 0:
                    break

    def view_bag(self):
        print(self.player.backpack, "\n")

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

    def view_trainer_card(self): # Fun addition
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