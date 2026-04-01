number = int(input("Input number: "))
height = number
if number % 2 == 0:
    height -= 1
if number <= 5:
    for row_a in range(number // 2):
        for column_i in range(number * 2):
            print(" ", end="")
        for column_j in range(row_a + 1):
            print("*", end="")
        print()

    for row_b in range(height // 2):
        for column_i in range(number * 2):
            print("*", end="")
        for column_j in range(row_b + (number // 2) + 1):
            print("*", end="")
        print()

    for row_c in range(number * 3):
        print("*", end="")
    print()

    for row_d in range(height // 2):
        for column_i in range(number * 2):
            print("*", end="")
        for column_j in range(number - (row_d + 1)):
            print("*", end="")
        print()

    for row_e in range(number // 2):
        for column_i in range(number * 2):
            print(" ", end="")
        for column_j in range(number - (row_e + (height // 2) + 1)):
            print("*", end="")
        print()
else:
    for row_a in range(number - 1):
        for column_i in range(number - (row_a + 1)):
            print(" ", end="")
        for column_j in range(row_a + 1):
            print("*", end="")
        if row_a + 1 > (number // 2):
            for column_k in range(number * 2):
                print("*", end="")
        print()

    for row_b in range(number * 3):
        print("*", end="")
    print()

    for row_c in range(number - 1):
        for column_i in range(row_c + 1):
            print(" ", end="")
        for column_j in range(number - (row_c + 1)):
            print("*", end="")
        if row_c < (height // 2):
            for column_k in range(number * 2):
                print("*", end="")
        print()