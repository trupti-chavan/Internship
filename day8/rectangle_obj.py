#Create a class Rectangle with length and width.
#Add a method to calculate and return the area.

class Rectangle:
    def __init__(self):
        self.length=22.00
        self.breadth=2.00
        print("Inside the initializer...")

    def input_details(self):
        self.length=float(input("Enter the length: "))
        self.breadth=float(input("Enter the Breadth: "))

    def cal_area(self):
        return self.length*self.breadth
    
r1=Rectangle()
r1.input_details()
area=r1.cal_area()
print(f"Area: {area}")
