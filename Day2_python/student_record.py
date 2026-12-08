
import json
students = []
def add_student():
    print("\n--- Add Student Details ---")
    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    mark1 = int(input("Enter Subject 1 Marks: "))
    mark2 = int(input("Enter Subject 2 Marks: "))
    mark3 = int(input("Enter Subject 3 Marks: "))
    student = {"id": student_id, "name": name, "marks": [mark1, mark2, mark3]}
    students.append(student)
    print("Student added successfully!")
    
def display_students():
    print("\n--- Student Records ---")
    if len(students) == 0:
        print("No student records found.")
    else:
        for student in students:
            print("\nStudent ID:", student["id"])
            print("Student Name:", student["name"])
            print("Subject 1 Marks:", student["marks"][0])
            print("Subject 2 Marks:", student["marks"][1])
            print("Subject 3 Marks:", student["marks"][2])
            
def search_student():
    student_id = input("\nEnter Student ID to search: ")
    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found!")
            print("Student ID:", student["id"])
            print("Student Name:", student["name"])
            print("Marks:", student["marks"])
            return
        print("Student not found.")

def calculate_average():
    if len(students) == 0:
        print("No student records available.")
    else:
        for student in students:
            total = sum(student["marks"])
            average = total / 3
            print("\nStudent Name:", student["name"])
            print("Average Marks:", average)

def save_records():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)
        print("Records saved successfully!")
def load_records():
    global students
    try:
        with open("students.json", "r") as file:
            students = json.load(file)
            print("Records loaded successfully!")
    except FileNotFoundError:
        print("No previous records found.")

def main():
    load_records()

    while True:
        print("\n===== STUDENT RECORD MANAGEMENT =====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Calculate Average Marks")
        print("5. Save Records")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            calculate_average()
        elif choice == "5":
            save_records()
        elif choice == "6":
            save_records()
            print("Thank you for using Student Record Management!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
