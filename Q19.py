# Question 19: Write a program to count the frequency of each character in a string.

text = input("Enter a string: ")

if not text:
    print("The string is empty.")
else:
    frequency = {}
    for char in text:
        frequency[char] = frequency.get(char, 0) + 1

    print("Character frequencies:")
    for char, count in frequency.items():
        print(f"'{char}': {count}")
