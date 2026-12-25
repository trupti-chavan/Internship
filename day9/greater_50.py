# Given a list of numbers, use filter() to extract numbers greater than 50.

def greater():
    list1=[]
    n=int(input("Enter the no. of elements: "))
    for num in range(n):
        num=int(input("Enter the list: "))
        list1.append(num)
    print(f"Original List: {list1}")
    gtr=lambda n: n>50
    res=list(filter(gtr,list1))
    print(f"Greater nos than 50 from list: {res}")
greater()