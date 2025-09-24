
students = []   

# Function to add a student
def add_student():
    name = input("Enter student name: ")
    roll = int(input("Enter roll number: "))
    marks = list(map(int, input("Enter marks in 3 subjects (space separated): ").split()))
    grade = input("Enter grade: ")

    student = dict(name=name, rollno=roll, marks=marks, grade=grade)
    students.append(student)
    print("✅ Student added successfully!\n")

# Function to calculate average marks
def avg(marks):
    return sum(marks) / len(marks)


def result(marks):
    if avg(marks) >= 35:
        return "Pass"
    else:
        return "Fail"

def show_students():
    if not students:
        print("⚠️ No students found!\n")
        return
    print("\n📌 Student Details:")
    for s in students:
        print("Name:", s["name"])
        print("Roll No:", s["rollno"])
        print("Marks:", s["marks"])
        print("Grade:", s["grade"])
        print("Average:", avg(s["marks"]))
        print("Result:", result(s["marks"]))
        print("-" * 40)

# Function to delete student by roll number
def delete_student():
    roll = int(input("Enter roll number to delete: "))
    for s in students:
        if s["rollno"] == roll:
            students.remove(s)
            print("❌ Student deleted successfully!\n")
            return
    print("⚠️ Student not found!\n")

def menu():
    while True:
        print("===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Show Students")
        print("3. Delete Student")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            show_students()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            print("👋 Exiting... Thank you!")
            break
        else:
            print("⚠️ Invalid choice! Try again.\n")

menu()
