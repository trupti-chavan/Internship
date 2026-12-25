#Create a class Item with name and price.
#Create a class Cart that contains multiple items.
#Add a method to calculate total price.

class Item:
    def __init__(self):
        self.name=None
        self.price=0.0

    def input(self):
        self.name=input("Enter Name: ")
        self.price=float(input("Enter Price: "))

    def display(self):
        print(f"Name of product: {self.name}")
        print(f"Price of product: {self.price}")

class Cart:
    def __init__(self,item):
        self.item_list=item

    def input_details(self):
        for item in self.item_list:
            item.input()

    def display_details(self):
        print("Product details...")
        for item in self.item_list:
            item.display()

    def total(self):
        total=0.0
        for item in self.item_list:
            total+=item.price
        print(f"Total of product: {total}")

i1=Item()
i2=Item()
item_list=[i1,i2]

c1=Cart(item_list)
c1.input_details()
c1.display_details()
c1.total()

    
        