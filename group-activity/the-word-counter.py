# Title: The Word Counter
# Description: Count how many words are in each sentence of an array.
# Author: Clark Richard Subion

def count_words(sentences):
    result = []

    for b in range(len(sentences)):
        words = sentences[b].split()
        count = len(words)
        result.append(count)

    output = "["
    for b in range(len(result)):
        if b > 0:
            output += ", "
        output += str(result[b])
    output += "]"
    print(f"Output: {output}")

input_sentences = ["Hello world", "Python is fun to learn"]
count_words(input_sentences)