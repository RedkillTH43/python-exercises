# Asks user for input
number = int(input("Input number: "))

# Checks if input is even, subtract 1 if it is
if number % 2 == 0:
    number -= 1

# Create pattern rows
for row in range(number):
    # Print first column of the pattern
    print("[]", end="")

    # Checks if current row is the first or last row then print
    if row == 0 or row == number - 1:
        for column in range(number - 2):
            print("[]", end="")

    # Checks if current row is the middle part of the pattern
    elif row == (number // 2):
        # Prints left side spaces
        for column_i in range((number // 2) - 1):
            print("  ", end="")

        # Prints the X pattern
        print("[]", end="")

        # Prints right side spaces
        for column_j in range((number // 2) - 1):
            print("  ", end="")

    # Checks if current row is less than the middle part of the pattern
    elif row < (number // 2):
        # Prints left side spaces
        for column_i in range(row - 1):
            print("  ", end="")

        # Prints left part of X
        print("[]", end="")

        # Prints middle spaces
        for column_j in range(number - ((row + 1) * 2)):
            print("  ", end="")

        # Prints right part of X
        print("[]", end="")

        # Prints right side spaces
        for column_k in range(row - 1):
            print("  ", end="")

    # Checks if current row is greater than the middle part of the pattern
    else:
        # Prints left side spaces
        for column_i in range((number // 2) - (row + 1 - (number // 2))):
            print("  ", end="")

        # Prints left part of X
        print("[]", end="")

        # Prints middle spaces
        for column_j in range((row * 2) - number):
            print("  ", end="")

        # Prints right part of X
        print("[]", end="")

        # Prints right side spaces
        for column_k in range((number // 2) - (row + 1 - (number // 2))):
            print("  ", end="")

    # Prints last column of the pattern
    print("[]")