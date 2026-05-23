# Title: Combobox Activity
# Description: Create a GUI Enrollment Form
# Author: John Lawrence Tamio

import tkinter as tk
from tkinter import ttk, messagebox

# Initializes main screen
root = tk.Tk()
root.title("GUI Enrollment Form")
root.geometry("500x500")

# Declare necessary variables
courses = ["BSIT", "BSCS", "BSEMC", "ACT"]
year_levels = ["1st Year", "2nd Year", "3rd Year", "4th Year"]

# Displays enrollment information
def submit():
    # Checks if widgets are empty then show error
    if not ent_student_name.get():
        messagebox.showerror("Error", "Student Name cannot be empty.")
        return
    if cbx_course.current() == -1:
        messagebox.showerror("Error", "Course cannot be empty.")
        return
    if cbx_year_level.current() == -1:
        messagebox.showerror("Error", "Year Level cannot be empty.")
        return

    # Get input values
    student_name = ent_student_name.get()
    selected_course = courses[cbx_course.current()]
    selected_year = year_levels[cbx_year_level.current()]

    # Display entered information
    messagebox.showinfo(
        title="Enrollment Information",
        message=f"Student Name: {student_name}\
                \nCourse: {selected_course}\
                \nYear Level: {selected_year}"
    )

# Create Frame widget
frm_form = tk.Frame(root)

# Create Label widgets
lbl_heading = tk.Label(root, text="GUI Enrollment Form", font=("Arial", 25))
lbl_student_name = tk.Label(frm_form, text="Student Name: *")
lbl_course = tk.Label(frm_form, text="Course: *")
lbl_year_level = tk.Label(frm_form, text="Year Level: *")

# Create input widgets
ent_student_name = tk.Entry(frm_form)
btn_submit = tk.Button(frm_form, text="Submit", command=submit)

# Create Combobox widgets
cbx_course = ttk.Combobox(frm_form, values=courses)
cbx_year_level = ttk.Combobox(frm_form, values=year_levels)

# Display widgets in form frame
lbl_student_name.grid(row=0, column=0, sticky=tk.W)
ent_student_name.grid(row=1, column=0, sticky=tk.W)
lbl_course.grid(row=2, column=0, sticky=tk.W)
cbx_course.grid(row=3, column=0, sticky=tk.W)
lbl_year_level.grid(row=4, column=0, sticky=tk.W)
cbx_year_level.grid(row=5, column=0, sticky=tk.W)
btn_submit.grid(row=6, column=0, pady=10)

# Display widgets
lbl_heading.pack(pady=10)
frm_form.pack(pady=5)

# Ensures main screen is running
root.mainloop()
