class Univercity:
    def __init__(self,name,city):
        self.name=name
        self.city=city
class Student:
    def __init__(self,student_name,age,univercity):
        self.student_name=student_name
        self.age=age
        self.univercity=univercity
    def info(self):
        print("name:",self.student_name)
        print("age:",self.age)
        print("univercity:",self.univercity.name    )
        print("city:",self.univercity.city)
u1 = Univercity("y-127:","Bishkek")
s2 = Student("Ariet",17,u1)
s2.info()

