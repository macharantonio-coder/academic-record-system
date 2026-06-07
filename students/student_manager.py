def add_student():
    student_id =input("Enter student ID: ")
    student_name = input("Enter student Name:")

    with open("data/students.txt", "a") as file:
        file.write(student_id + "," + student_name + "\n")

        print("student added successfully")