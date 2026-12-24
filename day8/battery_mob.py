#Create a class Battery with capacity.
#Create a class Mobile that contains a Battery object.
#Display mobile and battery details.

class Battery:
    def __init__(self):
        pass

    def input_capacity(self):
        self.capacity=int(input("Enter capacity: "))

    def display_capacity(self):
        print(f"Battery capacity: {self.capacity}")

class Mobile:
    def __init__(self):
        self.b=Battery()
         
    def input_details(self):
            self.brand=str(input("Enter the brand: "))
            self.model=str(input("Enter the model: "))
            self.b.input_capacity()

    def print_details(self):
            print(f"\nMobile brand: {self.brand}")
            print(f"mobile model: {self.model}")
            self.b.display_capacity()

m1=Mobile()
m1.input_details()
m1.print_details()