# Question 48: Write a program to demonstrate tuple concatenation, repetition and slicing.

tuple_a = (1, 2, 3)
tuple_b = (4, 5, 6)

# Concatenation using +
concatenated_tuple = tuple_a + tuple_b
print(f"Tuple A           : {tuple_a}")
print(f"Tuple B           : {tuple_b}")
print(f"Concatenation (+) : {concatenated_tuple}")

# Repetition using *
repeated_tuple = tuple_a * 3
print(f"Repetition (* 3)  : {repeated_tuple}")

# Slicing
print(f"Slice [1:4]       : {concatenated_tuple[1:4]}")
print(f"Slice [:3]        : {concatenated_tuple[:3]}")
print(f"Reversed [::-1]   : {concatenated_tuple[::-1]}")
