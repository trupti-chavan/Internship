def greater():
    list1=[]
    n=int(input("Enter no. of elements: "))
    for num in range(n):
        num=int(input("Enter the elments of the list: "))
        list1.append(num)
    print(f"List1: {list1}")
    list2=[]
    for num in list1:
        if num>=10:
            list2.append(num)
    print(f"List2: {list2}")
greater()