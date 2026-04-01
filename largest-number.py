first_number = int(input("Input first number: "))
second_number = int(input("Input second number: "))
third_number = int(input("Input third number: "))
if first_number == second_number and second_number == third_number:
    print("The numbers are equal")
elif first_number > second_number and first_number > third_number:
    print("Largest number:", first_number)
elif second_number > first_number and second_number > third_number:
    print("Largest number:", second_number)
elif third_number > first_number and third_number > second_number:
    print("Largest number:", third_number)
else:
    print("There is no largest number")