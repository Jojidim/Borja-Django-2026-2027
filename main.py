# Class
class Animal:
    # Class Attributes
    # These are attributes that is shared in all class instances.
    id_counter = 1
    animals = []

    def __init__(self, name, gender, sound):   # Constructor (via Dunder Method)
        # Instance Attributes
        self.id = self.id_counter
        self.name = name
        self.gender = gender
        self.sound = sound

        Animal.id_counter += 1
        Animal.animals.append(self)
        print(f"{self.name} is created successfully.")

    # Dunder Method: Representation
    def __repr__(self):
        return self.name

    # Instance Method: The method is binded to the instance
    def speak(self):
        print(f"{self.name} says {self.sound}")

    # Class Method: The method is in the class itself
    @classmethod
    def remove(cls, id, name):
        # TODO:
        # 1. Add a checker if the given if param is valid.
        # 2. Add the actual name of the removed instance in the successful message.
        target = next((x for x in cls.animals if x.id == id), None)
        if target is None:
            print(f"Animal id {id} is not valid.")
            return
        name = target.name


        Animal.animals = [x for x in Animal.animals if x.id != id]
        print(f"Animal id {id} named {name} is removed successfully.")


# Class Instance (Class Object)
# dog1 = Animal('Browny', 'Male')
# dog2 = Animal('Blacky', 'Female')

# cat = Animal('Garfield', 'Female')

# Call the instance attribute in print
# print(dog1.name)
# print(f'{dog1.id_counter=}')

# print(dog2.name)

# print(cat.gender)
# print(f'{cat.id_counter=}')

# dog1.id_counter += 1
# Animal.id_counter += 1
# print("After incrementation.")

# print(f'{dog1.id_counter=}')
# print(f'{cat.id_counter=}')

dog1 = Animal('Browny', 'Male', 'Arp!')
dog2 = Animal('Blacky', 'Female', 'Woof!')
cat = Animal('Garfield', 'Female', 'Meow!')

print(Animal.animals)

Animal.remove(2, "")

print(Animal.animals)

# print(Animal.animals)

# dog1.speak()
# dog2.speak()
# cat.speak()

# print(f"{dog1.id}")
# print(f"{dog2.id}")
# print(f"{cat.id}")

# pets = [dog1, dog2, cat]

# print(pets)