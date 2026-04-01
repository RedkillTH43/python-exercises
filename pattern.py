number = int(input("Input number: "))
if number % 2 == 0:
    number -= 1
for row in range(number):
    print("[]", end="")
    if row == 0 or row == number - 1:
        for column in range(number - 2):
            print("[]", end="")
    elif row == (number // 2):
        for column_i in range((number // 2) - 1):
            print("  ", end="")
        print("[]", end="")
        for column_j in range((number // 2) - 1):
            print("  ", end="")
    elif row < (number // 2):
        for column_i in range(row - 1):
            print("  ", end="")
        print("[]", end="")
        for column_j in range(number - ((row + 1) * 2)):
            print("  ", end="")
        print("[]", end="")
        for column_k in range(row - 1):
            print("  ", end="")
    else:
        for column_i in range((number // 2) - (row + 1 - (number // 2))):
            print("  ", end="")
        print("[]", end="")
        for column_j in range((row * 2) - number):
            print("  ", end="")
        print("[]", end="")
        for column_k in range((number // 2) - (row + 1 - (number // 2))):
            print("  ", end="")
    print("[]")