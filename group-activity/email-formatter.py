# Title: Email Formatter
# Description: Clean up a list of user emails so they all look professional and uniform.
# Author: Jomel Amo

def format_emails(emails):
    return [email.strip().lower() for email in emails]

emails = ["  User1@Gmail.com", "ADMIN@school.edu  "]
print(format_emails(emails))