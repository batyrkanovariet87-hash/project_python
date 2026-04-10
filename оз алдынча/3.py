class Temperature:
    def __init__(self, value):
        # Баштапкы маанини бергенде setter иштеши үчүн self.temp колдонобуз
        self.temp = value

    @property
    def temp(self):
        """Температураны алуу үчүн getter"""
        return self.__temp

    @temp.setter
    def temp(self, value):
        """Температураны өзгөртүүдө текшерүү жүргүзүүчү setter"""
        if value < -273:
            print("Temperature too low")
        else:
            self.__temp = value

    def increase(self, value):
        """Температураны көбөйтүүчү метод"""
        self.temp += value

    def decrease(self, value):
        """Температураны азайтуучу метод"""
        self.temp -= value

    @property
    def status(self):
        """Температуранын абалын аныктоочу property"""
        if self.temp > 30:
            return "Hot"
        elif 15 <= self.temp <= 30:
            return "Normal"
        else:
            return "Cold"

# --- Программаны текшерүү ---

# Объект түзүү
my_weather = Temperature(20)

print(f"Учурдагы температура: {my_weather.temp}°C")
print(f"Статус: {my_weather.status}")

print("-" * 20)

# Температураны көбөйтүү
my_weather.increase(15)
print(f"Көбөйтүлгөндөн кийин: {my_weather.temp}°C, Статус: {my_weather.status}")

# Температураны азайтуу (өтө төмөн маанини текшерүү)
print("-" * 20)
my_weather.decrease(310) # Бул жерде "Temperature too low" чыгышы керек