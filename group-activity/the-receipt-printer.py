# Title: The Receipt Printer
# Description: Format a list of items and prices into a clean readable receipt.
# Author: John Lawrence N. Tamio

"""
items = []
number_of_items = int(input("Enter number of items: "))

for number in range(number_of_items):
    item = input("Enter item: ")

print(passwords)
"""

# TO DO: Separate items and cost to their own variables
# TO DO: Format as clean, readable receipt
def print_receipt(items):
    items = items.strip("[]").replace("\"", "").split(", ")
    for password in items:
        if len(password) < 8:
            items.remove(password)
    print("Output: ", items)

inputted_items = input("Input: ")
print_receipt(inputted_items)
