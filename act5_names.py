# Jeffrey G. Buco
# BAET 2B 2102
# Activity 5 - Names List Operations

names = []

for i in range(5):
    name = input(f"Enter name {i + 1}: ")
    names.append(name)

names.sort()

print("\nNames in Alphabetical Order:")

for name in names:
    print(name)

print("Total Names:", len(names))