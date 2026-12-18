def asc_sort():
    list1=[]
    n=int(input("Enter the range of list: "))
    for i in range(n):
        num=int(input("Enter the no. in list: "))
        list1.append(num)
    print(f"List: {list1}")
    print('-'*80)
    list1.sort(reverse=True)
    print(f"Sorted list: {list1}")
    print(f"Second largest: {list1[1]}")
asc_sort()