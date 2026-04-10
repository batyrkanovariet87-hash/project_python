from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def make_payment(self):
        pass
class CardPayment(Payment):
    def make_payment(self):
        return "карта менен толонду"
class CashPayment(Payment):
    def make_payment(self):
        return"накталай толонду"
CardPayment = CardPayment()
CashPayment = CashPayment()
print(CardPayment.make_payment())
print(CashPayment.make_payment())

