from .base import Geometry

class Square(Geometry):

    def __init__(self, length):
        if length <= 0:
            raise ValueError("length must be positive")
        self.length = length

    def area(self):
        return self.length ** 2

    def perimeter(self):
        return 4 * self.length