# Question 37: Write a program to find the second-largest element in a list.

raw_input = input("Enter numbers separated by spaces: ").strip()

if not raw_input:
    print("The list is empty.")
else:
    try:
        numbers = [int(item) for item in raw_input.split()]
        unique_numbers = list(set(numbers))

        if len(unique_numbers) < 2:
            print("Need at least 2 distinct numbers to find the second-largest element.")
        else:
            unique_numbers.sort(reverse=True)
            print(f"List                  : {numbers}")
            print(f"Second-largest element: {unique_numbers[1]}")
    except ValueError:
        print("Please enter valid integers separated by spaces.")
