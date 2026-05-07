# Title: Censorship Bot
# Description: Automatically hide "bad words" or sensitive information in a chat log.
# Author: Jomel Amo

def censor_message(message, bad_word):
    chat = []
    for word in message:
        word = word.replace(bad_word, len(bad_word) * "*").replace(bad_word.capitalize(), len(bad_word) * "*")
        chat.append(word)
    return chat

message = (["I love pizza", "Pizza is life"], "pizza")
print(censor_message(message[0], message[1]))