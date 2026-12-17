n=int(input("Enter no.: "))
print(f"Number: {n}")

def fact_fun():
    i=1
    fact=1
    while i<=n:
        fact=i*fact
        i+=1
        
    return print(f"factorial of no.: {fact}")
fact_fun()
