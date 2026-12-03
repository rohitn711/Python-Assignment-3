# Question 23: Write a program to demonstrate single quotes, double quotes and triple quotes.

single_quoted = 'Hello, this is a single-quoted string.'
double_quoted = "It's easy to include an apostrophe in double quotes."
single_with_double = 'She said, "Python is fun!"'
triple_quoted = """This is a triple-quoted string.
It can span across multiple lines
and preserve line breaks."""

print("Single quotes:", single_quoted)
print("Double quotes:", double_quoted)
print("Single quotes containing double quotes:", single_with_double)
print("Triple quotes:\n" + triple_quoted)
