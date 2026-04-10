class Student:
    def __init__(self,grade):
        self.__grade=grade

    def get_grade(self):
        return self.__grade
    def set_grade(self,grade):
        if 61<grade<74:
            self.__grade=grade
            print("начар ")
        elif 74<grade<86:
            self.__grade=grade
            print("орточо")
        elif 87<grade<100:
            self.__grade=grade
            print("жакшыы!")
        else:
            print("студент ылдый оценка алынды!")
s1=Student(100)
s1.get_grade()
print(s1.get_grade())
s1.set_grade(100)


