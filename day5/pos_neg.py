def pn_fun():
    list1= []
    n=int(input("Enter how many elements in the list: "))
    for i in range(n):
        num=int(input("Enter the no in list: "))
        list1.append(num)
    print(f"List= {list1}")
    pcount=0
    ncount=0
    for num in list1:
        if num>0:
           pcount=pcount+1
    
        else:
            ncount=ncount+1
    print(f"negative count: {ncount}")
    print(f"positive count: {pcount}")
        
pn_fun()