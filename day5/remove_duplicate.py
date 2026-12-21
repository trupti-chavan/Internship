def remove_fun():
    list1=[]
    n=int(input("Enter no. of list: "))
    for num in range(n):
        i=0
        num= int(input("Enter the list: "))
        list1.append(num)
    print(f"List: {list1}")
    unique_list = []
    for i in list1:
        if i not in unique_list:
            unique_list.append(i)
    print(f"List without duplicates: {unique_list}")
remove_fun()