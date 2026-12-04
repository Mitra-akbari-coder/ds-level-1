list_number = []

list_number.append(int(input("Enter first value: ")))
list_number.append(int(input("Enter second value: ")))
list_number.append(int(input("Enter third value: ")))
list_number.append(int(input("Enter fourth value: ")))

your_number = int(input("Enter a value: "))

count_of_number = list_number.count(your_number)

print(f"There are {count_of_number} {your_number} in the list")
