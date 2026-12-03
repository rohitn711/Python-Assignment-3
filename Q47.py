# Question 47: Write a program to count the occurrences of a given element in a tuple using count().

raw_input = input("Enter tuple elements separated by spaces: ").strip()
items_tuple = tuple(raw_input.split())

if not items_tuple:
    print("The tuple is empty.")
else:
    target = input("Enter the element to count: ")
    occurrences = items_tuple.count(target)
    print(f"Tuple: {items_tuple}")
    print(f"'{target}' appears {occurrences} time(s) in the tuple.")
