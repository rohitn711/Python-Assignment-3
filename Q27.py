# Question 27: Write a program to access the first, last and middle elements of a list.

raw_input = input("Enter list elements separated by spaces: ").strip()

if not raw_input:
    print("The list is empty.")
else:
    items = raw_input.split()
    first_element = items[0]
    last_element = items[-1]

    print(f"List          : {items}")
    print(f"First element : {first_element}")
    print(f"Last element  : {last_element}")

    length = len(items)
    if length % 2 == 1:
        middle_element = items[length // 2]
        print(f"Middle element: {middle_element}")
    else:
        middle_left = items[(length // 2) - 1]
        middle_right = items[length // 2]
        print(f"Middle elements (even length): {middle_left}, {middle_right}")
