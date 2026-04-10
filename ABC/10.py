from abc import ABC, abstractmethod
class User(ABC):
    @abstractmethod
    def role(self):
        pass
class User1(User):
    def role(self):
        return "Admin башкарууда"
class User3(User):
    def role(self):
        return "client кардар колдонууда"
User1=User1()
User3=User3()
print(User1.role())
print(User3.role())

