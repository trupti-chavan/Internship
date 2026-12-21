def merge_list():
    list1=[]
    list2=[]
    n=int(input("Enter the no. of element: "))
    for num1 in range(n):
        num1=int(input("Enter the elements in list1: "))
        list1.append(num1)
    print(f"List1: {list1}")

    for num2 in range(n):
        num2=int(input("Enter the elements in list2: "))
        list2.append(num2)
    print(f"List2: {list2}")
    merge_list=[]
    for i in list1:      
        merge_list.append(i)
    for i in list2:
        merge_list.append(i)

    print(f"Mergered list: {merge_list}")

merge_list()

