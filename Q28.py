# Question 28: Write a program to find the largest and smallest elements in a list.

raw_input = input("Enter numbers separated by spaces: ").strip()

if not raw_input:
    print("The list is empty.")
else:
    try:
        numbers = [int(item) for item in raw_input.split()]
        largest = numbers[0]
        smallest = numbers[0]

        for num in numbers[1:]:
            if num > largest:
                largest = num
            if num < smallest:
                smallest = num

        print(f"List            : {numbers}")
        print(f"Largest element : {largest}")
        print(f"Smallest element: {smallest}")
    except ValueError:
        print("Please enter valid integers separated by spaces.")
