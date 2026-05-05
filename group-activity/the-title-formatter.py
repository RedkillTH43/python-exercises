# Title: The Title Formatter
# Description: Fix a list of messy book/movie titles so every word starts with a capital letter.
# Author: John Lawrence N. Tamio

"""
books = []
number_of_books = int(input("Enter number of books: "))
for number in range(number_of_books):
    book = input("Enter book title: ").title()
    books.append(book)

print(books)
"""
def format_title(books):
    books = books.strip("[]").replace("\"", "").title().split(", ")
    print("Output: ", books)

inputted_books = input("Input: ")
format_title(inputted_books)