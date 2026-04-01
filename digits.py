size = 5
for row_a in range(size):
    if row_a == 0:
        print(" ", end="")
        for column_i in range(size):
            print("_", end="")
        print("\t\t\t\t", end="")
        for column_j in range(size):
            print("_", end="")
        print("\t\t", end="")
        for column_k in range(size):
            print("_", end="")
        print()
    elif row_a == size - 1:
        print("|", end="")
        for column_i in range(size):
            print("_", end="")
        print("|", end="\t\t")
        print("|", end="\t\t")
        print("|", end="")
        for column_j in range(size - 1):
            print("_", end="")
        print("\t\t", end="")
        for column_k in range(size - 1):
            print("_", end="")
        print("|", end="\t\t")
        for column_l in range(size + 1):
            print(" ", end="")
        print("|")
    else:
        print("|", end="")
        for column_i in range(size):
            print(" ", end="")
        print("|", end="\t\t")
        print("|", end="\t\t")
        if row_a > size // 2:
            print("|", end="\t\t\t")
            for column_k in range(size - 1):
                print(" ", end="")
            print("|", end="\t\t")
            for column_l in range(size + 1):
                print(" ", end="")
            print("|", end="")
        elif row_a == size // 2:
            for column_j in range(size - 1):
                print("_", end="")
            print("|", end="\t\t")
            for column_k in range(size - 1):
                print("_", end="")
            print("|", end="\t\t")
            print("|", end="")
            for column_l in range(size):
                print("_", end="")
            print("|", end="")
        elif row_a < size // 2:
            for column_k in range(size - 1):
                print(" ", end="")
            print("|", end="\t\t")
            for column_l in range(size - 1):
                print(" ", end="")
            print("|", end="\t\t")
            print("|", end="")
            for column_q in range(size):
                print(" ", end="")
            print("|", end="")
        print()
