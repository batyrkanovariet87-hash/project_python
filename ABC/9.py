from abc import ABC, abstractmethod
class Games(ABC):
    @abstractmethod
    def play(self):
        pass
class Football(Games):
    def play(self):
        return "футбол ойнолууда"
class Chess(Games):
    def play(self):
        return "шахмат колдонууда"
Football=Football()
Chess=Chess()
print(Football.play())
print(Chess.play())