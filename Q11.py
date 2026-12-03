# Question 11: Write a program to count the occurrences of a particular character in a string.

text = input("Enter a string: ")
target_char = input("Enter the character to count: ")

if len(target_char) != 1:
    print("Please enter exactly one character.")
else:
    occurrences = text.count(target_char)
    print(f"'{target_char}' appears {occurrences} time(s) in the string.")
