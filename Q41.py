# Question 41: Write a program to demonstrate list slicing with different index ranges.

numbers = [10, 20, 30, 40, 50, 60, 70, 80]

print(f"Original list              : {numbers}")
print(f"Slice [1:5]                : {numbers[1:5]}")
print(f"From start to index 4 [:4] : {numbers[:4]}")
print(f"From index 3 to end [3:]   : {numbers[3:]}")
print(f"Negative indices [-4:-1]   : {numbers[-4:-1]}")
print(f"Every second element [::2] : {numbers[::2]}")
print(f"Reversed using slice [::-1]: {numbers[::-1]}")
