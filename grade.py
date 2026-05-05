score = int(input("Input score: "))
letter_grade = ""

if score <= 100 and score >= 91:
    letter_grade = "A"
elif score <= 90 and score >= 81:
    letter_grade = "B"
elif score <= 80 and score >= 71:
    letter_grade = "C"
elif score <= 70 and score >= 61:
    letter_grade = "D"
elif score <= 60 and score >= 1:
    letter_grade = "F"
else:
    letter_grade = "Invalid"
print("Letter grade:", letter_grade)