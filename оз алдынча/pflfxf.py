
class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def show_balance(self):
        print(f"Аккаунт: {self.name} | Учурдагы баланс: {self.balance} сом")


class UserAccount(Account):
    def __init__(self, name, balance, bank_name):
        super().__init__(name, balance)
        self.bank_name = bank_name

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Баланс +{amount} сомго толтурулду.")
        else:
            print("Ката: Сумма 0дон жогору болушу керек!")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Баланстан {amount} сом алынды.")
        else:
            print("Ката: Баланста жетишсиз каражат же туура эмес сумма!")

user = UserAccount("АРИЕТ ", 1000, "Оптима Банк")

print(f"Банктын аты: {user.bank_name}")
user.show_balance()

user.deposit(500)    # Акча кошуу
user.show_balance()

user.withdraw(300)   # Акча алуу
user.show_balance()