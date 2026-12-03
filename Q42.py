# Question 42: Write a program to count the frequency of a given element in a list.

raw_input = input("Enter list elements separated by spaces: ").strip()
items = raw_input.split()

if not items:
    print("The list is empty.")
else:
    target = input("Enter the element to count: ")
    frequency = items.count(target)
    print(f"List: {items}")
    print(f"'{target}' appears {frequency} time(s) in the list.")
