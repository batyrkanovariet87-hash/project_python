from abc import ABC, abstractmethod
class Food(ABC):
    @abstractmethod
    def cook(self):
        pass
class Cook(Food):
    def cook(self):
        return "pizza пица даярданууда"
class Cook2(Food):
    def cook(self):
        return "soup шорпо бышууда"
Cook=Cook()
Cook2=Cook2()
print(Cook.cook())
print(Cook2.cook())


