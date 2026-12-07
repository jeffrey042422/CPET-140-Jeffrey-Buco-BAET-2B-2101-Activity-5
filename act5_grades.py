# Jeffrey G. Buco
# BAET 2B 2102
# Activity 5 - Grades List Operations

grades = []

for i in range(5):
    score = float(input(f"Enter quiz score {i + 1}: "))
    grades.append(score)

grades.sort()

print("\nSorted Grades:", grades)
print("Total:", sum(grades))
print("Average:", sum(grades) / len(grades))
print("Highest Grade:", max(grades))
print("Lowest Grade:", min(grades))