#Create a class Calculator with methods:
#add(a, b)
#subtract(a, b)
#multiply(a, b)
#divide(a, b)

class Calculator:
    def __init__(self):
        pass

    def input_details(self):
        self.a=float(input("Enter a: "))
        self.b=float(input("Enter b: "))

    def addition(self):
        print(f"Addition: {self.a+self.b}")

    def subtraction(self):
        print(f"Subtraction: {self.a-self.b}")

    def multiplication(self):
        print(f"multiplication: {self.a*self.b}")

    def division(self):
        if(self.b>0):
            print(f"Division: {self.a/self.b}")
        else:
            print("Invalid value of b...")
c1=Calculator()
c1.input_details()
c1.addition()
c1.subtraction()
c1.multiplication()
c1.division()

