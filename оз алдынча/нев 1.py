class Temperature:
    def __init__(self, value):
        self.temp = value

     @property
    def get_temp(self):
        return self.__temp

     @temp.setter
    def set_temp(self, value):
        if value < -273:
            print("Temperature too low")
        else:
            self.__temp = value
    def increase(self, value):
        self.__temp += value

    def decrease(self, value):
        self.__temp -= value

    def status(self):
        if self.temp >30:
            return "Hot"
        elif 15<= self.temp <=30:
            return "Normal"
        else:
            return "Cold"

s1 = Temperature(26)



print(f"Учурдагы температура: {s1.get_temp}°C")
print(f"Статус: {s1.status}")

print("-" * 20)

# Температураны көбөйтүү
s1.increase(15)
print(f"Көбөйтүлгөндөн кийин: {s1.temp}°C, Статус: {s1.status}")


print("-" * 20)
s1.decrease(310)











