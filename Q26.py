# Question 26: Write a program to create a list of 10 numbers and display all its elements.

raw_input = input("Enter 10 numbers separated by spaces: ").strip()

if not raw_input:
    print("No numbers entered.")
else:
    try:
        numbers = [int(item) for item in raw_input.split()]
        if len(numbers) != 10:
            print(f"Note: Expected 10 numbers, received {len(numbers)}.")
        print("Elements in the list:")
        for index, number in enumerate(numbers, start=1):
            print(f"Element {index}: {number}")
    except ValueError:
        print("Please enter valid integers separated by spaces.")
