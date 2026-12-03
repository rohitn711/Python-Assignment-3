# Question 2: Write a program to count the number of vowels in a given string.

text = input("Enter a string: ")
vowels = "aeiouAEIOU"
vowel_count = 0

for char in text:
    if char in vowels:
        vowel_count += 1

print(f"Number of vowels: {vowel_count}")
