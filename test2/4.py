class Vehicle:
    def __init__(self, brand, model, year, max_speed):
        self.brand = brand
        self.model = model
        self.year = year
        self.max_speed = max_speed

    @property
    def model(self):
        return self._model

    @model.setter
    def model(self, value):
        self._model = value

    def calculate_price(self):
        return (self.max_speed * 10) + self.year

    def __eq__(self, other):
        if not isinstance(other, Vehicle):
            return False
        return (self.brand == other.brand) or (self.max_speed == other.max_speed)

    def __str__(self):
        return (
            f"--- {self.__class__.__name__} ---\n"
            f"Brand        : {self.brand}\n"
            f"Model        : {self.model}\n"
            f"Year         : {self.year}\n"
            f"Max Speed    : {self.max_speed}\n"
            f"Price        : {self.calculate_price()}"
        )


class Car(Vehicle):
    def __init__(self, brand, model, year, max_speed, doors, type_fuel):
        super().__init__(brand, model, year, max_speed)
        self.doors = doors
        self.type_fuel = type_fuel

    def __str__(self):
        base = super().__str__()
        return (
            f"{base}\n"
            f"Doors        : {self.doors}\n"
            f"Fuel Type    : {self.type_fuel}"
        )


class Motorcycle(Vehicle):
    def __init__(self, brand, model, year, max_speed, capacity_engine):
        super().__init__(brand, model, year, max_speed)
        self.capacity_engine = capacity_engine

    def calculate_price(self):
        return self.capacity_engine + (5 * self.max_speed) + self.year

    def __str__(self):
        base = super().__str__()
        return (
            f"{base}\n"
            f"Engine Cap.  : {self.capacity_engine}"
        )


class Bicycle(Vehicle):
    def __init__(self, brand, model, year, max_speed, size):
        super().__init__(brand, model, year, max_speed)
        self.size = size

    def __str__(self):
        base = super().__str__()
        return (
            f"{base}\n"
            f"Size         : {self.size}"
        )




car1 = Car("BMW", "X5", 2020, 240, 4, "Gasoline")
car2 = Car("BMW", "320i", 2018, 220, 4, "Gasoline")
moto = Motorcycle("Yamaha", "R1", 2019, 280, 1000)
bicycle = Bicycle("Giant", "Escape 3", 2021, 40, 27)

print(car1)
print()
print(car2)
print()
print(moto)
print()
print(bicycle)
print()

print("car1 == car2 ?", car1 == car2)
print("car1 == moto ?", car1 == moto)
