class Temperature:
    def __init__(self, value):
        self.temp = value

    @property
    def temp(self):
        return self.__temp

    @temp.setter
    def temp(self, value):
        if value < -273:
            print("Temperature too low")
        else:
            self.__temp = value

    def increase(self, value):
        self.temp += value

    def decrease(self, value):
        self.temp -= value

    @property
    def status(self):
        if self.temp > 30:
            return "Hot"
        elif 15 <= self.temp <= 30:
            return "Normal"
        else:
            return "Cold"




























print(f"Учурдагы температура: {s1.temp}°C")
print(f"Статус: {s1.status}")


