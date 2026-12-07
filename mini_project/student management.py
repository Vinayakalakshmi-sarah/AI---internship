
students = []

def add_student():
    name = input("Enter student name: ")

    marks = []

    for i in range(1, 6):
        mark = int(input("Enter subject " + str(i) + " marks: "))
        marks.append(mark)

    total = sum(marks)
    average = total / 5
    percentage = (total / 500) * 100

    if percentage >= 90:
        grade = "A"
    elif percentage >= 80:
        grade = "B"
    elif percentage >= 70:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "Fail"

    student = {
        "name": name,
        "total": total,
        "average": average,
        "percentage": percentage,
        "grade": grade
    }

    students.append(student)

    print("Student added successfully!")


def display_students():
    if len(students) == 0:
        print("No student records found.")
    else:
        for student in students:
            print("\nStudent Name:", student["name"])
            print("Total:", student["total"])
            print("Average:", student["average"])
            print("Percentage:", student["percentage"], "%")
            print("Grade:", student["grade"])


while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. Display Student Reports")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
