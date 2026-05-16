# Title: Personal Profile
# Description: A windows form for making a personal profile with information
# Author: John Lawrence Tamio

import tkinter as tk
from tkinter import messagebox

# Initializes main screen
root = tk.Tk()
root.title("Personal Profile")
root.geometry("500x1000")

# Supporting global variables
MAX_SUBJECTS = 6
hobbies = ["Drawing", "Coding", "Running", "Guitar", "Singing", "Dancing"]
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
    for hobby in selected_hobbies:
        hobby_info = hobby_info + ", " + hobby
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

# Restricts subject checkboxes once max reached
def disable_subjects():
    current_subjects = 0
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

# Evaluate birth month and return respective zodiac sign (simplify)
def month_to_zodiac(month):
    zodiac = ""
    match month.lower():
        case "january":
            zodiac = "Aquarius"
        case "february":
            zodiac = "Pisces"
        case "march":
            zodiac = "Aries"
        case "april":
            zodiac = "Taurus"
        case "may":
            zodiac = "Gemini"
        case "june":
            zodiac = "Cancer"
        case "july":
            zodiac = "Leo"
        case "august":
            zodiac = "Virgo"
        case "september":
            zodiac = "Libra"
        case "october":
            zodiac = "Scorpio"
        case "november":
            zodiac = "Sagittarius"
        case "december":
            zodiac = "Capricorn"
        case _:
            zodiac = "Invalid"
    return zodiac

# Declare variables for hobbies
var_drawing = tk.BooleanVar()
var_coding = tk.BooleanVar()
var_running = tk.BooleanVar()
var_guitar = tk.BooleanVar()
var_singing = tk.BooleanVar()
var_dancing = tk.BooleanVar()
hobbies_variables = [var_drawing, var_coding, var_running, var_guitar, var_singing, var_dancing]

# Declare variable for gender
var_gender = tk.StringVar()

# Declare variable for birth month
var_birthmonth = tk.StringVar()

# Declare variable for course
var_course = tk.StringVar()

# Declare variables for subjects
var_chem = tk.BooleanVar()
var_phys = tk.BooleanVar()
var_calc1 = tk.BooleanVar()
var_calc2 = tk.BooleanVar()
var_filipino = tk.BooleanVar()
var_contemp = tk.BooleanVar()
var_rva = tk.BooleanVar()
var_purcom = tk.BooleanVar()
var_nstp = tk.BooleanVar()
var_pathfit = tk.BooleanVar()
var_comprog = tk.BooleanVar()
var_eeshop = tk.BooleanVar()
var_meorientation = tk.BooleanVar()
var_basicelec = tk.BooleanVar()
subject_variables = [
    var_chem, var_phys, var_calc1, var_calc2,var_filipino, var_contemp, var_rva, var_purcom,
    var_nstp, var_pathfit, var_comprog, var_eeshop, var_meorientation, var_basicelec
]

# Create frame widgets to group related widgets
frm_form = tk.Frame(root)

frm_heading = tk.Frame(frm_form)
frm_name = tk.Frame(frm_form)
frm_gender = tk.Frame(frm_form)
frm_hobbies = tk.Frame(frm_form)
frm_birthmonth = tk.Frame(frm_form)
frm_course = tk.Frame(frm_form)
frm_subject = tk.Frame(frm_form)
frm_buttons = tk.Frame(frm_form)

# Create widgets for heading
lbl_header = tk.Label(frm_heading, text="My Personal Profile", font="Times 40")

# Create label widgets for input labels
lbl_firstname = tk.Label(frm_name, text="First Name: *")
lbl_lastname = tk.Label(frm_name, text="Last Name: *")
lbl_age = tk.Label(frm_name, text="Age: *")
lbl_gender = tk.Label(frm_gender, text="Gender: *")
lbl_hobbies = tk.Label(frm_hobbies, text="Hobbies:")
lbl_birthmonth = tk.Label(frm_birthmonth, text="Birth Month: *")
lbl_course = tk.Label(frm_course, text="Course: *")
lbl_subject = tk.Label(frm_subject, text="Subject:")

# Create entry widgets for inputs
ent_firstname = tk.Entry(frm_name, width=20)
ent_lastname = tk.Entry(frm_name, width=20)
ent_age = tk.Entry(frm_name, width=5)

# Create radiobutton widgets for gender input
rad_male = tk.Radiobutton(frm_gender, text="Male", variable=var_gender, value="Male")
rad_female = tk.Radiobutton(frm_gender, text="Female", variable=var_gender, value="Female")
rad_others = tk.Radiobutton(frm_gender, text="Others", variable=var_gender, value="Others")

# Create checkbutton widgets for hobbies inputs
chk_drawing = tk.Checkbutton(frm_hobbies, text="Drawing", variable=var_drawing)
chk_coding = tk.Checkbutton(frm_hobbies, text="Coding", variable=var_coding)
chk_running = tk.Checkbutton(frm_hobbies, text="Running", variable=var_running)
chk_guitar = tk.Checkbutton(frm_hobbies, text="Guitar", variable=var_guitar)
chk_singing = tk.Checkbutton(frm_hobbies, text="Singing", variable=var_singing)
chk_dancing = tk.Checkbutton(frm_hobbies, text="Dancing", variable=var_dancing)
hobbies_checkboxes = [chk_drawing, chk_coding, chk_running, chk_guitar, chk_singing, chk_dancing]

# Create radiobutton widgets for birth month input
rad_january = tk.Radiobutton(frm_birthmonth, text="January", variable=var_birthmonth, value="January")
rad_february = tk.Radiobutton(frm_birthmonth, text="February", variable=var_birthmonth, value="February")
rad_march = tk.Radiobutton(frm_birthmonth, text="March", variable=var_birthmonth, value="March")
rad_april = tk.Radiobutton(frm_birthmonth, text="April", variable=var_birthmonth, value="April")
rad_may = tk.Radiobutton(frm_birthmonth, text="May", variable=var_birthmonth, value="May")
rad_june = tk.Radiobutton(frm_birthmonth, text="June", variable=var_birthmonth, value="June")
rad_july = tk.Radiobutton(frm_birthmonth, text="July", variable=var_birthmonth, value="July")
rad_august = tk.Radiobutton(frm_birthmonth, text="August", variable=var_birthmonth, value="August")
rad_september = tk.Radiobutton(frm_birthmonth, text="September", variable=var_birthmonth, value="September")
rad_october = tk.Radiobutton(frm_birthmonth, text="October", variable=var_birthmonth, value="October")
rad_november = tk.Radiobutton(frm_birthmonth, text="November", variable=var_birthmonth, value="November")
rad_december = tk.Radiobutton(frm_birthmonth, text="December", variable=var_birthmonth, value="December")

# Create radiobutton widgets for course input
rad_bsee = tk.Radiobutton(frm_course, text="BSEE", variable=var_course, value="BSEE")
rad_bsme = tk.Radiobutton(frm_course, text="BSME", variable=var_course, value="BSME")
rad_bsece = tk.Radiobutton(frm_course, text="BSECE", variable=var_course, value="BSECE")
rad_deet = tk.Radiobutton(frm_course, text="DEET", variable=var_course, value="DEET")

# Create checkbutton widgets for subject inputs
chk_chem = tk.Checkbutton(frm_subject, text="Chemistry for Engineers", variable=var_chem, command=disable_subjects)
chk_phys = tk.Checkbutton(frm_subject, text="Physics for Engineers", variable=var_phys, command=disable_subjects)
chk_calc1 = tk.Checkbutton(frm_subject, text="Calculus 1", variable=var_calc1, command=disable_subjects)
chk_calc2 = tk.Checkbutton(frm_subject, text="Calculus 2", variable=var_calc2, command=disable_subjects)
chk_filipino = tk.Checkbutton(frm_subject, text="Filipinolohiya", variable=var_filipino, command=disable_subjects)
chk_contemp = tk.Checkbutton(frm_subject, text="The Contemporary World", variable=var_contemp, command=disable_subjects)
chk_rva = tk.Checkbutton(frm_subject, text="Reading Visual Arts", variable=var_rva, command=disable_subjects)
chk_purcom = tk.Checkbutton(frm_subject, text="Purposive Communication", variable=var_purcom, command=disable_subjects)
chk_nstp = tk.Checkbutton(frm_subject, text="NSTP", variable=var_nstp, command=disable_subjects)
chk_pathfit = tk.Checkbutton(frm_subject, text="Pathfit", variable=var_pathfit, command=disable_subjects)
chk_comprog = tk.Checkbutton(frm_subject, text="Computer Programming", variable=var_comprog, command=disable_subjects)
chk_eeshop = tk.Checkbutton(frm_subject, text="EE Shop Practice and Electrical Code", variable=var_eeshop, command=disable_subjects)
chk_meorientation = tk.Checkbutton(frm_subject, text="ME Orientation", variable=var_meorientation, command=disable_subjects)
chk_basicelec = tk.Checkbutton(frm_subject, text="Basic Electronics 1", variable=var_basicelec, command=disable_subjects)
subject_checkboxes = [
    chk_chem, chk_phys, chk_calc1, chk_calc2, chk_filipino, chk_contemp, chk_rva, chk_purcom,
    chk_nstp, chk_pathfit, chk_comprog, chk_eeshop, chk_meorientation, chk_basicelec
]

# Create button widgets for submitting and resetting
btn_reset = tk.Button(frm_buttons, text="Reset", command=reset_input)
btn_submit = tk.Button(frm_buttons, text="Submit", command=submit_input)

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
rad_male.grid(row=1, column=0, sticky=tk.W)
rad_female.grid(row=2, column=0, sticky=tk.W)
rad_others.grid(row=3, column=0, sticky=tk.W)

# Display checkbox widgets for hobbies input
lbl_hobbies.grid(row=0, column=0, sticky=tk.W, columnspan=2)
chk_drawing.grid(row=1, column=0, sticky=tk.W)
chk_coding.grid(row=2, column=0, sticky=tk.W)
chk_running.grid(row=3, column=0, sticky=tk.W)
chk_guitar.grid(row=1, column=1, sticky=tk.W)
chk_singing.grid(row=2, column=1, sticky=tk.W)
chk_dancing.grid(row=3, column=1, sticky=tk.W)

# Display radiobutton widgets in birth month frame
lbl_birthmonth.grid(row=0, column=0, sticky=tk.W, columnspan=3)
rad_january.grid(row=1, column=0, sticky=tk.W)
rad_february.grid(row=2, column=0, sticky=tk.W)
rad_march.grid(row=3, column=0, sticky=tk.W)
rad_april.grid(row=4, column=0, sticky=tk.W)
rad_may.grid(row=1, column=1, sticky=tk.W)
rad_june.grid(row=2, column=1, sticky=tk.W)
rad_july.grid(row=3, column=1, sticky=tk.W)
rad_august.grid(row=4, column=1, sticky=tk.W)
rad_september.grid(row=1, column=2, sticky=tk.W)
rad_october.grid(row=2, column=2, sticky=tk.W)
rad_november.grid(row=3, column=2, sticky=tk.W)
rad_december.grid(row=4, column=2, sticky=tk.W)

# Display radiobutton widgets in course frame
lbl_course.grid(row=0, column=0, sticky=tk.W)
rad_bsee.grid(row=1, column=0, sticky=tk.W)
rad_bsme.grid(row=2, column=0, sticky=tk.W)
rad_bsece.grid(row=3, column=0, sticky=tk.W)
rad_deet.grid(row=4, column=0, sticky=tk.W)

# Display checkbox widgets in subject frame
lbl_subject.grid(row=0, column=0, sticky=tk.W)
chk_chem.grid(row=1, column=0, sticky=tk.W)
chk_phys.grid(row=2, column=0, sticky=tk.W)
chk_calc1.grid(row=3, column=0, sticky=tk.W)
chk_calc2.grid(row=4, column=0, sticky=tk.W)
chk_filipino.grid(row=5, column=0, sticky=tk.W)
chk_contemp.grid(row=6, column=0, sticky=tk.W)
chk_rva.grid(row=7, column=0, sticky=tk.W)
chk_purcom.grid(row=1, column=1, sticky=tk.W)
chk_nstp.grid(row=2, column=1, sticky=tk.W)
chk_pathfit.grid(row=3, column=1, sticky=tk.W)
chk_comprog.grid(row=4, column=1, sticky=tk.W)
chk_eeshop.grid(row=5, column=1, sticky=tk.W)
chk_meorientation.grid(row=6, column=1, sticky=tk.W)
chk_basicelec.grid(row=7, column=1, sticky=tk.W)

# Display button widgets in buttons frame
btn_reset.grid(row=0, column=0)
btn_submit.grid(row=0, column=1)

# Display frames in root main screen
frm_heading.grid(row=0, column=0, sticky=tk.W, pady=15)
frm_name.grid(row=1, column=0, sticky=tk.W, pady=5)
frm_gender.grid(row=2, column=0, sticky=tk.W, pady=5)
frm_hobbies.grid(row=3, column=0, sticky=tk.W, pady=5)
frm_birthmonth.grid(row=4, column=0, sticky=tk.W, pady=5)
frm_course.grid(row=5, column=0, sticky=tk.W, pady=5)
frm_subject.grid(row=6, column=0, sticky=tk.W, pady=5)
frm_buttons.grid(row=7, column=0, pady=10)

frm_form.pack(pady=5, padx=10)

root.mainloop()