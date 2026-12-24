#Create a class Address with city and state.
#Create a class Person that has an Address object.
#Display person and address details.

class Address:
    def __init__(self):
        pass

    def input_address(self):
        self.city=str(input("Enter the City: "))
        self.state=str(input("Enter the State: "))


    def display_address(self):
        print(f"City: {self.city}")
        print(f"State: {self.state}")

class Person:
    def __init__(self):
        self.a=Address()

    def input_person(self):
        self.name=str(input("Enter Person name: "))
        self.a.input_address()

    def display_person(self):
        print(f"\nName: {self.name}")
        self.a.display_address()

b1=Person()
b1.input_person()
b1.display_person()