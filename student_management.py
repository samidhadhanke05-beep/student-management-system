def add_student():
    name = input("Enter Name: ")
    roll = input("Enter Roll No: ")
    phone = input("Enter Contact No: ")
    cgpa = input("Enter CGPA: ")

    with open("students.txt", "a") as file:
        file.write(f"{name},{roll},{phone},{cgpa}\n")

    print("Student data added successfully!")


def view_students():
    print("\nStudent List")

    try:
        with open("students.txt", "r") as file:
            lines = file.readlines()

            if not lines:
                print("No student records found.")
                return

            for line in lines:
                parts = line.strip().split(",")

                if len(parts) != 4:
                    print("Invalid record skipped:", line.strip())
                    continue

                name, roll, phone, cgpa = parts

                print("---------------------")
                print("Name :", name)
                print("Roll :", roll)
                print("Phone :", phone)
                print("CGPA :", cgpa)

    except FileNotFoundError:
        print("Data file not found.")


def delete_student():
    roll_delete = input("Enter Roll No to delete: ")
    found = False

    try:
        with open("students.txt", "r") as file:
            lines = file.readlines()

        with open("students.txt", "w") as file:
            for line in lines:
                parts = line.strip().split(",")

                if len(parts) != 4:
                    continue

                if parts[1] != roll_delete:
                    file.write(line)
                else:
                    found = True

        if found:
            print("Student deleted successfully!")
        else:
            print("Student not found.")

    except FileNotFoundError:
        print("Data file not found.")


def search_student():
    roll_search = input("Enter Roll No to search: ")
    found = False

    try:
        with open("students.txt", "r") as file:
            for line in file:
                parts = line.strip().split(",")

                if len(parts) != 4:
                    continue

                name, roll, phone, cgpa = parts

                if roll == roll_search:
                    print("\nStudent Found")
                    print("Name :", name)
                    print("Roll :", roll)
                    print("Phone :", phone)
                    print("CGPA :", cgpa)
                    found = True
                    break

        if not found:
            print("Student not found.")

    except FileNotFoundError:
        print("Data file not found.")


# MAIN MENU
while True:
    print("\n Student Management System ")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Search Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        delete_student()
    elif choice == "4":
        search_student()
    elif choice == "5":
        print("Program Ended")
        break
    else:
        print("Invalid data! Please enter correct choice.")
