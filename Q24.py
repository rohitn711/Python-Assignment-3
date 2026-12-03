# Question 24: Write a program to demonstrate string concatenation and repetition.

first_part = input("Enter the first string: ")
second_part = input("Enter the second string: ")
repeat_input = input("Enter how many times to repeat the first string: ").strip()

# String concatenation using +
concatenated = first_part + " " + second_part
print(f"Concatenated string: {concatenated}")

# String repetition using *
try:
    repeat_count = int(repeat_input)
    if repeat_count < 0:
        print("Repetition count cannot be negative.")
    else:
        repeated = first_part * repeat_count
        print(f"Repeated string ({repeat_count} times): {repeated}")
except ValueError:
    print("Invalid number entered for repetition count.")
