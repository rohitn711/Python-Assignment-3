# Question 35: Write a program to sort a list in ascending and descending order.

raw_input = input("Enter numbers separated by spaces: ").strip()

if not raw_input:
    print("The list is empty.")
else:
    try:
        numbers = [int(item) for item in raw_input.split()]
        ascending_list = sorted(numbers)
        descending_list = sorted(numbers, reverse=True)

        print(f"Original list   : {numbers}")
        print(f"Ascending order : {ascending_list}")
        print(f"Descending order: {descending_list}")
    except ValueError:
        print("Please enter valid integers separated by spaces.")
