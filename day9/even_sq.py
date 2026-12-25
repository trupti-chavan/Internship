# From a list of integers, use filter() to select even numbers, then use map() to square them.

def even_sq():
    list1=[]
    n=int(input("Enter the no. of elements: "))
    for num in range(n):
        num=int(input("Enter the list: "))
        list1.append(num)
    print(f"Original list: {list1}")
    even=lambda n:n%2==0
    res1=list(filter(even,list1))
    print(f"Even nos: {res1}")
    sq=lambda n: n**2
    res2=list(map(sq,res1))
    print(f"Square of even nos: {res2}")
even_sq()