name = input("Name: ")
section = input("Section: ")
picking_term = True
picking_option = True
master_record = {}
attendance_record = []
term = ""
while picking_term:
    print("[1] - Prelim\n[2] - Midterm\n[3] - Semi-Final\n[4] - Finals\n[5] - Exit")
    term_grade = int(input("Enter Term Grade: "))
    print()
    match term_grade:
        case 1:
            print("PRELIM")
            term = "Prelim"
            master_record[term] = attendance_record
        case 2:
            print("MIDTERM")
            term = "Midterm"
            master_record[term] = attendance_record
        case 3:
            print("SEMI-FINAL")
            term = "Semi-final"
            master_record[term] = attendance_record
        case 4:
            print("FINALS")
            term = "Finals"
            master_record[term] = attendance_record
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
                num_attendance_record = int(input("Enter number of Attendance Record: "))
                for record in range(num_attendance_record):
                    date = input("Date: ")
                    remarks = input("Remarks: ")
                    master_record[term].append([date, remarks])
            case 2:
                class_standing_record = int(input("Enter number of Class Standing Record: "))
                pass
            case 3:
                print("Major Exam")
            case 4:
                for row in range(12):
                    if row == 0 or row == 3 or row == 11:
                        for column in range(61):
                            print("=", end="")
                    elif row == 1:
                        print("|", end="")
                        print("PRELIM", end="\t")
                        print("|", end=" ")
                        print("Attendance", end="\t\t\t")
                        print("|", end=" ")
                        print("Class Standing", end="\t")
                        print("|", end=" ")
                        print("Major Exam", end="\t")
                        print("|", end="")
                    elif row == 2:
                        term = "Prelim"
                        if master_record[term]:
                            for record in master_record[term]:
                                print("|", end="")
                                print("      ", end="\t")
                                print("|", end=" ")
                                print(f"{record[0]} - {record[1]}", end="\t")
                                print("|", end=" ")
                                print("              ", end="\t")
                                print("|", end=" ")
                                print("          ", end="\t")
                                print("|")
                    elif row == 4:
                        print("|", end="")
                        print("MIDTERM", end="\t")
                        print("|", end=" ")
                        print("Attendance", end="\t\t\t")
                        print("|", end=" ")
                        print("Class Standing", end="\t")
                        print("|", end=" ")
                        print("Major Exam", end="\t")
                        print("|", end="")
                    elif row == 5:
                        term = "Midterm"
                        if master_record[term]:
                            for record in master_record[term]:
                                print("|", end="")
                                print("      ", end="\t")
                                print("|", end=" ")
                                print(f"{record[0]} - {record[1]}", end="\t")
                                print("|", end=" ")
                                print("              ", end="\t")
                                print("|", end=" ")
                                print("          ", end="\t")
                                print("|")
                    print()
            case 5:
                break
        print()
print("The program has exited successfully!")