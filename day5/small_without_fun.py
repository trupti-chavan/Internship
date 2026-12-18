list1= [11,22,33,44,55]
print(f"List= {list1}")

def small():
    small=list1[0]
    for i in list1:
        if i<small:
           small=i
    return print(f"{small}")
        
small()