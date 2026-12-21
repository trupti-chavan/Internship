def even():
    list1=[]
    n=int(input("Enter no. of elements: "))
    for num in range(n):
        num=int(input("Enter the elments of the list: "))
        list1.append(num)
    print(f"List1: {list1}")
    list2=[]
    for num in list1:
        if num%2==0:
            list2.append(num)
    print(f"Even no. List: {list2}")
even()