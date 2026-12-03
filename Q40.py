# Question 40: Write a program to find common elements between two lists.

first_input = input("Enter elements of the first list separated by spaces: ").strip()
second_input = input("Enter elements of the second list separated by spaces: ").strip()

list_one = first_input.split() if first_input else []
list_two = second_input.split() if second_input else []

common_elements = []
for item in list_one:
    if item in list_two and item not in common_elements:
        common_elements.append(item)

print(f"First list     : {list_one}")
print(f"Second list    : {list_two}")
print(f"Common elements: {common_elements}")
