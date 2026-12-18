num1=int(input("enter first no: "))
num2=int(input("enter second no: "))
num3=int(input("enter third no: "))
print(f"num1= {num1} num2 = {num2} num3 = {num3}")
def max_no(num1,num2,num3):
    if(num1>num2 and num1>num3):
        return num1
    elif num2>num3:
        return num2
    else:
        return num3
maxno=max_no(num1,num2,num3)
print(f"max no:{maxno}")