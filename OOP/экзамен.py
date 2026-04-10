class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def info(self):
        print(self.name,self.age)
class Student(Person):
    def __init__(self,group):
        self.group=group
    def study(self):
        print(self.group)
p1=Person("John",20)
p2=Student("f-1")
p1.info()
p2.study()





