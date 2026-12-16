
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["StudentDB"]
students = db["students"]

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        id = int(input("Enter Student ID: "))
        name = input("Enter Student Name: ")
        age = int(input("Enter Student Age: "))
        course = input("Enter Student Course: ")
        marks = int(input("Enter Student Marks: "))

        add = {
            "student_id": id,
            "name": name,
            "age": age,
            "course": course,
            "marks": marks
        }

        students.insert_one(add)
        print("Student added successfully!")

    elif choice == 2:
        print("\n----- ALL STUDENTS -----")

        for i in students.find():
            print(i)

    elif choice == 3:
        id = int(input("Enter Student ID: "))

        result = students.find_one({"student_id": id})

        if result:
            print("Student Found!")
            print(result)
        else:
            print("Student not found.")

    elif choice == 4:
        id = int(input("Enter Student ID: "))
        name = input("Enter new Student Name: ")

        result = students.update_one(
            {"student_id": id},
            {"$set": {"name": name}}
        )

        if result.modified_count > 0:
            print("Student updated successfully!")
        elif result.matched_count > 0:
            print("Name is already the same.")
        else:
            print("Student not found.")

    elif choice == 5:
        id = int(input("Enter Student ID: "))

        result = students.delete_one({"student_id": id})

        if result.deleted_count > 0:
            print("Student deleted successfully!")
        else:
            print("Student not found.")

    elif choice == 6:
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please enter 1 to 6.")
