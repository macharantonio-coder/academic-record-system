def add_course():
    course_id = input("Enter Course ID: ")
    course_name = input("Enter Course Name: ")

    with open("data/courses.txt", "a") as file:
        file.write(course_id + "," + course_name + "\n")

    print("Course added successfully!")