picking_term = True
picking_option = True
attendance_record = {"Prelim" : [], "Midterm" : [], "Semi-finals" : [], "Finals" : []}
class_standing_record = {"Prelim" : [], "Midterm" : [], "Semi-finals" : [], "Finals" : []}
major_exam_record = {"Prelim" : "", "Midterm" : "", "Semi-finals" : "", "Finals" : ""}
final_grade_record = {"Prelim" : 0.00, "Midterm" : 0.00, "Semi-finals" : 0.00, "Finals" : 0.00}
master_record = (attendance_record, class_standing_record, major_exam_record, final_grade_record)
project_score = ""
MINIMUM_RECORD = 3
MAXIMUM_RECORD = 5
MAXIMUM_SCORE = 60
MAXIMUM_EXAM_SCORE = 100
ATTENDANCE_PERCENTAGE = 0.20
CLASS_STANDING_PERCENTAGE = 0.40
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
                if len(master_record[0][chosen_term]) < MAXIMUM_RECORD:
                    num_attendance_record = int(input("Enter number of Attendance Record: "))
                    while len(master_record[0][chosen_term]) < 3 or (len(master_record[0][chosen_term]) + num_attendance_record) > MAXIMUM_RECORD:
                        if 3 <= num_attendance_record <= MAXIMUM_RECORD and len(master_record[0][chosen_term]) < 3:
                            break
                        if (len(master_record[0][chosen_term]) + num_attendance_record) == MAXIMUM_RECORD:
                            break
                        if num_attendance_record < 3 and len(master_record[0][chosen_term]) < 3:
                            print("Must be at least 3 records.")
                        elif (len(master_record[0][chosen_term]) + num_attendance_record) > MAXIMUM_RECORD:
                            print("Must not exceed maximum of 5 records.")
                        num_attendance_record = int(input("Enter number of A num_attendance Record: "))
                    for record in range(num_attendance_record):
                        date = input("Date: ")
                        remarks = input("Remarks: ")
                        master_record[0][chosen_term].append(f"{date} - {remarks}")
                else:
                    print("Reached maximum record.")
            case 2:
                if len(master_record[1][chosen_term]) < MAXIMUM_RECORD:
                    num_class_standing_record = int(input("Enter number of Class Standing Record: "))
                    while len(master_record[1][chosen_term]) < 3 or (len(master_record[1][chosen_term]) + num_class_standing_record) > MAXIMUM_RECORD:
                        if 3 <= num_class_standing_record <= MAXIMUM_RECORD and len(master_record[1][chosen_term]) < 3:
                            break
                        if (len(master_record[1][chosen_term]) + num_class_standing_record) == MAXIMUM_RECORD:
                            break
                        if num_class_standing_record < 3 and len(master_record[1][chosen_term]) < 3:
                            print("Must be at least 3 records.")
                        elif (len(master_record[1][chosen_term]) + num_class_standing_record) > MAXIMUM_RECORD:
                            print("Must not exceed maximum of 5 records.")
                        num_class_standing_record = int(input("Enter number of Class Standing Record: "))
                    for record in range(num_class_standing_record):
                        grade = input("Quiz/Activity/Case Study Grade: ")
                        while int(grade) > MAXIMUM_SCORE:
                            if int(grade) <= MAXIMUM_SCORE:
                                break
                            print("Scores must not exceed 20 points.")
                            grade = input("Quiz/Activity/Case Study Grade: ")
                        master_record[1][chosen_term].append(grade)
                else:
                    print("Reached maximum record.")
            case 3:
                grade = input(f"{chosen_term} Grade: ")
                master_record[2][chosen_term] = grade
                if chosen_term == "Finals":
                    project_score = input("Project Grade: ")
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

                        major_exam_percentage = 0.40
                        final_grade_percentage = 0.002
                        total_present = 0
                        total_score = 0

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
                            if is_major_exam_printed or not len(master_record[2][term]) or not master_record[2][term]:
                                record_major_exam = "              "
                            is_major_exam_printed = True

                            print(f"|             | {record_attendance} | {record_class_standing} | {record_major_exam} |")

                        for attendance in master_record[0][term]:
                            if "present" in attendance.lower():
                                total_present += 1

                        for class_standing in master_record[1][term]:
                            total_score += int(class_standing)

                        attendance_grade = (total_present / MAXIMUM_RECORD) * ATTENDANCE_PERCENTAGE
                        class_standing_grade = (total_score / (MAXIMUM_SCORE * MAXIMUM_RECORD)) * CLASS_STANDING_PERCENTAGE

                        if len(master_record[2][term]):
                            major_exam_score = int(master_record[2][term])
                            major_exam_grade = (major_exam_score / MAXIMUM_EXAM_SCORE) * major_exam_percentage
                            master_record[3][term] = (attendance_grade + class_standing_grade + major_exam_grade) * final_grade_percentage

                        if term == "Finals":
                            major_exam_percentage = 0.20
                            project_percentage = 0.20
                            final_grade_percentage = 0.004
                            if len(master_record[2][term]):
                                major_exam_score = int(master_record[2][term])
                                major_exam_grade = (major_exam_score / MAXIMUM_EXAM_SCORE) * major_exam_percentage
                                project_grade = (int(project_score) / MAXIMUM_EXAM_SCORE) * project_percentage
                                master_record[3][term] = (attendance_grade + class_standing_grade + major_exam_grade + project_grade) * final_grade_percentage

                overall_grade = 0.00

                for final_grade in list(master_record[3].values()):
                    if not final_grade:
                        break
                    overall_grade += final_grade
                print(f"Overall Grade: {overall_grade}")
            case 5:
                break
        print()
print("The program has exited successfully!")