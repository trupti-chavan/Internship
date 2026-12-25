#Create a class Student with name.
#Create a class Classroom that stores a list of students.
#Add a method to display all student names.

class Student:
    def __init__(self):
        self.s_name = None

    def input_name(self):
        self.s_name = str(input("Enter Student name: "))

    def display_name(self):
        print(f"Student name: {self.s_name}")

class Classroom:
    def __init__(self, students):
        self.s_list = students

    def input_details(self):
        for s in self.s_list:
            s.input_name()

    def display_all_students(self):
        print("\n--- All Students in Classroom ---")
        for s in self.s_list:
            s.display_name()

s1 = Student()
s2 = Student()
student_list = [s1, s2]

c1 = Classroom(student_list)
c1.input_details()
c1.display_all_students()
