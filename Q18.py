# Question 18: Write a program to find the longest word in a given sentence using string operations.

sentence = input("Enter a sentence: ").strip()

if not sentence:
    print("The sentence is empty.")
else:
    words = sentence.split()
    longest_word = words[0]
    for word in words[1:]:
        if len(word) > len(longest_word):
            longest_word = word

    print(f"Longest word: '{longest_word}' (length: {len(longest_word)})")
