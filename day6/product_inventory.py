#2. Product Inventory
#• Create a dictionary containing product names and quantities.
#• Allow the user to purchase products.
#• Reduce the available quantity.
#• Display products that are out of stock

products = {
    "Pen": 10,
    "Book": 5,
    "Pencil": 8
}

print("Available Products:", products)

name = input("Enter product name: ").title()
qty = int(input("Enter quantity: "))

if name in products:
    if products[name] >= qty:
        products[name] = products[name] - qty
        print("Purchase successful!")
    else:
        print("Out of stock!")
else:
    print("Product not found!")

print("Updated Inventory:", products)

print("Out of Stock Products:")

for name, qty in products.items():
    if qty == 0:
        print(name)
