name = input("Name: ")
section = input("Section: ")
picking_term = True
picking_option = True
while picking_term:
    print("[1] - Prelim\n[2] - Midterm\n[3] - Semi-Final\n[4] - Finals\n[5] - Exit")
    term_grade = int(input("Enter Term Grade: "))
    print()
    match term_grade:
        case 1:
            print("PRELIM")
        case 2:
            print("MIDTERM")
        case 3:
            print("SEMI-FINAL")
        case 4:
            print("FINALS")
        case 5:
            break
        case _:
            print("Invalid choice")
    while picking_option:
        print("[1] - Attendance\n[2] - Class Standing\n[3] - Major Exam\n[4] - Print Result\n[5] - Exit")
        option = int(input("Enter Options: "))
        print()
        match option:
            case 1:
                attendance_record = int(input("Enter number of Attendance Record: "))
                pass
            case 2:
                class_standing_record = int(input("Enter number of Class Standing Record: "))
                pass
            case 3:
                print("Major Exam")
            case 4:
                print("Print Result")
            case 5:
                break
        print()
print("The program has exited successfully!")