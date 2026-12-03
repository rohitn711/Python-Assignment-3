# Question 22: Write a program to demonstrate the difference between raw strings and normal strings.

normal_string = "C:\new_folder\test\file.txt"
raw_string = r"C:\new_folder\test\file.txt"

print("Normal string (escape sequences are interpreted):")
print(normal_string)

print("\nRaw string (escape sequences are treated as literal characters):")
print(raw_string)
