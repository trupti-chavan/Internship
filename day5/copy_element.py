def copy_element():
    list1=[]
    n=int(input("Enter no. of element: "))
    for num in range(n):
        num=int(input("Enter the element in list: "))
        list1.append(num)
    print(f"List: {list1}")
    copy_list=[]
    for i in list1:
        copy_list.append(i)
    print(f"Copy list: {copy_list}")
copy_element()