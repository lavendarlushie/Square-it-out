import random

random_numbers = []

for i in range(20):
    number = random.randint(1, 100)
    random_numbers.append(number)

even_numbers = []
odd_numbers = []

for num in random_numbers:
    if num % 2 == 0:
        even_numbers.append(num)
    else:
        odd_numbers.append(num)

print("Original list:", random_numbers)
print("Even numbers:", even_numbers)
print("Odd numbers:", odd_numbers)
