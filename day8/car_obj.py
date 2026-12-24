#Create a class Car with attributes: brand and model.
#Add a method to display car details.

class Car:
    def __init__(self,brand:str,model:str):
        self.brand=brand
        self.model=model

    def print_details(self):
        print(f"Car brand: {self.brand}")
        print(f"Car model: {self.model}")
c1=Car("Mahindra","Scorpio")
c1.print_details()
print('-'*50)

c2=Car("Toyota","Fortuner")
c2.print_details()
print('-'*50)
