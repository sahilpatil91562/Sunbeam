#Create a class Student with name and marks.
#Add a method to display student details.
class Student():
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def print_details(self):
        print(f"Name:{self.name}")
        print(f"Marks:{self.marks}")

p1=Student("Sahil",80)
p1.print_details()

p2=Student("Arya",90)
p2.print_details()