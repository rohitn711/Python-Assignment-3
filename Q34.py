# Question 34: Write a program to delete an element from a specified index using pop().

raw_input = input("Enter list elements separated by spaces: ").strip()
items = raw_input.split()

if not items:
    print("The list is empty. Nothing to pop.")
else:
    print(f"Original list: {items}")
    index_input = input(f"Enter the index to pop (0 to {len(items) - 1}): ").strip()

    try:
        index = int(index_input)
        removed_item = items.pop(index)
        print(f"Removed element: {removed_item}")
        print(f"Updated list   : {items}")
    except ValueError:
        print("Invalid input. Please enter an integer index.")
    except IndexError:
        print(f"Index {index_input} is out of range for list of length {len(items)}.")
