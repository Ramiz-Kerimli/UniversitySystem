from dataclasses import dataclass, field


@dataclass
class Course:
    courseID: str
    title: str
    teacher: object
    student: list = field(default_factory=list)

    def addStudent(self, student):
        if student not in self.student:
            self.student.append(student)
            print("Student added to course!")
        else:













































            print("Student already exists!")

    def removeStudent(self, student):
        if student in self.student:
            self.student.remove(student)
            print("Student removed from course!")
        else:
            print("Student not found!")

    def __len__(self):
        return len(self.student)

    