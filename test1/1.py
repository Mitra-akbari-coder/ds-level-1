user_name = input("What is your name? ")
user_age = int(input("How old are you? "))
user_height = float(input("How tall are you?(m) "))
user_weight = float(input("How much do you weigh?(kg) "))

bmi = user_weight / (user_height ** 2)

print(f"Mr./Ms. {user_name}, {user_age} years old, height {user_height}, weight {user_weight}kg, your body mass index is {bmi:.2f}")
