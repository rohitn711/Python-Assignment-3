# Question 17: Write a program to join a list of words into a single string using the join() method.

raw_words = input("Enter words separated by spaces: ").strip()

if not raw_words:
    print("No words entered.")
else:
    words_list = raw_words.split()
    joined_sentence = " ".join(words_list)
    print(f"Words list   : {words_list}")
    print(f"Joined string: {joined_sentence}")
