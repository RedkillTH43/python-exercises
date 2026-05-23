# Title: Multiplication Table GUI
# Description: Create a GUI multiplication table generator with an Entry widget for a number, Button "Generate Table", Text widget for output.
# Using a for loop, display the multiplication table from 1 to 10
# Author: John Lawrence Tamio

import tkinter as tk
from tkinter import messagebox

# Initialize main screen
root = tk.Tk()
root.title("Multiplication Table GUI")
root.geometry("900x600")

# Generate a multiplication table
def generate_table():
    # Ensures input is an integer
    try:
        input_num = int(ent_input.get())
    except ValueError:
        messagebox.showerror("Error", "Invalid input, please try again.")
        return

    # Checks if Text widget has contents, if it does then empty it
    if txt_output.size():
        txt_output.delete(0.0, 'end')

    # Enables Text widget for updating contents
    txt_output.config(state='normal')

    # Create supporting variable
    multiplication_info = ""

    # Creates the multiplication table row by row
    for row in range(1, input_num + 1):
        for column in range(1, input_num + 1):
            multiplication_info += f"{str(row * column)}".ljust((input_num // 10) + 3)

        # Checks if current row is not last row then add new line
        if not row == input_num:
            multiplication_info += "\n"

        # Inserts current row to the Text widget
        txt_output.insert(float(row), multiplication_info)

        # Reset the current row value
        multiplication_info = ""

    # Updates size of Text widget based on input
    txt_output.config(width=((input_num // 10) + 3) * input_num, height=input_num)

    # Disables Text widget to prevent editing
    txt_output.config(state="disabled")

    # Displays Text widget
    txt_output.pack(pady=5)

# Create widgets
lbl_heading = tk.Label(root, text="Multiplication Table GUI", font=("Arial", 25))
ent_input = tk.Entry(root)
btn_generate = tk.Button(root, text="Generate Table", command=generate_table)
txt_output = tk.Text(root, width=40, height=10)

# Display widgets
lbl_heading.pack(pady=5)
ent_input.pack(pady=5)
btn_generate.pack(pady=5)

# Ensures main screen is displayed
root.mainloop()