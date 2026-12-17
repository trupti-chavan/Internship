num=int(input("Enter number: "))

def pnz_no():
    if num==0:
        return print(f"The number is zero...")
    elif num>0:
        return print(f"The number is Positive...")
    else:
        return print(f"The number is negative...")
pnz_no()