#Create a class Teacher with name.
#Create a class Course that is associated with a Teacher.
#Display course and teacher details.

class Teacher:
    def __init__(self):
        self.t_name=None

    def input_name(self):
        self.t_name=str(input("Enter Teacher name: "))
        
    def display_name(self):
        print(f"Teacher name: {self.t_name}")
        
class Course:
    def __init__(self,Teacher):
        self.t= Teacher

    def input_details(self):
        self.name=str(input("Enter Course name: "))
        self.t.input_name()

    def display_details(self):
        print(f"\nCourse Name: {self.name}")
        self.t.display_name()
t=Teacher()

c1=Course(t)
c1.input_details()
c1.display_details()