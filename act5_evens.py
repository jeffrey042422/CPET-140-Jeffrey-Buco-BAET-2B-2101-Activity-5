# Jeffrey G. Buco
# BAET 2B 2102
# Activity 5 - Even Numbers

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_numbers = []

for number in numbers:
    if number % 2 == 0:
        even_numbers.append(number)

print("Original Numbers:", numbers)
print("Even Numbers:", even_numbers)