num=int(input("Enter number: "))

def pnz_no(num):
    if num==0:
        print(f"The number is zero...")
    elif num>0:
        print(f"The number is Positive...")
    else:
        print(f"The number is negative...")
pnz_no(num)