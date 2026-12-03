# Question 12: Write a program to find the first and last occurrence of a character using string methods.

text = input("Enter a string: ")
target_char = input("Enter the character to search: ")

if len(target_char) != 1:
    print("Please enter exactly one character.")
else:
    first_index = text.find(target_char)
    last_index = text.rfind(target_char)

    if first_index == -1:
        print(f"'{target_char}' was not found in the string.")
    else:
        print(f"First occurrence index: {first_index}")
        print(f"Last occurrence index: {last_index}")
