import json
import os

FILE_NAME = "students.json"
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        students = json.load(file)
else:
    students = []


students = []
def show_menu():
    print("\n===== Student Management System =====")
    print("1. Add New Student")
    print("2. View All Students")
    print("3. Search Student by ID")
    print("4. Update Student Record")
    print("5. Delete Student Record")
    print("6. Calculate Average GPA")
    print("7. Sort Students by GPA")
    print("8. Exit")
    
def add_student():
    student_id = input("Enter Student ID: ")

    for student in students:
        if student["id"] == student_id:
            print("Error: Student ID already exists!")
            return

    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    program = input("Enter Program: ")
    contact = input("Enter Contact Number: ")
    email = input("Enter Email: ")
    
    gpa = float(input("Enter GPA (0.0 - 4.0): "))
    
    if gpa < 0.0 or gpa > 4.0:
        print("Error: GPA must be between 0.0 and 4.0")
        return

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "program": program,
        "contact": contact,
        "email": email,
        "gpa": gpa
    }

    students.append(student)
    save_data()
    print("Student added successfully!")
    
def view_students():
    if len(students) == 0:
        print("No students found.")
        return

    for student in students:
        print("---------------------------------")
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Program:", student["program"])
        print("Contact:", student["contact"])
        print("Email:", student["email"])
        print("GPA:", student["gpa"])
        save_data()
        
def search_student():
    student_id = input("Enter Student ID to search: ")
    for student in students:
        if student["id"] == student_id:
            print("Student Found:")
            print(student)
            return
        save_data()
    print("Student not found.")

def delete_student():
    student_id = input("Enter Student ID to delete: ")
    for student in students:
        if student["id"] == student_id:
            confirm = input(f"Are you sure you want to delete {student['name']}? (yes/no): ").lower()
            if confirm == "yes":
                students.remove(student)
                print("Student deleted successfully.")
            else:
                print("Deletion canceled.")
            return
        save_data()
    print("Student not found.")
    
def calculate_average():
    if len(students) == 0:
        print("No students to calculate average.")
        return

    total = 0
    for student in students:
        total += student["gpa"]

    average = total / len(students)
    save_data()
    print("Average GPA:", round(average, 2))
    
def sort_students():
    students.sort(key=lambda x: x["gpa"], reverse=True)
    save_data()
    print("Students sorted by GPA (Highest to Lowest).")
    
def update_student():
    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student["id"] == student_id:
            confirm = input(f"Are you sure you want to update {student['name']}'s record? (yes/no): ").lower()
            if confirm != "yes":
                print("Update canceled.")
                return
                save_data()
            print("Leave blank if you don't want to change the value.")

            new_name = input("New Name: ")
            if new_name != "":
                student["name"] = new_name

            new_age = input("New Age: ")
            if new_age != "":
                student["age"] = int(new_age)

            new_program = input("New Program: ")
            if new_program != "":
                student["program"] = new_program

            new_contact = input("New Contact: ")
            if new_contact != "":
                student["contact"] = new_contact

            new_email = input("New Email: ")
            if new_email != "":
                student["email"] = new_email

            new_gpa = input("New GPA (0.0 - 4.0): ")
            if new_gpa != "":
                new_gpa = float(new_gpa)
                if 0.0 <= new_gpa <= 4.0:
                    student["gpa"] = new_gpa
                else:
                    print("Invalid GPA. Keeping old value.")

            print("Student updated successfully!")
            return
            save_data()
    print("Student not found.")

def save_data():
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)
    
while True:
    show_menu()
    choice = input("Choose an option: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        calculate_average()
    elif choice == "7":
        sort_students()
    elif choice == "8":
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Try again.")
        