from abc import ABC, abstractmethod
class Notification(ABC):
    @abstractmethod
    def send(self):
        pass
class Notification2(Notification):
    def send(self):
        return "Email жонотулду"
class Notification3(Notification):
    def send(self):
        return "sms жонтоулду"
Notification2=Notification2()
Notification3=Notification3()
print(Notification2.send())
print(Notification3.send())
