#super-бул родительскиий кластын метод чакырууга жардам берген функция
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f"Аты: {self.name}, Жашы: {self.age} жашта")

#ДОЧЕРНИЙ КЛАСС
class Employee(Person):
    def __init__(self, name, age, position):
        super().__init__(name, age)
        self.position = position

    def work(self):
        print(f"{self.name} {self.position} болуп иштейт.")

worker = Employee("Ариет", 17, "IT-адис")
worker.info()
worker.work()