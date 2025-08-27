# QUESTION ONE

# Base class
class Pet:
    def __init__(self, name, species, age):
        self.name = name
        self.species = species
        self.age = age
        self._mood = "neutral"  # Encapsulated attribute

    def feed(self):
        self._mood = "happy"
        return f"{self.name} is now {self._mood} after eating!"

    def play(self):
        self._mood = "excited"
        return f"{self.name} is {self._mood} after playing!"

    def get_mood(self):  # Encapsulation
        return f"{self.name}'s current mood is {self._mood}."

# Subclass: Dog
class Dog(Pet):
    def play(self):
        self._mood = "tail-wagging happy"
        return f"{self.name} fetches the ball and is {self._mood}!"

# Subclass: Cat
class Cat(Pet):
    def play(self):
        self._mood = "mildly amused"
        return f"{self.name} ignores the toy but is {self._mood} anyway."

# Example usage
buddy = Dog("Buddy", "Dog", 3)
whiskers = Cat("Whiskers", "Cat", 5)

print(buddy.feed())
print(buddy.play())
print(buddy.get_mood())

print(whiskers.feed())
print(whiskers.play())
print(whiskers.get_mood())



# QUESTION TWO

class Dog:
    def move(self):
        print("Running ")

class Car:
    def move(self):
        print("Driving ")

class Plane:
    def move(self):
        print("Flying ")

# Try 
d = Dog()
c = Car()
p = Plane()

d.move()
c.move()
p.move()