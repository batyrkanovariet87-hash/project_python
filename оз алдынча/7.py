#РОДИТЕЛЬСКИЙ
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f"Имя: {self.name}, возраст: {self.age}")
#ДОЧЕРНЫЙ КЛАСС
class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def study(self):
        print(f"{self.name} {self.course} курсун окуп жатат.")

#ОБЬЕКТ
student1 = Student("AIKA", 15, "Python NOMAD")
student1.info()
student1.study()



student2 = Student("ISMAIL", 19, "DG NOMAD")
student3 = Student("ARIET", 17, "NOMAD")

student2.info()
student2.study()

print()

student3.info()
student3.study()