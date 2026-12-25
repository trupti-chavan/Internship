#Create a class Employee with name and salary.
#Create a class Company that stores multiple employees.
#Add a method to display all employee details.

class Employee:
    def __init__(self):
        self.name=None
        self.salary=0.0

    def input(self):
        self.name=input("Enter the name: ")
        self.salary=float(input("Enter the salary: "))

    def display(self):
        print(f"Employee Name: {self.name} ")
        print(f"Employee salary: {self.salary} ")

class Company:
    def __init__(self,emp):
        self.emp_list=emp

    def input_details(self):
        for emp in self.emp_list:
            emp.input()

    def print_detail(self):
        for emp in self.emp_list:
            emp.display()

e1=Employee()
e2=Employee()
emp_list=[e1,e2]

c1=Company(emp_list)
c1.input_details()
c1.print_detail()


