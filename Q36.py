# Question 36: Write a program to reverse a list using the built-in list method.

raw_input = input("Enter list elements separated by spaces: ").strip()
items = raw_input.split()

if not items:
    print("The list is empty.")
else:
    print(f"Original list: {items}")
    items.reverse()
    print(f"Reversed list: {items}")
