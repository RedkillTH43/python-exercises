# Title: The Password Checker
# Description: Filter out weak passwords that are less than 8 characters long.
# Author: John Lawrence Tamio

"""
passwords = []
number_of_passwords = int(input("Enter number of passwords: "))

for number in range(number_of_passwords):
    password = input("Enter password: ")
    if len(password) >= 8:
        passwords.append(password)

print(passwords)
"""

"""
def check_password(passwords):
    passwords = passwords.strip("[]").replace("\"", "").split(", ")
    for password in passwords:
        if len(password) < 8:
            passwords.remove(password)
    print("Output: ", passwords)

inputted_passwords = input("Input: ")
check_password(inputted_passwords)
"""

def check_password(passwords):
    for password in passwords:
        if len(password) < 8:
            passwords.remove(password)
    return passwords

input_passwords = ["abc123", "securePass1", "hello", "myP@ssw0rd"]
print(f"Output: {check_password(input_passwords)}")