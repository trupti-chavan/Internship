n=int(input("Enter no.: "))
print(f"Number: {n}")

def sum_fun():
    i=1
    while i<=n:
        sum=i+n
        i+=1
    return print(f"Sum of n no.: {sum}")
sum_fun()
