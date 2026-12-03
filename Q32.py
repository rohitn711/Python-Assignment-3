# Question 32: Write a program to append five elements to an existing list.

items = ["apple", "banana"]
print(f"Existing list: {items}")

print("Enter 5 elements to append:")
for i in range(1, 6):
    element = input(f"Element {i}: ")
    items.append(element)

print(f"Updated list after appending 5 elements: {items}")
