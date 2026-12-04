from .base import Geometry
import math

class Triangle(Geometry):

    def __init__(self, side1, side2, side3):
        if side1 <= 0 or side2 <= 0 or side3 <= 0:
            raise ValueError("Triangle sides must be positive")

        if not (side1 + side2 > side3 and
                side1 + side3 > side2 and
                side2 + side3 > side1):
            raise ValueError("Invalid triangle")

        self.side1 = side1
        self.side2 = side2
        self.side3 = side3

    def area(self):

        # بررسی قائم الزاویه بودن
        if (self.side1**2 + self.side2**2 == self.side3**2):
            return (self.side1 * self.side2) / 2

        elif (self.side1**2 + self.side3**2 == self.side2**2):
            return (self.side1 * self.side3) / 2

        elif (self.side2**2 + self.side3**2 == self.side1**2):
            return (self.side2 * self.side3) / 2

        # اگر قائم الزاویه نبود
        s = self.perimeter() / 2
        return math.sqrt(
            s *
            (s - self.side1) *
            (s - self.side2) *
            (s - self.side3)
        )

    def perimeter(self):
        return self.side1 + self.side2 + self.side3

