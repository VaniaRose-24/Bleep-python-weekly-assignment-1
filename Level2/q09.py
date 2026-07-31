# ---------------------------------------------------------
# Question 9
# Function to return the longest word in a sentence
# ---------------------------------------------------------

def longest_word(sentence):

    words = sentence.split()
    longest = words[0]

    for word in words:
        if len(word) > len(longest):
            longest = word

    return longest


sentence = input("Enter a sentence: ")

print("Longest Word:", longest_word(sentence))