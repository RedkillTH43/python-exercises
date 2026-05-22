# Title: Number Generator GUI
# Description: Create a GUI program with an Entry widget for user input, Button labeled "Generate Numbers", Textbox or Listbox to display output
# Author: John Lawrence Tamio

# Import necessary modules
import tkinter as tk
from tkinter import messagebox

# Initialize the main screen
root = tk.Tk()
root.title("Number Generator GUI")
root.geometry("600x600")

# Displays output in a Listbox widget
def display_output(input_num):
    # Checks if input is invalid
    try:
        input_num = int(input_num)
    except ValueError:
        messagebox.showerror("Error", "Invalid input, please try again.")
        return

    # Checks if Listboxes are empty, if not then empty it
    if lst_numbers.size():
        lst_numbers.delete(0, lst_numbers.size())
    if lst_even_numbers.size():
        lst_even_numbers.delete(0, lst_even_numbers.size())
    if lst_sum_numbers.size():
        lst_sum_numbers.delete(0, lst_sum_numbers.size())

    # Create temporary variable for holding sum value
    sum_numbers = 0

    # Loop through inputted number
    for number in range(1, int(input_num) + 1):
        # Inserts given number into Listbox
        lst_numbers.insert(number, str(number))

        # Checks if number is even
        if number % 2 == 0:
            # Inserts given number into Listbox
            lst_even_numbers.insert(number, str(number))

        # Adds each number to the sum
        sum_numbers += number

    # Inserts sum to list
    lst_sum_numbers.insert(1, str(sum_numbers))

    # Updates sizes of Listbox according to contents
    lst_numbers.config(height=lst_numbers.size(), yscrollcommand=scrl_numbers.set)
    if lst_numbers.size() >= 10:
        lst_numbers.config(height=10)

    lst_even_numbers.config(height=lst_even_numbers.size(), yscrollcommand=scrl_even_numbers.set)
    if lst_even_numbers.size() >= 10:
        lst_even_numbers.config(height=10)

    lst_sum_numbers.config(height=lst_sum_numbers.size())

    # Display widgets inside numbers frame
    lbl_numbers.pack()
    lst_numbers.pack(side="left", fill="both", expand=1)
    scrl_numbers.pack(side="right", fill="y")

    # Display widgets inside even numbers frame
    lbl_even_numbers.pack()
    lst_even_numbers.pack(side="left", fill="both", expand=1)
    scrl_even_numbers.pack(side="right", fill="y")

    # Display widgets inside sum frame
    lbl_sum_numbers.pack()
    lst_sum_numbers.pack()

# Create frame widgets for organization
frm_numbers = tk.Frame(root)
frm_even_numbers = tk.Frame(root)
frm_sum_numbers = tk.Frame(root)

# Create initial widgets for input
lbl_heading = tk.Label(root, text="Number Generator GUI", font=("Arial", 25))
ent_number = tk.Entry(root)
btn_generate = tk.Button(root, text="Generate Numbers", command=lambda: display_output(ent_number.get()))

# Create Scrollbar widgets for each Listbox widget
scrl_numbers = tk.Scrollbar(frm_numbers, orient="vertical")
scrl_even_numbers = tk.Scrollbar(frm_even_numbers, orient="vertical")

# Create Label widgets for titles
lbl_numbers = tk.Label(frm_numbers, text="All Numbers:")
lbl_even_numbers = tk.Label(frm_even_numbers, text="All Even Numbers:")
lbl_sum_numbers = tk.Label(frm_sum_numbers, text="Sum of All Numbers:")

# Create Listbox widgets for outputs
lst_numbers = tk.Listbox(frm_numbers, yscrollcommand=scrl_numbers.set)
lst_even_numbers = tk.Listbox(frm_even_numbers, yscrollcommand=scrl_even_numbers.set)
lst_sum_numbers = tk.Listbox(frm_sum_numbers)

# Updates scrollbars
scrl_numbers.config(command=lst_numbers.yview)
scrl_even_numbers.config(command=lst_even_numbers.yview)

# Display widgets
lbl_heading.pack(pady=5)
ent_number.pack(pady=5)
btn_generate.pack(pady=5)
frm_numbers.pack(side="left", padx=15, pady=5, anchor="n")
frm_even_numbers.pack(side="left", padx=15, pady=5, anchor="n")
frm_sum_numbers.pack(side="left", padx=15, pady=5, anchor="n")

# Ensure screen is running
root.mainloop()
