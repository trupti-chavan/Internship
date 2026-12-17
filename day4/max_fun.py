n1=int(input("Enter the number 1: "))
n2=int(input("Enter the number 2: "))
n3=int(input("Enter the number 3: "))

def Max_no(n1,n2,n3):
    if n1>n2 and n1>n3:
        print(f"{n1} is larger...")
    elif n2>n3:
        print(f"{n2} is larger...")
    else:
        print(f"{n3} is larger...")
Max_no(n1,n2,n3)
