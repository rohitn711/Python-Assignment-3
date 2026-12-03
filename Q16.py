# Question 16: Write a program to split a sentence into individual words using the split() method.

sentence = input("Enter a sentence: ").strip()

if not sentence:
    print("The sentence is empty. No words to display.")
else:
    words = sentence.split()
    print(f"List of words: {words}")
    print("Individual words:")
    for word in words:
        print(word)
