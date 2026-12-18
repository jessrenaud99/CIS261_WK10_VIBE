#Jessyka Renaud
#CIS261
#WK10 VIBE Coding

import os
import sys


FILE_NAME = "student_grades.txt"


def calculate_average(test1, test2, test3):
    return (test1 + test2 + test3) / 3


def calculate_grade(average):
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def get_menu_choice():
    prompt = "Choose an option (1-5, ESC to exit): "
    print(prompt, end="", flush=True)

    if not sys.stdin.isatty():
        return input().strip().lower()

    if os.name == "nt":
        import msvcrt

        key = msvcrt.getwch()
    else:
        import termios
        import tty

        file_descriptor = sys.stdin.fileno()
        original_settings = termios.tcgetattr(file_descriptor)
        try:
            tty.setraw(file_descriptor)
            key = sys.stdin.read(1)
        finally:
            termios.tcsetattr(file_descriptor, termios.TCSADRAIN, original_settings)

    if key == "\x1b":
        print("ESC")
    else:
        print(key)
    return key.lower()


def get_required_text(prompt):
    while True:
        value = input(prompt).strip()
        if not value:
            print("This field cannot be empty.")
        elif "|" in value:
            print("Please do not include the pipe character (|).")
        else:
            return value


def get_test_score(test_number):
    while True:
        try:
            score = float(input(f"Enter Test {test_number} score (0-100): "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if 0 <= score <= 100:
            return score
        print("Score must be between 0 and 100.")


def add_student(students):
    print("\nAdd a student")
    name = get_required_text("Student name: ")
    student_id = get_required_text("Student ID: ")
    test1 = get_test_score(1)
    test2 = get_test_score(2)
    test3 = get_test_score(3)
    average = calculate_average(test1, test2, test3)

    students.append(
        {
            "name": name,
            "id": student_id,
            "test1": test1,
            "test2": test2,
            "test3": test3,
            "average": average,
            "grade": calculate_grade(average),
        }
    )
    print(f"Student record added for {name}.")


def display_students(students):
    if not students:
        print("\nNo student records to display.")
        return

    name_width = max(len("Name"), *(len(student["name"]) for student in students))
    id_width = max(len("Student ID"), *(len(student["id"]) for student in students))
    header = (
        f"{'Name':<{name_width}}  {'Student ID':<{id_width}}  "
        f"{'Test 1':>7}  {'Test 2':>7}  {'Test 3':>7}  {'Average':>7}  Grade"
    )
    print(f"\n{header}")
    print("-" * len(header))
    for student in students:
        print(
            f"{student['name']:<{name_width}}  {student['id']:<{id_width}}  "
            f"{student['test1']:>7.2f}  {student['test2']:>7.2f}  "
            f"{student['test3']:>7.2f}  {student['average']:>7.2f}  "
            f"{student['grade']}"
        )


def display_class_statistics(students):
    if not students:
        print("\nNo student records are available for statistics.")
        return

    averages = [student["average"] for student in students]
    print("\nClass statistics")
    print(f"Highest average: {max(averages):.2f}")
    print(f"Lowest average:  {min(averages):.2f}")
    print(f"Class average:   {sum(averages) / len(averages):.2f}")


def search_students(students):
    if not students:
        print("\nNo student records to search.")
        return

    search_term = input("\nEnter a student name to search for: ").strip().casefold()
    if not search_term:
        print("Please enter a name to search for.")
        return

    matches = [
        student for student in students
        if search_term in student["name"].casefold()
    ]
    if matches:
        display_students(matches)
    else:
        print(f"No students found matching '{search_term}'.")


def load_students(filename=FILE_NAME):
    students = []
    try:
        with open(filename, "r", encoding="utf-8") as student_file:
            for line_number, line in enumerate(student_file, start=1):
                fields = line.rstrip("\r\n").split("|")
                if len(fields) != 7:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                name, student_id, test1, test2, test3, saved_average, saved_grade = fields
                try:
                    scores = [float(test1), float(test2), float(test3)]
                    float(saved_average)
                except ValueError:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                if not name or not student_id or not saved_grade:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue
                if any(not 0 <= score <= 100 for score in scores):
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                average = calculate_average(*scores)
                students.append(
                    {
                        "name": name,
                        "id": student_id,
                        "test1": scores[0],
                        "test2": scores[1],
                        "test3": scores[2],
                        "average": average,
                        "grade": calculate_grade(average),
                    }
                )
    except FileNotFoundError:
        print("No saved student records found. Starting with an empty list.")
    except (OSError, UnicodeError) as error:
        print(f"Could not load student records: {error}")

    return students


def save_students(students, filename=FILE_NAME):
    try:
        with open(filename, "w", encoding="utf-8") as student_file:
            for student in students:
                student_file.write(
                    f"{student['name']}|{student['id']}|"
                    f"{student['test1']:.2f}|{student['test2']:.2f}|"
                    f"{student['test3']:.2f}|{student['average']:.2f}|"
                    f"{student['grade']}\n"
                )
    except (OSError, UnicodeError) as error:
        print(f"Could not save student records: {error}")
        return False

    print(f"Saved {len(students)} student record(s) to {filename}.")
    return True


def main():
    students = load_students()
    print("\nStudent Grade Calculator")

    try:
        while True:
            print("\n1. Add a student")
            print("2. Display all students")
            print("3. Show class statistics")
            print("4. Search by student name")
            print("5. Exit")
            choice = get_menu_choice()

            if choice in ("\x1b", "esc", "5"):
                break
            if choice == "1":
                add_student(students)
            elif choice == "2":
                display_students(students)
            elif choice == "3":
                display_class_statistics(students)
            elif choice == "4":
                search_students(students)
            else:
                print("Invalid choice. Select 1-5 or press ESC to exit.")
    except (EOFError, KeyboardInterrupt):
        print("\nInput ended. Exiting the program.")
    finally:
        save_students(students)

    print("Goodbye!")


if __name__ == "__main__":
    main()

