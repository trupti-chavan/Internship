#Create a class Student with name and marks.
#Add a method to display student details.

class Student:
    def __init__(self):
        self.name="Trupti"
        self.marks=8.10

    def input_details(self):
        self.name=str(input("Enter the name: "))
        self.marks=float(input("Enter the marks: "))

    def print_details(self):
        print(f"Name: {self.name}")
        print(f"Marks: {self.marks}")

s1=Student()
s1.input_details()
s1.print_details()