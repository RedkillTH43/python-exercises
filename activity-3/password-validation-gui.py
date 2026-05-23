# Title: Password Validation GUI
# Description: Create a password validation system using a while loop concept with Password Entry widget, Submit Button, Label for result.
# Author: John Lawrence Tamio

import tkinter as tk

# Initializes main screen
root = tk.Tk()
root.title("Password Validator GUI")
root.geometry("500x500")

# Declares necessary variable
PASSWORD = "python123"

# Handles submit button
def submit_password():
    # Get value of inputted password
    password = ent_password.get()

    # Loops if inputted password is not equal to defined password
    while password != PASSWORD:
        lbl_result.config(text="Incorrect Password.")
        lbl_result.pack(pady=5)
        return

    # Displays access if correct password
    lbl_result.config(text="Access Granted.")
    lbl_result.pack(pady=5)


# Create widgets
lbl_heading = tk.Label(root, text="Password Validation GUI", font=("Arial", 25))
ent_password = tk.Entry(root)
btn_submit = tk.Button(root, text="Submit", command=submit_password)
lbl_result = tk.Label(root)

# Display widgets
lbl_heading.pack(pady=5)
ent_password.pack(pady=5)
btn_submit.pack(pady=5)

# Ensures main screen is running
root.mainloop()
