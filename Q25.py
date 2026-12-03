# Question 25: Write a program to check whether two strings are equal, ignoring their case.

first_string = input("Enter the first string: ")
second_string = input("Enter the second string: ")

if first_string.lower() == second_string.lower():
    print("The two strings are equal (case ignored).")
else:
    print("The two strings are NOT equal.")
