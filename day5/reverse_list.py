def reverse_list():
    list1=[]
    n=int(input("Enter the no. of element: "))
    for num in range(n):
        num=int(input("Ente the elements in the list: "))
        list1.append(num)
    print(f"List1: {list1}")
    list2=[]
    for n in list1:
        list2.insert(0,n)
    print(f"Reverse list: {list2}")
reverse_list()