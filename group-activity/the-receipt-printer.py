# Title: The Receipt Printer
# Description: Format a list of items and prices into a clean readable receipt.
# Author: John Lawrence Tamio

"""
items = []
number_of_items = int(input("Enter number of items: "))

for number in range(number_of_items):
    item = input("Enter item: ")

print(passwords)
"""

"""
def print_receipt(receipts):
    receipts = receipts.strip("()").split("], [")
    items = receipts[0].strip("[]").replace("\"", "").split(", ")
    costs = receipts[1].strip("[]").split(", ")
    print("Output:")
    for item_number in range(len(items)):
        print(f"{items[item_number]}".ljust(11) + f"$ {costs[item_number]}")

inputted_items = input("Input: ")
print_receipt(inputted_items)
"""

def format_receipt(receipts):
    items, costs = receipts
    print("Output:")
    for item_number in range(len(items)):
        print(f"{items[item_number]}".ljust(11) + f"$ {costs[item_number]}")

input_list = (["Apple", "Notebook", "Pen"], [1.50, 3.99, 0.75])
format_receipt(input_list)