# Given two lists of equal length, use map() to create a new list containing the sum of corresponding elements.

def sum_2list():
    list1=[]
    a=int(input("Enter the no. of elements in list 1: "))
    for n1 in range(a):
        n1=int(input("Enter the list: "))
        list1.append(n1)
    print(f"List: {list1}")

    list2=[]
    b=int(input("Enter the no. of elements in list 2: "))
    for n2 in range(b):
        n2=int(input("Enter the list: "))
        list2.append(n2)
    print(f"List: {list2}")

    sum=lambda n1,n2: n1+n2
    sum_res=list(map(sum,list1,list2))
    print(f"Sum of both list: {sum_res}")
sum_2list()