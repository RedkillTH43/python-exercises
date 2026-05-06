# Title: The Title Formatter
# Description: Fix a list of messy book/movie titles so every word starts with a capital letter.
# Author: John Lawrence Tamio

"""
books = []
number_of_books = int(input("Enter number of books: "))
for number in range(number_of_books):
    book = input("Enter book title: ").title()
    books.append(book)

print(books)
"""

"""
def format_title(books):
    books = books.strip("[]").replace("\"", "").title().split(", ")
    print("Output: ", books)

inputted_books = input("Input: ")
format_title(inputted_books)
"""

# print("Output: ", input("Input: ").strip("[]").replace("\"", "").title().split(", "))

def format_title(books):
    for book_index in range(len(books)):
        books[book_index] = books[book_index].title()
    return books

input_books = ["the great gatsby", "harry potter and the chamber of secrets"]
print(f"Output: {format_title(input_books)}")