# Question 33: Write a program to delete an element from a list using the remove() method.

raw_input = input("Enter list elements separated by spaces: ").strip()
items = raw_input.split()

if not items:
    print("The list is empty. Nothing to remove.")
else:
    print(f"Original list: {items}")
    target = input("Enter the element to remove: ")

    try:
        items.remove(target)
        print(f"'{target}' removed. Updated list: {items}")
    except ValueError:
        print(f"'{target}' was not found in the list.")
