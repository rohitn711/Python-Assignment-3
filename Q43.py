# Question 43: Write a program to find the index of a specified element in a list.

raw_input = input("Enter list elements separated by spaces: ").strip()
items = raw_input.split()

if not items:
    print("The list is empty.")
else:
    target = input("Enter the element to find: ")
    try:
        position = items.index(target)
        print(f"List: {items}")
        print(f"First occurrence of '{target}' is at index {position}.")
    except ValueError:
        print(f"'{target}' was not found in the list.")
