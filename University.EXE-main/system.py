from universaty import *

university = University("MIT University")


def app():
 try:
    while True:
        print(f"""
========== {university.name} ==========

        1. Add Student
        2. Add Teacher
        3. Add Course
        4. Show Students
        5. Show Teachers
        6. Show Courses
        7. Find Student
        8. Find Teacher
        9. Find Course
        10. Enroll Student
        11. Show Enrollments
        12. Remove Student

            0. Exit
=======================================
""")

        choice = input("Enter your choice: ")

        if choice == "1":
            university.addStudent()

        elif choice == "2":
            university.addTeacher()

        elif choice == "3":
            university.addCourse()

        elif choice == "4":
            university.showStudents()

        elif choice == "5":
            university.showTeachers()

        elif choice == "6":
            university.showCourses()

        elif choice == "7":
            studentID = input("Enter student ID: ")
            student = university.findStudent(studentID)
            print(student if student else "Student not found!")

        elif choice == "8":
            teacherID = input("Enter teacher ID: ")
            teacher = university.findTeacher(teacherID)
            print(teacher if teacher else "Teacher not found!")

        elif choice == "9":
            courseID = input("Enter course ID: ")
            course = university.findCourse(courseID)
            print(course if course else "Course not found!")

        elif choice == "10":
            university.enrollStudent()

        elif choice == "11":
            university.showEnrollments()

        elif choice == "12":
            university.removeStudent()

        elif choice == "0":
            print("Goodbye...")
            break

        else:
            print("Invalid choice!")
 except Exception as e:
    print(f"An error occurred: {e}")