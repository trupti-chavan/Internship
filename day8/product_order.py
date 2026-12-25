#Create a class Product with name and price.
#Create a class Order that contains multiple products.
#Add a method to calculate the total order amount.

class Product:
    def __init__(self):
        self.name = None
        self.price = 0.0

    def input(self):
        self.name = input("Enter Name: ")
        self.price = float(input("Enter Price: "))

    def display(self):
        print(f"Name of product: {self.name}")
        print(f"Price of product: {self.price}")


class Order:
    def __init__(self, products):
        self.product_list = products

    def input_details(self):
        for product in self.product_list:
            product.input()

    def display_details(self):
        print("Product details...")
        for product in self.product_list:
            product.display()

    def total(self):
        total = 0.0
        for product in self.product_list:
            total += product.price
        print(f"Total order amount: {total}")
        return total


n = int(input("Enter number of products: "))
product_list = [Product() for _ in range(n)]

o1 = Order(product_list)
o1.input_details()
o1.display_details()
o1.total()
