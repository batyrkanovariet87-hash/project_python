class Dog:
    def speak(self):
        return("гав")
class Cat:
    def speak(self):
        return("мяу")
animals = [Dog(), Cat()]
for animal in animals:
    print(animal.speak())

