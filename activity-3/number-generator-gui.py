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
    lst_numbers.config(height=lst_numbers.size())
    lst_even_numbers.config(height=lst_even_numbers.size())
    lst_sum_numbers.config(height=lst_sum_numbers.size())

    # Displays Listbox widgets
    lbl_numbers.grid(row=0, column=0, pady=5)
    lst_numbers.grid(row=1, column=0, pady=5, sticky=tk.N)
    lbl_even_numbers.grid(row=0, column=1, pady=5)
    lst_even_numbers.grid(row=1, column=1, pady=5, sticky=tk.N)
    lbl_sum_numbers.grid(row=0, column=2, pady=5)
    lst_sum_numbers.grid(row=1, column=2, pady=5, sticky=tk.N)

# Create initial widgets for input
frm_output = tk.Frame(root)
lbl_heading = tk.Label(root, text="Number Generator GUI", font=("Arial", 25))
ent_number = tk.Entry(root)
btn_generate = tk.Button(root, text="Generate Numbers", command=lambda: display_output(ent_number.get()))

# Create Label widgets for titles
lbl_numbers = tk.Label(frm_output, text="All Numbers:")
lbl_even_numbers = tk.Label(frm_output, text="All Even Numbers:")
lbl_sum_numbers = tk.Label(frm_output, text="Sum of All Numbers:")

# Create Listbox widgets for outputs
lst_numbers = tk.Listbox(frm_output)
lst_even_numbers = tk.Listbox(frm_output)
lst_sum_numbers = tk.Listbox(frm_output)

# Display widgets
lbl_heading.pack(pady=5)
ent_number.pack(pady=5)
btn_generate.pack(pady=5)
frm_output.pack(pady=5)

# Ensure screen is running
root.mainloop()
