a=int(input("Enter no.1: "))
b=int(input("Enter no.2: "))
op=input("Enter the choice (+,-,*,/): ").strip()

def menu_driven(a,b,op):
    if op=='+' :
        return print(f"Addition: {a+b}")
    elif op =='-':
        return print(f"Subtraction: {a-b}")
    elif op =='*':
        return print(f"Multiplication: {a*b}")
    elif op =='/':
       if b == 0:
         print("Error: Cannot divide by zero")
       else:
          print(f"Division: {a / b}")
    else:
        return print("Invalid Choice...")
menu_driven(a,b,op)