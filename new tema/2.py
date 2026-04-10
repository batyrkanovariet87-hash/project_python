class wasp:
    def speak(self):
        return ("балл")
class wish:
    def speak(self):
        return ("мясо")
gg =[wasp(), wish()]
for g in gg:
    print(g.speak())

