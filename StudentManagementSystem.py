# ============================================================
# DevSphere Internship Program - Week 1 Task
# Console-Based Student Management System
#
# Language: Python
# Concepts Used:
# - Classes & Objects
# - Object-Oriented Programming (OOP)
# - Lists
# - Functions
# - Menu Driven Program
# - User Input
#
# Developed By:
# Muzamil Asghar
#
# ============================================================


class Student:
    """
    Student Class
    Stores student information.
    """

    def __init__(self, student_id, name, age, course):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course

    def display(self):
        print("-" * 60)
        print(f"Student ID : {self.student_id}")
        print(f"Name       : {self.name}")
        print(f"Age        : {self.age}")
        print(f"Course     : {self.course}")
        print("-" * 60)


class StudentManagementSystem:

    def __init__(self):
        self.students = []

    # -----------------------------
    # Feature 1
    # Add Student
    # -----------------------------
    def add_student(self):
        print("\n========== Add New Student ==========")

        student_id = input("Enter Student ID : ")
        name = input("Enter Student Name : ")
        age = input("Enter Student Age : ")
        course = input("Enter Course Name : ")

        student = Student(student_id, name, age, course)

        self.students.append(student)

        print("\nStudent added successfully!")

    # -----------------------------
    # Feature 2
    # View Students
    # -----------------------------
    def view_students(self):

        print("\n========== Student List ==========")

        if len(self.students) == 0:
            print("No students available.")
            return

        for student in self.students:
            student.display()

    # -----------------------------
    # Feature 3
    # Search Student
    # -----------------------------
    def search_student(self):

        print("\n========== Search Student ==========")

        search_id = input("Enter Student ID : ")

        found = False

        for student in self.students:

            if student.student_id == search_id:
                print("\nStudent Found\n")
                student.display()
                found = True
                break

        if not found:
            print("\nStudent not found.")

    # -----------------------------
    # Main Menu
    # -----------------------------
    def menu(self):

        while True:

            print("\n")
            print("=" * 60)
            print("      STUDENT MANAGEMENT SYSTEM")
            print("=" * 60)

            print("1. Add Student")
            print("2. View Students")
            print("3. Search Student")
            print("4. Exit")

            choice = input("\nEnter your choice: ")

            if choice == "1":
                self.add_student()

            elif choice == "2":
                self.view_students()

            elif choice == "3":
                self.search_student()

            elif choice == "4":
                print("\nThank you for using Student Management System.")
                print("Program Closed Successfully.")
                break

            else:
                print("\nInvalid choice! Please try again.")


# ============================================================
# Main Function
# ============================================================

def main():
    system = StudentManagementSystem()
    system.menu()


if __name__ == "__main__":
    main()