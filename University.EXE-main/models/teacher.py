from models.person import *


class Teacher(Person):
    teacherCount = 0

    def __init__(self, name, surname, age, teacherID, salary):
        super().__init__(name, surname, age)

        self.teacherID = teacherID
        self.__salary = salary
        self.courses = []

        Teacher.teacherCount += 1

    def addCourse(self, course):
        if course not in self.courses:
            self.courses.append(course)
        else:
            print("Course already exists!")

    @property
    def salary(self):
        return self.__salary

    def __str__(self):
        return f"ID: {self.teacherID}\n{super().__str__()}"

    @classmethod
    def getTeacherCount(cls):
        return cls.teacherCount