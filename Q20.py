# Question 20: Write a program to demonstrate string formatting using the format() method and f-strings.

name = input("Enter your name: ").strip() or "Alice"
age = input("Enter your age: ").strip() or "20"

# Using the format() method
formatted_with_method = "Hello, my name is {} and I am {} years old.".format(name, age)
formatted_named = "Student: {student_name}, Age: {student_age}".format(
    student_name=name, student_age=age
)

# Using f-strings
formatted_with_fstring = f"Hello, my name is {name} and I am {age} years old."

print("Using format()           :", formatted_with_method)
print("Using named format()     :", formatted_named)
print("Using f-string           :", formatted_with_fstring)
