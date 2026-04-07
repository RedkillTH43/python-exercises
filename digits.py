# Sets the size of the digits
size = 5

# Creates total rows based on size
for row_a in range(size):
    # Prints characters of first row
    if row_a == 0:
        # Prints the digit 0
        print(" ", end="")
        for column_i in range(size):
            print("_", end="")
        print(" ", end="")
        print("             ", end="")

        # Prints the digit 2
        for column_j in range(size - 1):
            print("_", end="")
        print(" ", end="")
        print("      ", end="")

        # Prints the digit 3
        for column_k in range(size - 1):
            print("_", end="")
        print()

    # Prints characters of last row
    elif row_a == size - 1:
        # Prints the digit 0
        print("|", end="")
        for column_i in range(size):
            print("_", end="")
        print("|", end="      ")

        # Prints the digit 1
        print("|", end="      ")

        # Prints the digit 2
        print("|", end="")
        for column_j in range(size - 1):
            print("_", end="")
        print("      ", end="")

        # Prints the digit 3
        for column_k in range(size - 1):
            print("_", end="")
        print("|", end="      ")

        # Prints the digit 4
        for column_l in range(size + 1):
            print(" ", end="")
        print("|")

    # Prints characters of middle rows
    else:
        # Prints the digit 0
        print("|", end="")
        for column_i in range(size):
            print(" ", end="")
        print("|", end="      ")

        # Prints the digit 1
        print("|", end="      ")

        # Checks if current row is greater than middle row
        if row_a > size // 2:
            # Prints lower half of digit 2
            print("|", end="    ")
            print("      ", end="")

            # Prints lower half of digit 3
            for column_k in range(size - 1):
                print(" ", end="")
            print("|", end="      ")

            # Prints lower half of digit 4
            for column_l in range(size + 1):
                print(" ", end="")
            print("|", end="")

        # Checks if current row is middle row
        elif row_a == size // 2:
            # Prints middle part of digit 2
            for column_j in range(size - 1):
                print("_", end="")
            print("|", end="      ")

            # Prints middle of part of digit 3
            for column_k in range(size - 1):
                print("_", end="")
            print("|", end="      ")

            # Prints middle part of digit 4
            print("|", end="")
            for column_l in range(size):
                print("_", end="")
            print("|", end="")

        # Checks if current row is less than middle row
        elif row_a < size // 2:
            # Prints upper half of digit 2
            for column_k in range(size - 1):
                print(" ", end="")
            print("|", end="      ")

            # Prints upper half of digit 3
            for column_l in range(size - 1):
                print(" ", end="")
            print("|", end="      ")

            # Prints upper half of digit 4
            print("|", end="")
            for column_q in range(size):
                print(" ", end="")
            print("|", end="")
        print()
