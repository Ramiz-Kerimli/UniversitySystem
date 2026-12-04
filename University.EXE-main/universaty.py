from models.student import *
from models.teacher import *
from models.course import *
from models.enrollment import *


class University:
    def __init__(self, name):
        self.name = name
        self.students = []
        self.teachers = []
        self.courses = []
        self.enrollments = []

    def addStudent(self):
        name = input("Enter name: ")
        surname = input("Enter surname: ")
        age = int(input("Enter age: "))
        studentID = input("Enter student ID: ")
        scholarshipID = input("Enter scholarship ID: ")

        for student in self.students:
            if student.studentID == studentID:
                print("Student already exists!")
                return

        student = Student(name, surname, age, studentID, scholarshipID)
        self.students.append(student)

        print("Student added successfully!")

    def addTeacher(self):
        name = input("Enter name: ")
        surname = input("Enter surname: ")
        age = int(input("Enter age: "))
        teacherID = input("Enter teacher ID: ")
        salary = float(input("Enter salary: "))

        for teacher in self.teachers:
            if teacher.teacherID == teacherID:
                print("Teacher already exists!")
                return

        teacher = Teacher(name, surname, age, teacherID, salary)
        self.teachers.append(teacher)

        print("Teacher added successfully!")

    def addCourse(self):
        courseID = input("Enter course ID: ")
        title = input("Enter course title: ")
        teacherID = input("Enter teacher ID: ")

        for course in self.courses:
            if course.courseID == courseID:
                print("Course already exists!")
                return

        teacher = self.findTeacher(teacherID)

        if teacher is None:
            print("Teacher not found!")
            return

        course = Course(courseID, title, teacher)
        self.courses.append(course)
        teacher.addCourse(course)

        print("Course added successfully!")

    def showStudents(self):
        if not self.students:
            print("No students found!")
            return

        for student in self.students:
            print(student)
            print("-" * 30)

    def showTeachers(self):
        if not self.teachers:
            print("No teachers found!")
            return

        for teacher in self.teachers:
            print(teacher)
            print(f"Salary: {teacher.salary}")
            print("-" * 30)

    def showCourses(self):
        if not self.courses:
            print("No courses found!")
            return

        for course in self.courses:
            print(f"""
Course ID: {course.courseID}
Title: {course.title}
Teacher: {course.teacher.name}
Students: {len(course)}
""")
            print("-" * 30)

    def findStudent(self, studentID=None):
        if studentID is None:
            studentID = input("Enter student ID: ")

        for student in self.students:
            if student.studentID == studentID:
                return student

        return None

    def findTeacher(self, teacherID=None):
        if teacherID is None:
            teacherID = input("Enter teacher ID: ")

        for teacher in self.teachers:
            if teacher.teacherID == teacherID:
                return teacher

        return None

    def findCourse(self, courseID=None):
        if courseID is None:
            courseID = input("Enter course ID: ")

        for course in self.courses:
            if course.courseID == courseID:
                return course

        return None

    def enrollStudent(self):
        studentID = input("Enter student ID: ")
        courseID = input("Enter course ID: ")

        student = self.findStudent(studentID)
        course = self.findCourse(courseID)

        if student is None:
            print("Student not found!")
            return

        if course is None:
            print("Course not found!")
            return

        for enrollment in self.enrollments:
            if enrollment.student == student and enrollment.course == course:
                print("Student already enrolled!")
                return

        course.addStudent(student)

        enrollment = Enrollment(student, course)
        self.enrollments.append(enrollment)

        print("Student enrolled successfully!")

    def showEnrollments(self):
        if not self.enrollments:
            print("No enrollments found!")
            return

        for enrollment in self.enrollments:
            print(f"""
Student: {enrollment.student.name} {enrollment.student.surname}
Student ID: {enrollment.student.studentID}
Course: {enrollment.course.title}
Course ID: {enrollment.course.courseID}
Teacher: {enrollment.course.teacher.name}
""")
            print("-" * 30)

    def removeStudent(self):
        studentID = input("Enter student ID: ")

        student = self.findStudent(studentID)

        if student is None:
            print("Student not found!")
            return

        for course in self.courses:
            course.removeStudent(student)

        for enrollment in self.enrollments[:]:
            if enrollment.student == student:
                self.enrollments.remove(enrollment)

        self.students.remove(student)

        print("Student removed successfully!")