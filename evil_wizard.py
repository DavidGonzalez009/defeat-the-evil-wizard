import random

# Base Character class

class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health

    def attack(self, opponent):
        damage = random.randint(
            self.attack_power - 5,
            self.attack_power + 5
        )

        opponent.health -= damage

        print(
            f"{self.name} attacks "
            f"{opponent.name} for {damage} damage!"
        )

    def heal(self):
        self.health += 20

        if self.health > self.max_health:
            self.health = self.max_health

        print(f"{self.name} healed to {self.health} health!")

    def display_stats(self):
        print(
            f"{self.name}'s Stats - "
            f"Health: {self.health}/{self.max_health}, "
            f"Attack Power: {self.attack_power}"
        )

# Archer class

class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=110, attack_power=30)

    def quick_shot(self, opponent):
        damage = self.attack_power * 2
        opponent.health -= damage
        print(f"{self.name} uses Quick Shot for {damage} damage!")

    def evade(self):
        print(f"{self.name} prepares to evade the next attack!")

# Warrior class

class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=25)

    def power_attack(self, opponent):
        damage = self.attack_power + 15
        opponent.health -= damage
        print(f"{self.name} uses Power Attack for {damage} damage!")

    def shield_bash(self):
        print(f"{self.name} uses Shield Bash!")

# Paladin class

class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=160, attack_power=20)

    def holy_strike(self, opponent):
        damage = self.attack_power + 20
        opponent.health -= damage
        print(f"{self.name} uses Holy Strike for {damage} damage!")

    def divine_shield(self):
        print(f"{self.name} activates Divine Shield!") 

# Mage class

class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)

    def fireball(self, opponent):
        damage = self.attack_power + 20
        opponent.health -= damage
        print(f"{self.name} casts Fireball for {damage} damage!")

    def mana_shield(self):
        print(f"{self.name} uses Mana Shield!")

# EvilWizard class

class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    def dark_spell(self, opponent):
        damage = self.attack_power + 25
        opponent.health -= damage
        print(f"{self.name} casts Dark Spell for {damage} damage!")

    def regenerate(self):
        self.health += 5

        if self.health > self.max_health:
            self.health = self.max_health

        print(
            f"{self.name} regenerates "
            f"5 health! Current health: "
            f"{self.health}"
        )

# Character Creation Function

def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer")
    print("4. Paladin")

    class_choice = input(
        "Enter the number of your class choice: "
    )

    name = input(
        "Enter your character's name: "
    )

    if class_choice == "1":
        return Warrior(name)

    elif class_choice == "2":
        return Mage(name)

    elif class_choice == "3":
        return Archer(name)

    elif class_choice == "4":
        return Paladin(name)

    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)

# Create the Player Character

player = create_character()

player.display_stats()

# Create the EvilWizard

wizard = EvilWizard("The Dark Wizard")

wizard.display_stats()

# Battle Loop

while wizard.health > 0 and player.health > 0:

    print("\n--- Your Turn ---")
    print("1. Attack")
    print("2. Use Special Ability")
    print("3. Heal")
    print("4. View Stats")

    choice = input("Choose an action: ")
    if choice == "1":
        player.attack(wizard)

    elif choice == "2":
        if isinstance(player, Warrior):
            player.power_attack(wizard)

        elif isinstance(player, Mage):
            player.fireball(wizard)

        elif isinstance(player, Archer):
            player.quick_shot(wizard)

        elif isinstance(player, Paladin):
            player.holy_strike(wizard)

        else:
            print("No special ability found.")   

    elif choice == "3":
        player.heal()

    elif choice == "4":
        player.display_stats()
        wizard.display_stats()

    else:
        print("Invalid choice.")

    if wizard.health > 0:
        wizard.regenerate()
        print("\nThe Dark Wizard attacks!")
        wizard.attack(player)  

    if player.health <= 0:
        print(f"{player.name} has been defeated!")    

# Determine the winner

if player.health <= 0:
    print("\nGAME OVER!")
    print("The Dark Wizard wins!")

elif wizard.health <= 0:
    print(f"\nCongratulations {player.name}!")
    print("You defeated The Dark Wizard!")