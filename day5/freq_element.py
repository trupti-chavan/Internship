def freq():
    list1=[]
    n=int(input("Enter no. of elements: "))
    for num in range(n):
        num=int(input("Enter the elments of the list: "))
        list1.append(num)
    print(f"List1: {list1}")
    element=int(input("Enter element: "))
    freq=0
    for num in list1:
        if num==element:
            freq+=1
    print(f"Frequency of element: {freq}")
freq()