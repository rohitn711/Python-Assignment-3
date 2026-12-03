# Question 30: Write a program to count the number of even and odd elements in a list.

raw_input = input("Enter integers separated by spaces: ").strip()

if not raw_input:
    print("The list is empty.")
else:
    try:
        numbers = [int(item) for item in raw_input.split()]
        even_count = 0
        odd_count = 0

        for num in numbers:
            if num % 2 == 0:
                even_count += 1
            else:
                odd_count += 1

        print(f"List         : {numbers}")
        print(f"Even elements: {even_count}")
        print(f"Odd elements : {odd_count}")
    except ValueError:
        print("Please enter valid integers separated by spaces.")
