# Title: Personal Profile
# Description: A windows form for making a personal profile with information
# Author: John Lawrence Tamio

import tkinter as tk
from tkinter import messagebox

# Initializes main screen
root = tk.Tk()
root.title("Personal Profile")
root.geometry("500x950")

# Supporting global variables
MAX_SUBJECTS = 6
genders = ["Male", "Female", "Others"]
courses = ["BSEE", "BSME", "BSECE", "DEET"]
hobbies = ["Drawing", "Coding", "Running", "Guitar", "Singing", "Dancing"]
months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
subjects = [
    "Chemistry", "Physics", "Calculus 1", "Calculus 2", "Filipinolohiya",
    "The Contemporary World", "Reading Visual Arts", "Purposive Communication", "NSTP",
    "Pathfit", "Comprog", "EE Shop", "ME Orientation", "Basic Electronics 1"
]
zodiacs = [
    "Aquarius", "Pisces", "Aries", "Taurus", "Gemini", "Cancer",
    "Leo", "Virgo", "Libra", "Scorpio", "Sagittarius", "Capricorn"
]

# Handles reset button click
def reset_input():
    ent_firstname.delete(0, "end")
    ent_lastname.delete(0, "end")
    ent_age.delete(0, "end")
    var_gender.set("")
    for i in range(len(hobbies_variables)):
        if hobbies_variables[i].get():
            hobbies_variables[i].set(False)
    var_birthmonth.set("")
    var_course.set("")
    for i in range(len(subject_variables)):
        subject_checkboxes[i].config(state="normal")
        if subject_variables[i].get():
            subject_variables[i].set(False)

# Handles submit button click
def submit_input():
    # Process inputted hobbies
    selected_hobbies = filter_hobbies()
    hobby_info = ""
    for selected_hobby in selected_hobbies:
        hobby_info = hobby_info + ", " + selected_hobby
    hobby_info = hobby_info.strip(" ,")

    # Process inputted subjects
    selected_subjects = filter_subjects()
    subject_info = ""
    for subject in selected_subjects:
        subject_info = subject_info + ", " + subject
    subject_info = subject_info.strip(" ,")

    # Process inputted birth month to include zodiac sign
    zodiac_info = month_to_zodiac(var_birthmonth.get())

    # Checks if inputs are empty
    if not ent_firstname.get():
        messagebox.showerror(title="Error", message="First name cannot be empty.")
        return

    if not ent_lastname.get():
        messagebox.showerror(title="Error", message="Last name cannot be empty.")
        return

    if not ent_age.get():
        messagebox.showerror(title="Error", message="Age cannot be empty.")
        return

    if not var_gender.get():
        messagebox.showerror(title="Error", message="Please choose your gender.")
        return

    if not var_birthmonth.get():
        messagebox.showerror(title="Error", message="Please choose your birth month.")
        return
    
    if not var_course.get():
        messagebox.showerror(title="Error", message="Please choose your course.")
        return

    # Ensures age is an integer
    try:
        age_info = int(ent_age.get())
        is_error = False
    except ValueError:
        messagebox.showerror(title="Error", message="Invalid value for Age, please try again.")
        is_error = True
        age_info = 0
        
    if not is_error:
        messagebox.showinfo(
            title="My Personal Information",
            message=f"Name: {ent_firstname.get()} {ent_lastname.get()}\n\
                    Age: {age_info}\n\
                    Gender: {var_gender.get()}\n\
                    Hobbies: {hobby_info if hobby_info else "None"}\n\
                    Birthmonth: {var_birthmonth.get()} - {zodiac_info}\n\
                    Course: {var_course.get()}\n\
                    Subject: {subject_info if subject_info else "None"}"
        )

# Disable subjects according to chosen course
def disable_special_subjects():
    if var_course.get() == "BSEE" or var_course.get() == "DEET":
        subject_checkboxes[-1].config(state="disabled")
        subject_variables[-1].set(False)
        subject_checkboxes[-2].config(state="disabled")
        subject_variables[-2].set(False)
    elif var_course.get() == "BSME":
        subject_checkboxes[-1].config(state="disabled")
        subject_variables[-1].set(False)
        subject_checkboxes[-3].config(state="disabled")
        subject_variables[-3].set(False)
    elif var_course.get() == "BSECE":
        subject_checkboxes[-3].config(state="disabled")
        subject_variables[-3].set(False)
        subject_checkboxes[-2].config(state="disabled")
        subject_variables[-2].set(False)
    else:
        return

# Restricts subject checkboxes once max reached
def disable_subjects():
    current_subjects = 0

    disable_special_subjects()

    for i in range(len(subject_variables)):
        if subject_variables[i].get():
            current_subjects += 1

    if current_subjects >= MAX_SUBJECTS:
        for i in range(len(subject_variables)):
            if not subject_variables[i].get():
                subject_checkboxes[i].config(state="disabled")
    else:
        for i in range(len(subject_variables)):
            subject_checkboxes[i].config(state="normal")
            disable_special_subjects()


# Evaluate each hobby checkbox and return result
def filter_hobbies():
    selected_hobbies = []
    for i in range(len(hobbies_variables)):
        if hobbies_variables[i].get():
            selected_hobbies.append(hobbies[i])
    return selected_hobbies

# Evaluate each subject checkbox and return result
def filter_subjects():
    selected_subjects = []
    for i in range(len(subject_variables)):
        if subject_variables[i].get():
            selected_subjects.append(subjects[i])
    return selected_subjects

# Evaluate birth month and return respective zodiac sign
def month_to_zodiac(month):
    zodiac = ""
    match month:
        case "January":
            zodiac = "Aquarius"
        case "February":
            zodiac = "Pisces"
        case "March":
            zodiac = "Aries"
        case "April":
            zodiac = "Taurus"
        case "May":
            zodiac = "Gemini"
        case "June":
            zodiac = "Cancer"
        case "July":
            zodiac = "Leo"
        case "August":
            zodiac = "Virgo"
        case "September":
            zodiac = "Libra"
        case "October":
            zodiac = "Scorpio"
        case "November":
            zodiac = "Sagittarius"
        case "December":
            zodiac = "Capricorn"
        case _:
            zodiac = "Invalid"
    return zodiac

# Declare variables for hobbies
hobbies_variables = []
for num in range(len(hobbies)):
    hobbies_variables.append(tk.BooleanVar())

# Declare variable for gender
var_gender = tk.StringVar()

# Declare variable for birth month
var_birthmonth = tk.StringVar()

# Declare variable for course
var_course = tk.StringVar()

# Declare variables for subjects
subject_variables = []
for subject_variable_num in range(len(subjects)):
    subject_variables.append(tk.BooleanVar())

# Create frame widgets to group related widgets
frm_form = tk.Frame(root)

frames = []
for frames_num in range(8):
    frames.append(tk.Frame(frm_form))

# Create widgets for heading
lbl_header = tk.Label(frames[0], text="My Personal Profile", font="Times 40")

# Create label widgets for input labels
lbl_firstname = tk.Label(frames[1], text="First Name: *")
lbl_lastname = tk.Label(frames[1], text="Last Name: *")
lbl_age = tk.Label(frames[1], text="Age: *")
lbl_gender = tk.Label(frames[2], text="Gender: *")
lbl_hobbies = tk.Label(frames[3], text="Hobbies:")
lbl_birthmonth = tk.Label(frames[4], text="Birth Month: *")
lbl_course = tk.Label(frames[5], text="Course: *")
lbl_subject = tk.Label(frames[6], text="Subject (up to 6):")

# Create entry widgets for inputs
ent_firstname = tk.Entry(frames[1], width=20)
ent_lastname = tk.Entry(frames[1], width=20)
ent_age = tk.Entry(frames[1], width=5)

# Create radiobutton widgets for gender input
genders_radiobuttons = []
for gender_num in range(len(genders)):
    genders_radiobuttons.append(tk.Radiobutton(frames[2], text=genders[gender_num], variable=var_gender, value=genders[gender_num]))

# Create checkbutton widgets for hobbies inputs
hobbies_checkboxes = []
for hobby_num in range(len(hobbies)):
    hobbies_checkboxes.append(tk.Checkbutton(frames[3], text=hobbies[hobby_num], variable=hobbies_variables[hobby_num]))

# Create radiobutton widgets for birth month input
birthmonth_radiobuttons = []
for month_num in range(len(months)):
    birthmonth_radiobuttons.append(tk.Radiobutton(frames[4], text=months[month_num], variable=var_birthmonth, value=months[month_num]))

# Create radiobutton widgets for course input
course_radiobuttons = []
for course_num in range(len(courses)):
    course_radiobuttons.append(tk.Radiobutton(frames[5], text=courses[course_num], variable=var_course, value=courses[course_num], command=disable_subjects))

# Create checkbutton widgets for subject inputs
subject_checkboxes = []
for subject_num in range(len(subjects)):
    subject_checkboxes.append(tk.Checkbutton(frames[6], text=subjects[subject_num], variable=subject_variables[subject_num], command=disable_subjects))

# Create button widgets for submitting and resetting
btn_reset = tk.Button(frames[7], text="Reset", command=reset_input)
btn_submit = tk.Button(frames[7], text="Submit", command=submit_input)

# Display widgets in heading frame
lbl_header.grid(row=0, column=0, sticky=tk.W)

# Display widgets in name frame
lbl_firstname.grid(row=0, column=0, sticky=tk.W)
ent_firstname.grid(row=1, column=0, sticky=tk.W, pady=5, padx=5)

lbl_lastname.grid(row=0, column=1, sticky=tk.W)
ent_lastname.grid(row=1, column=1, sticky=tk.W, pady=5, padx=5)

lbl_age.grid(row=2, column=0, sticky=tk.W)
ent_age.grid(row=3, column=0, sticky=tk.W, pady=5, padx=5)

# Display radiobutton widgets in gender frame
lbl_gender.grid(row=0, column=0, sticky=tk.W)
for rad_gender_num in range(len(genders)):
    genders_radiobuttons[rad_gender_num].grid(row=rad_gender_num + 1, column=0, sticky=tk.W)

# Display checkbox widgets for hobbies input
lbl_hobbies.grid(row=0, column=0, sticky=tk.W, columnspan=2)
for chk_hobby in range(len(hobbies)):
    if chk_hobby <= (len(hobbies) // 2) - 1:
        hobbies_checkboxes[chk_hobby].grid(row=chk_hobby + 1, column=0, sticky=tk.W)
    else:
        hobbies_checkboxes[chk_hobby].grid(row=chk_hobby - ((len(hobbies) // 2) - 1), column=1, sticky=tk.W)

# Display radiobutton widgets in birth month frame
lbl_birthmonth.grid(row=0, column=0, sticky=tk.W, columnspan=3)
for rad_birthmonth_num in range(len(months)):
    if rad_birthmonth_num <= (len(months) // 3) - 1:
        birthmonth_radiobuttons[rad_birthmonth_num].grid(row=rad_birthmonth_num + 1, column=0, sticky=tk.W)
    elif rad_birthmonth_num <= (len(months) // 3) * 2 - 1:
        birthmonth_radiobuttons[rad_birthmonth_num].grid(row=rad_birthmonth_num - ((len(months) // 3) - 1), column=1, sticky=tk.W)
    else:
        birthmonth_radiobuttons[rad_birthmonth_num].grid(row=rad_birthmonth_num - ((len(months) // 3) * 2 - 1), column=2, sticky=tk.W)

# Display radiobutton widgets in course frame
lbl_course.grid(row=0, column=0, sticky=tk.W)
for rad_course_num in range(len(courses)):
    course_radiobuttons[rad_course_num].grid(row=rad_course_num + 1, column=0, sticky=tk.W)

# Display checkbox widgets in subject frame
lbl_subject.grid(row=0, column=0, sticky=tk.W)
for chk_subject_num in range(len(subjects)):
    if chk_subject_num <= (len(subjects) / 2) - 1:
        subject_checkboxes[chk_subject_num].grid(row=chk_subject_num + 1, column=0, sticky=tk.W)
    else:
        subject_checkboxes[chk_subject_num].grid(row=chk_subject_num - ((len(subjects) // 2) - 1), column=1, sticky=tk.W)

# Display button widgets in buttons frame
btn_reset.grid(row=0, column=0)
btn_submit.grid(row=0, column=1)

# Display frames in root main screen
for frm_num in range(8):
    if frm_num <= 6:
        frames[frm_num].grid(row=frm_num, column=0, sticky=tk.W, pady=5)
    else:
        frames[frm_num].grid(row=frm_num, column=0, pady=10)

frm_form.pack(pady=5, padx=10)

root.mainloop()