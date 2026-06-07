def generate_report():
    print("\n===== STUDENT REPORT =====")

    try:
        with open("data/grades.txt", "r") as file:
            for line in file:
                print(line.strip())

    except:
        print("No records found.")