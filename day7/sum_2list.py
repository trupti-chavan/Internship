#  Given two lists of numbers, use map() to create a new list containing the sum of corresponding elements.

def sum_2list():
    list1=[1,2,3,4,5,6,7,8,9,10]
    list2=[11,22,33,44,55,66,77,88,99,100]
    print(f"List1: {list1}")
    print(f"List2: {list2}")
    sum=lambda n1,n2: n1+n2
    sum_res=list(map(sum,list1,list2))
    print(f"Sum of both list: {sum_res}")
sum_2list()