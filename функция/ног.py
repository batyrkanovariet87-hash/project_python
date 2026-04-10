class BankAccount:
    def init(self, balanse=0):
          self.__balance=balanсe
    def deposit(self, amoount):
        if amoount > 0:
           self.__balance+=amoount
           print("кошобуз")
        else:
           print("туура эмес ")

    def withdrow(self, amoount):
        if amoount <= self.__balance:
            self.__balance-=amoount
            print("акча алуу ")
        else:
            print("баланс жетишсиз")

    def get_balance(self):
        return self.__balance

ass= BankAccount(100)
ass.deposit(50)
ass.withdrow(7)
print(ass.get_balance())



class Student:
    def __init__(self):
        self.__grade = 0

    def set_grade(self, value):
        if 0 <= value <= 100:
            self.__grade = value
        else:
            print("Ката: баа 0–100 арасында болушу керек")

    def get_grade(self):
        return self.__grade