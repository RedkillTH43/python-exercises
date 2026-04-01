number = int(input("Input number: "))
print("Multiplication Table")

for row in range(number + 1):
    print(row, end="\t")
    for column in range(1, number + 1):
        if row == 0:
            print(column, end="\t")
        else:
            print(row * column, end="\t")
    print()