

def get_class_size():
    # Get number of students.
    while True:
        try:
            count = int(input("Enter number of students: "))

            if count > 0:
                return count

            print("Enter at least one student.")

        except ValueError:
            print("Invalid input! Enter a whole number.")


def get_student_name(number):
    # Get student name.
    while True:
        name = input(f"Enter name of student {number}: ").strip().title()

        if name:
            return name

        print("Name cannot be empty!")


def get_valid_mark(name):
    # student marks between 0 and 100.
    while True:
        try:
            mark = float(input(f"Enter marks for {name}: "))

            if 0 <= mark <= 100:
                return mark

            print("Marks must be between 0 and 100.")

        except ValueError:
            print("Invalid input! Enter numeric marks.")


def show_analysis(names, marks):
    # Calculate and display class performance.

    average = sum(marks) / len(marks)

    highest = max(marks)
    lowest = min(marks)

    passed = sum(1 for mark in marks if mark >= 50)
    failed = len(marks) - passed

    # Find students with highest and lowest marks.
    highest_students = [
        names[i] for i in range(len(marks))
        if marks[i] == highest
    ]

    lowest_students = [
        names[i] for i in range(len(marks))
        if marks[i] == lowest
    ]

    print("\n" + "=" * 50)
    print("             CLASS MARKS REPORT")
    print("=" * 50)

    print(f"Total Students : {len(names)}")
    print(f"Class Average  : {average:.2f}")

    print(f"Highest Marks  : {highest:.2f}")
    print(f"Highest Scorer : {', '.join(highest_students)}")

    print(f"Lowest Marks   : {lowest:.2f}")
    print(f"Lowest Scorer  : {', '.join(lowest_students)}")

    print(f"Passed Students: {passed}")
    print(f"Failed Students: {failed}")

    # Display students scoring above class average.
    print("\nStudents Above Class Average:")

    found = False

    for i in range(len(marks)):
        if marks[i] > average:
            print(f"{names[i]} : {marks[i]:.2f}")
            found = True

    if not found:
        print("No students above average.")

    # Sort marks from highest to lowest.
    print("\nMarks Sorted (Highest to Lowest):")

    sorted_marks = sorted(marks, reverse=True)

    for mark in sorted_marks:
        print(f"{mark:.2f}")

    print("=" * 50)


def main():
    # Collect student names and marks in separate lists.

    print("\n========== CLASS MARKS ANALYZER ==========")

    student_names = []
    student_marks = []

    total_students = get_class_size()

    for number in range(1, total_students + 1):

        print(f"\n--- Student {number} ---")

        name = get_student_name(number)
        mark = get_valid_mark(name)

        student_names.append(name)
        student_marks.append(mark)

    show_analysis(student_names, student_marks)


if __name__ == "__main__":
    main()
