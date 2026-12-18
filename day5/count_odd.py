def odd():
    list1= []
    n=int(input("Enter how many elements in the list: "))
    for i in range(n):
        
        num=int(input("Enter the no in list: "))
        list1.append(num)
    print(f"List= {list1}")
    count=0
    for num in list1:
        if num%2==1:
           count=count+1
    print(f"count: {count}")
        
odd()