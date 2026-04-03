picking_term = True
picking_option = True
attendance_record = {"Prelim" : [], "Midterm" : [], "Semi-finals" : [], "Finals" : []}
class_standing_record = {"Prelim" : [], "Midterm" : [], "Semi-finals" : [], "Finals" : []}
major_exam_record = {"Prelim" : "", "Midterm" : "", "Semi-finals" : "", "Finals" : ""}
master_record = (attendance_record, class_standing_record, major_exam_record)
MAX_ATTENDANCE_PER_TERM = 4
MAX_UNIT_PER_TERM = 5

name = input("Name: ")
section = input("Section: ")

while picking_term:
    print("[1] - Prelim\n[2] - Midterm\n[3] - Semi-Final\n[4] - Finals\n[5] - Exit")
    term_grade = int(input("Enter Term Grade: "))
    print()
    match term_grade:
        case 1:
            chosen_term = "Prelim"
        case 2:
            chosen_term = "Midterm"
        case 3:
            chosen_term = "Semi-finals"
        case 4:
            chosen_term = "Finals"
        case 5:
            break
        case _:
            chosen_term = "Invalid"
    print(f"{chosen_term.upper()}:")
    while picking_option:
        print("[1] - Attendance\n[2] - Class Standing\n[3] - Major Exam\n[4] - Print Result\n[5] - Exit")
        option = int(input("Enter Options: "))
        print()
        match option:
            case 1:
                if len(master_record[0][chosen_term]) == 3:
                    print()
                num_attendance_record = int(input("Enter number of Attendance Record: "))
                while len(master_record[0][chosen_term]) < 3:
                    if num_attendance_record >= 3:
                        break
                    print("Must be at least 3 records.")
                    num_attendance_record = int(input("Enter number of Attendance Record: "))
                for record in range(num_attendance_record):
                    date = input("Date: ")
                    remarks = input("Remarks: ")
                    master_record[0][chosen_term].append(f"{date} - {remarks}")
            case 2:
                num_class_standing_record = int(input("Enter number of Class Standing Record: "))
                while len(master_record[0][chosen_term]) < 3:
                    if num_class_standing_record >= 3:
                        break
                    print("Must be at least 3 records.")
                    num_class_standing_record = int(input("Enter number of Class Standing Record: "))
                for record in range(num_class_standing_record):
                    grade = input("Quiz/Activity/Case Study Grade: ")
                    master_record[1][chosen_term].append(grade)
            case 3:
                grade = input(f"{chosen_term} Grade: ")
                master_record[2][chosen_term] = grade
            case 4:
                for row in range(9):
                    if row in range(0, 9, 2):
                        for column in range(75):
                            print("=", end="")
                        print()
                    elif row % 2 != 0:
                        max_row = 1
                        is_major_exam_printed = False
                        match row:
                            case 1:
                                term = "Prelim"
                            case 3:
                                term = "Midterm"
                            case 5:
                                term = "Semi-finals"
                            case 7:
                                term = "Finals"
                            case _:
                                term = "Invalid"
                        for index in range(len(master_record) - 1):
                            if len(master_record[index][term]) > max_row:
                                max_row = len(master_record[index][term])
                        print(f"| {term.upper().ljust(11)} | Attendance           | Class Standing    | Major Exam     |")
                        for record_row in range(max_row):
                            try:
                                record_attendance = master_record[0][term][record_row].ljust(20)
                            except IndexError:
                                record_attendance = "                    "
                            try:
                                record_class_standing = master_record[1][term][record_row].ljust(17)
                            except IndexError:
                                record_class_standing = "                 "
                            record_major_exam = master_record[2][term].ljust(14)
                            if not len(master_record[2][term]) or not master_record[2][term]:
                                record_major_exam = "              "
                            print(f"|             | {record_attendance} | {record_class_standing} | {record_major_exam} |")
                    else:
                        print("Invalid option")
            case 5:
                break
        print()
print("The program has exited successfully!")