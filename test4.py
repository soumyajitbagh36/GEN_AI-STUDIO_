class Dog:
    species = "Canine"
    def __init__(self, name, age):
        self.name = name # Instance attribute
        self.age = age # Instance attribute


dog1 = Dog("Buddy", 3)
dog2 = Dog("Charlie", 5)

print(dog1.name,dog1.age,dog1.species)
print(dog2.name,dog2.age,dog2.species)
print(Dog.species)
