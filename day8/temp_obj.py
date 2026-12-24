#Create a class Temperature with a Celsius value.
#Add a method to convert it to Fahrenheit.

class Temp_conversion:
    def __init__(self):
        pass

    def input_details(self):
        self.c=float(input("Enter temperature in celcius: "))

    def conversion(self):
        print(f"Temp in fahrenheit: {(self.c*1.8)+32}")

t1=Temp_conversion()
t1.input_details()
t1.conversion()