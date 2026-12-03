# Question 6: Write a program to count uppercase and lowercase characters in a string.

text = input("Enter a string: ")
uppercase_count = 0
lowercase_count = 0

for char in text:
    if char.isupper():
        uppercase_count += 1
    elif char.islower():
        lowercase_count += 1

print(f"Uppercase characters: {uppercase_count}")
print(f"Lowercase characters: {lowercase_count}")
