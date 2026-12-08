# Author   : Anthony Corcoran
# Email    : anthonycorco@umass.edu
# Spire ID : 35889844

import random

# ==========================================
# 1. PREDEFINED GAME DATA
# ==========================================

# Pokémon species dictionary
POKEDEX = {
    # STARTERS
    "Chespin": {
        "type": ["Grass"],
        "category": "starter",
        "stats": {
            "HP": 45,
            "Damage": 12,
            "Speed": 8
        },
        "moves": ["Tackle", "Vine Whip", "Razor Leaf"]
    },

    "Fennekin": {
        "type": ["Fire"],
        "category": "starter",
        "stats": {
            "HP": 35,
            "Damage": 15,
            "Speed": 12
        },
        "moves": ["Scratch", "Ember", "Psybeam"]
    },

    "Froakie": {
        "type": ["Water"],
        "category": "starter",
        "stats": {
            "HP": 38,
            "Damage": 13,
            "Speed": 16
        },
        "moves": ["Pound", "Bubble", "Water Pulse"]
    },

    # COMMON ENCOUNTERS
    "Pikachu": {
        "type": ["Electric"],
        "category": "common",
        "stats": {
            "HP": 32,
            "Damage": 14,
            "Speed": 20
        },
        "moves": ["Quick Attack", "Thunder Shock", "Electro Ball"]
    },

    "Pancham": {
        "type": ["Fighting"],
        "category": "common",
        "stats": {
            "HP": 55,
            "Damage": 18,
            "Speed": 9
        },
        "moves": ["Tackle", "Arm Thrust", "Bite"]
    },

    # INTERMEDIATE ENCOUNTERS
    "Honedge": {
        "type": ["Steel", "Ghost"],
        "category": "intermediate",
        "stats": {
            "HP": 48,
            "Damage": 17,
            "Speed": 6
        },
        "moves": ["Tackle", "Shadow Sneak", "Iron Head"]
    }
}

# Type effectiveness
TYPE_CHART = {
    "Grass": {
        "Water": 2,
        "Fire": 0.5
    },

    "Fire": {
        "Grass": 2,
        "Water": 0.5
    },

    "Water": {
        "Fire": 2,
        "Grass": 0.5
    },

    "Electric": {
        "Water": 2
    },

    "Fighting": {
        "Normal": 2
    },

    "Ghost": {
        "Psychic": 2
    }
}

# Move dictionary
MOVE_DATA = {
    # NORMAL
    "Tackle": {
        "type": "Normal",
        "power": 1.0
    },
    "Scratch": {
        "type": "Normal",
        "power": 1.0
    },
    "Pound": {
        "type": "Normal",
        "power": 1.0
    },
    "Quick Attack": {
        "type": "Normal",
        "power": 1.0
    },

    # GRASS
    "Vine Whip": {
        "type": "Grass",
        "power": 1.2
    },
    "Razor Leaf": {
        "type": "Grass",
        "power": 1.5
    },

    # FIRE
    "Ember": {
        "type": "Fire",
        "power": 1.3
    },

    # PSYCHIC
    "Psybeam": {
        "type": "Psychic",
        "power": 1.4
    },

    # WATER
    "Bubble": {
        "type": "Water",
        "power": 1.0
    },
    "Water Pulse": {
        "type": "Water",
        "power": 1.5
    },

    # ELECTRIC
    "Thunder Shock": {
        "type": "Electric",
        "power": 1.2
    },
    "Electro Ball": {
        "type": "Electric",
        "power": 1.5
    },

    # FIGHTING
    "Arm Thrust": {
        "type": "Fighting",
        "power": 1.2
    },

    # DARK
    "Bite": {
        "type": "Dark",
        "power": 1.4
    },

    # GHOST
    "Shadow Sneak": {
        "type": "Ghost",
        "power": 1.2
    },

    # STEEL
    "Iron Head": {
        "type": "Steel",
        "power": 1.6
    }
}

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
        f

    def has_usable_pokemon(self):


# ==========================================
# 4. BATTLE
# ==========================================

class Battle:
    def __init__(self):

        # Player Pokemon

        # Opponent Pokemon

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

game = Game()
game.run()