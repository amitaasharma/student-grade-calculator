def calculate_grade(marks):
    if marks >= 90:
        return "A", "Excellent work! 🌟"
    elif marks >= 80:
        return "B", "Very Good! Keep it up! 👍"
    elif marks >= 70:
        return "C", "Good effort! You can do even better 🙂"
    elif marks >= 60:
        return "D", "You passed. Keep practicing 💪"
    else:
        return "F", "Don't worry, try again! You will improve 🌱"


name = input("Enter student name: ")

while True:
    try:
        marks = int(input("Enter marks (0-100): "))
        if 0 <= marks <= 100:
            break
        else:
            print("Invalid marks! Please enter a value between 0 and 100.")
    except ValueError:
        print("Invalid input! Please enter numeric marks only.")

grade, message = calculate_grade(marks)

print("\n📊 RESULT FOR", name.upper())
print("Marks:", marks, "/100")
print("Grade:", grade)
print("Message:", message)
