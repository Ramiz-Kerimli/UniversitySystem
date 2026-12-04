from models.person import *


class Student(Person):
    studentCount = 0

    def __init__(self, name, surname, age, studentID, scholarshipID):
        super().__init__(name, surname, age)

        self.studentID = studentID
        self.scholarshipID = scholarshipID
        self.__grades = []

        Student.studentCount += 1

    def addGrade(self, grade):
        if 0 <= grade <= 100:
            self.__grades.append(grade)
        else:
            print("Invalid grade!")

    @property
    def grades(self):
        return self.__grades.copy()

    def getAverage(self):
        if len(self.__grades) == 0:
            return 0

        return sum(self.__grades) / len(self.__grades)

    def __str__(self):
        return f"""
ID: {self.studentID}
Scholarship ID: {self.scholarshipID}
{super().__str__()}
"""

    @classmethod
    def getStudentCount(cls):
        return cls.studentCount