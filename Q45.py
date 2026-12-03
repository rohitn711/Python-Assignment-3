# Question 45: Write a program to demonstrate the use of append(), extend() and insert() methods.

fruits = ["apple", "banana"]
print(f"Initial list: {fruits}")

# append() adds a single element at the end
fruits.append("cherry")
print(f"After append('cherry')          : {fruits}")

# extend() adds all elements from another iterable at the end
fruits.extend(["mango", "orange"])
print(f"After extend(['mango', 'orange']): {fruits}")

# insert() adds an element at a specified index
fruits.insert(1, "grape")
print(f"After insert(1, 'grape')        : {fruits}")
