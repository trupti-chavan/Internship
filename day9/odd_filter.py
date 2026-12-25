#Given a list of integers, use filter() to extract all odd numbers.

def odd():
    list1=[]
    n=int(input("Enter the no. of elements: "))
    for num in range(n):
        num=int(input("Enter the list: "))
        list1.append(num)
    print(f"Original List: {list1}")
    odd=lambda n: n%2==1
    res=list(filter(odd,list1))
    print(f"Odd nos from list: {res}")
odd()