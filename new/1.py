from abc import ABC, abstractmethod
class Animal (ABC):
    @abstractmethod
    def make_sound(self):
        pass
class Dog (Animal):
    def make_sound(self):
        return "гав-гав"
DOG = Dog()
print(DOG.make_sound())





