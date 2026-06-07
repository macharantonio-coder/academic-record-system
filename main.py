from students.student_manager import add_student
from courses.course_manager import add_course
from grades.grade_manager import add_grade
from reports.report_generator import generate_report

while True:
    print("\n===== ACADEMIC RECORD SYSTEM =====")
    print("1. Add Student")
    print("2. Add Course")
    print("3. Add Grade")
    print("4. View Report")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        add_course()

    elif choice == "3":
        add_grade()

    elif choice == "4":
        generate_report()

    elif choice == "5":
        print("Program Ended.")
        break

    else:
        print("Invalid choice. Try again.")