# 1. Родительский класс (Ата-эне класс)
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f"Аты: {self.name}, Жашы: {self.age} жашта")

# 2. Дочерний класс (Бала класс)
class Employee(Person):
    def __init__(self, name, age, position):
        # super() аркылуу атасынын атын жана жашын өткөрүп беребиз
        super().__init__(name, age)
        self.position = position

    def work(self):
        # Родительский класстан келген self.name өзгөрмөсүн колдонобуз
        print(f"{self.name} {self.position} болуп иштейт.")

# 3. Объект түзүп текшерүү
# Жумушчунун объектин түзөбүз
worker = Employee("Аскат", 28, "IT-адис")

# Ата-эне класстан келген методду чакырабыз
worker.info()

# Өзүнүн ичиндеги методду чакырабыз
worker.work()


# 1. Родительский класс (Ата-эне класс)
class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def show_balance(self):
        print(f"Колдонуучу: {self.name}")
        print(f"Учурдагы баланс: {self.balance} сом")

# 2. Дочерний класс (Бала класс)
class UserAccount(Account):
    def __init__(self, name, balance, bank_name):
        # super() аркылуу Ата-эне класстын инициализаторун чакырабыз
        super().__init__(name, balance)
        self.bank_name = bank_name

    # 3. Жаңы методдорду кошуу
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Касса: {amount} сом ийгиликтүү кошулду.")
        else:
            print("Ката: Сумма 0дөн жогору болушу керек!")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Касса: {amount} сом ийгиликтүү алынды.")
        elif amount > self.balance:
            print("Ката: Калдык жетишсиз!")
        else:
            print("Ката: Сумма туура эмес жазылды!")

# 4. Объект түзүп текшерүү
print(f"--- Банк системасына кош келиңиз! ---")
user1 = UserAccount("Аман", 1000, "Демир Банк")

# Балансты чыгаруу
user1.show_balance()
print(f"Банк: {user1.bank_name}\n")

# Акча кошуу
user1.deposit(500)
user1.show_balance()
print()

# Акча алуу
user1.withdraw(300)
user1.show_balance()





# Родительский класс
class Book:
    def __init__(self, название, автор):
        self.название = название
        self.автор = автор

    def info(self):
        print(f"{self.название} автор: {self.автор}")


# Дочерний класс
class EBook(Book):
    def __init__(self, название, автор, размер_MB):
        super().__init__(название, автор)
        self.размер_MB = размер_MB

    def download(self):
        print(f"{self.название} жүктөлүүдө ({self.размер_MB} MB)")


# Объект түзүү
ebook = EBook("Python негиздери", "Асан уулу", 5)

# Методдорду чакыруу
ebook.info()
ebook.download()


# 1. Родительский класс: Person
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f"Имя: {self.name}, возраст: {self.age}")

# 2. Дочерний класс: OnlineStudent
class OnlineStudent(Person):
    def __init__(self, name, age, course):
        # super() аркылуу атасынын (Person) аты менен жашын иштетебиз
        super().__init__(name, age)
        self.course = course

    def study(self):
        print(f"{self.name} {self.course} курсун окуп жатат.")

# 3. Объекттерди түзүү жана текшерүү

# Биринчи студент
student1 = OnlineStudent("Айсулуу", 20, "Python Development")
student1.info()   # Атасынан келген метод
student1.study()  # Өзүнүн методу

print("-" * 30) # Бөлүүчү сызык

# 4. Чакырык: Дагы бир нече студент түзүү
student2 = OnlineStudent("Эмир", 19, "Graphic Design")
student3 = OnlineStudent("Нурислам", 22, "Data Science")

student2.info()
student2.study()

print("-" * 30)

student3.info()
student3.study()



