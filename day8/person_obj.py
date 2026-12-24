#Create a class Person with attributes: name and age.
#Create an object and print its details.

class Person:
    def __init__(self,name:str,age:int):
        self.name=name
        self.age=age

    def print_details(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

p1=Person("Trupti",19)
p1.print_details()