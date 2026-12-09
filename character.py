class Character:
    def __init__(self, name, role, attack_power):
        self.name = name
        self.role = role
        self.attack_power = attack_power
        self.health = 100
        self.potions = 2

    def show_info(self):
        print(f"Name: {self.name}")
        print(f"Role: {self.role}")
        print(f"Health: {self.health}/100")
        print(f"Attack Power: {self.attack_power}/50")
        print(f"Potions: {self.potions}")

    def attack(self, target):
        if target.health == 0:
            print("Attack cannot happen: Target has no health already")
        elif self.health == 0:
            print("Attack cannot happen: You have no health currently")
        else:
            target.health -= self.attack_power
            if target.health <= 0:
                target.health = 0
            if target.health == 0:
                print(f"{self.name} has KNOCKED OUT {target.name}.")
            else:
                print(f"{self.name} attacked {target.name}. {target.name} now has {target.health} health left.")

    def use_potion(self):
        if self.health == 0 or self.health == 100 or self.potions == 0:
            print(f"No can do {self.name}. You either have no health, full health, or no potions")
            print(f"Here is what you have: {self.health} health and {self.potions} potions left.")
        else: 
            self.potions -= 1
            if self.health <= 75:
                self.health += 25
            else: 
                self.health = 100
            print(f"{self.name} now has {self.health} hp. You have {self.potions} potions remaining.")

    def train(self):
        if self.health == 0:
            print("You need to rest before training")
        elif self.attack_power >= 45:
            self.attack_power = 50
            print("Successful training seesion. You have max attack power now.")
        else: 
            self.attack_power += 5
            print(f"Successful training session. {self.name} now has {self.attack_power} attack power.")


    def rest(self):
        if self.health == 100:
            print("You already have full health, go do something else.")
        elif self.health >= 70:
            self.health = 100
            print(f"Good nap, you now have full health.")
        else:
            self.health += 30
            print(f"Good nap, you now have {self.health} health.")

    def change_name(self, new_name):
        pass