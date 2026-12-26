class Student:
    def __init__(self, name):
        self.name = name


class Classroom:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display(self):
        print("Student Names:")

        for student in self.students:
            print(student.name)



s1 = Student("Sahil")
s2 = Student("Rahul")
s3 = Student("Amit")


c1 = Classroom()


c1.add_student(s1)
c1.add_student(s2)
c1.add_student(s3)


c1.display()