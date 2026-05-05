numbers = []

for i in range(1, 11):
    number = int(input("Enter number="))
    numbers.append(number)

number_tuple = tuple(numbers)
print("Numbers in tuple:", number_tuple)
