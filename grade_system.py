'''Function to convert marks to grades'''
def mark_to_grade(mark):
    if mark >= 90 and mark <= 100:
        return "A"
    elif mark >= 80 and mark <= 89:
        return "B"
    elif mark >= 70 and mark <= 79:
        return "C"
    elif mark >= 60 and mark <= 69:
        return "D"
    else:
        return "E"

grade_description = {
    "A": "Excellent",
    "B": "Very Good",
    "C": "Good",
    "D": "Average",
    "E": "Needs Improvement"
}

'''Getting the Input from the user and validating it'''
user_input = input("Enter mark (0-100): ").strip()

'''Error handling for invalid input'''
try:
    mark = int(user_input)
except ValueError:
    print("Invalid input. Please enter a whole number between 0 and 100.")
    exit()

if mark < 0 or mark > 100:
    print("Invalid mark. Mark must be between 0 and 100.")
    exit()

'''Getting the grade & description'''
grade = mark_to_grade(mark)
print(f"Mark entered: {mark} -> Grade: {grade} ({grade_description[grade]})")

