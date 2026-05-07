# Title: File Organizer
# Description: Help a computer sort through a messy folder by picking out specific image files.
# Author: Jomel Amo

def messy_file(files):
    for f in files:
        if f.lower().endswith("py") or f.lower().endswith("csv"):
            files.remove(f)
    return files

files = ["photo.jpg", "script.py", "logo.png", "data.csv"]
print(messy_file(files))