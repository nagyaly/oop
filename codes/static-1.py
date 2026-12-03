'''

'''
class Shape():
    def area(self):
        pass
        
    @staticmethod
    def valid(value):           #no self
        return value > 0


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 22/7 * self.radius ** 2

c1 = Circle(10)
print(c1.area())
print(Shape.valid(50))          #called from class direct