# Given a list of numbers, use filter() to extract numbers divisible by 3.

def divisible_by3():
    list1=[]
    n=int(input("Enter the no. of elements: "))
    for num in range(n):
        num=int(input("Enter the list: "))
        list1.append(num)
    print(f"Original list: {list1}")
    div=lambda n: n%3==0
    res=list(filter(div,list1))
    print(f"Divisible by 3: {res}")
divisible_by3()