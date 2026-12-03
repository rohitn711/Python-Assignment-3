# Question 13: Write a program to check whether a given string starts and ends with a particular character.

text = input("Enter a string: ")
target_char = input("Enter the character to check: ")

if not text:
    print("The string is empty.")
elif len(target_char) != 1:
    print("Please enter exactly one character.")
else:
    starts = text.startswith(target_char)
    ends = text.endswith(target_char)

    print(f"Starts with '{target_char}': {starts}")
    print(f"Ends with '{target_char}': {ends}")
    if starts and ends:
        print(f"The string both starts and ends with '{target_char}'.")
    else:
        print(f"The string does not both start and end with '{target_char}'.")
