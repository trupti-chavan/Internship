# Given a list of numbers, use filter() to extract negative numbers.

def neg():
    list1=[]
    n=int(input("Enter the no. of elements: "))
    for num in range(n):
        num=int(input("Enter the list: "))
        list1.append(num)
    print(f"Original list: {list1}")
    neg=lambda n: n<0
    res=list(filter(neg,list1))
    print(f"Positive nos. from list: {res}")
neg()