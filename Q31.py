# Question 31: Write a program to insert an element at a specified position in a list.

raw_input = input("Enter initial list elements separated by spaces: ").strip()
items = raw_input.split() if raw_input else []

new_element = input("Enter the element to insert: ")
position_input = input(f"Enter the index position (0 to {len(items)}): ").strip()

try:
    position = int(position_input)
    print(f"Original list: {items}")
    items.insert(position, new_element)
    print(f"Updated list : {items}")
except ValueError:
    print("Invalid index position. Please enter an integer.")
