'''
    ABC: is a builtin abstract class,
    you must extend this class the make your class abstract

    # abstract class:
    - cannot be instantiated (create object from)
    - must be extended to be used
    - you must override/implement (ALL) abstract methods

'''
from abc import ABC, abstractmethod
class Shape(ABC):           #extend ABC class
    @abstractmethod         #decorator
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 22/7 * self.radius ** 2

class Square(Shape):            #MUST OVERRIDE area
    def __init__(self, width):
        self.width = width

x = Shape()         #incorrect, you 

c1 = Circle(10)
print(c1.area())

s1 = Square(5)
print(s1.area())