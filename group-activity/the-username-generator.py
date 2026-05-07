# Title: The Username Generator
# Description: Create usernames from full names by combining first + last name, lowercased, separated by a dot.
# Author: Chelsey Janne Encinas


def username_generator(name_list):
    usernames = []

    for name in name_list:
        parts = name.split(" ")
        username = parts[0].lower() + "." + parts[1].lower()
        usernames.append(username)

    return usernames

names = ["John Doe", "Jane Smith"]

result = username_generator(names)
print(result)