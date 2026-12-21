def remove_list():
    list1=[]
    n=int(input("Enter the no. of elements: "))
    for num in range(n):
        num=int(input("Enter the elements in list: "))
        list1.append(num)
    print(f"List1: {list1}")
    list1.clear()
    print(f"List After clear: {list1}")
remove_list()