class Student:
    def __init__(self,name,grade):
        self.name=name
        self.grade=grade
        self.__status=0
    def set_grade(self,grade):
        if 0<grade<=100:
            self.grade=grade

            if 87<=grade<=100:
                self.__status="отлично"

            elif 61<=grade<=74:
                self.__status="ниский бал "
        else:
            print("баа туура эмес берилген")
    def get_grade(self):
        return self.__status
s1= Student("Ariet",17)
s1.set_grade(56)
print(s1.get_grade())