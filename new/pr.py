from abc import ABC, abstractmethod
# ABC
class Animal(ABC):

    @abstractmethod
    def make_sound(self):
        pass
# Мурас
class Dog(Animal):
    def make_sound(self):
        return "гав-гав"
dog = Dog()
print(dog.make_sound())
