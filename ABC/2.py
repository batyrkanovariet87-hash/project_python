from abc import ABC, abstractmethod
class Transport(ABC):
    @abstractmethod
    def move(self):
        pass
class Car (Transport):
    def move(self):
       return "унаа журуп атат "
class Bike(Transport):
    def move(self):
        return "велосипед журурп атат"
Car().move()
Bike().move()
print(Car().move())
print(Bike().move())

