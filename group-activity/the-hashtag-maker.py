# Title: The Hashtag Maker
# Description: Convert a list of phrases into social media hashtags.
# Author: Clark Richard Subion

def generate_hashtags(phrases):
    output = "["

    for a in range(len(phrases)):
        hashtag = "#" + phrases[a].replace(" ", "")
        formatted_hashtag = '"' + hashtag + '"'

        if a > 0:
            output += ", "
        output += formatted_hashtag

    output += "]"
    print(f"Output: {output}")

input_phrases = ["good morning", "love coding"]
generate_hashtags(input_phrases)