# ---------------------------------------------------------
# Question 10
# Remove spaces and count the number of words.
# ---------------------------------------------------------

text = input("Enter a sentence: ")

text_without_spaces = text.replace(" ", "")
word_count = len(text.split())

print("\nSentence without spaces:")
print(text_without_spaces)

print("Number of words:", word_count)