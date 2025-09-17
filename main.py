from database_handler import DatabaseHandler

db = DatabaseHandler()

while True:
    print("\n===== Student Management System =====")
    print("1. View All Students")
    print("2. Add Student")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")
    
    choice = int(input("Enter choice: "))

    if choice == 1:
        students = db.view_students()
        for s in students:
            print(s)
        

    elif choice == 2:
        roll = int(input("Enter Roll No: "))
        name = input("Enter Name: ")
        dept = input("Enter Department: ")
        age = int(input("Enter Age: "))
        per = float(input("Enter Percentage: "))
        db.add_student(roll, name, dept, age, per)

    elif choice == 3:
        roll = int(input("Enter Roll No to search: "))
        student = db.search_student(roll)
        print(student if student else "Student not found!")

    elif choice == 4:
        roll = int(input("Enter Roll No to update: "))
        name = input("Enter New Name: ")
        dept = input("Enter New Department: ")
        age = int(input("Enter New Age: "))
        per = float(input("Enter New Percentage: "))
        db.update_student(roll, name, dept, age, per)

    elif choice == 5:
        roll = int(input("Enter Roll No to delete: "))
        db.delete_student(roll)

    elif choice == 6:
        print("Exiting... Bye!")
        break

    else:
        print("Invalid choice! Try again.")
