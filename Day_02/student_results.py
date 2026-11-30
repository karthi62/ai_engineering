
SUBJECTS = ["Maths", "Science", "English"]


def read_marks(subject):
    while True:
        marks = float(input(f"Enter {subject} marks (0-100): "))

        if 0 <= marks <= 100:
            return marks

        print("Invalid marks. Try again.")


def calculate_average(marks_list):
    return sum(marks_list) / len(marks_list)


def assign_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


def is_pass(marks_list, pass_mark=40):
    for marks in marks_list:
        if marks < pass_mark:
            return False

    return True


def print_report(name, subjects, marks_list):
    average = calculate_average(marks_list)
    grade = assign_grade(average)
    result = is_pass(marks_list)

    print("\n========== STUDENT REPORT ==========")
    print(f"Student Name: {name}")

    for subject, marks in zip(subjects, marks_list):
        print(f"{subject}: {marks:.2f}")

    print(f"Average: {average:.2f}")
    print(f"Grade: {grade}")
    print(f"Result: {'PASS' if result else 'FAIL'}")
    print("====================================")


def print_class_summary(results):
    if not results:
        print("\nNo student records found.")
        return

    total_average = 0
    topper_name = ""
    topper_average = -1

    for name, marks_list in results:
        average = calculate_average(marks_list)
        total_average += average

        if average > topper_average:
            topper_average = average
            topper_name = name

    class_average = total_average / len(results)

    print("\n========== CLASS SUMMARY ==========")
    print(f"Total Students: {len(results)}")
    print(f"Class Average: {class_average:.2f}")
    print(f"Class Topper: {topper_name}")
    print(f"Topper Average: {topper_average:.2f}")
    print("===================================")


def main():
    results = []

    while True:
        name = input("\nStudent name (or 'quit'): ")

        if name.lower() == "quit":
            break

        marks_list = []

        for subject in SUBJECTS:
            marks = read_marks(subject)
            marks_list.append(marks)

        results.append((name, marks_list))

        print_report(name, SUBJECTS, marks_list)

    print_class_summary(results)


if __name__ == "__main__":
    main()
