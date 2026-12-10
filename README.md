# 4 Pillars:

## Encapsulation:
- The __ before a variable. 
- It restricts direct access(makes it private) to keep it safe from accidental changes preventing errors.

## Abstraction:
- The abc
- It hides the complicated work and shows only simple features to the user.

## Inheritance
- Inherits the variables and methods from the parent class so you don't have to rewrite the code

## Polymorphism
-ALlows different classes to use the same method name.

## Example of the 4 Pillars:

``` py
from abc import ABC, abstractmethod

# 1. ABSTRACTION: A blueprint forcing every character to have an attack() button
class Character(ABC):
    def __init__(self, name):
        self.name = name
        # 2. ENCAPSULATION: Health is locked with (__)
        self.__health = 100

    # Safe method to read health
    def get_health(self):
        return self.__health

    # Safe method to change health with rules
    def take_damage(self, amount):
        self.__health -= amount
        if self.__health < 0:
            self.__health = 0

    @abstractmethod
    def attack(self):
        pass

# 3. INHERITANCE: Warrior and Mage copy name, get_health(), and take_damage()
class Warrior(Character):
    # 4. POLYMORPHISM: Same attack() name, warrior behavior
    def attack(self):
        print(f"{self.name} swings a sword!")


class Mage(Character):
    # 4. POLYMORPHISM: Same attack() name, mage behavior
    def attack(self):
        print(f"{self.name} casts a fireball!")


# Testing all 4 pillars together
hero1 = Warrior("Arthur")
hero2 = Mage("Merlin")

# Polymorphism: Same command, different actions
hero1.attack()           # Output: Arthur swings a sword!
hero2.attack()           # Output: Merlin casts a fireball!

# Encapsulation: Health stops safely at 0 instead of -50
hero1.take_damage(150)
print(hero1.get_health()) # Output: 0
```

# Magic Methods

- **init** Creates object's variable 
- **str** Without it, it prints the memory 
- **repr** For developers, to find out whats wrong 
- **add** Can add an object
- **eq** Checks if equal
- **lt** Compares objects.

## Example of Magic Methods:
``` py 
class Score:
    # 1. __init__: 
    def __init__(self, points):
        self.points = points

    # 2. __str__: 
    def __str__(self):
        return f"{self.points} pts"

    # 3. __repr__: 
    def __repr__(self):
        return f"Score(points={self.points})"

    # 4. __add__: 
    def __add__(self, other):
        return Score(self.points + other.points)

    # 5. __eq__: 
    def __eq__(self, other):
        return self.points == other.points

    # 6. __lt__: 
    def __lt__(self, other):
        return self.points < other.points


s1 = Score(10)
s2 = Score(20)

print(s1)          # __str__  -> 10 pts
print(repr(s1))    # __repr__ -> Score(points=10)
print(s1 + s2)     # __add__  -> 30 pts
print(s1 == s2)    # __eq__   -> False
print(s1 < s2)     # __lt__   -> True
```