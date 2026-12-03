# Question 7: Write a program to count the number of digits, alphabets and special characters in a string.

text = input("Enter a string: ")
digit_count = 0
alphabet_count = 0
special_count = 0

for char in text:
    if char.isdigit():
        digit_count += 1
    elif char.isalpha():
        alphabet_count += 1
    else:
        special_count += 1

print(f"Alphabets: {alphabet_count}")
print(f"Digits: {digit_count}")
print(f"Special characters: {special_count}")
