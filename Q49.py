# Question 49: Write a program to demonstrate tuple immutability and create a modified tuple using concatenation.

numbers = (10, 20, 30, 40)
print(f"Original tuple: {numbers}")

# Attempting to modify a tuple directly raises TypeError
try:
    numbers[1] = 99
except TypeError as error:
    print(f"Immutability check failed as expected (TypeError): {error}")

# Creating a modified tuple (e.g., replacing index 1 with 99) using concatenation
modified_tuple = numbers[:1] + (99,) + numbers[2:]
print(f"Modified tuple using concatenation: {modified_tuple}")
print(f"Original tuple remains unchanged  : {numbers}")
