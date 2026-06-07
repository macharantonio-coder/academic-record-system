def add_grade():
    student_id = input("Enter Student ID: ")
    course_id = input("Enter Course ID: ")
    grade = input("Enter Grade: ")

    with open("data/grades.txt", "a") as file:
        file.write(student_id + "," + course_id + "," + grade + "\n")

    print("Grade added successfully!")