# Declares collection of records
attendance_record = {"Prelim" : [], "Midterm" : [], "Semi-finals" : [], "Finals" : []}
class_standing_record = {"Prelim" : [], "Midterm" : [], "Semi-finals" : [], "Finals" : []}
major_exam_record = {"Prelim" : [], "Midterm" : [], "Semi-finals" : [], "Finals" : []}
final_grade_record = {"Prelim" : 0.00, "Midterm" : 0.00, "Semi-finals" : 0.00, "Finals" : 0.00}
project_score = ""
master_record = (attendance_record, class_standing_record, major_exam_record, final_grade_record)

# Declares constants used in calculation
MINIMUM_RECORD = 3
MAXIMUM_RECORD = 5
MAXIMUM_SCORE = 60
MAXIMUM_EXAM_SCORE = 100
ATTENDANCE_PERCENTAGE = 0.20
CLASS_STANDING_PERCENTAGE = 0.40

# Declares variables used in calculation
major_exam_percentage = 0.40
final_grade_percentage = 0.20
total_present = 0
total_score = 0
max_row = 1
overall_grade = 0.00
is_major_exam_printed = False

# Asks user for their name and section
name = input("Name: ")
section = input("Section: ")

# Allows for looping indefinitely while picking a term until exited
while True:
    # Prints term choices
    print("[1] - Prelim\n[2] - Midterm\n[3] - Semi-Final\n[4] - Finals\n[5] - Exit")

    # Asks user for input based on choices
    term_grade = int(input("Enter Term Grade: "))
    print()

    # Checks what term is inputted and assigns it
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

    # Prints chosen term
    print(f"{chosen_term.upper()}:")

    # Allows for looping indefinitely while picking an option until exited
    while True:
        # Prints options for the chosen term
        print("[1] - Attendance\n[2] - Class Standing\n[3] - Major Exam\n[4] - Print Result\n[5] - Exit")

        # Asks user for input based on options
        option = int(input("Enter Options: "))
        print()

        # Checks what option is inputted and processes it accordingly
        match option:
            # Checks if option is Attendance
            case 1:
                # Checks if current number of attendance records in chosen term is less than 5
                if len(master_record[0][chosen_term]) < MAXIMUM_RECORD:
                    # Asks user for number of attendance records to input
                    num_attendance_record = int(input("Enter number of Attendance Record: "))

                    # Loops while current number of attendance records is less than 3
                    # or the current number of records plus inputted number of records is greater than 5
                    while len(master_record[0][chosen_term]) < 3 or (len(master_record[0][chosen_term]) + num_attendance_record) > MAXIMUM_RECORD:
                        # Checks if inputted number of records is greater than or equal to 3 and less than or equal to 5
                        # as well as the current number of records is less than 3.
                        # If it is, then it stops the loop
                        if 3 <= num_attendance_record <= MAXIMUM_RECORD and len(master_record[0][chosen_term]) < 3:
                            break

                        # Checks if current number of records plus inputted number of records equals to 5.
                        # If it is, then it stops the loop
                        if (len(master_record[0][chosen_term]) + num_attendance_record) == MAXIMUM_RECORD:
                            break

                        # Checks if inputted number of records is less than 3 and current number of records is less than 3
                        if num_attendance_record < 3 and len(master_record[0][chosen_term]) < 3:
                            print("Must be at least 3 records.")

                        # Checks if current number of records plus inputted number of records is greater than 5
                        elif (len(master_record[0][chosen_term]) + num_attendance_record) > MAXIMUM_RECORD:
                            print("Must not exceed maximum of 5 records.")

                        # Asks user for number of attendance records to input
                        num_attendance_record = int(input("Enter number of Attendance Record: "))

                    # Creates attendance records based on inputted number of records
                    for record in range(num_attendance_record):
                        # Asks user for date and remarks for attendance
                        date = input("Date: ")
                        remarks = input("Remarks: ")

                        # Saves the inputted date and remarks to the attendance records stored in master record
                        master_record[0][chosen_term].append(f"{date} - {remarks}")

                # Checks if number of attendance records is equal to 5
                else:
                    print("Reached maximum record.")

            # Checks if option is Class Standing
            case 2:
                # Checks if current number of class standing records in chosen term is less than 5
                if len(master_record[1][chosen_term]) < MAXIMUM_RECORD:
                    # Asks user for number of class standing records to input
                    num_class_standing_record = int(input("Enter number of Class Standing Record: "))

                    # Loops while current number of class standing records is less than 3
                    # or the current number of records plus inputted number of records is greater than 5
                    while len(master_record[1][chosen_term]) < 3 or (len(master_record[1][chosen_term]) + num_class_standing_record) > MAXIMUM_RECORD:
                        # Checks if inputted number of records is greater than or equal to 3 and less than or equal to 5
                        # as well as the current number of records is less than 3.
                        # If it is, then it stops the loop
                        if 3 <= num_class_standing_record <= MAXIMUM_RECORD and len(master_record[1][chosen_term]) < 3:
                            break

                        # Checks if current number of records plus inputted number of records equals to 5.
                        # If it is, then it stops the loop
                        if (len(master_record[1][chosen_term]) + num_class_standing_record) == MAXIMUM_RECORD:
                            break

                        # Checks if inputted number of records is less than 3 and current number of records is less than 3
                        if num_class_standing_record < 3 and len(master_record[1][chosen_term]) < 3:
                            print("Must be at least 3 records.")

                        # Checks if current number of records plus inputted number of records is greater than 5
                        elif (len(master_record[1][chosen_term]) + num_class_standing_record) > MAXIMUM_RECORD:
                            print("Must not exceed maximum of 5 records.")

                        # Asks user for number of class standing records to input
                        num_class_standing_record = int(input("Enter number of Class Standing Record: "))

                    # Creates class standing records based on inputted number of records
                    for record in range(num_class_standing_record):
                        # Asks user for grade on quiz/activity/case study
                        grade = input("Quiz/Activity/Case Study Grade: ")

                        # Checks if inputted grade is greater than 60
                        while int(grade) > MAXIMUM_SCORE:
                            # Checks if inputted grade is less than or equal to 60.
                            # If it is, then it stops the loop
                            if int(grade) <= MAXIMUM_SCORE:
                                break

                            # Prints message if inputted grade is greater than 60
                            print("Scores must not exceed 60 points.")

                            # Asks user for grade on quiz/activity/case study
                            grade = input("Quiz/Activity/Case Study Grade: ")

                        # Saves the inputted grade to the class standing records stored in master record
                        master_record[1][chosen_term].append(grade)

                # Checks if number of attendance records is equal to 5
                else:
                    print("Reached maximum record.")

            # Checks if option is Major Exam
            case 3:
                # Checks if current number of major exam records in chosen term is less than 1
                if len(master_record[2][chosen_term]) < 1:
                    # Asks user for grade on major exam
                    grade = input(f"{chosen_term} Grade: ")

                    # Checks if inputted grade is greater than 100
                    while int(grade) > MAXIMUM_EXAM_SCORE:
                        # Checks if inputted grade is less than or equal to 100.
                        # If it is, then it stops the loop
                        if int(grade) <= MAXIMUM_SCORE:
                            break

                        # Prints message if inputted grade is greater than 100
                        print("Exam scores must not exceed 100 points.")

                        # Asks user for grade on major exam
                        grade = input(f"{chosen_term} Grade: ")

                    # Saves the inputted grade to the major exam records stored in master record
                    master_record[2][chosen_term].append(grade)

                    # Checks if chosen term is finals
                    if chosen_term == "Finals":
                        # Asks user for grade on project
                        project_score = input("Project Grade: ")

                        # Checks if inputted grade is greater than 100
                        while int(project_score) > MAXIMUM_EXAM_SCORE:
                            # Checks if inputted grade is less than or equal to 100.
                            # If it is, then it stops the loop
                            if int(project_score) <= MAXIMUM_EXAM_SCORE:
                                break

                            # Prints message if inputted grade is greater than 100
                            print("Project scores must not exceed 100 points.")

                            # Asks user for grade on project
                            project_score = input("Project Grade: ")
                # Checks if number of major exam record is equal to 1
                else:
                    print("Reached maximum record.")

            # Checks if option is Print Result
            case 4:
                # Creates rows for the table
                for row in range(9):
                    # Checks if current row is even
                    if row % 2 == 0:
                        # Prints 75 equal sign characters as table dividers
                        for column in range(75):
                            print("=", end="")
                        print()

                    # Checks if current row is odd
                    else:
                        # Resets variables to default value
                        max_row = 1
                        is_major_exam_printed = False

                        # Checks current row and assigns its respective terms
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

                        # Loops through each record in master record
                        for index in range(len(master_record) - 1):
                            # Checks if length of current record in current term is greater than 1
                            if len(master_record[index][term]) > max_row:
                                # Assigns its length to be the max row
                                max_row = len(master_record[index][term])

                        # Prints header of the current term of the table
                        print(f"| {term.upper().ljust(11)} | Attendance           | Class Standing    | Major Exam     |")

                        # Creates rows for the records based on max rows
                        for record_row in range(max_row):
                            # Adds spaces to the attendance record of the term.
                            # If errors occur, replace variable with empty string.
                            try:
                                record_attendance = master_record[0][term][record_row].ljust(20)
                            except IndexError:
                                record_attendance = "                    "

                            # Adds spaces to the class standing record of the term.
                            # If errors occur, replace variable with empty string.
                            try:
                                record_class_standing = master_record[1][term][record_row].ljust(17)
                            except IndexError:
                                record_class_standing = "                 "

                            # Adds spaces to the major exam record of the term.
                            # If errors occur, replace variable with empty string.
                            try:
                                record_major_exam = master_record[2][term][0].ljust(14)
                            except IndexError:
                                record_major_exam = "              "

                            # Checks if major exam is already printed
                            if is_major_exam_printed:
                                # Replace variable with empty string
                                record_major_exam = "              "
                            is_major_exam_printed = True

                            # Prints row contents
                            print(f"|             | {record_attendance} | {record_class_standing} | {record_major_exam} |")

                        # Resets variables to default value
                        total_present = 0
                        total_score = 0
                        overall_grade = 0.00
                        major_exam_percentage = 0.40
                        final_grade_percentage = 0.20

                        # Loops through attendance records of current term
                        for attendance in master_record[0][term]:
                            # Checks if record is present
                            if "present" in attendance.lower():
                                # Adds 1 to total number of present
                                total_present += 1

                        # Loops through class standing records of current term
                        for class_standing in master_record[1][term]:
                            # Adds each score to total score
                            total_score += int(class_standing)

                        # Calculates attendance grade by dividing total present by 5 and multiplying by 20%
                        attendance_grade = (total_present / MAXIMUM_RECORD) * ATTENDANCE_PERCENTAGE

                        # Calculates class standing grade by dividing total score by maximum scores which is 300 and multiplying by 40%
                        class_standing_grade = (total_score / (MAXIMUM_SCORE * MAXIMUM_RECORD)) * CLASS_STANDING_PERCENTAGE

                        # Checks if major exam records is not empty
                        if len(master_record[2][term]):
                            # Converts major exam to integer
                            major_exam_score = int(master_record[2][term][0])

                            # Calculates major exam grade by dividing major exam score by 100 and multiplying by 40%
                            major_exam_grade = (major_exam_score / MAXIMUM_EXAM_SCORE) * major_exam_percentage

                            # Calculates term final grade by adding grades in attendance, class standing, and major exam then multiplying by 20%
                            master_record[3][term] = (attendance_grade + class_standing_grade + major_exam_grade) * final_grade_percentage

                        # Checks if term is finals
                        if term == "Finals":
                            # Changes variables for finals term final grade calculation
                            major_exam_percentage = 0.20
                            project_percentage = 0.20
                            final_grade_percentage = 0.40

                            # Checks if major exam grade is not empty
                            if len(master_record[2][term]):
                                # Converts major exam to integer
                                major_exam_score = int(master_record[2][term][0])

                                # Calculates major exam grade by dividing major exam score by 100 and multiplying by 20%
                                major_exam_grade = (major_exam_score / MAXIMUM_EXAM_SCORE) * major_exam_percentage

                                # Calculates project grade by dividing project score by 100 and multiplying by 20%
                                project_grade = (int(project_score) / MAXIMUM_EXAM_SCORE) * project_percentage

                                # Calculates term final grade by adding grades in attendance, class standing, and major exam then multiplying by 40%
                                master_record[3][term] = (attendance_grade + class_standing_grade + major_exam_grade + project_grade) * final_grade_percentage

                # Loops through final grade records
                for final_grade in list(master_record[3].values()):
                    # Skips current final grade record if empty
                    if not final_grade:
                        continue

                    # Adds final grade to overall grade
                    overall_grade += final_grade

                # Prints overall grade
                print(f"Overall Grade: {overall_grade}")

            # Checks if option is Exit and break the loop
            case 5:
                break
        print()

# Prints exit message
print("The program has exited successfully!")