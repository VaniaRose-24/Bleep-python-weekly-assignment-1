# ---------------------------------------------------------
# Question 4
# Create a list containing the lengths of each word
# ---------------------------------------------------------

sentence = input("Enter a sentence: ")

lengths = [len(word) for word in sentence.split()]

print("Length of each word:")
print(lengths)