#Given two lists of equal length, use map() to create a new list containing the product of corresponding elements.

def product_2list():
    list1=[]
    a=int(input("Enter the no. of elements in list 1: "))
    for n1 in range(a):
        n1=int(input("Enter the list: "))
        list1.append(n1)
    print(f"List: {list1}")

    list2=[]
    print("Enter list 2: ")
    for n2 in range(a):
        n2=int(input("Enter the list: "))
        list2.append(n2)
    print(f"List: {list2}")

    product=lambda n1,n2: n1*n2
    res=list(map(product,list1,list2))
    print(f"Sum of both list: {res}")
product_2list()