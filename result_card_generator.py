
SUBJECTS = [
    "English",
    "Mathematics",
    "Computer Science",
    "Physics",
    "Urdu"
]


def format_name(name):
    # Remove extra spaces and capitalize the student's name.
    return name.strip().title()


def get_valid_marks(subject):
    # Validate marks between 0 and 100.
    while True:
        try:
            marks = float(input(f"Enter marks in {subject} (0-100): "))

            if 0 <= marks <= 100:
                return marks

            print("Invalid marks! Enter between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")


def calculate_percentage(total, max_total):
    # Calculate student's percentage.
    return (total / max_total) * 100


def get_grade(percentage):
    # Assign grade according to percentage.
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Fail"


def get_student_name():
    # Get and format a non-empty student name.
    while True:
        name = input("Enter student name: ")

        if name.strip():
            return format_name(name)

        print("Name cannot be empty!")


def get_roll_number():
    # Validate roll number using isdigit().
    while True:
        roll = input("Enter roll number: ").strip()

        if roll.isdigit():
            return roll

        print("Invalid roll number! Digits only.")


def main():
    # Collect student details and generate result card.

    print("\n========== STUDENT RESULT CARD ==========")

    name = get_student_name()
    roll_number = get_roll_number()

    marks = {}

    for subject in SUBJECTS:
        marks[subject] = get_valid_marks(subject)

    total = sum(marks.values())
    max_total = len(SUBJECTS) * 100

    percentage = calculate_percentage(total, max_total)
    grade = get_grade(percentage)

    # Any subject below 40 means the student fails.
    if any(mark < 40 for mark in marks.values()):
        result = "Fail"
        grade = "Fail"
    elif percentage >= 50:
        result = "Pass"
    else:
        result = "Fail"

    print("\n" + "=" * 45)
    print("             STUDENT RESULT")
    print("=" * 45)

    print(f"Student Name : {name}")
    print(f"Roll Number  : {roll_number}")

    print("-" * 45)
    print(f"{'Subject':<25}{'Marks':>10}")
    print("-" * 45)

    for subject, mark in marks.items():
        print(f"{subject:<25}{mark:>10.2f}")

    print("-" * 45)

    print(f"Total Marks  : {total:.2f}")
    print(f"Maximum Marks: {max_total}")
    print(f"Percentage   : {percentage:.2f}%")
    print(f"Grade        : {grade}")
    print(f"Result       : {result}")

    print("=" * 45)


if __name__ == "__main__":
    main()
