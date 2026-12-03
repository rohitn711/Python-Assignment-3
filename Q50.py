# Question 50: Write a program to create two sets and perform union, intersection, difference and symmetric difference operations.

first_input = input("Enter elements of Set A separated by spaces: ").strip()
second_input = input("Enter elements of Set B separated by spaces: ").strip()

set_a = set(first_input.split()) if first_input else {1, 2, 3, 4}
set_b = set(second_input.split()) if second_input else {3, 4, 5, 6}

print(f"Set A               : {set_a}")
print(f"Set B               : {set_b}")
print(f"Union (A | B)       : {set_a | set_b}")
print(f"Intersection (A & B): {set_a & set_b}")
print(f"Difference (A - B)  : {set_a - set_b}")
print(f"Difference (B - A)  : {set_b - set_a}")
print(f"Symmetric Diff (A^B): {set_a ^ set_b}")
