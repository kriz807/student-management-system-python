students = []

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        student = {
            "id": input("Enter ID: "),
            "name": input("Enter Name: "),
            "age": int(input("Enter Age: ")),
            "course": input("Enter Course: "),
            "marks": float(input("Enter Marks: "))
        }
        students.append(student)
        print("Student added successfully!")

    elif choice == '2':
        for s in students:
            print(s)

    elif choice == '3':
        name = input("Enter name to search: ")
        for s in students:
            if s["name"].lower() == name.lower():
                print(s)
                break
        else:
            print("Student not found")

    elif choice == '4':
        sid = input("Enter ID to update: ")
        for s in students:
            if s["id"] == sid:
                s["marks"] = float(input("Enter new marks: "))
                print("Updated successfully")
                break
        else:
            print("Student not found")

    elif choice == '5':
        sid = input("Enter ID to delete: ")
        for s in students:
            if s["id"] == sid:
                students.remove(s)
                print("Deleted successfully")
                break
        else:
            print("Student not found")

    elif choice == '6':
        print("Exiting...")
        break
