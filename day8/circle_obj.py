#Create a class Circle with radius.
#Add a method to calculate the area.

class Circle:
    def __init__(self):
        self.r=12

    def input_details(self):
        self.r=float(input("Enter radius: "))

    def cal_area(self):
        return 3.14*self.r*self.r

c1=Circle()
c1.input_details()
area=c1.cal_area()
print(f"Area: {area}")
    
    