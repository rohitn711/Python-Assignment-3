# Question 29: Write a program to calculate the sum and average of all elements in a list.

raw_input = input("Enter numbers separated by spaces: ").strip()

if not raw_input:
    print("The list is empty. Cannot calculate sum and average.")
else:
    try:
        numbers = [float(item) for item in raw_input.split()]
        total = sum(numbers)
        average = total / len(numbers)

        print(f"List   : {numbers}")
        print(f"Sum    : {total}")
        print(f"Average: {average:.2f}")
    except ValueError:
        print("Please enter valid numbers separated by spaces.")
