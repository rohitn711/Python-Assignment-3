# Question 5: Write a program to check whether a given string is a palindrome.

text = input("Enter a string: ")

if not text:
    print("The string is empty.")
else:
    normalized_text = text.lower()
    reversed_text = ""
    for char in normalized_text:
        reversed_text = char + reversed_text

    if normalized_text == reversed_text:
        print(f"'{text}' is a palindrome.")
    else:
        print(f"'{text}' is not a palindrome.")
