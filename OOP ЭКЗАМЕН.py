class BankAccount:
    def __init__(self, balance):
        self.__balance=balance
    def deposit(self, amoount):
        if amoount >0:
            self.__balance += amoount
            print("кошуу")
        else:
             print("кошулду")

    def withdrow(self, amoount):
        if amoount <=self.__balance:
            self.__balance -= amoount
            print("алуу")
        else:
            print("алынды")
    def get_balance(self):
        return self.__balance

gg=BankAccount(100)
gg.deposit(100)
gg.withdrow(50)
print(gg.get_balance())






