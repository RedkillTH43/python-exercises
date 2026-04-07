# Asks user for input for number of rows
number = int(input("Input number: "))
print("Multiplication Table")

# Creates rows of numbers from 0 to input number
for row in range(number + 1):
    # Prints number line from 0 to input number, once per row
    print(row, end="\t")

    # Creates columns from 1 to input number
    for column in range(1, number + 1):
        # Prints column line from 1 to input number
        if row == 0:
            print(column, end="\t")

        # Prints the multiplication table from 1 to input number
        else:
            print(row * column, end="\t")
    print()