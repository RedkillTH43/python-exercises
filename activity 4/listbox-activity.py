# Title: Listbox Activity
# Description: Create a GUI program for Favorite Programming Languages
# Author: John Lawrence Tamio

import tkinter as tk
from tkinter import messagebox

# Initializes main screen
root = tk.Tk()
root.title("Favorite Programming Languages")
root.geometry("600x400")

# Declare necessary variable
prog_languages = ["Python", "Java", "JavaScript", "C++", "C#", "Lua"]

# Display selected programming language
def display_choice():
    # Get index of currently selected option
    selected_language = lst_languages.curselection()[0]

    # Display chosen programming language
    messagebox.showinfo(title="Info", message=f"You have chosen: {prog_languages[selected_language]}")

# Create widgets
lbl_title = tk.Label(root, text="Favorite Programming Languages", font=("Arial", 25))
lbl_heading = tk.Label(root, text="Choose your favorite programming language:")
lst_languages = tk.Listbox(root, height=len(prog_languages), selectmode=tk.SINGLE)
btn_display = tk.Button(root, text="Display Choice", command=display_choice)

# Populate options of Listbox widget
for option in range(len(prog_languages)):
    lst_languages.insert(option, prog_languages[option])

# Display widgets
lbl_title.pack(pady=5)
lbl_heading.pack(pady=5)
lst_languages.pack(pady=5)
btn_display.pack(pady=5)

# Ensures main screen is running
root.mainloop()
