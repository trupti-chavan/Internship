list1= [11,22,33,44,55]
print(f"List= {list1}")

def large():
    larger=list1[0]
    for i in list1:
        if i>larger:
           larger=i
    return print(f"{larger}")
        
large()