#Create a class Engine with attribute power.
#Create a class Car that has an Engine object.
#Display car and engine details.

class Engine:
    def __init__(self):
        self.power=None

    def input_power(self):
        self.power=int(input("Enter power: "))

    def display_power(self):
        print(f"Engine power: {self.power}")

class Car:
    def __init__(self):
        self.e=Engine()
        self.brand=None
        self.model=None
         
    def input_details(self):
            self.brand=str(input("Enter the brand: "))
            self.model=str(input("Enter the model: "))
            self.e.input_power()

    def print_details(self):
            print(f"Car brand: {self.brand}")
            print(f"Car model: {self.model}")
            self.e.display_power()

c1=Car()
c1.input_details()
c1.print_details()

