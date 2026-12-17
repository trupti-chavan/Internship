name=str(input("Enter name: "))
age=int(input("Enter age: "))
city=str(input("Enter City: "))
def show_details():
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"City: {city.upper()}")
    if age<=18:
        print(f"{name} is Minor")
    elif age>=18 and age<=59:
        print(f"{name} is Adult")
    else:
        print(f"{name} senior Citizen")
show_details()

