from abc import ABC, abstractmethod
class Device(ABC):
    @abstractmethod
    def turn_on(self):
        pass
class Device2(Device):
    def turn_on(self):
        return "phone телефон куйду"
class Device3(Device):
    def turn_on(self):
        return "laptop ноутбук куйду"
Device2=Device2()
Device3=Device3()
print(Device2.turn_on())
print(Device3.turn_on())
