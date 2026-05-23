# Title: Checkbox Activity
# Description: Create a GUI program titled "Student Skills Survey"
# Author: John Lawrence Tamio

import tkinter as tk
from tkinter import messagebox

# Initializes main screen
root = tk.Tk()
root.title("Student Skills Survey")
root.geometry("500x500")

# Declare necessary variable
skills = ["Python", "Web Development", "Networking", "Graphic Design", "Database Management"]

# Displays selected skills
def show_selected_skills():
    # Declare array to hold selected skills
    selected_skills = []

    # Loops through each variable
    for skill in range(len(skills)):
        # Checks if variable is 1 and add it to selected skills
        if var_skills[skill].get():
            selected_skills.append(skills[skill])

    # Turns an array to a string
    skills_info = ""
    for skill in selected_skills:
        skills_info += ", " + skill
    skills_info = skills_info.strip(", ")

    # Change to None if empty
    if not skills_info:
        skills_info = "None"

    # Display selected skills
    messagebox.showinfo("Selected Skills", message=f"Skills: {skills_info}")

# Create widgets
lbl_title = tk.Label(root, text="Student Skills Survey", font=("Arial", 25))
frm_skills = tk.Frame(root)
lbl_skills = tk.Label(frm_skills, text="Select your skills:")
btn_show = tk.Button(frm_skills, text="Show Selected Skills", command=show_selected_skills)
var_skills = []
chk_skills = []

# Creates integer variables in a loop
for var_skill in range(len(skills)):
    var_skills.append(tk.IntVar())

# Creates Checkbox widgets in a loop
for chk_skill in range(len(skills)):
    chk_skills.append(tk.Checkbutton(frm_skills, text=skills[chk_skill], variable=var_skills[chk_skill]))

# Display widgets
lbl_title.pack(pady=5)
frm_skills.pack(pady=5)

# Display Label widget in skills frame
lbl_skills.grid(row=0, column=0, pady=10)

# Display each Checkbox widget in skills frame
for chk_skill in range(len(skills)):
    chk_skills[chk_skill].grid(row=chk_skill + 1, column=0, sticky=tk.W)

# Display Button widget in skills frame
btn_show.grid(row=len(skills) + 1, column=0, pady=10)

# Ensures main screen is running
root.mainloop()
