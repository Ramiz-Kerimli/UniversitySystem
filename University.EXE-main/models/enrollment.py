from models.student import *
from models.course import *
from dataclasses import dataclass


@dataclass
class Enrollment:
    student: Student
    course: Course

    def getInfo(self):
        return (
            f"Student: {self.student.name} {self.student.surname}\n"
            f"Student ID: {self.student.studentID}\n"
            f"Course: {self.course.title}\n"
            f"Course ID: {self.course.courseID}"
        )