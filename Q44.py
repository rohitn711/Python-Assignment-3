# Question 44: Write a program to copy one list into another and demonstrate the difference between copy() and direct assignment.

original_list = [1, 2, 3, 4]

# Direct assignment creates a reference to the same list
assigned_list = original_list

# copy() creates a separate shallow copy of the list
copied_list = original_list.copy()

# Modify the original list
original_list.append(99)

print(f"Original list after append(99): {original_list}")
print(f"Direct assignment (=) list    : {assigned_list}  (changed because it shares the same reference)")
print(f"copy() method list            : {copied_list}  (unchanged because it is an independent copy)")
