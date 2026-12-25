# Given a list of integers, use filter() to extract all even numbers.

def even():
    list1=[]
    n=int(input("Enter the no. of elements: "))
    for num in range(n):
        num=int(input("Enter the list: "))
        list1.append(num)
    print(f"Original List: {list1}")
    even=lambda n: n%2==0
    res=list(filter(even,list1))
    print(f"Even nos from list: {res}")
even()