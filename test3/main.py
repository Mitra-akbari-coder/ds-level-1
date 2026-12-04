from Geometry.rectangle import Rectangle
from Geometry.circle import Circle
from Geometry.square import Square
from Geometry.triangle import Triangle


def save_result(text):
    with open("results1.txt", "a") as file:
        file.write(text + "\n")


list_of_shapes = [
    (Rectangle, (3, 4)),
    (Circle, (5,)),
    (Square, (6,)),
    (Triangle, (3, 4, 5)),

    # تست خطاها
    (Rectangle, (-5, 4)),
    (Circle, (-5,)),
    (Square, (-3,)),
    (Triangle, (1, 2, 10))
]


for ctor, args in list_of_shapes:
    try:
        shape = ctor(*args)

        area = shape.area()
        perimeter = shape.perimeter()

        result = f"{ctor.__name__} {args} -> area: {area:.2f} | perimeter: {perimeter:.2f}"

        print(result)
        save_result(result)

    except ValueError as e:
        error_msg = f"Error creating {ctor.__name__} with {args}: {e}"
        print(error_msg)
        save_result(error_msg)



