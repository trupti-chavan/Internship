def common_element():
    list1=[]
    list2=[]
    n= int(input("Enter no. of elements in list: "))
    for num1 in range(n):
        num1 = int(input("Enter the elements in the list: "))
        list1.append(num1)
    print(f"List1: {list1}")
    for num2 in range(n):
        num2 = int(input("Enter the elements in the list: "))
        list2.append(num2)
    print(f"List1: {list2}")
    i=0
    j=0
    for i in range(n):
        for j in range(n):
            if list1[i]==list2[j]:
                print(f"Common element: {list2[j]}")
common_element()