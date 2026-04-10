from abc import ABC, abstractmethod
class Employee (ABC):
    @abstractmethod
    def work(self):
        pass
class Maneger(Employee):
    def work(self):
        return "башкарууда"
class Develooper(Employee):
    def work(self):
        return "код жазууда"
Maneger = Maneger()
Develooper = Develooper()
print(Maneger.work())
print(Develooper.work())