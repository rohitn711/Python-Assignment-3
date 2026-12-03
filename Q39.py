# Question 39: Write a program to merge two lists into a single list.

first_input = input("Enter elements of the first list separated by spaces: ").strip()
second_input = input("Enter elements of the second list separated by spaces: ").strip()

list_one = first_input.split() if first_input else []
list_two = second_input.split() if second_input else []

merged_list = list_one + list_two

print(f"First list : {list_one}")
print(f"Second list: {list_two}")
print(f"Merged list: {merged_list}")
