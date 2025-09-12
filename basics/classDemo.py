# A simple class definition
class Dog:
    def __init__(self, name, age):
        # Attributes (data stored in the class)
        self.name = name
        self.age = age

    # Method (a function inside a class)
    def bark(self):
        return f"{self.name} says Woof!"

    # Another method
    def birthday(self):
        self.age += 1
        return f"Happy Birthday {self.name}, you are now {self.age} years old!"

# Using the class
busky = Dog("Buddy", 3)

print(busky.bark())          # Call a method
print(busky.birthday())      # Call another method
print(busky.age)             # Access an attribute

busky.bark()