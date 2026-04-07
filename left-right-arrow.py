# Asks user for size of arrow
number = int(input("Input number: "))
height = number

# Checks if inputted number is even and subtract 1 if it is
if number % 2 == 0:
    height -= 1

# Checks if inputted number is less than or equal to 5
if number <= 5:
    # Prints upper quarter part of the arrow head
    for row_a in range(number // 2):
        for column_i in range(number * 2):
            print(" ", end="")
        for column_j in range(row_a + 1):
            print("*", end="")
        print()

    # Prints the next upper quarter part of the arrow head and body
    for row_b in range(height // 2):
        for column_i in range(number * 2):
            print("*", end="")
        for column_j in range(row_b + (number // 2) + 1):
            print("*", end="")
        print()

    # Prints the middle part of the arrow
    for row_c in range(number * 3):
        print("*", end="")
    print()

    # Prints the lower quarter part of the arrow head
    for row_d in range(height // 2):
        for column_i in range(number * 2):
            print("*", end="")
        for column_j in range(number - (row_d + 1)):
            print("*", end="")
        print()

    # Prints the next lower quarter part of the arrow head
    for row_e in range(number // 2):
        for column_i in range(number * 2):
            print(" ", end="")
        for column_j in range(number - (row_e + (height // 2) + 1)):
            print("*", end="")
        print()
# Checks if inputted number is greater than 5
else:
    # Prints upper half of the arrow
    for row_a in range(number - 1):
        for column_i in range(number - (row_a + 1)):
            print(" ", end="")
        for column_j in range(row_a + 1):
            print("*", end="")
        if row_a + 1 > (number // 2):
            for column_k in range(number * 2):
                print("*", end="")
        print()

    # Prints middle part of the arrow
    for row_b in range(number * 3):
        print("*", end="")
    print()

    # Prints lower half of the arrow
    for row_c in range(number - 1):
        for column_i in range(row_c + 1):
            print(" ", end="")
        for column_j in range(number - (row_c + 1)):
            print("*", end="")
        if row_c < (height // 2):
            for column_k in range(number * 2):
                print("*", end="")
        print()