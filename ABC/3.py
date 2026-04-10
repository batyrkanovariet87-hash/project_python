from abc import ABC, abstractmethod
class Aimal(ABC):
    @abstractmethod
    def sound(self):
        pass
class Dog(Aimal):
    def sound(self):
        return "гав-гав"
class Cat(Aimal):
    def sound(self):
        return "мяу-мяу"
Dog = Dog()
Cat = Cat()
print(Dog.sound())
print(Cat.sound())

