from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Circle(Shape):
    def area(self):
        return "айлана аянты"
class Rectangle(Shape):
    def area(self):
        return "тик бурчтук аянты"
Circle = Circle()
Rectangle = Rectangle()
print(Circle.area())
print(Rectangle.area())

